# Octet sensitivity: refined optimization and robustness

Four strategies are optimized with one frozen prescription and compared with the CMS baseline. The selected points were then held fixed and tested. No simulation, training, inference, bootstrap or toy study was run, and the statistical model is unchanged.

**Notation.** A working point is max. ΔR / min. DP / min. P(S). DP is the detection probability. J is the geometric mean over 500–1500 GeV (11 masses) of the median expected 95% CL limit; smaller is better. An *improvement* is a ratio of J, reference over tested, so larger is better. N_eff = (Σw)²/Σw². α categories: 0.15–0.25, 0.25–0.35, 0.35–0.50. "Original" and "pairwise" are the two attention architectures. "Frozen" means the bin-by-bin simulation-statistics (MC-statistics) nuisances are fixed.

**Labels.** **[V]** verified from counts, code or Combine. **[I]** interpretation. **[R]** recommendation.

## 1. Executive summary

**Prescription.** Signal N_eff ≥ 25 at every mass, summed over α categories. No QCD N_eff minimum. All MC-statistics nuisances kept. Each strategy minimizes J on its own. The CMS baseline enters only the final comparison. It was committed in [PROTOCOL.md](PROTOCOL.md) before the new grid was evaluated.

| Strategy | Working point | J [pb] | vs CMS | vs CMS, frozen |
|---|---|---|---|---|
| CMS baseline | – | 0.1377 | 1 | 1 |
| Original, assignment only | 1.4 / 0.7 | 0.0959 | 1.44 | 1.11 |
| Pairwise, assignment only | 1.6 / 0.7 | 0.0737 | 1.87 | 1.56 |
| Original, with classification | 3.0 / 0.3 / 0.99995 | 0.0245 | 5.61 | 5.07 |
| Pairwise, with classification | none / 0.3 / 0.9996 | 0.0172 | 8.01 | 6.01 |

**What changed.** Three points are the same as under this prescription on the earlier grid. The pairwise classification point moved from 3.5 / 0.5 / 0.9995 (J = 0.0205) to a point that had not been tested (J = 0.0172).

**What holds.**
- Pairwise assignment improves on the CMS baseline: 1.41–2.48 in J over all tests. **[V]**
- Pairwise assignment beats original assignment in J in every test (1.11–1.41). The gain comes mostly from 500–600 GeV; over 700–1500 GeV it is 1.10. **[V]**
- Classification improves the original architecture by 2.4–5.1 in every test. **[V]**

**What does not hold.**
- The size of the pairwise classification gain (nominal 4.29) is not determined: 1.0–7.1 over the tests. **[V]**
- The ranking of the two classification strategies is not determined. Original/pairwise is 1.43 nominally, 1.01 when empty QCD slices are extrapolated with MC statistics frozen, and below 1 in several tests. **[V]**
- The pairwise assignment limit at 500 GeV depends on one simulated signal event. Without it the limit is 2.87 times weaker. **[V]**

**Recommendation for Section 5.C. [R]** Use the assignment-only comparison and the improvement from classification in the original architecture as main results. Show the pairwise classification point as nominal only, with its limitation. Do not rank the architectures with classification.

**Open points requiring a decision:**
1. Whether to show the pairwise classification point in the main figure, or only in the appendix.
2. Whether to generate more signal at 500–700 GeV. This is small and fixes the weakest part of the assignment-only result.
3. Whether to generate more QCD in the 300–600 GeV p̂T slices. This is needed only for the pairwise classification gain and the classification ranking.

## 2. Nominal optimization

### 2.1 Candidates and rejections

| Strategy | Architecture | Candidates (new) | Eligible | Rejected, signal N_eff < 25 | No valid likelihood |
|---|---|---|---|---|---|
| Assignment only | original | 78 (37) | 53 | 13 | 12 |
| Assignment only | pairwise | 78 (37) | 60 | 10 | 8 |
| Classification | original | 741 (256) | 539 | 167 | 35 |
| Classification | pairwise | 741 (256) | 203 | 195 | 343 |

