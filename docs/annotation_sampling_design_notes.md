# Annotation sample: design notes

Written 2026-11-14 from a working session. Status: design ideas and open decisions, nothing
implemented yet except the saved topic assignment. Related notes:
`docs/topic_label_aggregation_prior_bias.md`, topic-model spec in
`docs/superpowers/specs/2026-08-14-topic-modeling-lda-design.md`.

## 1. What is decided

- **Strata:** state x before/after AfD entry x broad policy area (21 areas from the topic
  assignment, broad level). 16 x 2 x 21 = 672 cells, so allocation will be proportional to
  cell size or areas will be merged for sampling where cells are empty.
- **Size:** 3 TOPs per student and wave x 3 waves x 250 students / 2 students per TOP = 1,125
  TOPs needed. First draw about 3,000 candidates, then select.
- **Pre-filter for incivility:** oversample TOPs with high pre-filter scores, do not exclude low
  ones. Keep a share of low-score TOPs and document inclusion probabilities, so prevalence and
  pre/post comparisons stay estimable with weights.
- **Where the code lives:** a new mode in `incivility_annotation/data/draw_sample.py`. It reads
  only from `DATA_ROOT` (organization rule 6): the assignment
  `measurement/topic_model/agenda_items/tops_policy_topic_<fit>_broad_<weighting>.parquet`, AfD
  entry dates, paragraphs and TOP segments.

## 2. TOPs without debate

Some TOPs contain only procedure (votes, referrals to committees, elections in the plenary).
Two candidate measures for "no debate to annotate":

| Measure | What it measures | AUC vs. Anna's procedural hand topics (n = 580, 35 procedural) | Youden cut |
|---|---|---|---|
| speech words (words in non-chair, non-interjection paragraphs) | whether there is debate | 0.87 | ~610 words |
| r_d (policy share of the topic mixture) | whether a policy area can be assigned | 0.78 | ~0.2 |

Speech words fits the purpose better and separates better (the difference is suggestive, n is
small, add a bootstrap interval). r_d stays as an indicator of stratum quality. Procedural
topics split into two groups: pure procedure without debate (votes on amendments: median 18
speech words; elections, referrals: ~108) and procedural vocabulary around real debates
(legislation, motions, petitions, government formation: 2,300 to 3,500 words).

**Question time** (Fragestunde, Mündliche Anfragen) is its own format: median 499 to 1,393 speech
words, 2 to 4 speakers, 1 to 6 interjections (other TOPs: 34). The r_d threshold keeps most of it
(only 9 to 14 % excluded). Whether question time belongs in an incivility sample is a substantive
decision (keep as own stratum, exclude, or treat as any TOP), not a statistical one.

## 3. Length and workload

- The median TOP has 115 paragraphs (= annotation items). The app shows all paragraphs (speech,
  chair, interjections).
- **Annotation pace** from real test runs, breaks removed with Tukey's far-out rule
  (Q3 + 3 x IQR per annotator):

  | Annotator | TOPs | paragraphs | s per paragraph (mean) | median |
  |---|---|---|---|---|
  | Susumu | 12 | 949 | 10.7 | 7.2 |
  | Anna | 12 | 949 | 13.9 | 8.9 |
  | Lisa | 5 | 394 | 23.3 | 11.6 |

  Anna and Susumu coded the same 12 TOPs. No sign that time per paragraph rises over the course
  of a TOP (Spearman about 0 for all three), for motivated testers and for time only.
- **Onboarding** (codebook + quiz) took Lisa about 42 minutes, Anna and Susumu under one minute.
  Students will be closer to Lisa. One person, so a rough value.
- **No fixed session:** students work from home over a week. A cap per TOP therefore follows
  from the workload per wave (a course decision) and from data quality, not from session length.
  At 16 s per paragraph (mean of all three) and 3 TOPs per wave: 2 h per wave = 450 paragraphs per
  wave, about 150 per TOP, about 100 per TOP in the first wave after onboarding.
- **Paragraph budget instead of a per-TOP cap (preferred):** combine TOPs so each student-wave
  gets about the same total (e.g. one long and two short). Assign TOPs to students at random
  within length bands, so annotator effects and TOP length are not confounded.

**Open:** hours per wave the course can ask for.

## 4. Long debates: windows

- A cap that excludes long TOPs drops the long, contested debates (budget, current-affairs
  debates), probably where much incivility happens, and empties many strata.
- **Window from the start of the debate:** simple, shows the opening. Risk: speaking order
  follows faction size and rotation, so a start window may cut off a disproportionate share of
  AfD speeches and of escalation later in the debate. That would be selection on post-treatment
  content.
- **Random window from a speech boundary,** possibly with the opener heading always shown:
  avoids position bias, loses the opening.
- **Check before deciding:** with the scored paragraphs for Bayern and Sachsen, where in debates
  do incivility and AfD speeches occur? If evenly spread, a start window is acceptable.
- **Letting annotators decide when to stop** produces missing data that is not at random and
  breaks agreement between the two annotators of a TOP. If used: a mandatory window both
  annotators see, plus an optional continuation stored and analysed separately.

## 5. Pre-filter: dictionary, LLM, and the order

| | Dictionary | LLM with the codebooks (vLLM on the cluster) |
|---|---|---|
| Cost | seconds to minutes for all 10.7 M paragraphs | hours for a few thousand TOPs |
| Order | before the draw: score the corpus, stratify by score band | after a first draw: two-phase sampling |
| Weights | from the strata | product of both inclusion probabilities |
| Covers | explicit impoliteness | impoliteness and moral incivility (as far as validated) |

