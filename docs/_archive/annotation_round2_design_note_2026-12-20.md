# Round 2 of the incivility annotation: two candidate sampling designs

Notation: population of size $N$, sample $S$ of size $n$, inclusion probability $\pi_i = \Pr(i \in S)$, strata $h = 1, \dots, H$ with $N_h$ and $n_h$, weights $1/\pi_i$. Superscripts $(1)$ and $(2)$ mark the two stages.

## 1. Why a second round, and why the candidate sample needs repair

The units are agenda items (TOPs) of 16 state parliaments. The quantity of interest is the share of uncivil paragraphs, estimated from human annotation of whole TOPs.

In November I drew a stratified candidate sample: 4 TOPs per cell (state $\times$ pre/post AfD entry $\times$ policy area, 672 cells), $\pi_i^{(1)} = n_h / N_h$, 2,680 candidates. Round 1 then annotated 360 of the 1,125 most toxic candidates with at least 30 paragraphs (toxicity by a classifier score, known for every TOP). Three problems with what we have:

**Too few TOPs, thin coverage.** The 360 TOPs fill 287 of the 671 cells. Per state $\times$ period the counts run from 1 (Sachsen-Anhalt before AfD entry) and 2 (Saarland after) up to 22. Group means for the thin states have no useful precision, and the AfD comparison runs on these groups.

**The population boundary was drawn by a flag that misfires.** The November pool excluded three groups of TOPs, which therefore had $\pi_i = 0$:

- TOPs flagged as question time by a text search in the first 400 characters ("Fragestunde", "Mündliche / Dringliche / Kleine Anfrage", "Regierungsbefragung"). The TOP after a question time starts with the chair closing it, so that debate is flagged too. Of the flagged TOPs with at least 30 paragraphs, 3,111 are outside the pool, 1,641 of them with 100 or more paragraphs, which are debates, not questions. In the hand-labelled protocols the flag catches 40 of 146 single questions and 13 of 402 substantive TOPs.
- TOPs whose share of policy content in the topic model (retained mass $r_d$) lies below a threshold set against hand-coded procedural TOPs: 3,558. Most of these are procedure, but the threshold also removes debates.
- TOPs from the years after an AfD exit from a parliament: 1,059.

In total 7,553 TOPs with at least 30 paragraphs (13 % of 56,884) had no chance of selection, 172 of them for more than one reason. They are less toxic by the classifier: mean toxic share 1.46 % against 2.32 % inside the pool, 2.21 % for all TOPs. Estimates from the November pool alone would describe a population whose edge is partly an artefact of the flag. Step 1 below gives these TOPs a probability above 0 without redrawing the candidates.

**Round 1 ranked by a score with an artefact.** The round-1 ranking used the first classifier run, in which applause lines naming two parties scored as toxic ("Beifall bei den GRÜNEN" 0.78, "Beifall DIE LINKE" 0.82), and applause-only lines made up 27 % of all flagged paragraphs. The ranking therefore oversampled applause for two parties along with incivility. Under the corrected score (party names masked), the paragraphs shown in round 1 are 3.3 % toxic against 2.6 % in a random pilot sample, so the intended oversampling was weak. The ranking is still a known function of the candidate sample and of the scores, so round 1 remains a valid phase-2 selection (section 4). Round 2 uses the corrected score for its toxicity tier.

Round 2 will add TOPs in one annotation round. The number of annotators is unknown. I expect 300 to 350 TOPs, each reviewed by two annotators, 4 TOPs per annotator (about 150 to 175 annotators).

## 2. Requirements

Every TOP with at least 30 paragraphs gets a known $\pi_i > 0$. The 360 round-1 TOPs stay in the sample. New TOPs oversample toxic debates and fill the states and periods that round 1 left thin. Estimates and standard errors are design-unbiased. Any number of completed TOPs between about 150 and 400 gives a valid sample.

## 3. Step 1: repair the candidate sample without redrawing it

Population: all TOPs with at least 30 paragraphs, $N = 56{,}884$ in 671 cells.

- The 2,281 November candidates with at least 30 paragraphs keep their $\pi_i^{(1)} = n_h / N_h$. Cutting at 30 paragraphs after the draw restricts the domain, it does not change $\pi_i$.
- The 7,553 TOPs the November pool had left out ("released") each get one independent coin that comes up heads with the $\pi_i^{(1)}$ of their cell. Heads means the TOP becomes a candidate.
- This is Poisson sampling (Ohlsson 1998, p. 150). The same device for units that enter a frame late is described as Bernoulli supplementation by Nirel et al. (2005, section 2).
- Expected supplement: 424 TOPs, so about 2,700 candidates in total.
- Result: every unit of the population has a known $\pi_i^{(1)} > 0$, and the probability of any pair is known (SRS within a cell, independence otherwise), so the variance of the stage-1 estimator can be estimated as for any stratified sample.