- "No valid likelihood" means an α category has no simulated QCD event, or there is no signal at some mass. No floor or extrapolated yield was used. **[V]**
- Eligible points with a reliability concern stay eligible. The concern is written in `all_working_points.csv`. **[V]**
- The classification optimization also contains every assignment-only point as "no P(S) cut". J(classification) ≤ J(assignment only) holds for both architectures. **[V]**
- P(S) thresholds are applied to log[P(S)/(1−P(S))] computed from both network outputs, so rounding of P(S) near 1 does not matter. **[V]**

**Which J is Combine.** All four optima, their neighbours, and every candidate within 5% of an optimum use Combine; so do the eligible classification candidates within 25%. The rest use an approximate likelihood for screening. On the 61 new points with both values, J agrees within 0.10%. The approximation decided no selection. **[V]**

**Boundaries.**
- Neither assignment-only point is at the edge of the grid. At ΔR < 1.4, DP > 0.8 has no valid likelihood for either architecture. **[V]**
- The original classification point is inside the grid.
- The pairwise classification point uses no ΔR requirement, which is the end of that axis. P(S) > 0.99965 fails the signal requirement. The protocol therefore called for no extension. **[V]**

### 2.2 Selected points

Yields are for 355 fb⁻¹. Signal efficiency is relative to all generated events (about 50,000 per mass).

| | Original, assign. | Pairwise, assign. | Original, class. | Pairwise, class. |
|---|---|---|---|---|
| Smallest signal N_eff (at 500 GeV) | 33 | 50 | 65 | 26 |
| Signal efficiency at 500 / 1000 / 1500 GeV | 0.07 / 0.46 / 1.2% | 0.10 / 0.78 / 1.4% | 0.13 / 3.2 / 4.5% | 0.05 / 1.9 / 3.0% |
| QCD yield, three α categories | 16626 / 1173 / 0.007 | 7835 / 7387 / 0.61 | 188 / 192 / 2222 | 0.57 / 4.0 / 416 |
| QCD raw events | 117005 / 9871 / 6 | 56888 / 38410 / 46 | 403 / 466 / 2239 | 3 / 21 / 548 |
| QCD N_eff | 1567 / 337 / 5.7 | 306 / 894 / 2.3 | 19.8 / 30.9 / 71 | 1.8 / 2.6 / 57 |
| Correct pairing at 500 / 1000 GeV | 76 / 47% | 76 / 56% | 0 / 18% | 0 / 11% |

Median expected limits [pb]:

| M_S [GeV] | CMS | Original, assign. | Pairwise, assign. | Original, class. | Pairwise, class. |
|---|---|---|---|---|---|
| 500 | 1.191 | 2.975 | 0.673 | 0.314 | 0.555 |
| 600 | 0.832 | 0.894 | 0.512 | 0.253 | 0.144 |
| 700 | 0.451 | 0.357 | 0.309 | 0.101 | 0.0722 |
| 800 | 0.277 | 0.185 | 0.147 | 0.0501 | 0.0337 |
| 900 | 0.166 | 0.0875 | 0.0880 | 0.0367 | 0.0186 |
| 1000 | 0.121 | 0.0568 | 0.0561 | 0.0186 | 0.0108 |
| 1100 | 0.0789 | 0.0336 | 0.0340 | 0.0134 | 0.0068 |
| 1200 | 0.0603 | 0.0292 | 0.0272 | 0.0083 | 0.0055 |
| 1300 | 0.0418 | 0.0216 | 0.0207 | 0.0054 | 0.0039 |
| 1400 | 0.0296 | 0.0202 | 0.0170 | 0.0038 | 0.0027 |
| 1500 | 0.0230 | 0.0168 | 0.0139 | 0.0031 | 0.0026 |

Original assignment is weaker than the CMS baseline at 500 and 600 GeV. **[V]**

![Limits](figures/pub_fig1_limits_all_methods.png)

### 2.3 Effect of the prescription and of the grid

