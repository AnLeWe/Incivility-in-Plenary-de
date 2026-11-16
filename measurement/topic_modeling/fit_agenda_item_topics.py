"""Corrected LDA run on agenda items (TOPs), plan: ~/.claude/plans/with-wider-k-rankge-bubbly-beaver.md.

Writes to DATA_ROOT/measurement/topic_model/agenda_items/:
- prepared/: tops.parquet (top_id, state, period, date, n_tokens, in_fit, in_sample, flags),
  vocabulary.json, dtm.npz (all TOPs x vocabulary, float64), docs.pkl (ordered tokens, the
  coherence reference), prepared.json (settings, versions, hashes).
- fits/<stage>_<lib>_k<K>_a<alpha>_s<seed>.pkl (+ .json, + .log with the ELBO / topic-diff trace).
- metrics/<stage>.parquet: per-word ELBO, c_v and UMass at topn 10/15/20/25, diversity (top 25).

Usage (topic_modeling_env, from the repo root):
    python measurement/topic_modeling/fit_agenda_item_topics.py prepare
    python measurement/topic_modeling/fit_agenda_item_topics.py fit <stage> [--workers 9]
    python measurement/topic_modeling/fit_agenda_item_topics.py evaluate <stage>
    python measurement/topic_modeling/fit_agenda_item_topics.py decide <stage>
    python measurement/topic_modeling/fit_agenda_item_topics.py all        # the whole chain, unattended

Versions: TOPIC_MODEL_VERSION=v2 (environment variable, read at import so worker processes see it)
writes to agenda_items_v2/ with the v2 vocabulary rule (VOCAB below); unset = the first run
(2026-11-12, agenda_items/), which is kept as is. Full-corpus stages were named fine_k<K> in the
first run and full_k<K> from v2 on.
"""
import os

for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[var] = "1"  # one core per fit, fits run in parallel processes

import argparse
import contextlib
import hashlib
import json
import logging
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import scipy.sparse as sp
from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
load_dotenv(HERE.parents[1] / ".env")  # repo root

from topic_modeling_lib import (  # noqa: E402
    build_dtm, build_vocabulary, clean_tokens, fit_lda, keep_vocabulary, lda_elbo_per_word, lda_gamma, converged_at, sklearn_elbo_trace,
    lda_topic_word, load_corpus, tokenize_in_chunks, topic_diversity, umass_mimno,
)

VERSION = os.environ.get("TOPIC_MODEL_VERSION", "")
OUT = Path(os.environ["DATA_ROOT"]) / "measurement" / "topic_model" / ("agenda_items" + (f"_{VERSION}" if VERSION else ""))

# token cache of the 2026-10-03 run (must match it, or spaCy reruns for 3 h)
RUN_PARAMS = {
    "corpus": "tops_since_2009-09-29.parquet", "min_words": 50, "by_paragraph": True, "states": None,
    "pre_post": None, "sample_n": None, "sample_seed": 20260814, "preprocessing": "de_core_news_lg_3.8.0",
}
CHUNK_SIZE = 2000

