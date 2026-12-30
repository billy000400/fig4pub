# Audit of the octet sensitivity optimization procedure

Audit date: 2026-12-29 (PST). Audited document: `OCTET_ARCHITECTURE_SENSITIVITY.md` as of commit `01cc523`.
Companion files: `octet_all_working_points.csv` (every point found, unfiltered) and `octet_optimization_comparison.csv` (every ranking quoted here).

No model was retrained, no inference or Combine job was launched, and no official working point, publication figure or manuscript file was changed.

**Labels.** **[V]** verified directly in a script, log, card set, Combine output or time-stamped session record. **[I]** interpretation. **[R]** recommendation. Times are UTC. WP = working point, written dR / DP / P(S).

---

## Executive summary

**1. How were the current working points actually selected?**
By hand, from Combine results, not by an optimization script.
The pairwise assignment-only point was picked in November because it had the best geometric mean of CMS/SPA-Net limits.
The other three were fixed on 2026-12-29, when a three-step rule (CMS wins, then downward steps, then geometric mean) was written down **after** all the limits had been printed. The statement in the current report that "the rule was fixed before the sets were ranked" is not supported by the record.

**2. Was any reporting or selection bias introduced?**
Yes, in the classification branch. No, in the assignment-only branch, where the rule and the plain geometric mean pick the same points.
In the classification branch the rule rejected five completed points with a better geometric mean (three original, two pairwise). The best of them, P(S) > 0.998 in both architectures, is not mentioned in the public report. We found no sign that the rule was chosen to favour an architecture, and it does not have that effect uniformly: at P(S) > 0.998 the pairwise lead is smaller, not larger.

**3. Is the current architecture comparison fair?**
Partly. Both arms share the same events, binning, nuisances and CMS baseline. The candidate lists were not the same: 20 original points against 40 pairwise points, and not "the same candidate list" as reported. This did not affect the geometric-mean optima, which are identical on the full and the shared grids.
The larger problem is statistical. The classification lead of 1.082 depends on the 500 GeV point, where **3 simulated signal events** survive in the pairwise arm. Without that mass the ratio is 0.984.

**4. Would geometric-mean optimization change our physics conclusions?**

| | assignment only | with classification |
| --- | --- | --- |
| Working points | unchanged | both arms move to 2.0 / 0.7 / 0.998 |
| Original/pairwise limit ratio | 1.301, unchanged | 1.082 becomes 1.020 |
| Conclusion | pairwise attention is better; robust | the architectures are not distinguishable; the present lead is not established |

We do **not** recommend adopting 0.998: it keeps 1, 2 and 10 simulated signal events at 500, 600 and 700 GeV in the pairwise arm.

**5. What additional computation is necessary before publication?**
More simulated signal at 500-700 GeV that neither network was trained on, then a selection rule fixed in advance, with selection and evaluation on separate events. No retraining is needed. The assignment-only conclusion can stand now with its uncertainty stated; the classification comparison should not be presented as an architecture gain until this is done.

---

## P0. What actually happened

### Summary by strategy

| | Original, assignment | Pairwise, assignment | Original, classification | Pairwise, classification |
| --- | --- | --- | --- | --- |
| Proxy scan grid | 140 points | 140 points | 336 tagged points | 336 tagged points |
| Completed in Combine (11 masses) | 9 | 14 | 11 | 26 |
| Card build failed | 1.2/0.7 | 1.2/0.7, 1.4/0.8, 1.6/0.9 | none found | none found |
| Current point | 1.4 / 0.7 | 1.6 / 0.7 | 1.8 / 0.7 / 0.995 | 2.0 / 0.7 / 0.995 |
| Date fixed | 2026-12-29 | 2026-11-24 | 2026-12-29 | 2026-12-29 (was 0.99 from 12-07) |
| How | by hand, after limits | by hand, after limits | by hand, after limits | by hand, after limits |
| Best geometric mean among completed? | yes | yes | no, 4th of 11 | no, 3rd of 26 |

All **[V]**. The scan grids are dR = 1.0-3.0 in steps of 0.2, plus 3.4, 3.8 and no cut, by DP from 0 to 0.9 (assignment), and a coarser dR/DP grid by P(S) > 0.5, 0.8, 0.9, 0.95, 0.99, 0.995 (classification). P(S) > 0.98, P(S) > 0.998 and the assignment-only dR < 2.5 were never in these scans; they were added directly in Combine.