## 4. Step 2: round 2 as a second draw inside the candidate sample

Round 2 selects from the candidates that round 1 did not annotate (about 2,300 TOPs). This is two-phase sampling: the candidate sample is phase 1, round 2 is phase 2, and the probability of a TOP in the final sample is $\pi_i^{(1)} \pi_i^{(2)}$, where $\pi_i^{(2)}$ is its round-2 probability given the candidate sample (multiplication rule).

Särndal and Swensson (1987, Result 0, p. 281) show that the weighted estimator with weights $1 / (\pi_i^{(1)} \pi_i^{(2)})$ is design-unbiased for any phase-1 design and any phase-2 design that may be chosen after seeing the phase-1 sample, and give the variance estimator (their eq. 3.3).

Beaumont, Beliveau and Haziza (2015, p. 525) state the same for this product weight.

The 360 round-1 TOPs enter phase 2 with $\pi_i^{(2)} = 1$ under both options. Their selection (most toxic candidates) depended only on the candidate sample and on classifier scores known for every TOP, which Result 0 allows.

Both options share three ingredients: a toxicity tier (the top quarter of the candidates' scores gets weight 3, the rest 1), the 32 state $\times$ period combinations with a common target of $(360 + \text{planned } n) / 32$ TOPs each, and a deficit per combination, $\max(\text{target} - \text{its round-1 TOPs}, 1)$.

Both hand the TOPs out down one list that is fixed before the round, so that the round can stop at any point. They differ in how the list is built and in which probabilities result.

### Option A: one chain by priority sampling

- Every candidate TOP gets a priority $p_i$: tier weight (3 or 1), times 2 if its cell has no round-1 TOP, then rescaled within its state $\times$ period combination so that the combination's priorities sum to its deficit.
- Each TOP draws a uniform random number $u_i$ and gets the key $u_i / p_i$. The list is sorted by key, smallest first. The app hands TOPs down this list.
- When the round stops after $n$ new TOPs, let $\kappa$ be the key of the first TOP not taken. Then $\pi_i^{(2)} = \min(1, p_i \kappa)$ for every TOP on the list (Duffield, Lund and Thorup 2007, Lemma 2.1). A TOP with a large priority has a large $\pi_i^{(2)}$, up to 1.
- Variance of the phase-2 part: a sum of one term per selected TOP (their section 2.3), the covariance between two TOPs is zero (section 2.4). So the standard error needs only $p_i$ and $\kappa$.
- Any prefix of the list is a priority sample of that size, so any stopping point is valid under the same condition as below.
- Character: one list for everything, no groups. The priorities level the states and periods and pull empty cells in, which gives the most cells covered (section 6). The price is more variable weights, because $\pi_i^{(2)}$ varies from TOP to TOP, and a method outside stratified sampling.

### Option B: stratified SRS with a filling allocation

- Groups: toxicity tier $\times$ state $\times$ period, 64 groups.
- Allocation, fixed before the round: at least 2 per group, the rest filling the state $\times$ period combinations toward the common target. A combination's share is proportional to its deficit, split 3 : 1 between the toxic tier and the rest by size. This is disproportionate allocation. A variant with the share proportional to the combination's size instead of its deficit ("by size") is in the simulation for comparison.
- Hand-out: inside each group the TOPs are put in random order. Across groups the order follows the allocation (first 2 per group, then by the deficit), so the thin states come first. The app hands this one list out in blocks of `tops_per_student` TOPs per pair, the next pair gets the next block. Pairs work in parallel over days, so a block a pair does not finish stays unfinished. The handed-out TOPs are a prefix of the list, the completed ones a subset of it, which adds a nonresponse step to the weights.
- Wherever the round stops, the completed TOPs of group $g$ are the first $n_g$ of a random order, so an SRS of size $n_g$ from the $N_g$ candidates in that group, and $\pi_i^{(2)} = n_g / N_g$ is read off the realized counts after the round. Taking the first $n$ units of a random order as an SRS is the standard permanent-random-number technique for SRS (Ohlsson 1998, p. 150 and Remark 2.1, p. 153).
- Character: within a group all TOPs have the same $\pi_i^{(2)}$, so the weights vary less and the standard error is smaller. The 2-per-group minimum keeps every group estimable. Everything is stratified sampling.

The one condition for both options: the stopping point depends on how many annotators came, not on the texts.

## 5. Estimation

- Weight of an annotated TOP: $1 / (\pi_i^{(1)} \pi_i^{(2)})$. The 360 round-1 TOPs have $1 / \pi_i^{(1)}$.
- Mean uncivil share: weighted sum of the TOP values divided by $N$, or by the sum of weights.
- Standard error, eq. 3.3 of Särndal and Swensson 1987, in two parts. The phase-1 part is the stratified-SRS variance of the candidate draw (the usual per-cell formula, with the round-2 weights inside), the same under both options.
- The phase-2 part differs: under Option A it is the sum of the per-TOP terms of Duffield, Lund and Thorup (2007, section 2.3), under Option B it is the stratified-SRS variance of round 2 within the 64 groups (Särndal and Swensson 1987, eq. 4.4, p. 283, the stratified variance formula with the stage-1 weights attached to each value).
- Under Option B, groups with fewer than 2 new TOPs contribute no phase-2 term, which the "at least 2 per group" rule avoids once about 130 TOPs are done.
- The variance estimate is unbiased, its square root (the SE) slightly too small on average, as for any estimated SE.

## 6. Check by simulation

2,000 repetitions of the whole procedure on the real population (classifier scores as stand-in for the annotation): candidate draw, coins, a round-1 stand-in of 360 TOPs, then round 2 under each option on the same samples.

Estimand: mean toxic share of the population, true value 2.21 %.

SE = standard deviation of the 2,000 estimates, in percentage points. CV = that SE divided by the true mean, in %. The SE in points depends on the level of the stand-in (2.21 %), which the human annotation will not reproduce, the CV carries over to another level approximately. $E[\hat V] / V$ compares the average of the SE formula's result (squared) with the variance observed over the 2,000 repetitions, 1 means unbiased.

| 350 new TOPs | Option B, filling | Option B, by size | Option A, chain |
| --- | --- | --- | --- |
| bias of the estimated mean, % | 0.0 | 0.0 | -0.2 |
| SE of the estimate, percentage points | 0.13 | 0.12 | 0.18 |
| CV of the estimate, % | 5.8 | 5.3 | 8.3 |
| $E[\hat V] / V$ | 0.97 | 1.04 | 1.05 |
| 95 % interval coverage | 0.94 | 0.95 | 0.94 |
| Kish design effect of the weights | 3.3 | 3.1 | 4.4 |
| smallest state $\times$ period count, rounds 1 + 2 | 19.0 | 11.6 | 16.5 |
| cells with an annotated TOP (of 671) | 470 | 463 | 492 |
| median CV of the 32 state $\times$ period means, % | 28 | 28 | 38 |

At 300 new TOPs Option B (filling) has CV 6.0 %, ratio 1.05, smallest group 17.0.

Cell view given the real round-1 TOPs (287 of 671 cells filled): after 350 new TOPs Option B leaves about 226 cells likely empty, Option A 172 (`figures/sampling/round2_cells_<design>_n350.pdf` with design Bfill, B or A, round 1 alone in `round1_tops_per_cell.pdf`).

Per state and period, given the real round 1, the totals after 350 range from 18 to 26 TOPs under Option B (filling), 11 to 33 under Option B (by size), 22 to 23 under Option A (`figures/sampling/round2_states_<design>_n350.pdf`).

Figure with all four sizes: `incivility_annotation/figures/round2_designs_simulation.png`, replicates in `DATA_ROOT/labelling/annotation_sample/simulation/` (script `incivility_annotation/data/simulate_round2_designs.py`, seed 20261226).

No TOP had $\pi_i^{(2)} = 0$ in any repetition. The exact phase-1 variance (closed form) and its simulated value differ by 2.6 %, which is the noise scale of the check. The phase-1 part is about one fifth of the total variance.

## 7. Where each piece comes from

| Step | Source | Where |
| --- | --- | --- |
| Coins at the cell rate for released TOPs | Ohlsson, E. (1998). Sequential Poisson Sampling. Journal of Official Statistics 14(2), 149 to 162. [Semantic Scholar record](https://www.semanticscholar.org/paper/Sequential-Poisson-Sampling-Ohlsson/df517a94fd9026c6d08c9f90f3d855070d8bda6f) | p. 150 (Poisson sampling, eq. 1.3, PRN for SRS since 1975), Remark 2.1 p. 153 |
| Same idea named for late entrants | Nirel, R., Reiter, L., Makovky, Y. and Kelner, I. (2005). Coordinating the PRN: combining sequential and Bernoulli-type sampling schemes in business surveys. FCSM Research Conference. [PDF](https://nces.ed.gov/FCSM/pdf/2005FCSM_Nirel_Reiter_etal_IIIB.pdf) (proceedings, not peer reviewed) | section 2 |
| Two-phase estimator and variance, phase 2 may depend on phase 1 | Särndal, C.-E. and Swensson, B. (1987). A general view of estimation for two phases of selection with applications to two-phase sampling and nonresponse. International Statistical Review 55(3), 279 to 294. [doi:10.2307/1403406](https://doi.org/10.2307/1403406) | Result 0 and eq. 3.1 to 3.3, p. 281. Stratified SRS in phase two, eq. 4.1 to 4.4, pp. 281 to 283 |
| Product weight $1 / (\pi_i^{(1)} \pi_i^{(2)})$ is design-unbiased | Beaumont, J.-F., Beliveau, A. and Haziza, D. (2015). Clarifying some aspects of variance estimation in two-phase sampling. Journal of Survey Statistics and Methodology 3(4), 524 to 542. [doi:10.1093/jssam/smv022](https://doi.org/10.1093/jssam/smv022) | p. 525 |
| Phase-2 probabilities may depend on the realized phase-1 sample (non-invariant design), so the product weight is the one to use | Beaumont, J.-F. and Haziza, D. (2016). A note on the concept of invariance in two-phase sampling designs. Survey Methodology 42(2), 319 to 323. [Statistics Canada PDF](https://www150.statcan.gc.ca/n1/pub/12-001-x/2016002/article/14662-eng.pdf) | p. 319 |
| Variance of the double expanded estimator when the phase-2 strata are formed from the phase-1 sample | Park, M. (2023). Variance estimation of a double expanded estimator for two-phase sampling. Communications for Statistical Applications and Methods 30(4), 403 to 410. [doi:10.29220/CSAM.2023.30.4.403](https://doi.org/10.29220/CSAM.2023.30.4.403) | eq. 3.5 ($\hat V = \hat V_1 + \hat V_2$), section 3.1 (first-phase sample stratified, SRS within strata) |
| Option A: priority sampling, $\pi_i^{(2)}$, per-unit variance, zero covariance, any prefix is a sample | Duffield, N., Lund, C. and Thorup, M. (2007). Priority sampling for estimation of arbitrary subset sums. Journal of the ACM 54(6), article 32. [doi:10.1145/1314690.1314696](https://doi.org/10.1145/1314690.1314696) | Lemma 2.1 p. 32:10, sections 2.3 to 2.5, pp. 32:10 to 32:12 |

Nothing here is a new result. The composition is ours: coins at the old cell rate, round-1 TOPs as a take-all part of phase two, the filling allocation, and the random order within groups (Option B) or the priority list (Option A) so that the stopping point can stay open. The simulation checks the composition.

## 8. Relation to the earlier suggestion

The suggestion was to keep the 2,680 candidates and fill the strata from them, weighted by toxicity and length. Both options do this: the toxicity tier and the deficit factor are that weighting, Option A in one priority list, Option B as an allocation.

Two things are added: the repair of the population boundary (section 3), which enlarges the candidate list before the filling starts, and the probability bookkeeping that makes weights and standard errors available after an open stopping point.

Length is not yet in either option, only the cut at 30 paragraphs. A variant of Option A with a length factor in the priority can be simulated the same way.

## 9. Questions

1. Is the take-all treatment of the 360 round-1 TOPs in phase two correct, that is, does their selection by classifier score within the candidate sample satisfy Result 0?
2. Is the argument correct that a stopping point which depends only on the number of annotators leaves $\pi_i^{(2)} = n_g / N_g$ (Option B) and $\pi_i^{(2)} = \min(1, p_i \kappa)$ (Option A) valid, given that the hand-out list is fixed before the round?
3. Is the two-part standard error (phase-1 stratified part plus phase-2 part) applied correctly for each option?
4. Allocation: target per state $\times$ period (as above), or per state only, letting pre and post differ?
5. Option A or Option B? A covers about 25 more cells and levels the state totals best, B has the smaller standard error (SE 0.13 vs 0.18 points, CV 5.8 vs 8.3 %) and the smaller spread of the group means. Which would you choose, and what weighs most for you?
