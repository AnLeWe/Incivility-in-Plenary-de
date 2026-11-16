"""Reusable functions for the exploratory LDA topic-modeling pipeline over
speeches_afd_prepost.parquet (built by preprocessing/afd_period_window.py). See
docs/superpowers/specs/2026-08-14-topic-modeling-lda-design.md (local-only) for the full design
rationale.
"""
import hashlib
import json
import os
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Callable

import joblib
import numpy as np
import pandas as pd
from gensim import corpora
from gensim.models import CoherenceModel, LdaModel
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split


@contextmanager
def timed(label: str, log: list[dict] | None = None):
    """Times the wrapped block, printing elapsed seconds and optionally appending
    {"step": label, "seconds": elapsed} to `log` -- used to estimate full-corpus runtime from a
    small sample/single-state run before committing to a bigger one."""
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    print(f"[{label}] {elapsed:.2f}s")
    if log is not None:
        log.append({"step": label, "seconds": elapsed})


CACHE_DIR = Path(__file__).resolve().parent / "run_history" / "cache"  # git-ignored, ~18 GB


def cache_key(params: dict) -> str:
    canonical = json.dumps(params, sort_keys=True, default=str)
    return hashlib.sha1(canonical.encode()).hexdigest()[:12]


def cache_path(params: dict, suffix: str) -> Path:
    return CACHE_DIR / f"{cache_key(params)}{suffix}"


def save_cache(obj, params: dict, suffix: str) -> Path:
    path = cache_path(params, suffix)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(obj, path)
    return path


# joblib.load uses pickle under the hood, but this cache only ever reads files this same
# pipeline wrote to a local directory under the repo -- never remote or user-supplied data --
# so there's no untrusted-deserialization risk here.
def load_cache(params: dict, suffix: str):
    path = cache_path(params, suffix)
    return joblib.load(path) if path.exists() else None


def _scan_cache_params(
    params: dict, method: str, k_range: list[int], seed: int, **extra
) -> dict:
    """Builds the cache key inputs for a K-scan: everything that changes the result must be in
    here. `seed` changes which models get fit, so a different seed must miss the cache; `k_range`
    is sorted so that [5, 10] and [10, 5] -- the same set of K's, hence the same computation --
    share one entry. `extra` carries method-specific fields (e.g. sklearn's *effective*,
    post-clamp n_iter)."""
    return {**params, "method": method, "k_range": sorted(k_range), "seed": seed, **extra}


def load_corpus(
    data_root: str,
    states: list[str] | None = None,
    pre_post: str | None = None,
    sample_n: int | None = None,
    seed: int = 42,
    corpus_file: str = "speeches_afd_prepost.parquet",
    min_words: int | None = None,
) -> pd.DataFrame:
    """Reads a document table from DATA_ROOT/processed/ and filters/samples it -- this function
    never rebuilds the table itself. `corpus_file` is speeches_afd_prepost.parquet (one document
    per speech, built by preprocessing/afd_period_window.py) or tops_since_<date>.parquet (one per
    agenda item, built by measurement/top_change/build_top_segments.py; has no pre_post column).
    `min_words` drops documents with fewer whitespace-separated words."""
    path = os.path.join(data_root, "processed", corpus_file)
    df = pd.read_parquet(path)

    if states is not None:
        df = df[df["state"].isin(states)]
    if pre_post is not None:
        df = df[df["pre_post"] == pre_post]
    if min_words is not None:
        df = df[df["text"].str.split().str.len() >= min_words]
    if sample_n is not None:
        df = df.sample(n=sample_n, random_state=seed)

    return df.reset_index(drop=True)