Proposed: (1) dictionary on the full corpus, (2) draw 3,000 stratified by state x before/after x
area x score band with oversampling of the high band, (3) optionally LLM scoring of the 3,000 for
moral incivility and a second oversampling step to 1,125, (4) before all of this, validate both
against the expert labels (`DATA_ROOT/labelling/expert_labels_sn_by.xlsx`, 949 paragraphs, Anna
and Susumu).

Literature in Anna's notes: Stoll (2024), German incivility dictionary and classifier (probably the
dictionary Susumu meant, to confirm with him); Stolwijk et al. (2025): automatic methods have
weak precision on the positive class, so human annotation of predicted positives is
recommended; Reinig et al. (2024): dictionaries for morality correlate poorly with human coding,
so a dictionary will mostly catch explicit impoliteness.

**Rough LLM effort for 3,000 TOPs:** about 10 M words, about 13 M input tokens, hours on a cluster
GPU with vLLM (estimate, depends on model and hardware).

## 6. Endogeneity for the later analysis (AfD entry -> incivility)

Anything measured from post-entry texts can be an outcome of the entry.

1. **Topic as a control is post-treatment:** AfD entry plausibly shifts the agenda (migration,
   extremism, the AfD's own motions). Controlling for topic removes the effect that runs through
   the agenda (bad control; Angrist and Pischke; Montgomery, Nyhan and Torres 2018). Report with
   and without topic controls, treat the agenda shift as a mechanism, or use topic for
   heterogeneity rather than as a control.
2. **Some topics contain the treatment or the outcome:** topic 58 (AfD, right-wing extremism,
   debate on democracy) has "afd" as its most typical word. Generic and procedural topics measure
   speech style, close to the outcome, and so does r_d in part. Control only with policy areas,
   leave topic 58 out or test without it.
3. **Sample selection on post-treatment variables:** debate length and speech amount rise with one
   more faction; the incivility pre-filter selects on the outcome. Use inverse-probability weights
   from the design, compare length and score distributions pre vs. post, run sensitivity checks
   with other length rules.
4. **Measurement error correlated with treatment:** incivility scoring validated so far on Sachsen
   and Bayern only. A different AfD style (irony, insinuation) may be measured differently pre vs.
   post (measurement invariance). OCR and TOP-boundary quality change over time.
5. **The treatment itself:** entry timing is not random (regional characteristics). With staggered
   entry: parallel trends and estimators for staggered adoption with heterogeneous effects.

Cleaner controls are variables fixed before entry (e.g. a state's topic profile in the
pre-period) or design features (state, period, date).

## 7. Open decisions

1. Hours per wave for students.
2. Start window vs. random window (after the position check).
3. Question time: own stratum, excluded, or as any TOP.
4. Exclusion measure: speech words (Youden or an annotation-based minimum) vs. r_d.
5. Bildung and Familie, Kinder und Jugend: separate areas or merged for sampling.
6. Empty policy label for the 1,388 TOPs with less than one expected policy word.
7. Pre-filter: which dictionary (confirm with Susumu), whether an LLM phase follows.

## 8. Log 2026-11-17: leaning towards U-30-100

Anna: "Mit der Einführung von min 30 hat sich das Coverage verbessert, auch das marginal. Jedenfalls
macht es kaum Unterschied. Dann können wir ja U-30-100 nehmen." Not final; to discuss with Susumu.

U-30-100 = phase-1 candidates U, TOPs with fewer than 30 paragraphs dropped, every TOP cut to its first
100 paragraphs, the 1,125 with the highest mean `p_toxic` over that window (toxic-bert-german). Figures
(script, not yet in the notebook), against U100-red (no lower bound) and C4-red:

| | U100-red | U-15-100 | U-30-100 | C4-red |
|---|---|---|---|---|
| paragraphs | 103,011 | 104,174 | 107,362 | 81,106 |
| toxic paragraphs (BERT, p >= 0.5) | 8,295 | 8,335 | 8,424 | 5,127 |
| share toxic | 8.1 % | 8.0 % | 7.8 % | 6.3 % |
| toxic per student and wave (3 TOPs) | 22.1 | 22.2 | 22.5 | 13.7 |
| cells covered (of 672) | 539 | 543 | 548 | 542 |
| characters per 100 TOPs (95 % range) | 2.06 M (1.93 to 2.19) | 2.08 M (1.96 to 2.20) | 2.15 M (2.04 to 2.26) | 1.79 M (1.65 to 1.92) |

Points still open for this choice:

- Start-window check (section 4), done on U for post-AfD TOPs with more than 100 paragraphs (836): AfD
  share of party speech paragraphs 17.9 % in the first 100, 20.1 % after. The first AfD paragraph comes
  at median position 77 and after paragraph 100 in 29.8 % of these TOPs (of 754 with any AfD
  paragraph): the window shows no AfD speech in about 3 of 10 long post-AfD debates.
- A cut is not a probability sample (no weights). Needed only if the human labels are also used to
  estimate GPT or BERT performance on the corpus; then the weighted phase-2 design applies.
- The lower bound of 30 needs a reason (e.g. short TOPs are votes or referrals without debate; check
  the shortest TOPs in the notebook).
- Interjection scores differ by state, possibly recording style (notebook 9.7).