### The four kinds of criterion

| Role | What was used | Status |
| --- | --- | --- |
| Generate candidates | Cut-and-count scan. Assignment: S/sqrt(B + sigma_B^2), geometric mean relative to CMS (`rank_wp.py`). Classification: Asimov Z with sigma_B, panels in quadrature (`rank3d.py`) | **[V]** scripted |
| Decide what reaches Combine | Hand-picked shortlist from the scan, with n_eff >= 10 as a gate; later, neighbours of the current best and points copied from the other arm | **[V]** manual |
| Select the final point | Combine geometric mean, plus judgement about simulated statistics (pairwise, Nov-Dec); the three-step rule (12-29) | **[V]** manual; no selection script existed |
| Diagnostics and reporting only | CMS win count (until 12-29), exclusion reach, frozen-MC-statistics limits, parametric-fit limits | **[V]** |

### Pairwise, assignment only
- 10-31: the study starts with S/sqrt(B) only. The 11-mass win count appears as a description of results, not as a selection step. **[V]** (`spanet_cut_study/FINDINGS.md`)
- 11-23: the proxy is replaced by one including the background MC error, because plain S/sqrt(B) had picked a point (3.4/0.6) that failed in Combine. **[V]**
- 11-24: four points go to Combine. 1.6/0.7 is chosen: best geometric mean with and without MC-statistics nuisances among them, and 11/11 wins. All criteria agreed, so none was decisive. **[V]**
- 12-05: following a request to sweep directly in Combine rather than with a proxy, the grid grows to 14 points. 1.6/0.7 stays best. **[V]**

### Pairwise, with classification
- 12-05: 1.6/0.7/0.99 is the first choice.
- 12-07: a wider dR by P(S) grid moves it to **2.0/0.7/0.99**. At that time P(S) > 0.995 already had the better geometric mean and was **explicitly rejected**: lowest panel statistics too thin, and the gain did not survive freezing the MC-statistics nuisances.
- 12-08: a floor of n_eff >= 30 in every alpha panel is written down after nine points had been measured; the chosen point has 31. The notes say the point is "chosen by validity, not by minimisation". **[V]** (`kube/notes/STUDY_SUMMARIES.md`)
- 12-29: the new rule moves it to **0.995**, the point rejected on 12-07, without re-applying the n_eff floor (its panels have 66, 98 and 13). **[V]**

### Original attention, both strategies
- 12-29 09:05-09:33: 6 + 6 candidates are picked by hand from the scans. The assignment list includes 1.2/0.7, the top proxy point, whose card build then fails.
- 10:10: the first results are tabulated by geometric mean. In the classification branch the leader is 1.8/0.3/0.995 (2.694).
- 10:13: ten more card sets are requested at the leading pairwise points. The final counts are 9 and 11.
- 10:50:26 and 10:51:04: tables of all original and pairwise points are printed, sorted by geometric mean, with win counts and downward steps alongside.
- 10:51:53: the session is marked "Fixing a selection rule that applies to both architectures, then producing the comparison figures".
- 10:52:40: figures are produced at the four current points. 10:55:04: the rule first appears in text. **[V]**

A script that orders points by the full rule first appears on 2026-12-30 at 06:05, as a check after the fact. **[V]**

### Points excluded before Combine
- **Four plain points failed in the card builder**: pairwise 1.2/0.7, 1.4/0.8, 1.6/0.9 and original 1.2/0.7. The error is identical: `alpha_0p35_0p50: no QCD event for spanet; the channel cannot be built`. A fifth, a mass-asymmetry variant, failed the same way. This is a limit of the software and the simulated sample, not evidence of poor sensitivity. **[V]**
- **Original 1.2/0.7 was the top proxy point of its arm** (2.195). Its limit is unknown, so the original assignment optimum is the best *measurable* point. **[I]**
- Scan points with n_eff < 10 were dropped from the ranking but kept in the scan files. **[V]**
- **The gate was applied unevenly.** Of the 26 completed pairwise classification points, 21 were in the scan, and 12 of those, including the current one, have a scan n_eff below 10 in at least one mass window. They reached Combine because that grid was swept directly. The first original candidates were taken from points passing the gate. **[V]**

### Completed results missing from the public report
The public report shows four selected points and the same-WP controls. Not shown there:
- P(S) > 0.998 for both arms, the best geometric mean in each;
- pairwise 2.0/0.8/0.995, and original 1.8/0.3/0.995 and 1.8/0.5/0.995, all with better geometric means than the selected points;
- all the points that do worse than the CMS baseline (pairwise 2.5/0.7 at 0.970 and 3.0/0.7 at 0.648).