def make_spacy_preprocessor(nlp, n_process: int = 1, batch_size: int = 1000) -> Callable[[list[str]], list[list[str]]]:
    """Returns a tokenize/lemmatize/stopword-removal function bound to `nlp`. Passed a
    spacy.blank("de") in tests (fast, no model download) and spacy.load("de_core_news_lg") in
    the real notebook -- this indirection makes preprocessing swappable without
    changing build_gensim_corpus/build_sklearn_corpus, which only see the token lists this
    produces. `n_process` > 1 runs nlp.pipe in parallel worker processes; `batch_size` is how many
    documents each worker parses at once -- keep it small for long documents (agenda items run to
    100k words), since a batch's parsed tokens are all held in memory. Neither changes the tokens."""

    def _preprocess(texts: list[str]) -> list[list[str]]:
        docs = nlp.pipe(texts, disable=[p for p in ("parser", "ner") if p in nlp.pipe_names],
                        n_process=n_process, batch_size=batch_size)
        result = []
        for doc in docs:
            tokens = []
            for tok in doc:
                # Use lemma if available, otherwise use text (for blank models)
                token_value = tok.lemma_ if tok.lemma_ else tok.text
                if tok.is_alpha and not tok.is_stop and len(token_value) > 2:
                    tokens.append(token_value.lower())
            result.append(tokens)
        return result

    return _preprocess


def tokenize_by_paragraph(
    preprocess: Callable[[list[str]], list[list[str]]], texts: list[str]
) -> list[list[str]]:
    """Tokenizes each text paragraph by paragraph (split on newlines) and joins the tokens back
    per text. spaCy holds a whole document in memory while parsing it, so this bounds memory by
    the longest paragraph instead of the longest document (agenda items run to 100k words)."""
    paragraphs, owner = [], []
    for i, text in enumerate(texts):
        for paragraph in text.split("\n"):
            paragraphs.append(paragraph)
            owner.append(i)
    result = [[] for _ in texts]
    for i, tokens in zip(owner, preprocess(paragraphs)):
        result[i].extend(tokens)
    return result