# vocabulary, decided 2026-11-11 (same lists as agenda_item_topics.ipynb)
MIN_TOKENS = 50
FILLERS = ["herr", "dame", "geehrt", "kollege", "kollegin", "sagen"]
STATE_WORDS = [
    "bayern", "bayerisch", "berlin", "berliner", "brandenburg", "brandenburger", "brandenburgisch",
    "bremen", "bremer", "bremisch", "hamburg", "hamburger", "hamburgisch", "hessen", "hessisch",
    "niedersachsen", "niedersachse", "niedersächsisch", "saarland", "saarländisch", "sachsen", "sachse",
    "sächsisch", "thüringen", "thüringer", "thüringisch", "württemberg", "württembergisch",
    "badenwürttembergisch", "rheinland", "westfalen", "vorpommern", "holstein", "anhalt", "freistaat",
    "stuttgart", "stuttgarter", "münchen", "münchner", "potsdam", "potsdamer", "wiesbaden", "schwerin",
    "hannover", "düsseldorf", "mainz", "saarbrücken", "dresden", "dresdner", "magdeburg", "kiel", "erfurt",
]
ADDRESS_WORDS = ["frau"]
TITLE_WORDS = [
    "präsidentin", "vizepräsidentin", "landtagspräsidentin", "ministerpräsidentin", "kollegin", "ministerin",
    "staatsministerin", "staatssekretärin", "senatorin", "bürgermeisterin", "staatsrätin", "abg",
    "abgeordneter", "abgeordnete",
]
NO_BELOW_SHARE = 0.005
# v2 (audit 2026-11-14): party names and transcribed reactions leave the vocabulary (they track AfD
# presence and debate tone, not policy content); the upper pruning bound drops from 99 % to 50 %
# because 99 % removed nothing (most frequent word in 85 % of TOPs) and 113 words in more than
# half of all TOPs are parliament language (fraktion, antrag, drucksache ...) and generic verbs.
PARTY_WORDS = ["afd", "spd", "cdu", "csu", "grüne", "fdp", "linke", "npd", "bsw", "piraten", "ssw"]
STAGE_DIRECTION_WORDS = ["beifall", "zwischenruf", "zuruf", "lachen", "gelächter", "heiterkeit", "unruhe", "glocke"]
VOCAB = {
    "": {"no_above_share": 0.99, "extra_stopwords": []},
    "v2": {"no_above_share": 0.5, "extra_stopwords": PARTY_WORDS + STAGE_DIRECTION_WORDS},
}[VERSION]
SAMPLE_SHARE, SAMPLE_SEED = 0.20, 20261112   # stratified by state x period, within the fitting set
COHERENCE_TOPN = [10, 15, 20, 25]
ETA = 0.01

# Stages. Each config: (lib, K, alpha, passes, seed, data) with data in {"sample", "fit", "equiv"}.
# P (passes) is set from the pilot trace; the screen and coarse stages use PMAX and are cut
# back to P only for the comparison if needed (the trace shows where each fit flattened).
PMAX = 150
# full-corpus seeds: primary K (within 1 SD) gets 3 sklearn + 2 gensim runs for per-topic stability,
# the alternative K (within 2 SD) 1 + 1 for the K comparison at area level. v1 had 2 + 1 at both.
FULL_SEEDS = {
    "primary": [("sklearn", 20261117), ("sklearn", 20261118), ("gensim", 20261119), ("sklearn", 20261120), ("gensim", 20261121)],
    "alternative": [("sklearn", 20261117), ("gensim", 20261119)],
}
STAGES = {
    "equiv": [("gensim", 20, 0.1, 20, 20261113, "equiv"), ("sklearn", 20, 0.1, 20, 20261113, "equiv")],
    # K=80 first: 6 workers take one K=80 fit each, 3 workers two K=40 fits each, so all end together
    "alpha": [("sklearn", k, a, PMAX, 20261114, "sample") for k in (80, 40) for a in (0.01, 0.05, 0.1, 0.2, 0.5, 1.0)],
}