| | Requirement | Grid | Assign.: original | Assign.: pairwise | O/P | Class.: original | Class.: pairwise | O/P |
|---|---|---|---|---|---|---|---|---|
| A | signal and per-category QCD N_eff ≥ 25 | earlier | 1.4/0.5, 0.1058 | 1.8/0.8, 0.0818 | 1.29 | 3.0/none/0.9999, 0.0267 | 3.5/0.3/0.998, 0.0420 | 0.63 |
| B | signal N_eff ≥ 25 | earlier | 1.4/0.7, 0.0959 | 1.6/0.7, 0.0737 | 1.30 | 3.0/0.3/0.99995, 0.0245 | 3.5/0.5/0.9995, 0.0205 | 1.20 |
| C | signal N_eff ≥ 25 | expanded | 1.4/0.7, 0.0959 | 1.6/0.7, 0.0737 | 1.30 | 3.0/0.3/0.99995, 0.0245 | none/0.3/0.9996, 0.0172 | 1.43 |

Entries are working point and J [pb]. O/P = J(original)/J(pairwise).

- Assignment only: the ratio is 1.29–1.30 in all three. **[V]**
- Classification: the ranking reverses between A and B, and the ratio changes again with the grid alone (B to C). **[V]**

## 3. QCD coverage

![Coverage](figures/pub_fig4_slice_coverage.png)

The figure gives raw surviving events per p̂T slice. Two denominators are used: input events after the production filter, and events after trigger and four-jet preselection (`qcd_slice_samples.csv`).

**CMS and SPA-Net selections differ.** The baseline requires ΔR < 2.0, |Δη| < 1.1 and mass asymmetry < 0.1. SPA-Net selections use ΔR, DP and P(S), with no Δη or asymmetry requirement. The CMS slice counts are a recount that differs from the official templates by one bin-edge event in 4 of 100 bins; its limits use the official templates. **[V]**

1. **Does the CMS baseline miss slices?** Yes. 20–100 and 100–200 GeV are empty, and 200–300 GeV has one event. **[V]**
2. **Are the gaps in low-p̂T, high-weight slices?** In the total selection, yes, for all five methods. In single α categories, high-p̂T slices with small weights are empty too. **[V]**
3. **Does it get worse from CMS to assignment to classification?** Yes. Events in 300–400 GeV: 373, then 5 and 13, then 4 and 0. The total QCD N_eff falls from 25,700 to 1755 and 886, then to 93 and 59. **[V]**
4. **Is one architecture affected more?** With classification, pairwise is. It has no event at 300–400 GeV, and three-quarters of its bins (18 of 24) have N_eff < 10. For the original architecture it is 28 of 46 bins. In assignment only, both have one nearly empty category. **[V]**
5. **Small acceptance or too few events?** Both.
   - 100–200 GeV: 21 of 7.2 million events pass the preselection. The expected yield after selection is far below one weighted event, so an empty slice is expected. **[I]**
   - 300–400 GeV with pairwise classification: the extrapolated yield is 32, while one simulated event weighs 118. Only about 0.3 events are expected, so zero does not show that the yield is negligible. **[I]**
6. **Do the gaps overlap with sensitive regions?** For pairwise classification, yes: the 300–400 GeV gap falls in the high-α category, which carries most of the sensitivity. For the CMS baseline and assignment only, the populated slices dominate above 500 GeV. **[V]**
7. **Common limitation?** Partly. The 100–300 GeV gap is common. The 300–400 GeV gap is specific to pairwise classification. A common gap does not prove that its effect cancels in ratios. **[I]**

## 4. Robustness at fixed working points

These tests use the same simulated events. They are not independent confirmations.

