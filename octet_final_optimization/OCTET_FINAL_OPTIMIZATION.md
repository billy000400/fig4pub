# Octet projected sensitivity: working-point optimization and MC statistical validation

> **Status: not a final choice.** The working points below are the optima of the scan under the stated statistical criteria. They are reference configurations, not final publication choices. The diagnostic study in [`../octet_optimization_diagnostics`](../octet_optimization_diagnostics/OCTET_OPTIMIZATION_DIAGNOSTICS.md) shows that the ranking with classification depends on the QCD requirement. It also replaces recommendation 4 below, the QCD N_eff ≥ 25 minimum in every α category, with a check of the simulated phase space.

Simulation study, 355 fb⁻¹ at 13.6 TeV. All limits are expected 95% CL upper limits on σ×B. Labels: **[V]** verified by calculation here, **[I]** interpretation, **[R]** recommendation. Working points are written ΔR max / DP min / P(S) min. "QCD N_eff" always means the smallest N_eff among the three α categories unless stated otherwise.

## 1. Executive summary

1. **[V]** The 20% signal requirement (signal N_eff ≥ 25 at every mass) can be met in all four strategies, but it is not sufficient. It does not protect against a depleted QCD template.
2. **[V]** In the assignment-only branch, the signal-only optimum of the pairwise model (1.6/0.7) has 50 signal events at 500 GeV, yet its 500 GeV limit depends on **one** event in the α 0.35–0.50 category, where the QCD yield is 0.6 events. Refitting with Combine without that category raises the 500 GeV limit by a factor 2.87 and J from 0.0737 to 0.0815 pb. The earlier architecture ratio of 1.30 becomes 1.18.
3. **[V]** In the classification branch, J keeps falling as P(S) is tightened until the QCD simulation runs out. The order of the two architectures depends on how much QCD statistics is required: original/pairwise = 1.20 with the signal-only requirement, 0.82, 0.64 and 0.51 when QCD N_eff ≥ 10, 25 and 45 is added.
4. **[R]** Use one criterion for all four strategies: signal N_eff ≥ 25 at every mass **and** QCD N_eff ≥ 25 in every α category. This is an alternative to the primary requirement, not the primary requirement itself. It was adopted after seeing the results.

| Strategy | Signal-only criterion | J [pb] | **Signal + QCD criterion** | **J [pb]** | vs CMS | Masses better than CMS |
|---|---|---|---|---|---|---|
| Original, assignment | 1.4/0.7 | 0.09589 | **1.4/0.5** | **0.10584** | 1.30 | 9/11 |
| Pairwise, assignment | 1.6/0.7 | 0.07372 | **1.8/0.8** | **0.08183** | 1.68 | 10/11 |
| Original, classification | 3.0/0.3/0.99995 | 0.02453 | **3.0/none/0.9999** | **0.02668** | 5.16 | 11/11 |
| Pairwise, classification | 3.5/0.5/0.9995 | 0.02050 | **3.5/0.3/0.998** | **0.04202** | 3.28 | 11/11 |

5. **[I]** Supported: pairwise attention improves the assignment-only sensitivity by roughly 1.2–1.4. **Not supported:** any ranking of the architectures with classification, and any interpretation of the classification limits at 500 GeV.

## 2. Objective and eligibility

J(w) is the geometric mean over the 11 masses (500–1500 GeV) of the nominal Combine median expected limit, including all nuisances. One point per strategy, common to all masses. Performance relative to CMS, smoothness, reach and architecture order were not used.

- Signal N_eff = (Σw)²/Σw² in the fitted range, summed over the three α categories, at every mass.
- The card builder must find a non-empty QCD template in each category, and all 11 fits must return ordered quantiles away from the r boundary.
- N_eff is compared with 1/δ² at a relative tolerance of 1e-9; equality passes. Nothing is rounded down.
- Ties (relative ΔJ < 1e-12): larger ΔR, then lower DP, then lower P(S). No tie occurred.

N_eff ≥ 25 is a proposed, analysis-specific precision requirement. It is not an official CMS requirement. The rules were written before any new configuration was evaluated, but **not blind**: 60 limits were already known. The P(S) axis was extended twice after screening, for both architectures, because the optimum sat on its edge.

## 3. Grid coverage

| Set | Configurations | Combine |
|---|---|---|
| Original scan | 60 | 60 |
| Union completion (both architectures) | 26 | 26 |
| Extension (both architectures) | 966 | 154 |
| Total | 1052 | 240 (nominal and frozen, 11 masses each) |

