# DATA_ROOT index

One line per file in `DATA_ROOT`: what writes it, what reads it, status. Update this file in the
same commit as the code that adds, renames or retires a file. Status is `current`, `legacy`
(superseded, kept for reproducing old results, move to `_archive/` when convenient) or `?`
(producer not verified).

Started 2026-10-03 from a grep over the code, so producer/reader lists may be incomplete.

## raw/ (external, never modified)

| file | source | read by | status |
|---|---|---|---|
| `stateparl_v3_parquet/stateparl_v3_{paragraphs,speeches,protocols,mandates}.parquet` | StateParl v3 release (doi 10.7802/3062) | almost everything | current |
| `statepol/*_1.0.4.csv` | StatePol 1.0.4 | `analysis/explore_pol.ipynb` | current |
| `afd_entry.xlsx` | hand-curated | `src/afd_entry_dates.py` | current |
| `Corpora_PLS_germany.zip` | ParlLawSpeech | `src/ParlLawSpeech-Initial-Exploration.qmd` | legacy |
| `{bb,by}_motions_metadata.{csv,parquet}` | scraped, `src/` | ? | ? |
| `paragraphs*.{csv,parquet,zip}`, `protocols.*`, `mandateMappings.*`, `stateparl_csv*`, `stateparl_rds.zip` | StateParl v2 | old notebooks only | legacy |
| `stateparl_v3-0-0_parquet.zip` | StateParl v3 download | nothing (unzipped copy above) | legacy |

## processed/

| file | written by | read by | status |
|---|---|---|---|
| `afd_entry_dates.csv` | `src/afd_entry_dates.py` (R twin `src/afd_entry_dates.R`) | `preprocessing/afd_period_window.py`, `measurement/impoliteness_lib.py`, analysis notebooks | current |
| `nsc.parquet` | `preprocessing/nsc_rule_parser.py` | `nsc_party_type_explode.py`, `nsc_paragraph_flags.py`, `measurement/impoliteness_lib.py`, `analysis/nsc_analysis.ipynb` | current |
| `nsc_party_type.parquet` | `preprocessing/nsc_party_type_explode.py` | `analysis/nsc_analysis.ipynb` | current |
| `nsc_paragraph_flags.parquet` | `preprocessing/nsc_paragraph_flags.py` | joins by `paragraph_id` | current |
| `ordnungsruf_flags.parquet` | `preprocessing/ordnungsruf_flags.py` | `measurement/impoliteness_lib.py` | current |
| `speeches_afd_prepost.parquet` | `preprocessing/afd_period_window.py` | `measurement/topic_modeling/topic_modeling.ipynb` | current |
| `top_boundaries.parquet` | `preprocessing/top_boundaries.py` (rule-based detector) | `measurement/top_change/top_boundaries_exploration.ipynb` | legacy (replaced by the BERT TOP model) |
| `top_segments_since_2009-09-29.parquet` | `measurement/top_change/build_top_segments.py` | `measurement/top_change/top_segments_exploration.ipynb` | current |
| `tops_since_2009-09-29.parquet` | `measurement/top_change/build_top_segments.py` | `measurement/topic_modeling/topic_modeling.ipynb`, `top_segments_exploration.ipynb`, `incivility_annotation/data/draw_sample.py` | current |
| `scored_paragraphs_<state>_<model>_<variant>.{parquet,json}` | `measurement/build_scored_paragraphs.py` (joins the `impoliteness_full_*`/`morality_full_*` scores (morality optional: `by` has impoliteness only), all paragraphs of their protocols and `top_segments_since_*`) | `incivility_annotation/data/draw_sample.py --scored` | current |
| `audit_strat_sample_state_year_party.csv` | `analysis/nsc_analysis.ipynb` | same | current |
| `interjections.parquet` | nothing in the current code | nothing | legacy |
| `fliesstext_bb_20180627.txt` | `src/fliesstext_bb_2018.py` | ? | ? |
| `plot_*.{pdf,png}` (52 files) | `analysis/{nsc,impoliteness,morality}_analysis.ipynb` | — | current, belongs in `figures/` |

