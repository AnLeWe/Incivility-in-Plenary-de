# Round 2 of the incivility annotation: proposed sampling design

For discussion, 2026-12-20. Notation follows the lecture script, chapter 3: population of size N, sample S of size n, inclusion probability pi_i = Pr(i in S) (Def. 3.2.3), strata h = 1, ..., H with N_h and n_h, weights 1/pi_i (section 3.3.3), weighted estimator of a mean as in Def. 3.3.1. Superscripts (1) and (2) mark the two stages.

## 1. Starting point

- The units are agenda items (TOPs) of 16 state parliaments. The quantity of interest is the share of uncivil paragraphs, estimated from human annotation of whole TOPs.
- In November I drew a stratified candidate sample: 4 TOPs per cell (state x pre/post AfD entry x policy area, 672 cells), pi_i^(1) = n_h / N_h, 2,680 candidates. Round 1 then annotated 360 of the 1,125 most toxic candidates with at least 30 paragraphs (toxicity by a classifier score, known for every TOP).
- The November pool had excluded TOPs by a text flag for question time that misfires (it also removes the debate right after a Fragestunde), by a procedural-share threshold, and the years after an AfD exit. These TOPs had pi_i = 0, so they could not be part of the population.
- Round 2 will add TOPs in one annotation round. The number of annotators is unknown. I expect 300 to 350 TOPs, each reviewed by two annotators, 4 TOPs per annotator (about 150 to 175 annotators).

## 2. Requirements

Every TOP with at least 30 paragraphs gets a known pi_i > 0. The 360 round-1 TOPs stay in the sample. New TOPs oversample toxic debates and fill the states and periods that round 1 left thin. Estimates and standard errors are design-unbiased. Any number of completed TOPs between about 150 and 400 gives a valid sample. The design stays within stratified sampling.

## 3. Step 1: repair the candidate sample without redrawing it

Population: all TOPs with at least 30 paragraphs, N = 56,884 in 671 cells.

- The 2,281 November candidates with at least 30 paragraphs keep their pi_i^(1) = n_h / N_h. Cutting at 30 paragraphs after the draw restricts the domain, it does not change pi_i.
- The 7,553 TOPs the November pool had left out ("released") each get one independent coin that comes up heads with the pi_i^(1) of their cell. Heads means the TOP becomes a candidate. This is Poisson sampling (Ohlsson 1998, p. 150). The same device for units that enter a frame late is described as Bernoulli supplementation by Nirel et al. (2005, section 2). Expected supplement: 424 TOPs, so about 2,700 candidates in total.
- Result: every unit of the population has a known pi_i^(1) > 0, and the probability of any pair is known (SRS within a cell, independence otherwise), so the variance of the stage-1 estimator can be estimated as for any stratified sample.

## 4. Step 2: round 2 as a second stratified draw inside the candidate sample

Round 2 selects from the candidates that round 1 did not annotate (about 2,300 TOPs). This is two-phase sampling: the candidate sample is phase 1, round 2 is phase 2, and the probability of a TOP in the final sample is pi_i^(1) x pi_i^(2), where pi_i^(2) is its round-2 probability given the candidate sample (multiplication rule). Särndal and Swensson (1987, Result 0, p. 281) show that the weighted estimator with weights 1 / (pi_i^(1) pi_i^(2)) is design-unbiased for any phase-1 design and any phase-2 design that may be chosen after seeing the phase-1 sample, and give the variance estimator (their eq. 3.3). Beaumont, Beliveau and Haziza (2015, p. 525) state the same for this product weight.

The 360 round-1 TOPs enter phase 2 with pi_i^(2) = 1. Their selection (most toxic candidates) depended only on the candidate sample and on classifier scores known for every TOP, which Result 0 allows.

The new TOPs: stratified SRS a second time.