They are recorded in internal notes. **[V]** All are now in `octet_all_working_points.csv`.

---

## P1. Where the ranking criteria came from

| | 1. CMS win count | 2. Fewest downward steps | 3. Geometric mean of CMS/SPA-Net |
| --- | --- | --- | --- |
| First appears | 10-31, as a description | 12-29 10:49:53, in an agent's script comment | 11-23/24 for limits (10-31 for S/sqrt(B)) |
| First used to rank | 12-29 ~10:52 | 12-29 ~10:52 | 11-24 |
| Requested by the user? | No request found. The 12-29 brief says not to select points based on which *architecture* wins | No. No mention in the brief or any request found | Yes: the 12-29 brief asks for the historical objective, or else the geometric mean of limit ratios |
| Introduced by an agent? | As a criterion, yes | Yes | Proposed by an agent, later adopted in the brief |
| In a selection script before the choice? | Printed, not sorted on | Printed, not sorted on | Yes, tables were sorted on it |
| Changed the outcome? | Yes: rejects 0.998 (pairwise), 1.8/0.3/0.995 and 1.8/0.5/0.995 (original) | Yes: rejects 0.998 (original) and 2.0/0.8/0.995 (pairwise) | Decides what is left |
| Retrospective? | As a criterion, yes | Yes | No |

All **[V]**. "No request found" means none in the session records available; requests made elsewhere cannot be excluded.

Two internal statements are also incorrect. "Monotonicity did no work in the pairwise classification branch" overlooks 2.0/0.8/0.995 (geometric mean 2.794, 11/11 wins, 2 downward steps), which only criterion 2 removes. "The rule was fixed beforehand" was the reason given on 2026-12-30 when the choice of 0.995 was confirmed, so **that confirmation rested on an incorrect premise**. **[V]**

### Is the monotonicity criterion justified? No.
There is no physical requirement that the median limit on r increases with mass. r is the cross-section limit divided by the predicted cross section, so it falls whenever the limit improves faster than the prediction drops, for example where the signal clears the lower mass edge of a panel (354, 526 and 606 GeV). **[I]**

The 60 ranked points have 64 downward steps in 36 points. None is a failed fit:

| Check | Result |
| --- | --- |
| Fit status | 660/660 SPA-Net fits have five ordered quantiles, none at a range boundary **[V]** |
| Independent reproduction | all 660 medians reproduced from the card templates to within 0.3% **[V]** |
| Steps larger than 2 bootstrap standard deviations | 0 of 64 **[V]** |
| Steps larger than 1 standard deviation | 6 of 64 **[V]** |
| Still present with all MC-statistics nuisances frozen | 20 of 64 **[V]** |
| Gone both when frozen and when only the signal MC error is removed | 23 of 64 **[V]** |

So each individual step is consistent with statistical fluctuation of the simulation. The 20 steps that survive freezing are not caused by the MC-statistics nuisances; fluctuations of the templates or real sensitivity changes remain possible, and the present samples cannot separate them. **[I]** The CMS baseline curve has no downward step.

Counting downward steps therefore mostly counts noise. It penalises noisy curves, but not in a calibrated way. Fit validity should be checked directly.

### A mechanism the report does not mention
With `autoMCStats 10 0 1`, bins with background n_eff <= 10 receive separate nuisances for signal and background, so **the signal MC error enters the limit**. This was confirmed in the Combine source and by the reproduction, which is wrong by up to a factor of ten at 500 GeV if the signal term is left out. **[V]** Removing it changes the current pairwise classification limit at 500 GeV from r = 0.209 to 0.113.

---

## P2. All available results

`octet_all_working_points.csv` has 1085 rows, one per card set and fit model:

| Status | Rows |
| --- | --- |
| Completed, nominal template fit | 80 |
| Completed, MC-statistics nuisances frozen | 58 |
| Completed, parametric fits | 39 |
| CMS baseline rows (included in the three lines above) | 4 |
| Partial: only one mass point exists | 6 |
| Not built: empty QCD panel | 5 |
| Missing: cards exist, no Combine output, or proxy scan only | 897 |