| Test | CMS / original assign. | CMS / pairwise assign. | O/P assign. | Class. gain, original | Class. gain, pairwise | O/P class. |
|---|---|---|---|---|---|---|
| Nominal | 1.44 | 1.87 | 1.30 | 3.91 | 4.29 | 1.43 |
| Signal MC statistics removed | 1.54 | 1.96 | 1.28 | 3.73 | 4.07 | 1.39 |
| QCD MC statistics negligible | 1.06 | 1.47 | 1.38 | 4.60 | 3.99 | 1.20 |
| All MC statistics frozen | 1.11 | 1.56 | 1.41 | 4.57 | 3.85 | 1.19 |
| Without α 0.15–0.25 | not defined | 2.48 | not defined | not defined | 7.05 | 1.56 |
| Without α 0.25–0.35 | 1.51 | 1.68 | 1.11 | 4.09 | 5.74 | 1.55 |
| Without α 0.35–0.50 | 1.51 | 1.78 | 1.18 | 2.38 | not defined | not defined |
| Bins with QCD N_eff ≥ 4 | 1.44 | 1.82 | 1.26 | 3.54 | 3.40 | 1.21 |
| Empty slices extrapolated | 1.44 | 1.85 | 1.29 | 3.88 | 3.55 | 1.17 |
| Same, MC statistics frozen | 1.11 | 1.55 | 1.40 | 4.54 | 3.27 | 1.01 |
| Same, with a statistical error on the addition | 1.45 | 1.86 | 1.28 | 3.04 | 2.07 | 0.87 |
| 95% bound in 300–400 GeV, frozen | 1.11 | 1.56 | 1.41 | 4.57 | 2.28 | 0.70 |
| 95% bound in 300–400 GeV, with its error | 1.44 | 1.87 | 1.30 | 3.91 | 0.99 | 0.33 |

All values are from Combine. The complete table, including frozen versions, is `robustness_summary.csv`. The ranges quoted in Section 1 cover all of it, except the variants that extrapolate with constant retention, which validation disfavours (Section 4.4), and the bounds whose added yield carries no statistical error, which are not meaningful for large additions.

### 4.1 MC-statistics nuisances

| Method | Nominal/frozen J | Signal part | QCD part |
|---|---|---|---|
| CMS baseline | 1.76 | 1.05 | 1.74 |
| Original, assignment only | 1.36 | 1.12 | 1.29 |
| Pairwise, assignment only | 1.47 | 1.10 | 1.37 |
| Original, classification | 1.59 | 1.07 | 1.51 |
| Pairwise, classification | 1.32 | 1.04 | 1.27 |

- The CMS baseline has the largest ratio although it has the most events, so freezing lowers every improvement over CMS in assignment only. **[V]**
- Pairwise classification has the smallest ratio although it has the fewest events. The nuisances describe uncertainty in populated bins. They cannot describe slices with no surviving event. **[I]**

### 4.2 Removing one α category

`leave_one_alpha_out.csv` gives the change at every mass.

- **Unconstrained cases.** Original assignment without α 0.15–0.25, and pairwise classification without 0.35–0.50, have no limit at 500 GeV because no signal remains. No J is quoted for them. **[V]**
- **Negligible.** Original assignment 0.35–0.50 changes nothing; pairwise classification 0.15–0.25 changes J by 0.1%. **[V]**
- **Important and sparse.** Pairwise assignment 0.35–0.50 (N_eff 2.3) changes the 500 GeV limit by +187% and every other mass by at most 4%. Pairwise classification 0.25–0.35 (N_eff 2.6) changes J by 15%. **[V]**
- **Zero-signal categories.** The nominal cards drop a category with no simulated signal at that mass. Keeping it as background only changes J by at most 0.7%, and one limit by at most 7% (original assignment, 500 GeV). **[V]**

### 4.3 Alternative binning

Bins were merged using background only until each reached QCD N_eff ≥ 4 (uncertainty at most 50%).

- CMS and original assignment: J changes by less than 0.1%. Pairwise assignment: +2.9%, and +31% at 500 GeV. Original classification: +10%. Pairwise classification: +30%. **[V]**
- Three categories cannot meet the requirement even as a single bin: pairwise assignment 0.35–0.50, and pairwise classification 0.15–0.25 and 0.25–0.35. They were kept as one bin. **[V]**

### 4.4 Empty slices

**Bounds.** For N events and none surviving, the one-sided 95% bound is ε = 1 − 0.05^(1/N), so the yield bound is close to 3 times the event weight whatever N is. It assumes independent events of equal weight, which holds within a slice. N is the number of input events; the filter efficiency is in the weight. The point was selected on the same events, so the bound is indicative. The bounds are not simultaneous and must not be added. **[V]**

