"""Toxicity probability per paragraph with Anke Stoll's toxic-bert-german, for the TOPs in a candidates file.

Model: ankekat1000/toxic-bert-german (bert-base-german-cased fine-tuned on ~14,000 German news and
Facebook comments, labels "not toxic" / "toxic"). Checked on 626 agreed labels (expert consensus
plus annotation exercises 1 and 2, 2026-11-16): AUC 0.81 for impolite vs not impolite, DIKI 0.55.

Input:  a candidates CSV with a top_id column (DATA_ROOT/labelling/annotation_sample/candidates_*.csv)
        DATA_ROOT/processed/tops_since_2009-09-29.parquet, top_segments_since_2009-09-29.parquet
        DATA_ROOT/raw/stateparl_v3_parquet/stateparl_v3_paragraphs.parquet
Output: DATA_ROOT/measurement/toxicity/toxic_bert_german_<candidates stem>.{parquet,json}
        one row per paragraph: top_id, paragraph_id, affiliation, n_chars, p_toxic

Speed: paragraphs are sorted by length before batching, so each batch pads to similar lengths.
Settings: max 512 tokens (truncation), batch 64, float32 on MPS (as in the validation run).

Usage: norm_env/bin/python measurement/score_toxic_bert.py <candidates.csv>
"""
import json
import os
import sys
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
cand_path = Path(sys.argv[1])
top_ids = pd.read_csv(cand_path, usecols=["top_id"])["top_id"]

tops = pd.read_parquet(D / "processed" / f"tops_since_{SINCE}.parquet", columns=["top_id", "protocol_id", "top_seq"])
tops = tops[tops["top_id"].isin(top_ids)]
assert len(tops) == top_ids.nunique(), "candidate TOP missing in the TOP table"
seg = pd.read_parquet(D / "processed" / f"top_segments_since_{SINCE}.parquet", columns=["paragraph_id", "protocol_id", "top_seq"])
rows = seg.merge(tops, on=["protocol_id", "top_seq"])
par = pd.read_parquet(D / "raw" / "stateparl_v3_parquet" / "stateparl_v3_paragraphs.parquet",
                      columns=["paragraph_id", "affiliation", "content"], filters=[("paragraph_id", "in", rows["paragraph_id"].tolist())])
rows = rows.merge(par, on="paragraph_id")[["top_id", "paragraph_id", "affiliation", "content"]]
rows["content"] = rows["content"].fillna("").astype(str)
rows["n_chars"] = rows["content"].str.len()
print(f"{len(tops):,} TOPs, {len(rows):,} paragraphs", flush=True)

out = D / "measurement" / "toxicity"
# reuse scores of earlier runs with the same model and settings (a paragraph's score does not depend on the TOP set)
SETTINGS = {"model": MODEL, "max_len": MAX_LEN, "batch": BATCH, "device": DEVICE, "dtype": "float32"}
known = {}
for meta_path in sorted(out.glob("toxic_bert_german_*.json")):
    meta = json.loads(meta_path.read_text())
    if all(meta.get(k) == v for k, v in SETTINGS.items()):
        prev = pd.read_parquet(meta_path.with_suffix(".parquet"), columns=["paragraph_id", "p_toxic"])
        known.update(zip(prev["paragraph_id"], prev["p_toxic"]))
rows["p_toxic"] = rows["paragraph_id"].map(known)
todo = rows[rows["p_toxic"].isna()]
print(f"{len(rows) - len(todo):,} paragraphs reused from earlier runs, {len(todo):,} to score", flush=True)

tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL).to(DEVICE).eval()
toxic = {v: k for k, v in model.config.id2label.items()}["toxic"]

order = np.argsort(todo["n_chars"].to_numpy(), kind="stable")
texts = todo["content"].to_numpy()[order]
p = np.empty(len(texts))
start = time.time()
with torch.inference_mode():
    for b, i in enumerate(range(0, len(texts), BATCH)):
        enc = tok(list(texts[i:i + BATCH]), truncation=True, max_length=MAX_LEN, padding=True, return_tensors="pt").to(DEVICE)
        p[i:i + BATCH] = torch.softmax(model(**enc).logits.float(), dim=-1)[:, toxic].cpu().numpy()
        if b % 200 == 0:
            done = i + len(enc["input_ids"])
            print(f"{done:,}/{len(texts):,} paragraphs, {(time.time() - start) / done * 1000:.1f} ms each, "
                  f"{(time.time() - start) / 60:.1f} min", flush=True)
rows.loc[todo.index[order], "p_toxic"] = p
assert rows["p_toxic"].notna().all()

out.mkdir(parents=True, exist_ok=True)
stem = out / f"toxic_bert_german_{cand_path.stem}"
rows.drop(columns="content").to_parquet(stem.with_suffix(".parquet"), index=False)
stem.with_suffix(".json").write_text(json.dumps({
    "created": pd.Timestamp.now().isoformat(timespec="seconds"), "script": "Rhetoric-Change-in-Plenary-de/measurement/score_toxic_bert.py",
    **SETTINGS, "candidates": str(cand_path.relative_to(D)), "n_tops": len(tops), "n_paragraphs": len(rows),
    "n_reused": len(rows) - len(todo), "minutes": round((time.time() - start) / 60, 1)}, indent=1))
print(f"done in {(time.time() - start) / 60:.1f} min -> {stem.name}.parquet", flush=True)