The extension covers ΔR 1.2 to none, DP none to 0.8 and P(S) 0.95 to 0.99998. 245 configurations have an empty QCD category and cannot be built. The other points not sent to Combine were screened with an approximate profile-likelihood fit that agrees with Combine on J within 0.09% on all 240 common points. For every requirement, the best point left out is at least 4% worse than the selected one. Every candidate and its exclusion reason is in `octet_final_working_points.csv`.

## 4. Reproduction of earlier results [V]

- 60 card sets rebuilt: bin edges and raw counts identical, Σw and Σw² within 1e-8. Combine rerun on four sets: all 88 medians identical.
- The earlier unconstrained optima are reproduced: 1.4/0.7, 1.6/0.7, 2.0/0.7/0.998 and 2.0/0.7/0.998, with J = 0.09589, 0.07372, 0.04761 and 0.04666.
- At 500 GeV the last two have 25 and **1** raw signal events. The original one passes the 20% requirement exactly at the boundary.
- Raw counts at 500 GeV for pairwise 2.5/0.7/0.995 and none/0.7/0.995 are 16 and 209, as expected.
- Restricted to the original scan plus the requirement, the pairwise classification optimum moves to none/0.7/0.995 (J = 0.06235). The union grid gives the same four points.

## 5. MC precision

All signal events of one mass have equal weights, so signal N_eff equals the raw count. QCD weights are σL/N per p̂T slice and are identical for both architectures; N ≈ 19.6 M per slice. Raw counts, Σw, Σw², N_eff, yields and uncertainties are in `octet_mc_statistics.csv` (inclusive and per category, every candidate and CMS) and `octet_mc_statistics_bins.csv` (per final bin, selected points and CMS).

### Scan of the signal requirement (extended grid; full table in `octet_precision_scan.csv`)

| Requirement (N_eff) | Orig. assignment | Pair. assignment | Orig. classification | Pair. classification |
|---|---|---|---|---|
| none | 1.4/0.7, 0.09589 | 1.6/0.7, 0.07372 | 2.5/none/0.99998, 0.02149 | 3.5/0.7/0.9995, 0.01656 |
| 30% (11.11) | same | same | 2.5/none/0.99995, 0.02373 | 3.5/0.5/0.9995, 0.02050 |
| 25% (16) | same | same | 3.0/0.3/0.99995, 0.02453 | same |
| **20% (25)** | **same, min 33** | **same, min 50** | **same, min 65** | **same, min 27** |
| 15% (44.44) | 1.4/0.6, 0.10026 | same | same | 3.5/0.6/0.999, 0.03078 |
| 10% (100) | 1.8/0.5, 0.12175 | 1.6/0.3, 0.09087 | 3.0/none/0.9999, 0.02668 | 3.5/none/0.999, 0.03118 |

The minimum is always at 500 GeV. At 20% there are 22, 26, 98 and 47 eligible points. Some point satisfies every requirement in every strategy on the extended grid. In the original scan, no original-architecture assignment point reaches 10%.

### Background requirement (20% signal requirement kept)

| Min. QCD N_eff per category | Orig. assignment | Pair. assignment | Orig./pair. | Orig. classification | Pair. classification | Orig./pair. |
|---|---|---|---|---|---|---|
| not required | 1.4/0.7 | 1.6/0.7 | 1.301 | 3.0/0.3/0.99995 | 3.5/0.5/0.9995 | 1.197 |
| 10 | 1.6/0.6 | 1.8/0.8 | 1.232 | 3.0/0.3/0.99995 | 3.0/none/0.999 | 0.823 |
| 25 | 1.4/0.5 | 1.8/0.8 | 1.293 | 3.0/none/0.9999 | 3.5/0.3/0.998 | 0.635 |
| 45 | 1.8/0.7 | 1.8/0.8 | 1.367 | 3.0/none/0.9998 | 2.5/0.3/0.995 | 0.508 |

### Background diagnostics