| Slice [GeV] | Yield bound | Extrapolated yield, pairwise classification |
|---|---|---|
| 100–200 | 63,700 | 0.9 |
| 200–300 | 2,720 | 10 |
| 300–400 | 354 | 32 |

For 100–300 GeV the bounds exceed the whole selected background and say little. For 20–100 GeV the bound is 3×10⁷ events; no event of that slice passes the trigger.

**Extrapolation.** The retention from P(S) > 0.98 to the final threshold is fitted as a function of p̂T and applied to empty slices. Where nothing survives at 0.98, and for CMS and assignment only, the acceptance of the next populated slice is used, which is conservative.

- Validation: each populated slice was predicted from the others. The p̂T-dependent fit gives χ²/n of 1.6 (original) and 0.95 (pairwise). Constant retention gives about 22 for both, so it is only an extreme case. **[V]**
- Added yield: 39 events on 2602 (original) and 50 on 420 (pairwise). For CMS and assignment only it is 1–4%. **[V]**

**Effect on limits.** The normalization, the shape and the Asimov data were changed together. The shape is that of the same slice at a looser threshold. Three treatments of the addition are given because there is no unique one:

| J relative to nominal | Original, class. | Pairwise, class. |
|---|---|---|
| Added yield, errors as simulated | 1.01 | 1.22 |
| Same, MC statistics frozen (relative to frozen) | 1.01 | 1.19 |
| Added yield with the statistical error of that slice | 1.30 | 2.13 |

The last row is extreme. Many bins receive much less than one simulated event, and Combine then uses errors above 100%.

With frozen MC statistics and the extrapolated yields, the best J of the two architectures over the grid are 0.0155 and 0.0154. **[V, approximate likelihood]** In this test their sensitivities are indistinguishable. **[I]**

A large bound can also *improve* a limit, because added events constrain the common QCD normalization. The bounds are therefore not strict bounds on the limit. **[V]**

### 4.5 Single events

| Method | Largest J change, one QCD event removed | 500 GeV limit, one QCD event removed | 500 GeV limit, one signal event removed |
|---|---|---|---|
| CMS baseline | −0.3% | −0.4% | +14% |
| Original, assignment only | −0.3% | −1.0% | +16% |
| Pairwise, assignment only | −1.5% | −13% | **+187%** |
| Original, classification | −2.8% | −6.8% | +59% |
| Pairwise, classification | −5.9% | −14% | +11% |

- QCD changes were scanned with the approximate likelihood and the largest confirmed with Combine. The scan covers events of weight ≥ 0.9 (≥ 7 for CMS), plus lighter ones that make up at least half of a bin. **[V]**
- At 500 GeV, one signal event at m₂ⱼ = 1058–1118 GeV in a bin with 0.09 expected QCD events carries about 98% of the pairwise assignment information. **[V]**
- Without that event the pairwise J would be 10% larger, and O/P in assignment only would be 1.18 instead of 1.30. **[V]**
- Signal N_eff ≥ 25 controls the total number of signal events. It does not prevent one event in an almost empty bin from setting the limit. **[I]**

### 4.6 Stability of the optima

![Threshold](figures/pub_fig6_threshold_scan.png)

- **Original classification** has a true plateau. With ΔR and DP fixed, J stays within 5% of its minimum for most thresholds from 0.99994 to 0.99998. **[V]**
- **Pairwise classification** has no plateau. J falls until the signal requirement stops it, so the point is a limit set by that requirement and not a minimum. Raising the threshold from 0.999586 to 0.9996 improves J by 19%, while QCD events disappear one by one. Beyond the selected point J stays near 0.015–0.016. **[V]**
- Configurations within 5% of the best J: 3 (original assignment), 3 (pairwise assignment), 7 (original classification), 2 (pairwise classification). The last two differ only in DP > 0.3 or none. **[V]**
- The improvement from B to C in pairwise classification is of the kind expected when a scan selects downward fluctuations of a sparse background. **[I]**