def prepare() -> None:
    """Tokens from cache -> second cleaning pass -> fitting set -> pruning -> saved matrices."""
    import spacy

    nlp_meta = spacy.load("de_core_news_lg", exclude=["tok2vec", "tagger", "morphologizer", "parser",
                                                      "lemmatizer", "attribute_ruler", "ner", "senter"]).meta
    assert f"{nlp_meta['lang']}_{nlp_meta['name']}_{nlp_meta['version']}" == RUN_PARAMS["preprocessing"]

    corpus_df = load_corpus(os.environ["DATA_ROOT"], sample_n=None, seed=RUN_PARAMS["sample_seed"],
                            corpus_file=RUN_PARAMS["corpus"], min_words=RUN_PARAMS["min_words"])

    def no_spacy(_):
        raise RuntimeError("token cache miss: refusing to rerun spaCy")

    tokenized = tokenize_in_chunks(no_spacy, corpus_df["text"].tolist(), RUN_PARAMS, chunk_size=CHUNK_SIZE)

    mandates = pd.read_parquet(Path(os.environ["DATA_ROOT"]) / "raw" / "stateparl_v3_parquet" / "stateparl_v3_mandates.parquet")
    surnames = set(mandates["speaker_mandate"].str.split().str[-1].str.lower())
    fillers = set(FILLERS) | set(STATE_WORDS) | set(VOCAB["extra_stopwords"])
    clean = clean_tokens(tokenized, fillers, set(ADDRESS_WORDS), set(TITLE_WORDS) | surnames)
    n_tokens = np.array([len(d) for d in clean])
    in_fit = n_tokens >= MIN_TOKENS

    dictionary = build_vocabulary([d for d, f in zip(clean, in_fit) if f], NO_BELOW_SHARE, VOCAB["no_above_share"])
    docs = keep_vocabulary(clean, dictionary)
    dtm = build_dtm(docs, dictionary).tocsr()
    vocab = [dictionary[i] for i in range(len(dictionary))]

    from spacy.lang.de.stop_words import STOP_WORDS
    assert not set(vocab) & (fillers | STOP_WORDS)
    assert dtm.sum() == sum(len(d) for d in docs)

    tops = corpus_df[["top_id", "protocol_id", "state", "period", "date", "top_seq"]].copy()
    tops["n_tokens"] = n_tokens
    tops["n_tokens_vocab"] = np.asarray(dtm.sum(axis=1)).ravel().astype(int)
    tops["in_fit"] = in_fit
    heading = corpus_df["text"].str.slice(0, 400)
    tops["segment_0"] = corpus_df["top_seq"] == 0
    tops["question_time"] = heading.str.contains(
        r"Fragestunde|Mündliche Anfrage|Dringliche Anfrage|Kleine Anfrage|Regierungsbefragung", case=False)
    tops["budget"] = heading.str.contains(r"Haushaltsgesetz|Haushaltsplan|Einzelplan|Nachtragshaushalt", case=False)
    fit_rows = tops[tops["in_fit"]]
    sample_idx = fit_rows.groupby(["state", "period"], group_keys=False).apply(
        lambda g: g.sample(frac=SAMPLE_SHARE, random_state=SAMPLE_SEED)).index
    tops["in_sample"] = tops.index.isin(sample_idx)

    out = OUT / "prepared"
    out.mkdir(parents=True, exist_ok=True)
    tops.to_parquet(out / "tops.parquet", index=False)
    sp.save_npz(out / "dtm.npz", dtm)
    (out / "vocabulary.json").write_text(json.dumps(vocab, ensure_ascii=False))
    joblib.dump(docs, out / "docs.pkl")
    import gensim, sklearn
    record = {
        "version": VERSION, "run_params": RUN_PARAMS, "min_tokens": MIN_TOKENS, "fillers": FILLERS,
        "state_words": STATE_WORDS, "extra_stopwords": VOCAB["extra_stopwords"],
        "address_words": ADDRESS_WORDS, "title_words": TITLE_WORDS, "n_surnames": len(surnames),
        "no_below_share": NO_BELOW_SHARE, "no_above_share": VOCAB["no_above_share"],
        "sample_share": SAMPLE_SHARE, "sample_seed": SAMPLE_SEED, "n_tops": len(tops),
        "n_fit": int(in_fit.sum()), "n_sample": int(tops["in_sample"].sum()), "n_vocab": len(vocab),
        "n_tokens_total": int(dtm.sum()), "nnz": int(dtm.nnz),
        "versions": {"gensim": gensim.__version__, "sklearn": sklearn.__version__, "spacy": spacy.__version__,
                     "numpy": np.__version__, "scipy": sp.__name__ and __import__("scipy").__version__},
        "hash_top_ids": hashlib.sha1("\n".join(tops["top_id"].astype(str)).encode()).hexdigest(),
        "hash_vocabulary": hashlib.sha1("\n".join(vocab).encode()).hexdigest(),
        "hash_lib": hashlib.sha1((HERE / "topic_modeling_lib.py").read_bytes()).hexdigest(),
    }
    (out / "prepared.json").write_text(json.dumps(record, indent=1, ensure_ascii=False))
    print(json.dumps({k: v for k, v in record.items() if k.startswith("n_")}, indent=1))
    print(tops[["in_fit", "in_sample", "segment_0", "question_time", "budget"]].sum())
    share = tops[tops["in_sample"]]["state"].value_counts(normalize=True) - fit_rows["state"].value_counts(normalize=True)
    print("largest state share difference sample vs fitting set (pp):", round(100 * share.abs().max(), 2))