| Point | QCD N_eff by α category | QCD yield by α category | Final bins with N_eff < 10 |
|---|---|---|---|
| CMS baseline | 28163 / 7860 / 495 | 2.45e5 / 2.23e5 / 2.01e4 | 3/32, 4/35, 7/33 |
| Orig. 1.4/0.7 | 1567 / 337 / **5.7** | 16626 / 1173 / 0.004 | 1/24, 4/22, 5/5 |
| Pair. 1.6/0.7 | 306 / 894 / **2.3** | 7835 / 7387 / 0.6 | 3/27, 2/24, **14/14** |
| Orig. 1.4/0.5 | 4979 / 739 / 28.8 | 47853 / 2288 / 0.2 | 2/26, 7/25, 8/8 |
| Pair. 1.8/0.8 | 280 / 801 / 59.5 | 2986 / 13146 / 319 | 2/26, 3/24, 15/22 |
| Orig. 3.0/0.3/0.99995 | 19.8 / 30.9 / 71.0 | 188 / 192 / 2222 | 11/13, 12/15, 5/18 |
| Pair. 3.5/0.5/0.9995 | **5.4 / 7.4** / 66.9 | 1.9 / 10.3 / 503 | 4/4, 10/10, 8/14 |
| Orig. 3.0/none/0.9999 | 39.5 / 60.4 / 203 | 282 / 429 / 4303 | 7/13, 11/16, 5/19 |
| Pair. 3.5/0.3/0.998 | 25.9 / 97.2 / 833 | 74 / 583 / 12816 | 14/14, 8/16, 6/18 |

- **Empty categories.** An empty QCD category stops the card builder; such points are excluded, not patched. This excludes every pairwise point with P(S) ≥ 0.9998.
- **Binning.** Bins are merged only until the QCD content is non-zero, so a bin may contain a single simulated event. `autoMCStats` accounts for the statistical error of such a bin, but not for a yield that is wrong because no event from a high-weight slice survived. **[I]** The binning is acceptable where N_eff is large and not reliable for the classification categories above. It was not changed.
- **Single-event test** (`octet_single_event_influence.csv`, approximate fit). Removing one signal event changes the 500 GeV limit by +186% at pairwise 1.6/0.7 and +16% at original 1.4/0.7. At the recommended assignment points the largest change at any mass is 13% (original) and about 8% (pairwise). At the recommended **classification** points it is still +54% (original) and +74% (pairwise) at 500 GeV.

**Is the primary requirement adequate? [I]** No. It counts signal over all categories and says nothing about QCD. The proposed alternative adds one of the background levels fixed in advance as a supplementary test. The value 25 gives the same 20% precision as for the signal and matches the size of the 20% QCD normalisation nuisance. It leaves the assignment ratio unchanged (1.29 against 1.30) and moves the classification comparison against the pairwise model.

## 6. Optimised working points and final comparisons

"Reach" is where the median limit crosses the generated σ×B. LOO is the range of the ratio when one mass is left out with the points fixed. Per-mass values are in `octet_final_limits.csv`. Reporting only, not used in the selection.

| Point | J | vs CMS | Better than CMS | Reach [GeV] |
|---|---|---|---|---|
| CMS baseline | 0.13773 | – | – | about 750 |
| Orig. 1.4/0.5 | 0.10584 | 1.301 | 9 (not 500, 600) | 904 |
| Pair. 1.8/0.8 | 0.08183 | 1.683 | 10 (not 500) | 940 |
| Orig. 3.0/none/0.9999 | 0.02668 | 5.163 | 11 | 1383 |
| Pair. 3.5/0.3/0.998 | 0.04202 | 3.278 | 11 | 1168 |
| Orig. 1.4/0.7 (signal-only) | 0.09589 | 1.436 | 9 (not 500, 600) | 958 |
| Pair. 1.6/0.7 (signal-only) | 0.07372 | 1.868 | 11 | 960 |
| Orig. 3.0/0.3/0.99995 (signal-only) | 0.02453 | 5.614 | 11 | 1382 |
| Pair. 3.5/0.5/0.9995 (signal-only) | 0.02050 | 6.718 | 11 | 1459 |

| Comparison (limit ratio, above 1 favours the second) | Signal + QCD criterion | LOO | Signal-only criterion | LOO |
|---|---|---|---|---|
| Original / pairwise, assignment, own points | 1.293 | 1.25–1.35 | 1.301 | **1.15**–1.34 |
| Original / pairwise, assignment, common point | 1.333 (1.8/0.6) | 1.23–1.40 | 1.347 (1.6/0.7) | 1.14–1.43 |
| Original / pairwise, classification, own points | 0.635 | 0.61–0.66 | 1.197 | 1.16–1.33 |
| Original / pairwise, classification, common point | 1.286 (3.0/0.6/0.998) | 1.23–1.37 | 2.058 (3.5/0.5/0.9995) | 1.98–2.18 |
| Assignment / classification, original | 3.97 | 3.65–4.18 | 3.91 | 3.58–4.11 |
| Assignment / classification, pairwise | 1.95 | 1.89–2.03 | 3.60 | 3.41–4.14 |