### 4.7 Low-mass reconstruction

![Pairing](figures/pub_fig7_pairing_purity.png)

| Selection | M_S | Signal events | Correct pairing | Within ±15% of M_S | Limit with correct pairs only / all |
|---|---|---|---|---|---|
| Original, assign. | 500 / 600 / 700 | 33 / 56 / 83 | 76 / 71 / 58% | 67 / 59 / 53% | 1.26 / 1.32 / 1.36 |
| Pairwise, assign. | 500 / 600 / 700 | 50 / 105 / 169 | 76 / 81 / 71% | 68 / 70 / 53% | 4.01 / 1.15 / 1.33 |
| Original, class. | 500 / 600 / 700 | 65 / 184 / 377 | 0 / 3 / 11% | 0 / 51 / 68% | no limit / 3.7 / 3.9 |
| Pairwise, class. | 500 / 600 / 700 | 26 / 92 / 173 | 0 / 0 / 3% | 0 / 40 / 72% | no limit / no limit / 13.8 |

- Before the P(S) requirement the classification selections already have few correct pairs at 500 GeV (7% and 3%), because ΔR < 3.0 or no ΔR requirement is loose. The P(S) requirement lowers this further at every mass. At 1000 GeV correct pairs pass it 1.6 (original) and 2.9 (pairwise) times less often than incorrect ones. **[V]**
- At 500 GeV with classification, no selected event is correctly paired and the median m₂ⱼ is about 1.5 M_S. **[V]**
- The effect continues at high mass: correct pairs are at most 19% (original) and 12% (pairwise) with classification. **[V]**
- Mass thresholds matter for low masses. In pairwise assignment at 500 GeV, 89 of 127 correctly paired events in the α range fall below them. **[V]**

These are three different properties. **[I]**
- *Resonance reconstruction* is supported for assignment only, at low mass.
- *Event discrimination* is what classification adds.
- *Search sensitivity* follows from both. A better limit with classification must not be described as better pairing or as an observed mass peak at M_S.

### 4.8 The point that fails the tests

The nominal pairwise classification point fails the robustness tests: two categories cannot be binned at 50% precision, J depends on an empty slice, and there is no plateau. It is kept unchanged as the nominal result.

- **Least restrictive remedy. [R]** Quote it as nominal with the range of Section 4, and do not use it to rank architectures. More QCD simulation is the real remedy.
- **Alternatives, for reference only.** If each category must have QCD N_eff ≥ 10, the best pairwise point is 3.0 / none / 0.999 with J = 0.0298 and the original point is unchanged, so O/P is 0.82. With N_eff ≥ 5 it is 3.5 / 0.5 / 0.9995 with J = 0.0205 and O/P is 1.20. The ranking follows the threshold, so neither replaces the nominal point. **[V]**

## 5. Answers