def fit_name(stage, lib, k, alpha, passes, seed, data):
    return f"{stage}_{lib}_k{k}_a{alpha}_p{passes}_s{seed}_{data}"


def rows_for(data: str, tops: pd.DataFrame) -> np.ndarray:
    if data == "sample":
        return np.flatnonzero(tops["in_sample"].to_numpy())
    if data == "fit":
        return np.flatnonzero(tops["in_fit"].to_numpy())
    return np.flatnonzero(tops["in_sample"].to_numpy())[:2000]  # equiv: first 2,000 sampled TOPs


def run_fit(stage, lib, k, alpha, passes, seed, data) -> str:
    name = fit_name(stage, lib, k, alpha, passes, seed, data)
    path = OUT / "fits" / f"{name}.pkl"
    if path.exists():
        return f"{name}: cached"
    path.parent.mkdir(parents=True, exist_ok=True)
    tops = pd.read_parquet(OUT / "prepared" / "tops.parquet")
    X = sp.load_npz(OUT / "prepared" / "dtm.npz")[rows_for(data, tops)]
    log_path = path.with_suffix(".log")
    handler = logging.FileHandler(log_path)
    logging.getLogger("gensim").addHandler(handler)
    logging.getLogger("gensim").setLevel(logging.INFO)
    start = time.perf_counter()
    with open(log_path, "a") as log, contextlib.redirect_stdout(log):
        model = fit_lda(lib, X, k, alpha, ETA, passes, seed)
    seconds = time.perf_counter() - start
    logging.getLogger("gensim").removeHandler(handler)
    topic_word = lda_topic_word(lib, model)
    rows = rows_for(data, tops)
    if data == "fit":  # full-corpus fits: topic shares for every TOP, short ones included (inferred)
        gamma = lda_gamma(lib, model, sp.load_npz(OUT / "prepared" / "dtm.npz"))
        elbo = lda_elbo_per_word(X, gamma[rows], topic_word, alpha, ETA)
        rows = np.arange(len(tops))
    else:
        gamma = lda_gamma(lib, model, X)
        elbo = lda_elbo_per_word(X, gamma, topic_word, alpha, ETA)
    # joblib only ever loads files this script wrote itself (DATA_ROOT, not external input)
    joblib.dump({"model": model, "topic_word": topic_word, "gamma": gamma, "rows": rows,
                 "elbo_per_word": elbo, "seconds": seconds}, path)
    path.with_suffix(".json").write_text(json.dumps({
        "stage": stage, "lib": lib, "k": k, "alpha": alpha, "eta": ETA, "passes": passes, "seed": seed,
        "data": data, "n_docs": X.shape[0], "n_tokens": float(X.sum()), "elbo_per_word": elbo,
        "seconds": seconds, "settings": "fit_lda in topic_modeling_lib.py (batch VB, see docstring)",
    }, indent=1))
    return f"{name}: {seconds:.0f}s, elbo/word {elbo:.4f}"


def stage_configs(stage: str) -> list[tuple]:
    """Fixed stages from STAGES, later stages from OUT/stages/<stage>.json (written by decide())."""
    if stage in STAGES:
        return STAGES[stage]
    return [tuple(c) for c in json.loads((OUT / "stages" / f"{stage}.json").read_text())["configs"]]


def elbo_trace(name: str) -> pd.Series:
    """Per-word ELBO every 10 passes of the sklearn fit `name` (see sklearn_elbo_trace)."""
    return sklearn_elbo_trace(OUT / "fits" / f"{name}.log")


