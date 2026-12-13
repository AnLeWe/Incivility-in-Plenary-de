"""Toxicity probability per paragraph with Anke Stoll's toxic-bert-german, for the TOPs in a candidates file or for all TOPs.

Model: ankekat1000/toxic-bert-german (bert-base-german-cased fine-tuned on ~14,000 German news and
Facebook comments, labels "not toxic" / "toxic"). Checked on 626 agreed labels (expert consensus
plus annotation exercises 1 and 2, 2026-11-16): AUC 0.81 for impolite vs not impolite, DIKI 0.55.

Input:  a candidates CSV with a top_id column (DATA_ROOT/labelling/annotation_sample/candidates_*.csv),
        or "all" for every TOP in the TOP table
        DATA_ROOT/processed/tops_since_2009-09-29.parquet, top_segments_since_2009-09-29.parquet
        DATA_ROOT/raw/stateparl_v3_parquet/stateparl_v3_paragraphs.parquet
Output: DATA_ROOT/measurement/toxicity/toxic_bert_german_<candidates stem | all_tops_since_2009-09-29>.{parquet,json}
        one row per paragraph: top_id, paragraph_id, affiliation, n_chars, p_toxic

Speed: paragraphs are sorted by length before batching, so each batch pads to similar lengths.
Settings: max 512 tokens (truncation), batch 64, float32 on MPS (as in the validation run).
Checkpoints: every --ckpt-batches batches the scores so far go to parts/<output name>/part_NNNN.parquet.
A rerun with the same input reads them and scores only the rest; the folder is removed once the
output is written. A checkpoint holds whole batches, so a resumed run forms the same batches.

Usage: norm_env/bin/python measurement/score_toxic_bert.py <candidates.csv | all> [--out DIR] [--ckpt-batches N]
"""
import argparse
import json
import os
import shutil
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from dotenv import load_dotenv
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODEL, MAX_LEN, BATCH, DEVICE = "ankekat1000/toxic-bert-german", 512, 64, "mps"
SINCE = "2009-09-29"

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
D = Path(os.environ["DATA_ROOT"])
ap = argparse.ArgumentParser()
ap.add_argument("candidates", help='candidates CSV with a top_id column, or "all"')
ap.add_argument("--out", type=Path, default=D / "measurement" / "toxicity", help="output folder")
ap.add_argument("--ckpt-batches", type=int, default=8000, help="batches per checkpoint (8000 x 64 = 512,000 paragraphs)")
args = ap.parse_args()

tops = pd.read_parquet(D / "processed" / f"tops_since_{SINCE}.parquet", columns=["top_id", "protocol_id", "top_seq"])
if args.candidates == "all":
    name, source = f"all_tops_since_{SINCE}", "all"
else:
    cand_path = Path(args.candidates).resolve()
    top_ids = pd.read_csv(cand_path, usecols=["top_id"])["top_id"]
    tops = tops[tops["top_id"].isin(top_ids)]
    assert len(tops) == top_ids.nunique(), "candidate TOP missing in the TOP table"
    name = cand_path.stem
    source = str(cand_path.relative_to(D)) if cand_path.is_relative_to(D) else str(cand_path)
seg = pd.read_parquet(D / "processed" / f"top_segments_since_{SINCE}.parquet", columns=["paragraph_id", "protocol_id", "top_seq"])
rows = seg.merge(tops, on=["protocol_id", "top_seq"])
par = pd.read_parquet(D / "raw" / "stateparl_v3_parquet" / "stateparl_v3_paragraphs.parquet",
                      columns=["paragraph_id", "affiliation", "content"], filters=[("paragraph_id", "in", rows["paragraph_id"].tolist())])
rows = rows.merge(par, on="paragraph_id")[["top_id", "paragraph_id", "affiliation", "content"]]
del seg, par
assert rows["paragraph_id"].is_unique, "a paragraph appears twice (TOP segments or paragraphs file)"
rows["content"] = rows["content"].fillna("").astype(str)
rows["n_chars"] = rows["content"].str.len()
print(f"{len(tops):,} TOPs, {len(rows):,} paragraphs", flush=True)

out = args.out
stem = out / f"toxic_bert_german_{name}"
parts = out / "parts" / stem.name
# reuse scores of earlier runs with the same model and settings (a paragraph's score does not depend on the TOP set)
SETTINGS = {"model": MODEL, "max_len": MAX_LEN, "batch": BATCH, "device": DEVICE, "dtype": "float32"}