1. **Four nominal points?** 1.4/0.7; 1.6/0.7; 3.0/0.3/0.99995; none/0.3/0.9996. **[V]**
2. **Change after refining?** Only pairwise classification (Section 2.3). **[V]**
3. **Is the pairwise improvement robust in assignment only?** Its sign is, in J. Its size is not at 500 GeV, where one signal event dominates. At 900–1100 GeV the two architectures are equal within about 1% nominally. **[V]**
4. **Is the classification improvement robust?** For the original architecture yes: at least 2.4. For the pairwise architecture an improvement is likely, but its size is not determined, and the extreme bound removes it. **[V]**
5. **Is one classification architecture better?** Not established. They are compatible within the limitations of the simulation. **[I]**
6. **Does the CMS baseline have coverage limits?** Yes, below 300 GeV. The estimated effect on J is below 1% with errors as simulated and 3% with the statistical error of the addition. **[V]**
7. **Are relative improvements more stable than absolute limits?** Not in general. J changes by 1.32–1.76 when MC statistics are frozen, while the improvements over CMS change by 1.11–1.33. Ratios within SPA-Net assignment are the most stable. The pairwise classification ratios are not. **[V]**
8. **Is Combine adequate for populated bins?** Yes, as implemented: bins with at most 10 effective QCD events get Poisson terms. It does not cover empty slices, bins that were never populated, or selection on fluctuations. **[V/I]**
9. **Is the prescription defensible without a QCD minimum?** Yes for assignment only and original classification, together with the tests above. Alone it is not sufficient for pairwise classification. **[I]**
10. **Do the points depend too much on missing slices, single events or sparse bins?** Pairwise classification: yes. Pairwise assignment: only at 500 GeV. Original classification: moderately (10% from binning). Original assignment: no, apart from few signal events at 500–600 GeV. **[V/I]**
11. **Is low-mass classification physically defensible?** As event discrimination, yes. As resonance reconstruction at 500–600 GeV, no. **[I]**
12. **Is more QCD simulation necessary for the main conclusions?** Not for the assignment improvement or for the existence of the improvement from classification in the original architecture. It is for the last two rows below. **[R]**
13. **Which slices and how many events?** See Section 6.
14. **Where does each result go?** See Section 7.
15. **Minimum remaining work for 5.C?** Decide on the three open points in Section 1, then adapt the draft text. No new computation is strictly required if the classification ranking is not claimed. **[R]**

## 6. Additional simulation, if wanted

Estimates for a 10% statistical precision on each α-category yield, using extrapolated yields where slices are empty (`qcd_simulation_need.csv`). About 19.6 million events per slice were generated. **[I]**

| Goal | Sample | Increase |
|---|---|---|
| Assignment improvement | signal, 500–700 GeV | about 10 times (0.5 million per mass) |
| Same, precise limits | QCD 200–400 GeV | about 3–8 times in the leading category |
| Classification improvement, original | QCD 300–400 / 400–500 / 500–600 GeV | about 40 / 30 / 11 times |
| Classification ranking | the row above, plus the pairwise high-α category: 300–400 / 400–500 / 500–600 GeV | about 17 / 8 / 4 times |
| Pairwise categories below α 0.35 | QCD 300–700 GeV | 30–400 times: not realistic without a generator filter |

A filter on H_T or a biased p̂T spectrum would lower these numbers, since only 6% of the 300–400 GeV events pass the trigger.

## 7. Use in the paper [R]

| Placement | Content |
|---|---|
| Main text | The prescription. Assignment-only limits and ratios. The improvement from classification in the original architecture. |
| Main text, qualified | Pairwise over original in assignment only: mainly 500–600 GeV, and sensitive to signal statistics at 500 GeV. Low-mass classification as event discrimination. |
| Appendix | Pairwise classification point with its range. Slice coverage. Nominal/frozen comparison. Alternative binning. Category removal. Threshold scan. |
| Do not claim | That one architecture is better with classification. A factor of 8 over CMS without qualification. Resonance reconstruction at 500–600 GeV with classification. |

Draft text: [SECTION_5C_DRAFT.tex](SECTION_5C_DRAFT.tex). The manuscript was not changed.

## 8. Record

- **Combine** v10.1.0 (CMSSW_14_1_0_pre4), `AsymptoticLimits -t -1 --expectSignal 0 --run blind`. Options, nuisances and grid: `scripts/run_config.json`.
- **Statistical model.** Lumi 1.6% on signal and QCD, QCD normalization 20% common to all categories, `* autoMCStats 10 0 1`, Asimov data equal to the QCD template.
- **Newly evaluated configurations:** 586 (293 per architecture), from existing predictions. A further 110 thresholds were counted only for Figure 6 and were never candidates.
- **New Combine limits:** 902 for candidates (82 configurations), 1492 for the robustness variants, 15 for signal-event removal, 110 to check the card writer. The card writer reproduces earlier official limits within 10⁻⁹.
- **Reused Combine results:** 240 working points and the CMS baseline.
- **Failed or excluded.** 42 jobs failed when two batches wrote the same workspaces. All variant results from that attempt were deleted and rerun. Combine cannot build a channel with an empty signal template, so the zero-signal test uses background-only channels. The final set has no failed limit.