def decide(after: str) -> None:
    """Rule-based choices so the stages run unattended; every choice and its inputs go to
    OUT/decisions.json and are provisional until Anna reviews them.
    after alpha: P from the traces (plan: first pass with < 1e-4 relative change over 10
    passes, x 1.25, rounded up to 10, max over the fits, capped at PMAX), alpha with the best
    mean per-word ELBO over K = 40 and 80, then the coarse stage (K = 20..120 step 10, 2 seeds).
    after coarse: the smallest K within 1 and within 2 seed SDs of the best mean c_v top 10,
    each fit on all fitting TOPs with the seeds in FULL_SEEDS (primary for the 1 SD K,
    alternative for the 2 SD K). The estimated wall time of the longest fit is recorded."""
    from topic_modeling_lib import match_topics

    decisions_path = OUT / "decisions.json"
    decisions = json.loads(decisions_path.read_text()) if decisions_path.exists() else {}
    metrics = pd.read_parquet(OUT / "metrics" / f"{after}.parquet")
    (OUT / "stages").mkdir(parents=True, exist_ok=True)

    if after == "alpha":
        conv = {n: converged_at(elbo_trace(n)) for n in metrics["name"]}
        hits = [c for c in conv.values() if c is not None]
        passes = PMAX if len(hits) < len(conv) else min(PMAX, int(np.ceil(1.25 * max(hits) / 10) * 10))
        mean_elbo = metrics.groupby("alpha")["elbo_per_word"].mean()
        alpha = float(mean_elbo.idxmax())
        # dominant-topic stability across alpha at each K (topics matched one to one to the chosen alpha)
        stability = {}
        for k, g in metrics.groupby("k"):
            ref = joblib.load(OUT / "fits" / f"{g.loc[g['alpha'] == alpha, 'name'].iloc[0]}.pkl")
            for _, row in g.iterrows():
                other = joblib.load(OUT / "fits" / f"{row['name']}.pkl")
                cols, _ = match_topics(ref["topic_word"], other["topic_word"])
                inv = np.argsort(cols)
                stability[f"k{k}_a{row['alpha']}"] = float(np.mean(ref["gamma"].argmax(1) == inv[other["gamma"].argmax(1)]))
        decisions["alpha_stage"] = {"converged_at": conv, "passes": passes, "mean_elbo_by_alpha": mean_elbo.to_dict(),
                                    "alpha": alpha, "dominant_topic_agreement_with_chosen_alpha": stability}
        configs = [("sklearn", k, alpha, passes, seed, "sample") for k in range(120, 10, -10) for seed in (20261115, 20261116)]
        (OUT / "stages" / "coarse.json").write_text(json.dumps({"configs": configs}, indent=1))
    elif after == "coarse":
        # c_v rises slowly towards the top of the range, so the highest mean mostly marks the range
        # end. Differences between K are judged against the seed noise (plan): pooled SD of
        # c_v top 10 between the two seeds at the same K. Candidates: the smallest K within 1 SD
        # of the best mean, and the smallest K within 2 SD.
        cv = metrics.groupby("k")["c_v_top10"].mean()
        seed_sd = float(np.sqrt(metrics.groupby("k")["c_v_top10"].var(ddof=1).mean()))
        k_1sd = int(min(k for k in cv.index if cv[k] >= cv.max() - seed_sd))
        k_2sd = int(min(k for k in cv.index if cv[k] >= cv.max() - 2 * seed_sd))
        ks = sorted({k_1sd, k_2sd}, reverse=True)
        a, p = decisions["alpha_stage"]["alpha"], decisions["alpha_stage"]["passes"]
        tops = pd.read_parquet(OUT / "prepared" / "tops.parquet")
        # each fit runs on one core, so wall time = the longest single fit. Measured on the sample
        # (9 fits in parallel), scaled by the number of TOPs; contention makes this conservative.
        sec_per_k = (metrics["seconds"] / metrics["k"]).median() * tops["in_fit"].sum() / tops["in_sample"].sum()
        for k in ks:
            seeds = FULL_SEEDS["primary" if k == k_1sd else "alternative"]
            configs = [(lib, k, a, p, seed, "fit") for lib, seed in seeds]
            (OUT / "stages" / f"full_k{k}.json").write_text(json.dumps({"configs": configs}, indent=1))
        decisions["coarse_stage"] = {
            "mean_c_v_top10_by_k": cv.to_dict(), "seed_sd_c_v_top10": seed_sd, "k_best_mean": int(cv.idxmax()),
            "k_within_1sd": k_1sd, "k_within_2sd": k_2sd, "full_k": ks,
            "estimated_hours_longest_fit": round(sec_per_k * max(ks) / 3600, 1),
            "note": "provisional, Anna chooses K after reading topics; more K can be fit afterwards",
        }
    decisions_path.write_text(json.dumps(decisions, indent=1, default=str))
    print(json.dumps(decisions, indent=1, default=str))