def tokenize_in_chunks(
    preprocess: Callable[[list[str]], list[list[str]]],
    texts: list[str],
    params: dict,
    chunk_size: int = 2000,
) -> list[list[str]]:
    """Runs `preprocess` over `texts` in chunks of `chunk_size` documents and caches each chunk
    under params | {"artifact": "tokenized_chunk", ...}, so an interrupted run resumes at the first
    missing chunk instead of starting over. The result is the same as preprocess(texts). To
    tokenize paragraph by paragraph, pass lambda chunk: tokenize_by_paragraph(preprocess, chunk)."""
    result = []
    n_chunks = -(-len(texts) // chunk_size)
    for i in range(n_chunks):
        lo, hi = i * chunk_size, min((i + 1) * chunk_size, len(texts))
        chunk_params = {**params, "artifact": "tokenized_chunk", "chunk_size": chunk_size, "chunk": i, "n_docs": len(texts)}
        tokens = load_cache(chunk_params, suffix=".pkl")
        if tokens is None:
            start = time.perf_counter()
            tokens = preprocess(texts[lo:hi])
            save_cache(tokens, chunk_params, suffix=".pkl")
            print(f"[chunk {i + 1}/{n_chunks}] {hi - lo} documents in {time.perf_counter() - start:.0f}s", flush=True)
        result.extend(tokens)
    return result


def build_gensim_corpus(tokenized_docs: list[list[str]]) -> tuple[corpora.Dictionary, list]:
    dictionary = corpora.Dictionary(tokenized_docs)
    corpus = [dictionary.doc2bow(doc) for doc in tokenized_docs]
    return dictionary, corpus


def gensim_coherence_scan(
    tokenized_docs: list[list[str]],
    dictionary,
    corpus: list,
    k_range: list[int],
    params: dict,
    seed: int = 42,
) -> pd.DataFrame:
    """Fits a gensim LdaModel per k in k_range, scored by c_v coherence. Cached under
    params | {"method": "gensim", ...} (see _scan_cache_params) so re-running the notebook with
    unchanged params/k_range/seed loads from disk instead of re-fitting."""
    cache_params = _scan_cache_params(params, "gensim", k_range, seed)
    cached = load_cache(cache_params, suffix=".pkl")
    if cached is not None:
        return cached

    rows = []
    for k in k_range:
        start = time.perf_counter()
        model = LdaModel(corpus=corpus, id2word=dictionary, num_topics=k, random_state=seed)
        coherence = CoherenceModel(
            model=model, texts=tokenized_docs, dictionary=dictionary, coherence="c_v",
        ).get_coherence()
        elapsed = time.perf_counter() - start
        print(f"[gensim k={k}] {elapsed:.2f}s, coherence={coherence:.4f}")
        rows.append({"k": k, "coherence": coherence, "seconds": elapsed, "model": model})

    result = pd.DataFrame(rows)
    save_cache(result, cache_params, suffix=".pkl")
    return result


def build_sklearn_corpus(tokenized_docs: list[list[str]]):
    """Reuses the already-tokenized/lemmatized docs from make_spacy_preprocessor -- the
    vectorizer's analyzer is the identity function, it does no tokenization of its own."""
    vectorizer = CountVectorizer(analyzer=lambda tokens: tokens)
    dtm = vectorizer.fit_transform(tokenized_docs)
    return vectorizer, dtm


def sklearn_topic_words(model, vectorizer, topn: int = 10) -> list[list[str]]:
    """Top `topn` words per topic from a fitted sklearn LatentDirichletAllocation, as word
    strings (not IDs) -- the shape gensim's CoherenceModel needs when scoring topics that
    didn't come from a gensim model."""
    feature_names = vectorizer.get_feature_names_out()
    topics = []
    for component in model.components_:
        top_indices = component.argsort()[::-1][:topn]
        topics.append([feature_names[i] for i in top_indices])
    return topics


def sklearn_topic_coherence(model, vectorizer, tokenized_docs: list[list[str]], dictionary, topn: int = 10) -> float:
    """c_v coherence for a fitted sklearn LDA model, scored the same way as gensim's
    (CoherenceModel against `dictionary`, built from the same tokenized_docs) -- lets the two
    libraries' models be compared on one shared metric, not just each library's own native
    score (gensim's own coherence vs. sklearn's held-out log-likelihood)."""
    topics = sklearn_topic_words(model, vectorizer, topn=topn)
    return CoherenceModel(
        topics=topics, texts=tokenized_docs, dictionary=dictionary, coherence="c_v",
    ).get_coherence()


def sklearn_loglikelihood_search(
    dtm,
    vectorizer,
    tokenized_docs: list[list[str]],
    dictionary,
    k_range: list[int],
    params: dict,
    n_iter: int | None = None,
    seed: int = 42,
) -> pd.DataFrame:
    """Random search over k_range, each k scored by held-out log-likelihood (sklearn's
    LatentDirichletAllocation.score() on a 20% validation split) -- the approach from the
    linked practical guide -- AND by c_v coherence (via sklearn_topic_coherence), so this can
    be compared against gensim_coherence_scan's coherence on the same metric, not just eyeballed
    across two different criteria.

    k_range is sorted before sampling from it so that the K's actually tried depend only on the
    *set* of K's requested, matching the cache key built from the same sorted list. n_iter enters
    the cache key clamped (its effective value), so n_iter=None and n_iter=len(k_range) -- the
    same search -- share one cache entry."""
    k_range = sorted(k_range)
    n_iter = len(k_range) if n_iter is None else min(n_iter, len(k_range))

    cache_params = _scan_cache_params(params, "sklearn", k_range, seed, n_iter=n_iter)
    cached = load_cache(cache_params, suffix=".pkl")
    if cached is not None:
        return cached

    train_dtm, val_dtm = train_test_split(dtm, test_size=0.2, random_state=seed)

    rng = np.random.default_rng(seed)
    tried_ks = rng.choice(k_range, size=n_iter, replace=False)

    rows = []
    for k in tried_ks:
        start = time.perf_counter()
        model = LatentDirichletAllocation(n_components=int(k), random_state=seed)
        model.fit(train_dtm)
        score = model.score(val_dtm)
        coherence = sklearn_topic_coherence(model, vectorizer, tokenized_docs, dictionary)
        elapsed = time.perf_counter() - start
        print(f"[sklearn k={k}] {elapsed:.2f}s, log_likelihood={score:.2f}, coherence={coherence:.4f}")
        rows.append({
            "k": int(k), "log_likelihood": score, "coherence": coherence,
            "seconds": elapsed, "model": model,
        })

    result = pd.DataFrame(rows)
    save_cache(result, cache_params, suffix=".pkl")
    return result


# ---------------------------------------------------------------------------------------------
# Corrected run (agenda_item_topics.ipynb, 2026-11-11): both libraries in batch mode with the
# same explicit settings, an alpha x K grid on a random sample, one cache file per model. Every
# setting that changes a model's result is in its cache key (see ~/.claude/lessons.md).


def drop_address(doc: list[str], address_words: set[str], followers: set[str]) -> list[str]:
    """`doc` without the address uses of `address_words`: a word in `address_words` is dropped
    when the next token is in `followers` (titles like präsidentin, MP surnames). "frau" in
    "Frau Präsidentin" goes, "frau" in "Gewalt gegen Frauen" stays."""
    nexts = doc[1:] + [None]
    return [w for w, nxt in zip(doc, nexts) if not (w in address_words and nxt in followers)]


def clean_tokens(
    tokenized_docs: list[list[str]], fillers: set[str], address_words: set[str], followers: set[str]
) -> list[list[str]]:
    """Second cleaning pass over the cached spaCy lemmas, in this order: spaCy's German stopword
    list checked on the lemma (make_spacy_preprocessor checks the surface form, so "sagen" from
    "wir sagen" survived while "sagte" did not), address uses of `address_words`, then `fillers`
    everywhere. Keeps token order (c_v reads windows)."""
    from spacy.lang.de.stop_words import STOP_WORDS

    out = []
    for doc in tokenized_docs:
        doc = [w for w in doc if w not in STOP_WORDS]
        doc = drop_address(doc, address_words, followers)
        out.append([w for w in doc if w not in fillers])
    return out


def build_vocabulary(docs: list[list[str]], no_below_share: float, no_above_share: float) -> corpora.Dictionary:
    """Dictionary over `docs` (already cleaned), then relative pruning (Maier et al. 2018, p. 101):
    drops words in fewer than `no_below_share` or more than `no_above_share` of the documents.
    prune_at=None and keep_n=None switch off gensim's caps (2,000,000 words while building,
    100,000 after filtering), which would otherwise drop words silently."""
    dictionary = corpora.Dictionary(docs, prune_at=None)
    dictionary.filter_extremes(
        no_below=int(np.ceil(no_below_share * len(docs))), no_above=no_above_share, keep_n=None,
    )
    return dictionary


def keep_vocabulary(tokenized_docs: list[list[str]], dictionary: corpora.Dictionary) -> list[list[str]]:
    """The tokens of each document that are in `dictionary`, in their original order. Used as the
    sklearn input and as the c_v reference texts, so all three see the same words."""
    vocab = dictionary.token2id
    return [[w for w in doc if w in vocab] for doc in tokenized_docs]


def build_dtm(tokens: list[list[str]], dictionary: corpora.Dictionary):
    """Document-term matrix whose column j is gensim word id j, so sklearn's components_ and
    gensim's get_topics() share one column order. float64, the precision both fits use. With a
    fixed vocabulary, CountVectorizer's min_df/max_df/max_features play no role."""
    vectorizer = CountVectorizer(analyzer=lambda doc: doc, vocabulary=[dictionary[i] for i in range(len(dictionary))])
    return vectorizer.fit_transform(tokens).astype(np.float64)


def fit_grid(
    lib: str,
    k_values: list[int],
    alphas: list[float],
    bow: list,
    dtm,
    dictionary: corpora.Dictionary,
    settings: dict,
    params: dict,
) -> pd.DataFrame:
    """Fits one LDA model per (k, alpha) with `lib` ("gensim" or "sklearn"), eta = 1/k, and the
    explicit `settings` (passes, doc_iterations, tol, seed, workers). Each model is cached in its
    own file with a .json sidecar of its parameters, so an interrupted grid resumes and a wider
    grid reuses finished models. Returns one row per model with the in-sample per-word
    log-likelihood bound (reported, not used for selection) and the fit time."""
    from gensim.models import LdaMulticore

    rows = []
    for k in k_values:
        for alpha in alphas:
            model_params = {**params, **settings, "artifact": "grid_model", "lib": lib, "k": k,
                            "alpha": alpha, "eta": 1 / k}
            cached = load_cache(model_params, suffix=".pkl")
            if cached is None:
                start = time.perf_counter()
                if lib == "gensim":
                    model = LdaMulticore(
                        bow, id2word=dictionary, num_topics=k, alpha=alpha, eta=1 / k, batch=True,
                        passes=settings["passes"], iterations=settings["doc_iterations"],
                        gamma_threshold=settings["tol"], workers=settings["workers"],
                        chunksize=int(np.ceil(len(bow) / settings["workers"])),
                        random_state=settings["seed"], eval_every=None,
                    )
                    bound = model.log_perplexity(bow)
                else:
                    model = LatentDirichletAllocation(
                        n_components=k, doc_topic_prior=alpha, topic_word_prior=1 / k,
                        learning_method="batch", max_iter=settings["passes"],
                        max_doc_update_iter=settings["doc_iterations"], mean_change_tol=settings["tol"],
                        evaluate_every=-1, n_jobs=settings["workers"], random_state=settings["seed"],
                    ).fit(dtm)
                    bound = model.score(dtm) / dtm.sum()
                cached = {"model": model, "bound_per_word": bound, "seconds": time.perf_counter() - start}
                path = save_cache(cached, model_params, suffix=".pkl")
                path.with_suffix(".json").write_text(json.dumps(model_params, indent=1, sort_keys=True, default=str))
                print(f"[{lib} k={k} alpha={alpha}] {cached['seconds']:.0f}s, bound/word={bound:.3f}", flush=True)
            rows.append({"lib": lib, "k": k, "alpha": alpha, **cached})
    return pd.DataFrame(rows)


def topic_word_matrix(lib: str, model) -> np.ndarray:
    """P(word | topic), topics x words, rows sum to 1, columns in gensim word-id order."""
    if lib == "gensim":
        return model.get_topics()
    return model.components_ / model.components_.sum(axis=1, keepdims=True)


def top_word_lists(lib: str, model, dictionary: corpora.Dictionary, topn: int) -> list[list[str]]:
    return [[dictionary[i] for i in np.argsort(-row)[:topn]] for row in topic_word_matrix(lib, model)]


def topic_diversity(topics: list[list[str]]) -> float:
    """Share of unique words among all topics' top words (Dieng, Ruiz & Blei 2020)."""
    words = [w for topic in topics for w in topic]
    return len(set(words)) / len(words)


def evaluate_grid(
    grid: pd.DataFrame, dictionary, tokens: list[list[str]], bow: list,
    topns: list[int], topn_diversity: int = 25,
) -> pd.DataFrame:
    """Adds c_v and UMass coherence for each topn in `topns` (mean over a model's topics,
    reference corpus = the training documents; columns c_v_top10, u_mass_top10, ...) and topic
    diversity over the top `topn_diversity` words. All topic lists of all models and topns go
    into one CoherenceModel per measure, so the corpus is scanned once each; per-topic scores
    are the same as in separate calls (checked 2026-11-11)."""
    spans, all_topics = [], []
    for row, (model, lib) in enumerate(zip(grid["model"], grid["lib"])):
        ranked = top_word_lists(lib, model, dictionary, max(topns))
        for topn in topns:
            spans.append((row, topn, len(all_topics), len(all_topics) + len(ranked)))
            all_topics += [topic[:topn] for topic in ranked]
    out = grid.copy()
    for measure, source in (("c_v", {"texts": tokens}), ("u_mass", {"corpus": bow})):
        per_topic = CoherenceModel(topics=all_topics, dictionary=dictionary, coherence=measure,
                                   topn=max(topns), **source).get_coherence_per_topic()
        for topn in topns:
            out[f"{measure}_top{topn}"] = [np.mean(per_topic[a:b]) for _, t, a, b in spans if t == topn]
    out[f"diversity_top{topn_diversity}"] = [
        topic_diversity(top_word_lists(lib, m, dictionary, topn_diversity))
        for m, lib in zip(grid["model"], grid["lib"])
    ]
    return out


def relevance_top_words(topic_word: np.ndarray, word_share: np.ndarray, dictionary, lam: float = 0.6,
                        topn: int = 10) -> list[list[str]]:
    """Top words per topic ranked by relevance (Sievert & Shirley 2014):
    lam * log P(w|t) + (1 - lam) * log(P(w|t) / P(w)). lam = 1 is plain probability order; lower
    lam pushes corpus-wide words like 'antrag' down. Maier et al. 2018 use lam = 0.6."""
    log_p = np.log(topic_word + 1e-12)
    relevance = lam * log_p + (1 - lam) * (log_p - np.log(word_share + 1e-12))
    return [[dictionary[i] for i in np.argsort(-row)[:topn]] for row in relevance]


def topic_shares(lib: str, model, bow: list, dtm) -> np.ndarray:
    """Topic mixture per document (documents x topics, rows sum to 1) for any documents in the
    model's vocabulary, including ones it was not fit on."""
    if lib == "gensim":
        gamma, _ = model.inference(bow)
        return gamma / gamma.sum(axis=1, keepdims=True)
    return model.transform(dtm)


# ---------------------------------------------------------------------------------------------
# Corrected run, revised 2026-11-11 (plan ~/.claude/plans/with-wider-k-rankge-bubbly-beaver.md):
# gensim and sklearn as the same estimator, batch variational EM with every setting written out.


def fit_lda(lib: str, X, k: int, alpha: float, eta: float, passes: int, seed: int):
    """Fits LDA on the CSR document-term matrix X (float64, columns = vocabulary ids) as batch
    variational EM with identical settings in both libraries. Nothing is left at a default that
    changes the result:
    - gensim: update_every=0 (batch), decay=0.0 (without it each pass after the first only blends
      the new statistics in with weight rho, about 0.16 at defaults), offset=1.0 and chunksize=2000
      (no effect on the math once decay=0, chunksize only bounds memory), eval_every=None (the
      default evaluates perplexity on a chunk every pass and draws from the random stream),
      dtype=float64, single process (LdaMulticore is not reproducible).
    - sklearn: learning_method="batch", perp_tol=0.0 (no early stop, so it runs `passes` passes
      like gensim), evaluate_every=10 with verbose=1 (ELBO trace on stdout), n_jobs=1 (results
      depend on n_jobs otherwise).
    - both: E-step capped at 100 iterations per document, tolerance 1e-3 on the mean change of gamma."""
    if lib == "gensim":
        from gensim.matutils import Sparse2Corpus

        return LdaModel(
            corpus=Sparse2Corpus(X, documents_columns=False), num_topics=k,
            id2word={i: str(i) for i in range(X.shape[1])}, distributed=False, chunksize=2000,
            passes=passes, update_every=0, alpha=alpha, eta=eta, decay=0.0, offset=1.0,
            eval_every=None, iterations=100, gamma_threshold=1e-3, minimum_probability=0.0,
            random_state=seed, ns_conf=None, minimum_phi_value=0.01, per_word_topics=False,
            callbacks=None, dtype=np.float64,
        )
    return LatentDirichletAllocation(
        n_components=k, doc_topic_prior=alpha, topic_word_prior=eta, learning_method="batch",
        learning_decay=0.7, learning_offset=10.0, max_iter=passes, batch_size=128,
        evaluate_every=10, total_samples=1e6, perp_tol=0.0, mean_change_tol=1e-3,
        max_doc_update_iter=100, n_jobs=1, verbose=1, random_state=seed,
    ).fit(X)


def lda_topic_word(lib: str, model) -> np.ndarray:
    """Variational topic-word parameters lambda (topics x words), unnormalized. Row-normalize for
    P(word | topic). gensim's get_topics() is the normalized version of the same matrix."""
    return model.state.get_lambda() if lib == "gensim" else model.components_


def lda_theta(lib: str, model, X) -> np.ndarray:
    """Topic shares per document (rows sum to 1): gamma / sum(gamma), no minimum-probability cut.
    sklearn starts the E-step from gamma = 1, gensim from a random gamma, so both converge to
    the same fixed point up to the 1e-3 tolerance."""
    if lib == "gensim":
        from gensim.matutils import Sparse2Corpus

        gamma, _ = model.inference(list(Sparse2Corpus(X, documents_columns=False)))
        return gamma / gamma.sum(axis=1, keepdims=True)
    return model.transform(X)


def lda_gamma(lib: str, model, X) -> np.ndarray:
    """Unnormalized variational document-topic parameters gamma (documents x topics) for the rows
    of X, from each library's own E-step (sklearn starts at gamma = 1, gensim at a random gamma)."""
    if lib == "gensim":
        from gensim.matutils import Sparse2Corpus

        gamma, _ = model.inference(list(Sparse2Corpus(X, documents_columns=False)))
        return gamma
    return model._unnormalized_transform(X)


def lda_elbo_per_word(X, gamma: np.ndarray, topic_word: np.ndarray, alpha: float, eta: float,
                      chunk: int = 2000) -> float:
    """In-sample evidence lower bound of LDA divided by the number of tokens in X, computed the
    same way for both libraries (the formula of sklearn's _approx_bound and gensim's bound, which
    crashes for float64 models and loops over every token in Python):
    word term sum_dw n_dw log sum_k exp(E[log theta_dk] + E[log beta_kw]), the document term
    with alpha and gamma, the topic term with eta and lambda (= topic_word, unnormalized).
    Comparable across K, alpha and libraries on the same X, not across different X."""
    from scipy.special import gammaln, psi

    X = X.tocsr()
    e_log_theta = psi(gamma) - psi(gamma.sum(axis=1, keepdims=True))
    e_log_beta = psi(topic_word) - psi(topic_word.sum(axis=1, keepdims=True))
    exp_beta = np.exp(e_log_beta)
    word = 0.0
    for lo in range(0, X.shape[0], chunk):
        sub = X[lo:lo + chunk].tocoo()
        exp_theta = np.exp(e_log_theta[lo + sub.row])
        word += np.sum(sub.data * np.log(np.einsum("ik,ki->i", exp_theta, exp_beta[:, sub.col])))
    n_topics = gamma.shape[1]
    doc = (np.sum((alpha - gamma) * e_log_theta) + np.sum(gammaln(gamma) - gammaln(alpha))
           + X.shape[0] * gammaln(alpha * n_topics) - np.sum(gammaln(gamma.sum(axis=1))))
    vocab_size = topic_word.shape[1]
    topic = (np.sum((eta - topic_word) * e_log_beta) + np.sum(gammaln(topic_word) - gammaln(eta))
             + n_topics * gammaln(eta * vocab_size) - np.sum(gammaln(topic_word.sum(axis=1))))
    return float((word + doc + topic) / X.sum())


def umass_mimno(top_ids: np.ndarray, B) -> np.ndarray:
    """Mean pairwise Mimno coherence with add-one count smoothing. The original Mimno et al. (2011) 
    score sums pair contributions. Gensim u_mass also averages pairs, but uses epsilon smoothing
    on probabilities rather than add-one smoothing on counts."""
    scores = []
    for ids in top_ids:
        sub = B[:, ids]
        co = (sub.T @ sub).toarray()
        df = np.diag(co)
        m, l = np.triu_indices(len(ids), k=1)[::-1]  # m ranked below l
        scores.append(np.mean(np.log((co[m, l] + 1) / df[l])))
    return np.array(scores)


def match_topics(a: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """One-to-one matching of the topics of two models with the same number of topics over the
    same vocabulary: the optimal assignment on cosine similarity of the topic-word rows
    (scipy.optimize.linear_sum_assignment, a modified Jonker-Volgenant algorithm). Returns (index
    in b for each row of a, matched cosine), so the index array is a permutation and
    np.argsort of it maps b's topics back to a's. Maier et al. (2018) count a pair as reproduced
    at cosine > 0.7. For models with different K (e.g. 60 vs 80) use a many-to-one argmax of
    the cosine instead, which shows how topics split."""
    from scipy.optimize import linear_sum_assignment

    if a.shape[0] != b.shape[0]:
        raise ValueError(f"match_topics needs the same number of topics, got {a.shape[0]} and {b.shape[0]}")
    an = a / np.linalg.norm(a, axis=1, keepdims=True)
    bn = b / np.linalg.norm(b, axis=1, keepdims=True)
    sim = an @ bn.T
    rows, cols = linear_sum_assignment(-sim)
    order = np.argsort(rows)
    return cols[order], sim[rows, cols][order]


def sklearn_elbo_trace(log_path) -> pd.Series:
    """Per-word ELBO every 10 passes, read from the verbose log of a sklearn fit (fit_lda with
    evaluate_every=10 prints the perplexity, which is exp(-ELBO per word)). Index = pass."""
    import re

    text = Path(log_path).read_text()
    pairs = re.findall(r"iteration: (\d+) of max_iter: \d+, perplexity: ([\d.]+)", text)
    return pd.Series({int(i): -np.log(float(p)) for i, p in pairs}, dtype=float)


def gensim_topic_diff_trace(log_path) -> pd.Series:
    """gensim's "topic diff" per pass from the INFO log of a gensim fit: the mean absolute change
    of E[log beta] in that pass's M-step. Falls towards 0 as the topics stop moving. Index = pass."""
    import re

    diffs = re.findall(r"topic diff=([\d.e+-]+)", Path(log_path).read_text())
    return pd.Series([float(d) for d in diffs], index=range(1, len(diffs) + 1), dtype=float)


def converged_at(trace: pd.Series, tol: float = 1e-4) -> int | None:
    """First pass where the per-word ELBO changed by less than `tol` (relative) over 10 passes
    (the plan's stopping rule). None if that never happens within the trace."""
    for i in trace.index[1:]:
        if i - 10 in trace.index and abs(trace[i] - trace[i - 10]) / abs(trace[i - 10]) < tol:
            return int(i)
    return None


def maier_reliability(a: np.ndarray, b: np.ndarray, topn: int = 10, threshold: float = 0.7) -> float:
    """Topic reproduction between two models as in Maier et al. (2018, p. 102, after Niekler
    2016): for each topic of one model, the cosine similarity with every topic of the other model
    is computed on the probabilities of their top words, and the topic counts as matched if its
    maximum similarity is above `threshold`. Returns the share of matched topics. Choices the
    paper leaves open, fixed here: the vector for a pair of topics spans the union of both topics'
    top `topn` words, P(word | topic) from the row-normalized topic-word matrices, and the score
    is the mean of both directions (a -> b and b -> a), so it does not depend on the order.
    Unlike match_topics, a topic may be matched by several topics, and K may differ."""
    pa, pb = a / a.sum(axis=1, keepdims=True), b / b.sum(axis=1, keepdims=True)
    top_a, top_b = np.argsort(-pa, axis=1)[:, :topn], np.argsort(-pb, axis=1)[:, :topn]

    def best_similarity(p, top_p, q, top_q):
        best = np.empty(len(p))
        for i in range(len(p)):
            sims = []
            for j in range(len(q)):
                words = np.union1d(top_p[i], top_q[j])
                x, y = p[i, words], q[j, words]
                sims.append(x @ y / (np.linalg.norm(x) * np.linalg.norm(y)))
            best[i] = max(sims)
        return best

    a_to_b = np.mean(best_similarity(pa, top_a, pb, top_b) > threshold)
    b_to_a = np.mean(best_similarity(pb, top_b, pa, top_a) > threshold)
    return float((a_to_b + b_to_a) / 2)