- **Ranked pool: 60 points** (20 original, 40 pairwise) with the same definition, full QCD sample and all eleven masses. Variants (merged panels, common low edge, asymmetry cuts, smaller samples, single-mass training) are listed but not ranked.
- **Failed fits: one point, in one alternative fit.** Pairwise 1.6/0.7/0.995 with the parametric background gives r = 15532 and 1505 at 500 and 600 GeV. Its nominal template fit is fine.
- **Poor sensitivity is not failure.** One early set without post-pairing cuts has r > 100 at most masses, with normal fits.
- **The report's "45" pairwise points could not be reproduced.** We find 40. Adding the five mass-asymmetry variants gives 45, which is probably the origin. **[I]**

### Grid overlap (completed points)

| | Shared | Original only | Pairwise only | Union |
| --- | --- | --- | --- | --- |
| Assignment | 9 | 0 | 5 | 14 |
| Classification | 8 | 3 | 18 | 29 |

Shared assignment points: 1.4/{0.6, 0.7}, 1.6/{0.5, 0.6, 0.7, 0.8}, 1.8/{0.7, 0.8}, 2.0/0.7.
Shared classification points: 1.6/0.7/0.99; 1.8/0.7/{0.99, 0.995}; 2.0/0.7/{0.99, 0.995, 0.998}; 2.0/0.8/{0.99, 0.995}.

---

## P3. Re-optimization with the geometric mean of the cross-section limits

J is the geometric mean over the eleven masses of the median expected limit on sigma x B, in pb; smaller is better. The CMS limits are identical in every set, so **ranking by J is exactly the same as ranking by criterion 3 alone**. **[V]** Wins and reach are shown for reporting only.

### Top five, all valid points

| Strategy | Arm | Point | J [pb] | Above best | Reach [GeV] | Wins |
| --- | --- | --- | --- | --- | --- | --- |
| Assignment | Original | **1.4/0.7 (current)** | 0.09589 | - | 958 | 9 |
| | | 1.6/0.7 | 0.09932 | 3.6% | 773 (a) | 8 |
| | | 1.4/0.6 | 0.10026 | 4.6% | 931 | 9 |
| | | 1.6/0.6 | 0.10082 | 5.1% | 787 (a) | 9 |
| | | 1.6/0.5 | 0.10641 | 11.0% | 777 (a) | 9 |
| Assignment | Pairwise | **1.6/0.7 (current)** | 0.07372 | - | 960 | 11 |
| | | 1.6/0.8 | 0.07501 | 1.7% | 992 | 10 |
| | | 1.6/0.6 | 0.07699 | 4.4% | 935 | 11 |
| | | 1.6/0.5 | 0.08062 | 9.4% | 918 | 11 |
| | | 1.8/0.8 | 0.08183 | 11.0% | 940 | 10 |
| Classification | Original | 2.0/0.7/0.998 | 0.04761 | - | 1235 | 10 |
| | | 1.8/0.3/0.995 | 0.05112 | 7.4% | 1218 | 9 |
| | | 1.8/0.5/0.995 | 0.05214 | 9.5% | 1217 | 9 |
| | | **1.8/0.7/0.995 (current)** | 0.05379 | 13.0% | 1203 | 10 |
| | | 2.0/0.7/0.995 | 0.05768 | 21.1% | 1076 | 10 |
| Classification | Pairwise | 2.0/0.7/0.998 | 0.04666 | - | 1196 (b) | 9 |
| | | 2.0/0.8/0.995 | 0.04930 | 5.7% | 1152 | 11 |
| | | **2.0/0.7/0.995 (current)** | 0.04969 | 6.5% | 1143 | 11 |
| | | 1.8/0.7/0.99 | 0.05031 | 7.8% | 1131 | 11 |
| | | 2.0/0.7/0.99 | 0.05313 | 13.9% | 1058 | 11 |

Reach is the highest mass at which the median r crosses 1.
(a) The excluded range is not contiguous: r > 1 again at some lower masses.
(b) Exclusion is lost between 575 and 619 GeV.

### Shared grid only
The optimum and the current point are the same as above in all four cases. In the original classification arm the ranking becomes 0.998; 1.8/0.7/0.995 (+13.0%, current); 2.0/0.7/0.995 (+21.1%); 1.8/0.7/0.99 (+30.1%); 1.6/0.7/0.99 (+33.0%). The full lists are in `octet_optimization_comparison.csv`.

### Common working point, minimizing sqrt(J_original x J_pairwise)