- Groups: toxicity tier (top quarter of the candidates' scores vs the rest) x state x period, 64 groups.
- Allocation, fixed before the round: at least 2 per group, the rest filling the state x period combinations toward a common target. Target = (360 + planned n) / 32. A combination's share is proportional to max(target minus its round-1 TOPs, 1), split 3 : 1 between the toxic tier and the rest by size. This is disproportionate allocation (script, section 3.3.2, Table 3.3).
- Hand-out: inside each group the TOPs are put in random order. Across groups the order follows the allocation (first 2 per group, then by the deficit), so the thin states come first. The app hands TOPs down this one list and gives an unfinished TOP to the next pair.
- Wherever the round stops, the completed TOPs of group g are the first n_g of a random order, so an SRS of size n_g from the N_g candidates in that group, and pi_i^(2) = n_g / N_g is read off the realized counts after the round. Taking the first n units of a random order as an SRS is the standard permanent-random-number technique for SRS (Ohlsson 1998, p. 150 and Remark 2.1, p. 153). The one condition: the stopping point depends on how many annotators came, not on the texts.

## 5. Estimation

- Weight of an annotated TOP: 1 / (pi_i^(1) pi_i^(2)). The 360 round-1 TOPs have 1 / pi_i^(1).
- Mean uncivil share: weighted sum of the TOP values divided by N (Def. 3.3.1), or by the sum of weights.
- Standard error, eq. 3.3 of Särndal and Swensson 1987, in two parts: the phase-1 part is the stratified-SRS variance of the candidate draw (the script's formula per cell, with the round-2 weights inside), the phase-2 part is the stratified-SRS variance of round 2 within the 64 groups (their eq. 4.4, p. 283, which is the script's stratified variance formula with the stage-1 weights attached to each value). Both parts use only pi_i^(1), pi_i^(2) and the known pair probabilities of SRS. Groups with fewer than 2 new TOPs contribute no phase-2 term, which the "at least 2 per group" rule avoids once about 130 TOPs are done.
- The variance estimate is unbiased, its square root (the SE) slightly too small on average, as for any estimated SE.

## 6. Check by simulation

2,000 repetitions of the whole procedure on the real population (classifier scores as stand-in for the annotation): candidate draw, coins, a round-1 stand-in of 360 TOPs, then round 2. For comparison, the alternative I had considered first, a priority-sampling chain (Duffield, Lund and Thorup 2007), run on the same samples. Estimand: mean toxic share of the population, true value 2.21 %. CV = standard error of the estimate divided by the true mean. "E[V_hat] / true variance" compares the average of the SE formula's result (squared) with the variance observed over the 2,000 repetitions, 1 means unbiased.

| 350 new TOPs | proposed design | same, allocation by group size | chain |
| --- | --- | --- | --- |
| bias of the estimated mean, % | 0.0 | 0.0 | -0.2 |
| CV of the estimate, % | 5.8 | 5.3 | 8.3 |
| E[V_hat] / true variance | 0.97 | 1.04 | 1.05 |
| 95 % interval coverage | 0.94 | 0.95 | 0.94 |
| Kish design effect of the weights | 3.3 | 3.1 | 4.4 |
| smallest state x period count, rounds 1 + 2 | 19.0 | 11.6 | 16.5 |
| cells with an annotated TOP (of 671) | 470 | 463 | 492 |
| median CV of the 32 state x period means, % | 28 | 28 | 38 |

At 300 new TOPs the proposed design has CV 6.0 %, ratio 1.05, smallest group 17.0. Cell view given the real round-1 TOPs (287 of 671 cells filled): after 350 new TOPs the stratified designs leave about 226 cells likely empty, the chain 172 (`figures/sampling/round2_cells_<design>_n350.pdf`, round 1 alone in `round1_tops_per_cell.pdf`). Per state and period, given the real round 1, the totals after 350 range from 18 to 26 TOPs under the proposed allocation, 11 to 33 under allocation by size, 22 to 23 under the chain (`figures/sampling/round2_states_<design>_n350.pdf`). Figure with all four sizes: `incivility_annotation/figures/round2_designs_simulation.png`, replicates in `DATA_ROOT/labelling/annotation_sample/simulation/` (script `incivility_annotation/data/simulate_round2_designs.py`, seed 20261226). No TOP ever had pi_i^(2) = 0. The exact phase-1 variance (closed form) and its simulated value differ by 2.6 %, which is the noise scale of the check. The phase-1 part is about one fifth of the total variance.

## 7. Where each piece comes from

| Step | Source | Where |
| --- | --- | --- |
| Stratified SRS, pi_i, weights, disproportionate allocation | Lecture script, chapter 3 | Def. 3.2.3, 3.3.1, sections 3.3.2 and 3.3.3 |
| Coins at the cell rate for released TOPs | Ohlsson, E. (1998). Sequential Poisson Sampling. Journal of Official Statistics 14(2), 149 to 162. [Semantic Scholar record](https://www.semanticscholar.org/paper/Sequential-Poisson-Sampling-Ohlsson/df517a94fd9026c6d08c9f90f3d855070d8bda6f), PDF in Zotero | p. 150 (Poisson sampling, eq. 1.3, PRN for SRS since 1975), Remark 2.1 p. 153 |
| Same idea named for late entrants | Nirel, R., Reiter, L., Makovky, Y. and Kelner, I. (2005). Coordinating the PRN: combining sequential and Bernoulli-type sampling schemes in business surveys. FCSM Research Conference. [PDF](https://nces.ed.gov/FCSM/pdf/2005FCSM_Nirel_Reiter_etal_IIIB.pdf) (proceedings, not peer reviewed) | section 2 |
| Two-phase estimator and variance, phase 2 may depend on phase 1 | Särndal, C.-E. and Swensson, B. (1987). A general view of estimation for two phases of selection with applications to two-phase sampling and nonresponse. International Statistical Review 55(3), 279 to 294. [doi:10.2307/1403406](https://doi.org/10.2307/1403406) | Result 0 and eq. 3.1 to 3.3, p. 281. Stratified SRS in phase two, eq. 4.1 to 4.4, pp. 281 to 283 |
| Product weight 1 / (pi^(1) pi^(2)) is design-unbiased | Beaumont, J.-F., Beliveau, A. and Haziza, D. (2015). Clarifying some aspects of variance estimation in two-phase sampling. Journal of Survey Statistics and Methodology 3(4), 524 to 542. [doi:10.1093/jssam/smv022](https://doi.org/10.1093/jssam/smv022) | p. 525 |
| Phase-2 probabilities may depend on the realized phase-1 sample (non-invariant design), so the product weight is the one to use | Beaumont, J.-F. and Haziza, D. (2016). A note on the concept of invariance in two-phase sampling designs. Survey Methodology 42(2), 319 to 323. [Statistics Canada PDF](https://www150.statcan.gc.ca/n1/pub/12-001-x/2016002/article/14662-eng.pdf) | p. 319 |
| Recent confirmation: variance of the double expanded estimator when the phase-2 strata are formed from the phase-1 sample | Park, M. (2023). Variance estimation of a double expanded estimator for two-phase sampling. Communications for Statistical Applications and Methods 30(4), 403 to 410. [doi:10.29220/CSAM.2023.30.4.403](https://doi.org/10.29220/CSAM.2023.30.4.403) | eq. 3.5 (V_hat = V_hat_1 + V_hat_2), section 3.1 (first-phase sample stratified, SRS within strata). Read in the journal's HTML version, which has no page breaks |
| Alternative considered: priority sampling chain | Duffield, N., Lund, C. and Thorup, M. (2007). Priority sampling for estimation of arbitrary subset sums. Journal of the ACM 54(6), article 32. [doi:10.1145/1314690.1314696](https://doi.org/10.1145/1314690.1314696) | sections 2.1 to 2.5, pp. 32:9 to 32:12 |

Nothing here is a new result. The composition is ours: coins at the old cell rate, round-1 TOPs as a take-all part of phase two, the filling allocation, and the random order within groups so that the stopping point can stay open. The simulation checks the composition. Not yet read: Särndal, Swensson and Wretman (1992), chapter 9 (textbook form of the two-phase results).

## 8. Questions

1. Is the take-all treatment of the 360 round-1 TOPs in phase two acceptable to you?
2. Is "the stopping point depends only on the number of annotators" an assumption you would accept, given that the hand-out list is fixed before the round?
3. Allocation: target per state x period (as above), or per state only, letting pre and post differ?
4. Is the chain's extra coverage of about 25 cells worth its lower precision (CV 8.5 vs 5.5 %) and the extra method? I lean to the stratified design.
