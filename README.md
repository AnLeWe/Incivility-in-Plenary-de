

# Incivility in German Parliamentary Debates

This project examines civility norms in German state parliament
(Landtag) and Bundestag plenary debates, with a focus on how the entry
of the AfD has affected rhetorical norms. It operationalises a
three-dimensional civility framework — moral civility, justificatory
civility, and politeness (Bardon et al. 2023) — using manual annotation
and computational text analysis.

## Repository structure

``` text
├── src/                    Python notebooks for scraping and exploration
├── preprocessing/          ETL: parses raw nsc (interjection) rows into clean, structured dataframes;
│                           rule-based TOP (agenda item) boundary detector
├── labelling/              Manual annotation: Streamlit civility annotator; TOP-opener annotator,
│                           gold labels and annotation conventions
├── measurement/            Construct measurement: LLM impoliteness classifier, topic modeling,
│                           TOP-opener classifier (measurement/top_change/)
├── analysis/               R scripts and Quarto documents for statistical analysis
├── utils/                  Shared project-wide constants (e.g. the color scheme)
├── codebook/               Annotation codebooks; dataset documentation PDFs are local only
├── references/             Project bibliography (references.bib)
├── figures/                Output plots and tables
└── paper/                  Manuscript drafts
```

## Data

Two corpora are used:

**StateParl** (Nguyen et al. 2026) — German state parliament plenary
debates. Current version: v3 (released 2026-07-01, doi.org/10.7802/3062)
— 16,078,467 paragraphs, 1,072,934 speeches, 9,492 protocols, 17,543
mandates; coverage 2000–2025. Key files, in
`DATA_ROOT/raw/stateparl_v3_parquet/`:

- `stateparl_v3_paragraphs.parquet` — one row per paragraph,
  incl. `mandate_id`, `affiliation`, `content`
- `stateparl_v3_speeches.parquet` — one row per speech (consecutive
  same-speaker paragraphs)
- `stateparl_v3_protocols.parquet` — session metadata
- `stateparl_v3_mandates.parquet` — speaker/mandate crosswalk

Codebook: `codebook/StateParl_Documentation_v3-0-0.pdf` (local only, not
in git; download it from the DOI above). Legacy v2 (2025,
doi.org/10.7802/2854) is CSV-based and no longer used by the pipeline.

- `DATA_ROOT/labelling/annotations_input.csv` — 2021 speech paragraphs
- `DATA_ROOT/labelling/annotations_input_2018.csv` — 2018 speech
  paragraphs with model-generated labels: sentiment, toxicity,
  deliberativeness, DIKI incivility

**Bundestag** — Federal parliament plenary debates, Wahlperioden 18–21
(~74k speeches). Scraped from
`https://dserver.bundestag.de/btp/{wp}/{wp}{nr:03d}.xml` using
`src/scrape-parliament.ipynb`.

**AfD entry dates** — `DATA_ROOT/raw/afd_entry.xlsx` — manually curated,
used as treatment variable.

## Setup

### Data access

All bulk data lives in a shared Google Drive folder, not GitHub. Install
the Drive desktop app, sync the shared folder, then point the project at
your local copy:

``` bash
cp .env.example .env       # Python — edit DATA_ROOT to your local Drive path
cp .Renviron.example .Renviron   # R/RStudio — same, auto-loaded on project open
```

Both files are gitignored — each person sets their own path without
touching tracked files. Scripts read from and write to `DATA_ROOT`
directly (it’s a normal synced folder, so writes show up in Drive like
any other local file). `DATA_ROOT` is organized by pipeline stage:

``` text
DATA_ROOT/
├── raw/                    Scraped/downloaded source data (paragraphs, protocols, motions, ...)
├── labelling/              Labelling-stage inputs and checkpoints (annotations_input*.csv, ckpt_*.csv)
├── measurement/            Constructed variables/indices consumed by analysis/
├── processed/              Other derived outputs from src/ preprocessing scripts
├── docs/                   Codebooks and reference PDFs for the datasets above
└── resources/              External lexicons/dictionaries (e.g. DIKI incivility word lists)
```

### uv

`uv` is required to create the Python virtual environment.

**Mac/Linux:**

``` bash
brew install uv
```

**Windows:**

1.  Install with winget:

``` powershell
winget install -e --id astral-sh.uv
```

2.  Verify:

``` powershell
uv --version
```

3.  If still not found, add the winget package folder to your user PATH
    (adjust versioned folder name if needed):

``` powershell
$uvDir = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe"
setx PATH "$($env:PATH);$uvDir"
```

Then open a new terminal and run `uv --version` again.

### Python

``` bash
uv venv norm_env    # picks up the version pinned in .python-version
source norm_env/bin/activate
uv pip install -r requirements.txt
```

### Python: `topic_modeling_env` (topic modeling only)

The topic-modeling code
(`measurement/topic_modeling/topic_modeling_lib.py`,
`measurement/topic_modeling/topic_modeling.ipynb`,
`measurement/topic_modeling/test_topic_modeling_lib.py`) runs in a
second, narrowly-scoped virtualenv on **Python 3.11**, not `norm_env`:
`gensim` has no usable wheel for the Python 3.14 that `norm_env` is
pinned to. Everything else in the project — including the rest of
`measurement/` — keeps using `norm_env`.

``` bash
/opt/homebrew/bin/python3.11 -m venv topic_modeling_env   # or: $(which python3.11) -m venv ...
topic_modeling_env/bin/pip install -r requirements-topic-modeling.txt
topic_modeling_env/bin/pip install jupyter   # notebook/kernel tooling, not import-scanned
topic_modeling_env/bin/python -m spacy download de_core_news_lg
topic_modeling_env/bin/python -m ipykernel install --user \
  --name topic_modeling_env --display-name "topic_modeling_env (py3.11)"
```