| Strategy | Common point | Original/pairwise there | Frozen MC statistics |
| --- | --- | --- | --- |
| Assignment | **1.6 / 0.7** | 1.347 | 1.304 |
| Classification | **2.0 / 0.7 / 0.998** | 1.020 | 0.922 |

A ratio above 1 means the pairwise arm has the stronger limit. In the assignment branch pairwise is better at **all nine** shared points (1.14 to 1.55). In the classification branch the ratio ranges from 0.95 to 1.43, and with MC-statistics nuisances frozen from 0.88 to 1.17.

The report's caveat that freezing does not change the architecture ordering holds at the selected points (1.408 and 1.012), but not in general: it reverses at 2.0/0.7/0.995 (0.960) and 2.0/0.7/0.998 (0.922).

---

## P4. How reliable is the optimization?

### Same events for selection and evaluation
Yes. **[V]** Every point is chosen and quoted on the same QCD and signal events. A split by event parity was used once, on S/sqrt(B) in the early study, and never on limits.

### Simulated statistics

| Current point | Background n_eff per alpha panel | Bins with n_eff <= 10 | Signal events at 500 / 600 / 700 GeV |
| --- | --- | --- | --- |
| Original 1.4/0.7 | 1567 / 337 / 5.7 | 10 of 51 | 33 / 56 / 83 |
| Pairwise 1.6/0.7 | 306 / 894 / 2.3 | 19 of 65 | 50 / 105 / 169 |
| Original 1.8/0.7/0.995 | 454 / 128 / 19 | 21 of 51 | 29 / 74 / 123 |
| Pairwise 2.0/0.7/0.995 | 66 / 98 / 13 | 33 of 49 | **3 / 12 / 42** |
| *Pairwise 2.0/0.7/0.998* | 16 / 26 / 7 | 40 of 41 | **1 / 2 / 10** |

These are raw simulated events surviving all cuts, from about 50,000 test events per mass. The networks were trained on the other ~95% of the signal sample.

### Dependence on individual masses
- **Optimum with one mass dropped.** Assignment: dropping 500 GeV moves both arms (original to 1.6/0.7 by 1.0%, pairwise to 1.6/0.8 by 5.3%); no other mass matters. Classification: the original optimum never moves; the pairwise optimum moves only when 700 GeV is dropped, to 2.0/0.8/0.995 by 0.8%.
- **Architecture ratio with 500 GeV dropped.** Assignment: 1.301 becomes 1.151. Classification: 1.082 becomes **0.984**. No other single mass reverses it.
- **Where the advantage sits.** Assignment: 4.4 at 500 GeV and 1.7 at 600, and between 0.99 and 1.26 above. Classification: pairwise is better from 500 to 1100 GeV, but the **original is better at every mass from 1200 to 1500** (ratios 0.62 to 0.83) and has the longer reach (1203 against 1143 GeV).

### Bootstrap
100 replicas resampled the simulated events, using the same draws for all points and both arms. The fractions describe stability under resampling; they are not probabilities that a statement is true.

| Quantity | Assignment | Classification |
| --- | --- | --- |
| Current point ranked best, original | 77% | 1% (0.998: 93%) |
| Current point ranked best, pairwise | 47% (1.6/0.8: 51%) | 31% (0.998: 29%) |
| Original/pairwise at current points | 1.301, central 68%: 1.14-1.38 | 1.082, central 68%: 0.94-1.32 |
| Replicas with pairwise better | 100% | 77% |
| Same, without 500 GeV | 99% | 69% |

- In the pairwise classification arm the current point, 0.998 and 1.8/0.7/0.99 are not separated. In 41% of replicas 0.998 keeps no signal at all at 500 GeV.
- In the original classification arm, the preference for 0.998 over the current point is stable (99% of replicas). This is a real cost of the present rule for that arm.

### Cross-validation is feasible, and was run
The best point was chosen on one half of the events and evaluated on the other (21 splits, both directions):

| | Point chosen most often | Mean loss against the best point on the other half |
| --- | --- | --- |
| Original, assignment | 1.4/0.7 (39 of 42) | 1.2% |
| Pairwise, assignment | 1.6/0.7 and 1.6/0.8 (21 each) | 8% |
| Original, classification | 0.998 (38 of 42) | 2% |
| Pairwise, classification | 0.995 (14 of 42), no majority | ~21% (c) |