## measurement/

| file | written by | read by | status |
|---|---|---|---|
| `top_change/top_openers_<model>_since_<date>.{parquet,json}` (+ `_chunks/`) | `measurement/top_change/score_corpus.py` | `build_top_segments.py` | current |
| `impoliteness_full_<state>_<model>_<variant>.csv`, `morality_full_<state>_<model>_<variant>.csv` | `measurement/score_with_model.py` | `analysis/impoliteness_analysis.ipynb`, `analysis/morality_analysis.ipynb` | current |
| `impoliteness_full_by_gemma4-12b_baseline copy*.csv` | manual copies | nothing | delete after checking |
| `impoliteness_pilot_predictions_<date>_<model>_n<N>[_<variant>].csv` | `measurement/score_with_model.py`, `measurement/impoliteness_pilot.ipynb` | `compute_interrater_agreement.py`, `analysis/data_exploration.ipynb` | current |
| `pilot_sample_n{500,2000}_seed20260723.csv` | probably `measurement/impoliteness_pilot.ipynb` | `measurement/score_with_model.py` | ? |
| `top_sequence_example_bb_5_86_top14_qwen3_window_flag.csv` | nothing in the current code | nothing | legacy |
| `topic_model/agenda_items/prepared/{tops.parquet,dtm.npz,vocabulary.json,docs.pkl,prepared.json}` | `measurement/topic_modeling/fit_agenda_item_topics.py prepare` | same script (`fit`, `evaluate`), `measurement/topic_modeling/agenda_item_topics.ipynb` | current (2026-11-12) |
| `topic_model/agenda_items/fits/<stage>_<lib>_k<K>_a<alpha>_p<passes>_s<seed>_<data>.{pkl,json,log}` | `measurement/topic_modeling/fit_agenda_item_topics.py fit` | same script (`evaluate`, `decide`), `measurement/topic_modeling/agenda_item_topics.ipynb` | current (2026-11-12) |
| `topic_model/agenda_items/tops_topic_mixture_<fit>.parquet` | `measurement/topic_modeling/topic_labels_and_assignment.ipynb` (save cell) | later topic control (any weighting, also R) | current (2026-11-14) |
| `topic_model/agenda_items/tops_policy_topic_<fit>_<level>_<weighting>.{parquet,json}` | `measurement/topic_modeling/topic_labels_and_assignment.ipynb` (save cell) | `incivility_annotation/data/draw_sample.py` (planned) | current (2026-11-14): `broad_theta` and `broad_words` written, thresholds derived in the notebook and recorded in the `.json`. `broad_words` (gamma minus alpha) is the one in use (decided 2026-11-16); `broad_theta` kept for comparison |
| `topic_model/agenda_items/{metrics/<stage>.parquet,stages/<stage>.json,decisions.json}` | `measurement/topic_modeling/fit_agenda_item_topics.py evaluate`, `decide` | `measurement/topic_modeling/agenda_item_topics.ipynb`, `topic_labels_and_assignment.ipynb` | current (2026-11-12), decisions provisional until reviewed |
| `topic_model/agenda_items_v2/{prepared,fits,metrics,stages}/…`, `decisions.json`, `run_all.log` | `TOPIC_MODEL_VERSION=v2 measurement/topic_modeling/fit_agenda_item_topics.py all` (same file layout as `agenda_items/`; fit names start with `full_k<K>`) | `measurement/topic_modeling/agenda_item_topics.ipynb` (v1 vs v2) | current (2026-11-15), no labels yet; `stages/full_k80.json` added by hand outside the K rule, for the comparison with v1 at equal K. A v2.1 refit with a data-derived party list is planned |
| `toxicity/toxic_bert_german_<candidates stem>.{parquet,json}` | `measurement/score_toxic_bert.py` (one row per paragraph, p_toxic from ankekat1000/toxic-bert-german) | `analysis/annotation_sample_descriptives.ipynb`, phase 2 of the annotation draw | current (2026-11-16/17); `…_candidates_v1words_4percell_…` belongs to the superseded candidates file |
| `toxicity/toxic_bert_german_all_tops_since_2009-09-29.{parquet,json}` | `measurement/score_toxic_bert.py all` (all 10.7M paragraphs of the 73,676 TOPs) | `analysis/sampling.ipynb` | current (2026-12-13, 569 min, 1,013,775 scores reused from the candidates files); 114 paragraphs of TOP segments are not in it (segment 0 without a TOP document); `toxicity/parts/<output name>/` holds checkpoints only while a run is in progress. Scores short protocol lines by the party and person names they carry (`analysis/sampling.ipynb` section 6), see the `_mask_parties_names_v2` file |
| `toxicity/toxic_bert_german_all_tops_since_2009-09-29_maskparties.{parquet,json}` | `measurement/score_toxic_bert.py all --mask-parties` (mask version parties_v1: party names replaced by "Fraktion") | `score_toxic_bert.py --mask` (scores reused where the v2 text equals the v1 text), `analysis/sampling.ipynb` (planned: per-state plot, v0 vs v1 vs v2) | current (2026-12-14, 149.5 min, 7,085,008 scores reused from the unmasked run) |
| `toxicity/toxic_bert_german_all_tops_since_2009-09-29_mask_parties_names_v2.{parquet,json}` | `measurement/score_toxic_bert.py all --mask` (mask version parties_names_v2: party names to "Fraktion", flagged surnames in name position to "Müller", see `measurement/party_names.py`; scores reused where the masked text equals the unmasked or the v1 text) | `analysis/sampling.ipynb` (planned) | current (2026-12-14, 9.8 min: 7,024,180 scores from the unmasked run, 3,593,606 from v1, 128,364 scored); share toxic 2.9 % (unmasked 6.2 %, v1 3.0 %) |
| `toxicity/toxicity_name_tests_{templates,caps_words,mandate_names}.parquet`, `toxicity/toxicity_name_tests_sample_n300_seed20261213.parquet`, `toxicity/toxicity_name_tests.json` | `measurement/toxicity_name_tests.py` (party names in fixed sentences; a sample scored as written, with capitals in title case and with names masked; caps words that are not party names; mandate surnames scored in "(Abg. <surname>)", flagged at >= 0.5, with their full names) | `analysis/sampling.ipynb` section 6; `mandate_names` also `measurement/score_toxic_bert.py --mask` | current (2026-12-13) |