The common-point classification result does not contradict the separately optimised one: the same numerical P(S) cut is much tighter for the pairwise network. At equal cut value it removes far more QCD, so a common P(S) is not a like-for-like comparison.

## 7. Nominal versus frozen MC statistics

`autoMCStats 10 0 1` is present for all channels. In Combine the threshold is compared with the background N_eff only. At or below 10, each process gets its own bin nuisance, including the signal. Above 10, one Gaussian nuisance covers the total error, **which includes the signal error**. "include-signal = 0" therefore does not remove signal statistics. The signal part was isolated by refitting with signal errors set to zero; the remainder is background.

| Point | J nominal / J frozen | Signal part | Background part | Median impact | Largest impact |
|---|---|---|---|---|---|
| CMS baseline | 1.763 | – | – | +78% | +132% (500) |
| Orig. 1.4/0.5 | 1.342 | 1.084 | 1.238 | +18% | +136% (500) |
| Pair. 1.8/0.8 | 1.654 | 1.039 | 1.591 | +52% | +243% (500) |
| Orig. 3.0/none/0.9999 | 1.629 | 1.067 | 1.528 | +69% | +93% (900) |
| Pair. 3.5/0.3/0.998 | 2.210 | 1.086 | 2.034 | +127% | +163% (600) |

- **[V]** Limited **QCD** simulation, not signal, dominates the MC-statistical cost everywhere.
- **[V]** Among eligible points, nominal and frozen rankings agree in classification (rank correlation 0.88 and 0.91, same optimum). In assignment they do not (−0.50 original, 0.18 pairwise): frozen fits prefer 2.0/0.7 (original) and 1.8/0.8 (pairwise). Nominal selection rewards points with better QCD statistics.
- With frozen statistics, original/pairwise is 1.59 (assignment) and 0.86 (classification) at the recommended points; the gain over CMS is 0.99, 1.58, 4.77 and 4.11 in the order of the first table. **[V]** The original model's assignment-only gain over CMS therefore disappears when MC statistics is frozen.
- These ratios do not show that the templates have converged. Freezing removes the nuisance, not the fluctuation in the template.

## 8. Low-mass region (500, 600, 700 GeV)

Raw events at 500 GeV out of 49 945 generated, correct pairings in parentheses:

| Step | CMS | Orig. 1.4/0.5 | Pair. 1.8/0.8 | Orig. 1.6/0.7 | Pair. 1.6/0.7 |
|---|---|---|---|---|---|
| HLT and four jets | 17116 | 17116 | 17116 | 17116 | 17116 |
| ΔR | 9187 (1322) | 304 (120) | 598 (384) | 500 (190) | 345 (231) |
| DP (CMS: Δη, asymmetry) | 1969 (563) | 215 (94) | 144 (115) | 122 (74) | 165 (127) |
| α category | 1920 (557) | 192 (87) | 144 (115) | 115 (71) | 165 (127) |
| Fit range (354/526/606 GeV) | 241 (138) | 75 (49) | 27 (22) | 39 (29) | 50 (38) |
| Same, 600 GeV | 494 (282) | 115 (66) | 90 (77) | 86 (58) | 105 (85) |
| Same, 700 GeV | 899 (426) | 142 (69) | 177 (132) | 132 (76) | 169 (120) |
| QCD yield in fit range | 4.88e5 | 5.01e4 | 1.65e4 | 3.56e4 | 1.52e4 |

- **Acceptance.** All methods start from the same events. The tight ΔR cut removes 96–98% of them and is the largest loss for SPA-Net. It is needed to reject QCD when no event classifier is used.
- **Category thresholds.** They remove 87% of the CMS events, 61% (original 1.4/0.5) and 81% (pairwise 1.8/0.8) at 500 GeV. Correct pairs peak near 435 GeV, below the 526 and 606 GeV thresholds, so only the lowest α category contributes a peak.
- **Reconstruction.** After ΔR the pairwise model has more correct pairs (231 against 190 at the same 1.6 cut) and better resolution: 68% half-width of the correct pairs 41 against 47 GeV at 500 and 60 against 74 GeV at 600.
- **Background.** This is the main difference. In the lowest α category around the 500 GeV peak, at the common point 1.6/0.7, the original model keeps 35 signal events over a QCD yield of 23.7k; the pairwise model keeps 45 over 5.9k.
- **Statistics.** S/√B in that window is higher for pairwise by 2.6 ± 0.6 (1.6/0.7), 2.5 ± 0.4 (1.8/0.6) and 1.7 ± 0.4 (recommended points). The errors treat the samples as independent.