(c) From the 30 of 42 trials with a finite limit; the other 12 keep no signal event at some mass, so the true loss is larger.
Losses are differences in ln J. Halving the sample makes every point noisier, so this test is conservative.

Selection and evaluation on separate halves is therefore workable now for assignment only. For pairwise with classification the signal sample is too small.

### No defensible cut-off emerges from the data
The best pairwise classification point depends on the floor placed on the weakest panel's n_eff: 0.998 with no floor, 2.0/0.8/0.995 at 10, 2.0/0.7/0.99 at 20, 2.5/0.7/0.995 at 45. The thresholds used so far (10, 30, 100) have no derivation in the records. We therefore propose no new one. The usual meaning of n_eff is a relative error of 1/sqrt(n_eff): 32%, 18% and 10% for those three values.

### Limits of this audit
- The bootstrap, cross-validation and some frozen limits use a light re-implementation of the Combine fit. It agrees with Combine within 0.3% on 660 nominal and 0.2% on 506 frozen medians. Such values are marked "reproduction" in the CSV.
- Event-level inputs reproduce the card yields: exactly for the original arm, within 3 events per card set for pairwise.
- The bootstrap keeps every signal-free alpha panel, which Combine cards drop; this changes the 500 GeV limit by at most 12%.
- The bootstrap covers simulated statistics only, not detector modelling, training variation or systematic uncertainties.
- Requests made outside the recorded sessions are not visible to us.

---

## Recommendations

None of these has been acted on.

1. **[R] Correct the report text**: "fixed before the sets were ranked", "the same candidate list", "45" pairwise points, and "a falling r-limit ... is a thin-MC fit instability". State that the rule was written after the limits were known, and report the 0.998 results.
2. **[R] Drop the win count and monotonicity as selection criteria.** Keep wins and reach as reported outcomes. Check fit validity through fit status and simulated event counts.
3. **[R] Assignment only: keep the current points.** Quote 1.30 with its simulation uncertainty and note that much of it comes from 500 GeV (1.15 without it).
4. **[R] Classification: make no architecture claim yet.** Within present statistics the two arms are compatible, with pairwise ahead at low mass and original ahead from 1200 GeV.
5. **[R] Generate new signal at 500-700 GeV, not used in training.** At the current pairwise point, 3 of about 50,000 events survive at 500 GeV. About 100 survivors (10% precision) would take roughly 1.7 million test events; about 30 would take 0.5 million. Only inference on these events and card rebuilding are needed.
6. **[R] Fix the procedure before looking at the new limits**: one shared grid, minimize J, select on one half and evaluate on the other. Extend the P(S) axis beyond 0.998 only if the statistics support it, since 0.998 is at the edge of the measured range.
7. **[R] Make the card builder handle an empty QCD panel** so that tight points such as original 1.2/0.7 can be measured.

---

## Evidence index

| Topic | Source |
| --- | --- |
| Rule text and claims audited | `OCTET_ARCHITECTURE_SENSITIVITY.md` sections 1 and 6 |
| Early study and metric | `/maad-vol/spanet_cut_study/FINDINGS.md`, `README.md` |
| Proxy ranking scripts | `/maad-vol/spanet_cut_study/scripts/rank_wp.py`, `rank3d.py` |
| Scan tables | `/maad-vol/spanet_cut_study{,_vanilla}/results/scans/joint_dr_det_nopost_9M`, `joint_dr_det_cls_9M` |
| Failed builds | `/maad-vol/spanet_cut_study/logs/build9_{dr1p2_det0p7,dr1p4_det0p8,dr1p6_det0p9}.log`, `asym_c098_a010.log`; `/maad-vol/spanet_cut_study_vanilla/logs/build9v_dr1p2_det0p7.log` |
| Rejection of 0.995 and the n_eff floor (Dec 7-8) | `kube/notes/STUDY_SUMMARIES.md` |
| Original-attention campaign | `kube/notes/OCTET_VANILLA_SENSITIVITY_STATUS.md` |
| Tables printed before the rule | `rank_full.py`, `rank_full_uaf.py` on the Combine host, run 2026-12-29 10:50-10:51 |
| First script ordering by the rule | `verify_rule.py` on the Combine host, 2026-12-30 06:05 |
| Limits and templates | `maad_datacards/sets/<card set>/{results,results_nomcstat,parametric*}` and `tables/templates_bins.csv` |
| Order of events | time-stamped working-session records for 10-31 to 12-15 and 12-29/30 (private; paraphrased here) |