The last step registers the Jupyter kernel that
`measurement/topic_modeling/topic_modeling.ipynb` expects (its saved
metadata names the kernel `topic_modeling_env`). Run the topic-modeling
tests with this venv too:
`topic_modeling_env/bin/python -m pytest measurement/topic_modeling/test_topic_modeling_lib.py`.

### R

Open `Incivility-in-Plenary-de.Rproj` in RStudio. Packages: `tidyverse`,
`arrow`, `lubridate`.

## Annotation tools

### Streamlit annotator (exploratory)

An exploratory Streamlit app in `labelling/` for manual coding of
StateParl v3 paragraphs on three civility dimensions (politeness, moral
civility, justificatory civility) plus interruption type. It was a test
and will not be reused. It is separate from the annotation setup for the
actual study. Each annotator gets a persistent local ID stored in
`labelling/.annotator_id`.

``` bash
norm_env/bin/streamlit run labelling/annotator_app.py
```

Annotations are saved to `labelling/annotations_output.csv` (not tracked
in git). The app resumes from the last coded position on restart and
supports switching between datasets (2010 / 2018 / 2021) and
Bundesländer.

See `labelling/streamlit_annotator_exploratory.md` for requirements,
input data, label definitions and the output format.

### TOP-opener annotation

Gold labels for where a new agenda item (Tagesordnungspunkt, TOP) or
thematic unit starts in the presiding officer’s (`pre`) paragraphs, for
two samples of protocols (v1: 47, v2: 48; one row per `pre` paragraph):

``` bash
norm_env/bin/python labelling/top_boundaries_annotator.py        # v1 sample
norm_env/bin/python labelling/top_boundaries_annotator.py --v2   # v2 sample
```

The annotator reads `labelling/top_boundaries_annotation_input*.csv` and
writes `labelling/top_boundaries_opener_labels*.csv` (tracked in git).
Labelling rules are in
`labelling/top_boundaries_annotation_conventions.md`; the pre-labelling
workflow used for the second half of the annotation (every label
reviewed by hand) is in
`labelling/top_boundaries_prelabelling_method.md`.

## TOP-opener classification

`measurement/top_change/top_change_classification_v1_v2.ipynb`
classifies whether a block of the presiding officer’s paragraphs opens a
new TOP or thematic unit, on both annotation samples (95 protocols).
Consecutive `pre` paragraphs are joined into blocks, also across
interjection-only (`nsc`) gaps. It compares chance baselines, the
rule-based detector (`preprocessing/top_boundaries.py`), bag-of-words
models with nested C/threshold tuning, and a fine-tuned German encoder
(ModernGBERT_134M) on the block alone, with neighbouring chair blocks,
and with the surrounding speeches.

- Folds are frozen per protocol in
  `measurement/top_change/fold_assignment.csv`, so label fixes don’t
  reshuffle them.
- Out-of-fold predictions are checkpointed (`nested_oof_checkpoint.pkl`,
  `bert_oof_checkpoint_<variant>.pkl`), so the notebook runs in minutes.
  The BERT folds are trained in a separate process with
  `norm_env/bin/python measurement/top_change/run_bert_cv.py`.
- Final model: ModernGBERT on the block alone (G0). On the held-out test
  split (1 protocol per state, 16 protocols), it reaches F1 0.981 (CV
  mean 0.923), against 0.932 for the best bag-of-words model and 0.725
  for the rule-based detector.
  `norm_env/bin/python measurement/top_change/run_bert_final.py` trains
  it on the CV pool (about 20 min) and saves it to
  `DATA_ROOT/models/top_change/`. That evaluated model is the production
  model; the test split is never trained on.
- `norm_env/bin/python measurement/top_change/score_corpus.py --model g0_block_cv_pool`
  scores all chair blocks of the corpus from 2009-09-29 (636,021 blocks,
  about 2 h on an Apple-silicon Mac) into
  `DATA_ROOT/measurement/top_change/`. `--check` first confirms it
  rebuilds the training blocks and reproduces the test scores.
- `measurement/top_change/top_change_error_analysis.md` records the
  error reviews and the label fixes they led to.

It runs in `norm_env` (`scikit-learn`, `torch` and `transformers` are in
`requirements.txt`). Tests for the rule-based detector run from inside
`preprocessing/`:
`cd preprocessing && ../norm_env/bin/python -m pytest test_top_boundaries.py`.

## Render exploration doc

``` bash
quarto render src/ParlLawSpeech-Initial-Exploration.qmd
```

## References

<div id="refs" class="references csl-bib-body hanging-indent"
entry-spacing="0">

<div id="ref-bardonDisaggregatingCivilityPoliteness2023"
class="csl-entry">

Bardon, Aurélia, Matteo Bonotti, Steven T. Zech, and William Ridge.
2023. “Disaggregating Civility: Politeness, Public-Mindedness and Their
Connection.” *British Journal of Political Science* 53 (1): 308–25.
<https://doi.org/10.1017/S000712342100065X>.

</div>

<div id="ref-nguyenDecodingGermanPolitics2026" class="csl-entry">

Nguyen, Christoph, Eric Beltermann, Sabine Kropp, and Antonios Souris.
2026. “Decoding German Politics with StateParl—A Text Corpus of Plenary
Protocols in the 16 German Länder Parliaments.” *Politische
Vierteljahresschrift*, January.
<https://doi.org/10.1007/s11615-025-00643-5>.

</div>

</div>