def fit(stage: str, workers: int) -> None:
    configs = stage_configs(stage)
    with ProcessPoolExecutor(max_workers=min(workers, len(configs))) as pool:
        futures = [pool.submit(run_fit, stage, *c) for c in configs]
        for f in as_completed(futures):
            print(f.result(), flush=True)


def evaluate(stage: str) -> None:
    """Coherence with all TOPs as reference: c_v (gensim, 110-token windows, all models' topics
    in one CoherenceModel so the corpus is read once, topn truncated from 25), UMass (Mimno),
    diversity over the top 25 words."""
    from gensim import corpora
    from gensim.models import CoherenceModel

    vocab = json.loads((OUT / "prepared" / "vocabulary.json").read_text())
    docs = joblib.load(OUT / "prepared" / "docs.pkl")
    B = (sp.load_npz(OUT / "prepared" / "dtm.npz") > 0).astype(np.float64).tocsc()
    dictionary = corpora.Dictionary()
    dictionary.token2id = {w: i for i, w in enumerate(vocab)}
    dictionary.id2token = dict(enumerate(vocab))
    dictionary.dfs = dict(enumerate(np.asarray(B.sum(axis=0)).ravel().astype(int)))
    dictionary.num_docs = B.shape[0]

    rows, all_topics, spans = [], [], []
    for cfg in stage_configs(stage):
        name = fit_name(stage, *cfg)
        fitted = joblib.load(OUT / "fits" / f"{name}.pkl")
        top_ids = np.argsort(-fitted["topic_word"], axis=1)[:, :max(COHERENCE_TOPN)]
        row = {"name": name, **dict(zip(["lib", "k", "alpha", "passes", "seed", "data"], cfg)),
               "elbo_per_word": fitted["elbo_per_word"], "seconds": fitted["seconds"]}
        for n in COHERENCE_TOPN:
            row[f"u_mass_top{n}"] = umass_mimno(top_ids[:, :n], B).mean()
        row["diversity_top25"] = topic_diversity([[vocab[i] for i in t] for t in top_ids[:, :25]])
        spans.append((len(all_topics), len(all_topics) + len(top_ids)))
        all_topics += [[vocab[i] for i in t] for t in top_ids]
        rows.append(row)

    cm = CoherenceModel(topics=all_topics, texts=docs, dictionary=dictionary, coherence="c_v",
                        window_size=110, topn=max(COHERENCE_TOPN), processes=9)
    for n in sorted(COHERENCE_TOPN, reverse=True):  # counts are collected for the first topn
        cm.topn = n                                  # evaluated, so go from 25 down to 10
        per_topic = cm.get_coherence_per_topic()
        for row, (a, b) in zip(rows, spans):
            row[f"c_v_top{n}"] = float(np.mean(per_topic[a:b]))
    out = OUT / "metrics"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_parquet(out / f"{stage}.parquet", index=False)
    print(pd.DataFrame(rows).drop(columns=["name"]).round(4).to_string())


def run_all(workers: int) -> None:
    """The whole derivation in one call: prepare (skipped if done), alpha screen, K grid, the two
    rule-based decisions, then every full-corpus stage decide() wrote. Finished fits are cached,
    so a rerun after an interruption continues where it stopped."""
    def step(label):
        print(f"\n=== {label} ({pd.Timestamp.now():%Y-%m-%d %H:%M}) ===", flush=True)

    if not (OUT / "prepared" / "prepared.json").exists():
        step("prepare"); prepare()
    for stage in ("alpha", "coarse"):
        step(f"fit {stage}"); fit(stage, workers)
        step(f"evaluate {stage}"); evaluate(stage)
        step(f"decide after {stage}"); decide(stage)
    for path in sorted((OUT / "stages").glob("full_k*.json"), reverse=True):   # largest K first
        stage = path.stem
        step(f"fit {stage}"); fit(stage, workers)
        step(f"evaluate {stage}"); evaluate(stage)
    step("done")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["prepare", "fit", "evaluate", "decide", "all"])
    parser.add_argument("stage", nargs="?")
    parser.add_argument("--workers", type=int, default=9)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare()
    elif args.command == "fit":
        fit(args.stage, args.workers)
    elif args.command == "evaluate":
        evaluate(args.stage)
    elif args.command == "all":
        run_all(args.workers)
    else:
        decide(args.stage)