def scores(paths):
    """paragraph_id -> p_toxic from parquet files, as a Series for .map()."""
    frames = [pd.read_parquet(f, columns=["paragraph_id", "p_toxic"]) for f in paths]
    if not frames:
        return pd.Series(dtype=float)
    return pd.concat(frames).drop_duplicates("paragraph_id").set_index("paragraph_id")["p_toxic"]


earlier = [m.with_suffix(".parquet") for m in sorted(out.glob("toxic_bert_german_*.json"))
           if all(json.loads(m.read_text()).get(k) == v for k, v in SETTINGS.items()) and m.with_suffix("") != stem]
if (parts / "settings.json").exists():
    assert json.loads((parts / "settings.json").read_text()) == SETTINGS, f"{parts} was written with other settings"
else:
    parts.mkdir(parents=True, exist_ok=True)
    (parts / "settings.json").write_text(json.dumps(SETTINGS, indent=1))
part_files = sorted(parts.glob("part_*.parquet"))
rows["p_toxic"] = rows["paragraph_id"].map(scores(earlier))
n_reused = int(rows["p_toxic"].notna().sum())
rows["p_toxic"] = rows["p_toxic"].fillna(rows["paragraph_id"].map(scores(part_files)))
n_resumed = int(rows["p_toxic"].notna().sum()) - n_reused
todo = rows[rows["p_toxic"].isna()]
print(f"{n_reused:,} paragraphs reused from earlier runs, {n_resumed:,} from {len(part_files)} checkpoints, "
      f"{len(todo):,} to score", flush=True)

tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL).to(DEVICE).eval()
toxic = {v: k for k, v in model.config.id2label.items()}["toxic"]

order = np.argsort(todo["n_chars"].to_numpy(), kind="stable")
texts = todo["content"].to_numpy()[order]
ids = todo["paragraph_id"].to_numpy()[order]
p = np.empty(len(texts))
step = args.ckpt_batches * BATCH
n_parts = len(part_files)
start = time.time()
with torch.inference_mode():
    for c in range(0, len(texts), step):
        for i in range(c, min(c + step, len(texts)), BATCH):
            enc = tok(list(texts[i:i + BATCH]), truncation=True, max_length=MAX_LEN, padding=True, return_tensors="pt").to(DEVICE)
            p[i:i + BATCH] = torch.softmax(model(**enc).logits.float(), dim=-1)[:, toxic].cpu().numpy()
            if (i // BATCH) % 200 == 0:
                done = i + len(enc["input_ids"])
                print(f"{done:,}/{len(texts):,} paragraphs, {(time.time() - start) / done * 1000:.1f} ms each, "
                      f"{(time.time() - start) / 60:.1f} min", flush=True)
        tmp = parts / f"part_{n_parts:04d}.tmp"
        pd.DataFrame({"paragraph_id": ids[c:c + step], "p_toxic": p[c:c + step]}).to_parquet(tmp, index=False)
        tmp.rename(tmp.with_suffix(".parquet"))
        n_parts += 1
        print(f"checkpoint {tmp.with_suffix('.parquet').name}: {min(c + step, len(texts)):,}/{len(texts):,} paragraphs", flush=True)
rows.loc[todo.index[order], "p_toxic"] = p
assert rows["p_toxic"].notna().all()

out.mkdir(parents=True, exist_ok=True)
rows.drop(columns="content").to_parquet(stem.with_suffix(".parquet"), index=False)
stem.with_suffix(".json").write_text(json.dumps({
    "created": pd.Timestamp.now().isoformat(timespec="seconds"), "script": "Rhetoric-Change-in-Plenary-de/measurement/score_toxic_bert.py",
    **SETTINGS, "candidates": source, "n_tops": len(tops), "n_paragraphs": len(rows),
    "n_reused": n_reused, "n_resumed": n_resumed, "minutes": round((time.time() - start) / 60, 1)}, indent=1))
assert pd.read_parquet(stem.with_suffix(".parquet"), columns=["p_toxic"])["p_toxic"].notna().sum() == len(rows)
shutil.rmtree(parts)
print(f"done in {(time.time() - start) / 60:.1f} min -> {stem.name}.parquet", flush=True)