**[I]** The original model's weaker low-mass sensitivity is real in direction. It comes mainly from less QCD rejection, then from resolution and pairing, not from acceptance alone. Its size is not well determined: the 500 GeV limit ratio is 1.6, 2.9, 4.4 or 7.2 depending on the point, and part of the largest values comes from the single event described above.

**Classification at 500 GeV [V].** At the recommended points, 112 of 118 (original) and 214 of 216 (pairwise) selected events lie above 600 GeV, and 0 and 1 are correctly paired. The quoted 500 GeV limit comes from a mispaired tail, not from a resonance. At 600 GeV, 10 of 268 and 6 of 599 are correctly paired. The 500 GeV point was not removed or changed.

## 9. Conclusions: the eight questions

1. **Is 20% feasible and defensible?** Feasible in all four strategies. Defensible as a signal precision requirement, but insufficient alone.
2. **Reliable points for all four?** For assignment, yes, with the signal + QCD criterion. For classification, the points are usable as reference values only.
3. **Sensitivity sacrificed?** Relative to the unconstrained optimum, the signal-only 20% costs 0%, 0%, 14% and 24% in J. The signal + QCD criterion costs 10%, 11%, 24% and 154%.
4. **Stable conclusions?** Pairwise better in assignment: yes, 1.23–1.37 across all requirements on the extended grid, 1.18 at the signal-only points without the third category. Classification improves both architectures: yes. Architecture order with classification: **no**, it reverses.
5. **Original at low mass?** Genuine in direction, uncertain in size (section 8).
6. **More simulation?** Not strictly for the assignment-only result. For a classification comparison, more QCD is needed. More signal at 500–700 GeV is cheap and advisable.
7. **Minimum remaining work?** Replace the assignment-only points, numbers and figures; state the criterion; then either present classification as an indicative gain without architecture ranking, or produce the QCD in section 11.
8. **Recommended points?** 1.4/0.5, 1.8/0.8, 3.0/none/0.9999 and 3.5/0.3/0.998, with signal N_eff ≥ 25 at every mass and QCD N_eff ≥ 25 in every α category.

## 10. Reference working points [R]

| Strategy | ΔR max | DP min | P(S) min | Min. signal N_eff | QCD N_eff by category | Status |
|---|---|---|---|---|---|---|
| Original, assignment | 1.4 | 0.5 | – | 75 | 4979 / 739 / 28.8 | reference, not final |
| Pairwise, assignment | 1.8 | 0.8 | – | 27 | 280 / 801 / 59.5 | reference, not final |
| Original, classification | 3.0 | none | 0.9999 | 118 | 39.5 / 60.4 / 203 | provisional |
| Pairwise, classification | 3.5 | 0.3 | 0.998 | 216 | 25.9 / 97.2 / 833 | provisional |

If strict use of the primary requirement is preferred, the points are 1.4/0.7, 1.6/0.7, 3.0/0.3/0.99995 and 3.5/0.5/0.9995; section 5 explains why two of them are not reliable.

## 11. Limitations and necessary computation

- The study is not blind, and the selected J is the minimum of many noisy values, so it is somewhat optimistic. No bootstrap was run.
- The same simulated events are used to choose the points and to quote the limits.
- The single-event test uses the approximate fit; the category removal was confirmed with Combine.
- In classification, the true optimum may lie at tighter P(S) than the QCD sample can test.

**Recommended simulation (not generated).**

| Sample | Amount | Purpose | Estimated cost |
|---|---|---|---|
| QCD, six p̂T slices from 300 to 900 GeV | 5 times present size, about +470 M events | QCD N_eff ≥ 25 at pairwise P(S) > 0.9995 (now 5.4) | about 11 000 CPU-hours |
| Signal at 500, 600, 700 GeV | 10 times present size, about +1.35 M events | remove single-event effects | about 31 CPU-hours |

Costs are scaled from a measured signal job (28 CPU-minutes per 20 000 events, wall time about twice that). The QCD figure assumes the same time per event and excludes network inference, so it is an order-of-magnitude estimate.

## Files

`octet_final_working_points.csv`, `octet_precision_scan.csv`, `octet_final_limits.csv`, `octet_mc_statistics.csv`, `octet_mc_statistics_bins.csv`, `octet_single_event_influence.csv`, and `figures/` (PDF and PNG). Figures 1–3 use the signal + QCD criterion; files ending in `_signal_only_criterion` show the primary requirement. No earlier result, figure or manuscript file was changed.