## models/

| file | written by | read by | status |
|---|---|---|---|
| `top_change/g0_block_cv_pool/` (weights + `model_card.json`) | `measurement/top_change/run_bert_final.py` | `score_corpus.py` | current (production TOP model) |

## labelling/

| file | written by | read by | status |
|---|---|---|---|
| `reliability/round1_ratings_long_export<date>.rds` | `analysis/reliability/00_data_prep.R` (round-1 exports in `incivility_annotation/data/round1/`) | the model files `analysis/reliability/01_*.R` onward | current (export 2026-12-22, written 2026-12-29) |
| `annotations_input*.{csv,parquet}` (5 versions) | `preprocessing/build_annotator_datasets.ipynb` | `labelling/config.py` (Streamlit annotator) | ? which version is current |
| `server_backups/otree_<date>_<HHMM>.dump` | hourly `pg_dump` on the annotation server (`otree-backup.timer`, see `incivility_annotation/docs/server.md`), copied here with `rsync` from the Mac | restore with `pg_restore` (server.md) | current (since 2026-11-20); raw participant data, do not edit; the server keeps 14 days, this folder keeps the newest dump only |
| `ckpt_paragraphs_2018_*`, `paragraphs_2018_annotated.*` | old sentiment/toxicity runs | nothing | legacy |
| `top_boundaries_annotation_input.csv` | `top_boundaries_exploration.ipynb` | — | legacy copy, live file is the repo's `labelling/` |
| `top_boundaries_opener_labels.csv` | — | — | stale copy, differs from the repo's `labelling/` (live gold labels) |
| `topic_label_evidence_<fit>.{md,csv}` | `measurement/topic_modeling/topic_labels_and_assignment.ipynb` (evidence cell) | Anna's label review | current (2026-11-13) |
| `topic_labels_<fit>_draft_<date>.csv` | Claude (LLM draft from the evidence file, written once) | the notebook's review cell | current, frozen (2026-11-13) |
| `topic_labels_<fit>_blind_<date>.csv` | the notebook session (10 topics drawn with seed 20261114, topic 0 replaced with seed 20261115); Anna labels them before seeing the draft | comparison with the draft | current (2026-11-13); Anna's filled version: `..._blind_2026-11-13_filled.csv` (hand labels, exported from Numbers, written once) |
| `topic_labels_<fit>_review.csv` | created once by the review cell of `topic_labels_and_assignment.ipynb` from the draft; checks and notes by Anna (Google Sheet), final columns pre-filled from the draft (37) and filled by Claude on Anna's request (43), each with `filled_by` and `fill_reason` (rule 7: dated copies when final) | renormalization cell | current (2026-11-13), under review |
| `topic_labels_<fit>_review_frozen_2026-11-14.csv` | copy of the review file (rule 7), sha256 `c1062199…` | fallback if the live review file changes | frozen (2026-11-14) |
| `_archive/topic_labels_<fit>_empty_template_2026-11-13.csv` | first template cell (empty, superseded) | nothing | legacy |
| `annotation_sample/candidates_v1words_noqt[_afterexit][_p<min>-<max>]_<P>percell_seed<S>.{csv,json}` | `incivility_annotation/data/draw_sample.py --stratified candidates` (phase 1: P TOPs per state x period x area cell; `_p30-100` = pool cut to 30 to 100 paragraphs; `_afterexit` = `--after-exit-only`: TOPs after an AfD exit in HB/SH) | `measurement/score_toxic_bert.py`, `analysis/annotation_sample_descriptives.ipynb` | current (2026-11-16/17); `_archive/candidates_v1words_4percell_*` superseded (question time still in); `_archive/candidates_v1words_noqt_afterexit_p30-inf_4percell_seed20261218.*` drawn 2026-12-18, retired 2026-12-19 (after-exit years are part of the post cells, no own stratum) |
| `annotation_sample/final_<candidates stem>_min<L>_window<W>_n<N>.{csv,json}` | `incivility_annotation/data/draw_sample.py --stratified final` (U-30-100: candidates with >= L paragraphs, first W paragraphs each, top N by window score; a cut, no weights; column `english`: simple random sample of `--n-english` TOPs, `--english-seed`, that get an English translation) | annotation app (to come), `incivility_annotation/data/de-en_translate.py` | current (2026-11-17), leaning, not final |
| `annotation_sample/round2_wave2_list_handed_n350_seed898394.{csv,json}` | `incivility_annotation/data/simulate_round2_pooling.py --draw --n 350 --versions handed --seed 898394` (the ordered list of wave 2, drawn 2026-12-22: all 56,884 TOPs of the population, the 356 round-1 TOPs included (column `in_round1`; a round-1 TOP drawn again gets a second pair and counts once in the pooled estimate), random permutation within each of the 64 strata, the 128 minimum TOPs first, then the j-th TOP of stratum h at key (j - 0.5) / n_h, so that the first 350 positions are the allocation; the .json holds seed, boundary, ratio, checks and the allocation) | `incivility_annotation/data/draw_sample.py --wave2` (the app file of wave 2, 2026-12-23: the first 650 positions, 100 paragraphs per TOP, written to the annotation repo's `data/`), weights after the round | current (2026-12-22), the binding list of wave 2; the two draws of 2026-12-21 with the frame without the round-1 TOPs (done and handed version) are in `annotation_sample/_archive/` |
| `annotation_sample/round2_wave2_list_handed_n350_seed898394_window100_first652_paragraphs.json` | `incivility_annotation/data/draw_sample.py --wave2 round2_wave2_list_handed_n350_seed898394 --positions 652 --window 100` (sidecar of the app file of wave 2, `incivility_annotation/data/<same stem>.csv`: 652 TOPs = 163 blocks of 4, 58,323 paragraphs, 461 cut at 100, 5 handed out in round 1, 78 outside the round-1 pool rule, 23 question-time flagged, 20 after an AfD exit; since 2026-12-30 the chain order is the list order arranged in blocks so that the two halves of a block share no Land and, where that allows it, a block with two or more AfD-speaker TOPs has one in each half (arrange_halves, 48 blocks reordered within, 3 neighbour swaps, listed in the json; AfD in both halves in 60 of 163 blocks, 34 of the first 87); the csv lives in the annotation repo, not here; the 650-position build of 2026-12-23 is superseded, its json in `_archive/`) | none | current (2026-12-30) |
| `annotation_sample/simulation/round2_population_p30_v2share.parquet` | `incivility_annotation/data/simulate_round2_pooling.py` (every TOP with >= 30 paragraphs, segment 0 out: Land x Periode x Toxizitaetsgruppe stratum, score = share of toxic paragraphs in the first 100 in pp, Score-Klasse, Ausschluss-Flag, round-1 status `handed` (356, handed out to German pairs) and `done` (TOPs with two complete German reviews: 322 in `annotation_2026-12-08.csv`, the export the file was built from; 324 since 2026-12-22, rebuild on the next export) | `simulate_round2_pooling.py`, `analysis/plot_round2_pooling_cells.py` (English area labels) | current (2026-12-21, review scripts in `simulation/` read the older `population_p30-inf_v2share.parquet`) |
| `annotation_sample/simulation/round2_allocation_<version>_n<N>.csv`, `round2_sim_reps_<version>_n<N>_seed<S>.csv`, `round2_sim_summary_seed<S>.csv` | `incivility_annotation/data/simulate_round2_pooling.py` (filling allocation per stratum; one row per replicate with the wave-2-alone, pooled and raked estimates of the mean score; summary with bias, SE, RMSE and coverage per version x n x estimator; `<version>` handed = m_h counts the 356 handed out to German pairs, done = the 322; frame = the whole population, a TOP drawn in both waves counts once; `--frame new` writes the same files with `_framenew`, the frame without the round-1 TOPs) | `docs/annotation_round2_pooling_design_2026-12-21.md` sec. 4.5 and 11 | current (2026-12-22, seed 898394, 1,000 replicates, n 300 / 325 / 350; the run of 2026-12-21 with the frame without the round-1 TOPs is in `simulation/_archive/framenew_2026-12-21/`) |
| `annotation_sample/simulation/round2_cells_<version>_n<N>.csv` | `incivility_annotation/data/simulate_round2_pooling.py` (one row per Land x Periode x Politikfeld cell: population, round-1 TOPs counted in m_h, expected new TOPs and P(cell still empty) under the allocation, analytic) | `analysis/plot_round2_pooling_cells.py` (figures/sampling/round1_tops_per_cell, round2_cells_<version>_n<N>, round2_states_<version>_n<N>, round2_strata_<version>_n<N> from the allocation file) | current (2026-12-21) |
| `annotation_sample/simulation/population_p30-inf_v2share.parquet` | `incivility_annotation/data/_archive/simulate_round2_designs.py` (archived 2026-12-21 with Options A and B) (built once: every TOP with >= 30 paragraphs, segment 0 out, with its state x period x area cell, the November rate pi1 = cell_n / cell_N, the pool and candidate flags, and the share of toxic paragraphs (v2 scores, p >= 0.5) among its first 100) | the same script | still read by the Option C review scripts in `simulation/` (`sim_pooling.py`, `wave2_variants.py`, `cell_coverage.py`, `afd_expect.py`); to be rebuilt by the Option C script | legacy producer (2026-12-21) |
| `annotation_sample/simulation/_archive/round2_designs_<frame>_rep<R>_n<n1-n2-...>.csv` | `incivility_annotation/data/_archive/simulate_round2_designs.py` (one row per Monte Carlo replicate of stage 1, the round-1 stand-in and the three round-2 designs at each n: estimate, the two variance parts, design effect, coverage counts, state x period means) | summary and figure `incivility_annotation/figures/round2_designs_simulation.{png,json}`, written by the same run | nothing (Options A and B dropped 2026-12-21, plots in `analysis/_archive/plot_round2_cells.py`) | legacy |
| `annotation_sample/simulation/_archive/round2_cells_<frame>_rep<R>_n<N>.csv` | `incivility_annotation/data/_archive/simulate_round2_designs.py --cell-projection` (one row per state x period x area cell: population size, candidates, round-1 TOPs, and per design the expected new TOPs and P(cell still empty) after N new TOPs, given the real candidates and the real round-1 TOPs, only coins and round 2 random) | `analysis/plot_round2_cells.py` (figures/sampling/round1_tops_per_cell and round2_cells_<design>_n<N>) | nothing (Options A and B dropped 2026-12-21, plots in `analysis/_archive/plot_round2_cells.py`) | legacy |
| `annotation_sample/translations/<input stem>_en_<model>_c<N>.{csv,json}`, `..._en_cache.jsonl`; `translations/test_exercise2_prompt_v<k>_<hash>/` | `incivility_annotation/data/de-en_translate.py` (OpenAI Responses API, one request per paragraph, N preceding paragraphs as context; sidecar holds the prompt, its hash, tokens) | annotation app (to come) | test runs on exercise 2 (prompt v1, v2, 2026-11-17); the 70 `english` TOPs not translated yet |
| `expert_labels_sn_by.xlsx` | `analysis/expert_agreement.ipynb` (from `incivility_annotation/test_data` and the expert set CSVs) | by hand; LLM runs merge on `paragraph_id` | current |

## logs/

| file | written by | status |
|---|---|---|
| `runtime_log.jsonl` | `utils/runtime_log.py` (via `score_with_model.py`, `impoliteness_pilot.ipynb`) | current |
| `score_toxic_bert_all_tops_20261212.log` | stdout of `measurement/score_toxic_bert.py all` (progress, checkpoints) | current |

## resources/, docs/

External reference material (DIKI dictionaries, codebooks, constitutions). `resources/DIKI_*.csv`
is read by `analysis/impoliteness_analysis.ipynb`.

## Outside DATA_ROOT

- `labelling/top_boundaries_{annotation_input,opener_labels}{,_v2}.csv` (repo): live TOP gold
  labels, written by `labelling/top_boundaries_annotator.py`, read by
  `top_change_classification_v1_v2.ipynb`.
- `incivility_annotation/data/sample_labelled_tops_n100_seed20261003.csv`: oTree prototype sample
  (TOPs with hand topics from the gold labels above, one row per paragraph), plus `practice_top.csv`,
  written by `incivility_annotation/data/draw_sample.py`.
- `incivility_annotation/data/practice_tops_<state>_<model>_<variant>_top3_<words>.csv`: the 3 most uncivil
  TOPs by Gemma score (impoliteness only where morality was not scored, `by`), one per protocol, written by
  `draw_sample.py --scored`; `<words>` = `max1500words` (300-1500 words), `nocap` (300+) or `min1501words`
  (1501+). Expert sets of the oTree app: `sn` = max1500words + nocap, `by` = max1500words + min1501words.
- `incivility_annotation/data/quiz.csv`: quiz items with reference labels, hand-written (placeholders now).
