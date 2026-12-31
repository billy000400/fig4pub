# Octet optimization diagnostics

Diagnostic study of the scan in [`../octet_final_optimization`](../octet_final_optimization). Nothing here is a final publication choice. No new scan, simulation, training or bootstrap was run, and the nominal statistical model and binning are unchanged.

**Notation.** A working point is written max. ΔR / min. DP / min. P(S). DP is the detection probability. J is the geometric mean over the 11 masses (500–1500 GeV) of the median expected 95% CL limit on σ×B; smaller is better. N_eff = (Σw)²/Σw². α categories are 0.15–0.25, 0.25–0.35 and 0.35–0.50. "Original" and "pairwise" are the two attention architectures. Ratios are J(original)/J(pairwise), so values above 1 favour pairwise.

**Labels.** **[V]** verified from counts, code or Combine output. **[I]** interpretation. **[R]** recommendation.

## 1. Executive summary

1. **How different are the scores and the discrimination?** The score scales are very different and the discrimination is similar. **[V]** To reach the same QCD yield, the original network needs a value of 1−P(S) about 10 to 130 times smaller. At equal QCD yield its mean signal yield is 1.02 (loose) to 0.73 (tightest) times the pairwise one. The original network is better at 500 GeV and the pairwise network is better from about 900 GeV. Equal numerical thresholds therefore do not compare like with like.
2. **Is the scan sufficient?** It is enough to diagnose the problem, but not to fix a pairwise classification point. **[V]** 91 of 576 classification combinations and 7 of 48 assignment combinations were not tested, all away from the classification optima. The step from P(S) 0.998 to 0.999 takes the smallest pairwise QCD N_eff from 25.9 to 5.5 and J from 0.0420 to 0.0311. The next step after 0.9995 has an empty category.
3. **Are category-level requirements sufficient for a binned analysis?** No. **[V]** They miss both sides. At pairwise 3.5/0.5/0.9995 the category that fails (N_eff 5.4) changes J by 0.2% when removed, while bins with at most four raw QCD events carry 55% of the approximate sensitivity. Category N_eff also says nothing about generator slices that have no surviving events.
4. **Why does the ranking reverse?** Because the per-category QCD requirement pushes the pairwise network to a much looser threshold, where the uncertainty from finite QCD simulation is large. **[V]** Between its two optima the pairwise J rises by a factor of 2.05. With depleted slices filled by extrapolation and no simulation-statistics terms, the same step changes J by a factor of 0.99. **[I]** The reversal is a property of the simulated sample and the rule, not of the discrimination.
5. **Why are low-mass events mispaired?** The mass thresholds remove the correct pairs. **[V]** At 500 GeV about 90% of correct pairs lie below the category thresholds (354, 526, 606 GeV), before any classifier cut. The classifier then prefers wrong pairs further. At 500 GeV the limit comes from wrong pairs at higher reconstructed mass. **[I]** It is a valid counting sensitivity to the signal model, but not a resonance peak at 500 GeV.

**Overall [I].** For assignment only, pairwise attention is ahead under every prescription tested (ratio 1.19 to 1.37). With classification no ranking is established: most prescriptions give 1.0 to 1.4, a per-category QCD minimum of 10 or more gives 0.5 to 0.8, a total QCD N_eff of 100 or more gives 0.86, and filling the depleted slices gives 0.97 to 1.04 with a method uncertainty of about 20%.

## 2. Score distributions

Figures 1–7; `score_threshold_efficiencies.csv`, `score_roc_summary.csv`, `matched_background_comparison.csv`.

**Same events [V].** Both networks were evaluated on identical files: 77,194,482 preselected QCD events and the same signal events.

**Independence [V].** The training file has 10,419,096 events. None of the 91,435,038 evaluation rows (signal and QCD) appears in it, and there are no duplicates within any evaluation slice or mass. The classification head is trained jointly with the assignment, on the same file, with the same split. The two networks were trained separately with identical options apart from the pairwise-interaction switch. The classifier training gives each p̂T slice above 200 GeV equal total weight, so neither score is a calibrated probability for the physical QCD mixture.

**Precision [V].** The original score rounds to exactly 1 in single precision for 791 signal and 54 QCD events. This gives the isolated spikes above 6.5 in Figures 2–4. The selection uses the logarithm of the ratio of both class outputs, which does not saturate; the two definitions differ for at most 20 events. The pairwise score never saturates. Its largest values are 0.999946 (signal) and 0.99991 (QCD), so no event passes 0.99995.

**Discrimination [V].** AUC with physical QCD weights:

| Selection | Signal | Original | Pairwise |
|---|---|---|---|
| Common preselection | equal-mass mixture | 0.958 | 0.967 |
| ΔR < 3.0, DP > 0.3, fit range | equal-mass mixture | 0.912 | 0.903 |
| same | 500 GeV | 0.887 | 0.845 |
| same | 1000 GeV | 0.926 | 0.921 |
| same | 1500 GeV | 0.914 | 0.926 |

**Equal threshold (ΔR < 3.0, DP > 0.3, fit range) [V].** At P(S) > 0.998 the QCD efficiency is 0.018 (original) and 0.001 (pairwise). At 0.9995 it is 0.0037 and 4.6×10⁻⁵, with signal efficiencies of 0.28 and 0.029.

**Equal QCD yield [V].**

| QCD yield | 10⁶ | 10⁵ | 2×10⁴ | 10⁴ | 3×10³ | 500 | 200 |
|---|---|---|---|---|---|---|---|
| Signal yield, original / pairwise (geometric mean) | 1.02 | 1.00 | 0.97 | 0.93 | 0.86 | 0.85 | 0.73 |

At equal total QCD yield the pairwise selection has the higher total QCD N_eff. **[I]** So the pairwise network is not intrinsically short of simulated events. What it lacks is events in the lowest-yield category.

## 3. Scan coverage

Figures 8 and 9; `scan_coverage_summary.csv`, `scan_missing_configurations.csv`, `scan_all_configurations.csv`, `scan_neighbourhoods.csv`.

| Axis | Assignment only | With classification |
|---|---|---|
| Max. ΔR | 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.5, 3.0 | 1.6, 1.8, 2.0, 2.2, 2.5, 3.0, 3.5, none |
| Min. DP | none, 0.3, 0.5, 0.6, 0.7, 0.8 | same |
| Min. P(S) | – | 0.9, 0.95, 0.98, 0.99, 0.995, 0.998, 0.999, 0.9995, 0.9998, 0.9999, 0.99995, 0.99998 |

Neither grid is a full product. The untested assignment points are 1.2/none, 2.5/none and 3.0 with every DP except 0.7. The untested classification points are all at P(S) 0.9 or 0.95. Both architectures have the same grid. The extension covered the full ΔR × DP product for P(S) ≥ 0.98.

| Count | Original, assignment | Pairwise, assignment | Original, classification | Pairwise, classification |
|---|---|---|---|---|
| Combinations in the product | 48 | 48 | 576 | 576 |
| Evaluated from events | 41 | 41 | 485 | 485 |
| Empty QCD category | 3 | 3 | 26 | 213 |
| Fails signal N_eff ≥ 25 (non-empty QCD) | 4 | 0 | 166 | 159 |
| Passes signal, fails QCD N_eff ≥ 25 | 7 | 11 | 68 | 29 |
| Passes both | 27 | 27 | 225 | 84 |
| Combine limits available | 26 | 26 | 111 | 77 |

The remaining points use an approximate likelihood that agrees with Combine on J within 0.09%.

**Neighbourhoods [V].**

| Point | What surrounds it | Reading |
|---|---|---|
| Original 3.0/none/0.9999 | 0.99995 gives J × 0.92 with N_eff 19.8; 0.9998 gives × 1.05; ΔR 2.5 and 3.5 give × 1.07 and × 1.08; DP 0.3 gives × 1.00 | Shallow minimum in ΔR, flat in DP, limited in P(S) by the QCD requirement |
| Pairwise 3.5/0.3/0.998 | 0.999 gives J × 0.74 with N_eff 5.5; 0.995 gives × 1.42; ΔR 3.0 gives × 1.02; DP none and 0.5 give × 1.00 | Not a minimum in P(S). It sits on the QCD boundary, and the grid does not resolve where between 0.998 and 0.999 N_eff falls below 25 |
| Pairwise 3.5/0.5/0.9995 | 0.9998 has an empty category; 0.999 gives × 1.54 | Last buildable P(S) value. Not shown to be a minimum |
| Pairwise, assignment 1.8/0.8 | DP 0.8 is the end of the axis; 1.8/0.7 has N_eff 21.4 | Edge of the DP grid |

**The no-classifier case [V].** The classification scan does not contain a "no P(S) cut" point, and it starts at ΔR 1.6 rather than 1.2. The same networks produce both branches, so the no-classifier case is nested in the model but not in the grid. In all 73 comparable (ΔR, DP, requirement) cases the best classification point beats the no-classifier point (`nesting_check.csv`). **[I]** Adding it would not change either optimum. **[R]** Include it, so that the two branches are nested by construction.

## 4. Bin-level validation

Figure 10 (nine selections) and Figure 17; `template_bins_final.csv`, `template_bins_by_pthat_slice.csv`, `template_bins_cms.csv`, `template_bins_cms_by_pthat_slice.csv`, `template_reliability_summary.csv`.

Binning rule: Figure-9 bins are merged from the left until the QCD content is above zero, and the empty tail above the last populated bin is dropped together with its signal. The dropped tail holds at most 0.3% of the signal at any optimum.

| Point | J [pb] | Bins | Raw QCD = 1 / 2 / 3 / <5 | J without bins ≤ 1 raw | J without bins ≤ 4 raw | Sensitivity share of bins ≤ 4 raw |
|---|---|---|---|---|---|---|
| CMS baseline | 0.1377 | 100 | 3 / 3 / 1 / 8 | – | – | 0% |
| Original 1.4/0.7 | 0.0959 | 51 | 5 / 1 / 0 / 7 | × 1.00 | × 1.00 | 4% |
| Pairwise 1.6/0.7 | 0.0737 | 65 | 4 / 4 / 1 / 14 | × 1.00 | × 1.11 | 17% |
| Original 1.4/0.5 | 0.1058 | 59 | 3 / 1 / 2 / 7 | × 1.00 | × 1.00 | 0% |
| Pairwise 1.8/0.8 | 0.0818 | 72 | 5 / 0 / 3 / 8 | × 1.00 | × 1.00 | 0% |
| Original 3.0/0.3/0.99995 | 0.0245 | 46 | 3 / 1 / 2 / 7 | × 1.01 | × 1.04 | 29% |
| Pairwise 3.5/0.5/0.9995 | 0.0205 | 28 | 3 / 3 / 4 / 13 | × 1.05 | × 1.16 | 55% |
| Original 3.0/none/0.9999 | 0.0267 | 48 | 5 / 0 / 0 / 6 | × 1.02 | × 1.02 | 25% |
| Pairwise 3.5/0.3/0.998 | 0.0420 | 48 | 2 / 1 / 2 / 5 | × 1.00 | × 1.00 | 1% |

The share is the mass-averaged share of s²/(b+σ_b²). It ignores the nuisance profile, which is why the limit moves much less than the share suggests. **[I]** Sparse bins overlap with well-populated ones and are partly redundant.

**Missing high-weight slices [V].** One simulated event in the 200–300, 300–400, 400–500, 500–600 and 600–700 GeV slices stands for 907, 118, 25, 7.0 and 2.4 expected events. If such a slice has no survivor, the template is low and no uncertainty is assigned. The table compares each simulated yield with an extrapolation that takes slice shapes from P(S) > 0.98 and fits the survival probability against p̂T.

| Point | α | Raw | N_eff | Simulated yield | Extrapolated yield | Extrapolated share in empty slices |
|---|---|---|---|---|---|---|
| Pairwise 3.5/0.5/0.9995 | 0.15–0.25 | 8 | 5.4 | 1.9 | 3.5 (2.9–14.5) | 85% |
| | 0.25–0.35 | 44 | 7.4 | 10.3 | 18.7 (18.7–27.2) | 44% |
| | 0.35–0.50 | 755 | 66.9 | 502 | 530 | 4% |
| Pairwise 3.5/0.3/0.998 | 0.15–0.25 | 243 | 25.9 | 74 | 100 | 27% |
| | 0.25–0.35 | 1377 | 97.2 | 583 | 655 | 7% |
| | 0.35–0.50 | 13411 | 833 | 12816 | 13202 | 1% |
| Original 3.0/0.3/0.99995 | 0.15–0.25 | 403 | 19.8 | 188 | 179 | 10% |
| | 0.25–0.35 | 466 | 30.9 | 192 | 187 | 4% |
| | 0.35–0.50 | 2239 | 71.0 | 2222 | 2060 | 0% |
| Original 3.0/none/0.9999 | 0.15–0.25 | 756 | 39.5 | 282 | 284 | 6% |
| | 0.25–0.35 | 929 | 60.4 | 429 | 447 | 7% |
| | 0.35–0.50 | 4176 | 203 | 4303 | 4259 | 1% |

Ranges in brackets are the three slope assumptions; other rows quote the default. A constant survival probability, which ignores the observed p̂T dependence, gives α 0.35–0.50 yields up to twice the simulated ones and is disfavoured there.

**Conclusions.** The lowest category of pairwise 0.9995 is built only from events above p̂T 800 GeV and its background is probably low by a factor of about two or more **[V/I]**. "Non-zero content" is not a sufficient merging rule: it allows bins with one event and does not detect empty slices **[I]**. Category N_eff is not an adequate indicator on its own **[V]**.

## 5. Statistical model

Combine v10.1.0. Checked in the cards, template builder, templates, source code and workspaces.

| Item | Finding |
|---|---|
| Simulation errors included | **[V]** Yes for signal and QCD, through `* autoMCStats 10 0 1` |
| Histogram errors | **[V]** Value Σw, variance Σw². In 240 template files, values and variances match an independent recount to 10⁻⁹ relative. Rebinning sums both. No bin has zero or negative QCD content |
| Meaning of the options | **[V]** Threshold 10 effective background events. The 0 excludes signal from the threshold decision only; signal errors stay in the model. This agrees with the [Combine documentation](https://cms-analysis.github.io/HiggsAnalysis-CombinedLimit/latest/part2/bin-wise-stats/) |
| QCD N_eff > 10 in a bin | **[V]** One Gaussian parameter for the total, including the signal error |
| QCD N_eff ≤ 10 | **[V]** One parameter per process: Poisson if that process has N_eff ≤ 10, otherwise Gaussian |
| Parameters floating | **[V]** Yes, with global observables. For example 46 nuisances for pairwise 0.9995 at 1000 GeV (11 Poisson signal, 22 Poisson QCD, 5 Gaussian signal, 6 Gaussian total, luminosity, QCD normalisation) |
| Other nuisances | Luminosity 1.6% on signal and QCD, QCD normalisation 20%. No double counting found |
| Zero error | **[V]** The process or bin is skipped. A signal-empty bin has no signal nuisance |
| Floors or replacements | **[V]** None. Tiny backgrounds enter as they are |
| Categories without signal at a mass | **[V]** Removed from the card. They still constrain the shared QCD normalisation, so this is not exactly neutral: the effect on a limit is at most 8% (original 1.4/0.7) and 3% (pairwise 0.9995), and below 0.3% at the other optima (`likelihood_checks.csv`) |
| Observed data | Asimov data equal to the QCD template |

**What the model covers [I].** Fluctuations of the events that are present, including single-event bins, which get a wide Poisson constraint.

**What it does not cover.** (a) Slices with no survivors. (b) Weight spread inside a bin: the N_eff-based Poisson term uses an average weight. (c) Sculpting of the Asimov data, which follow the same fluctuation as the template. Items (a) and (c) can reward poor coverage, because losing the last heavy event lowers the background and its error together.

**Frozen comparison [V].** "Frozen" fixes every simulation-statistics parameter, signal and QCD, at nominal, and leaves the templates unchanged. Removing the `autoMCStats` line gives identical limits at the three masses checked.

| Point | Nominal J | Signal terms off | QCD terms off | All frozen | Nominal / frozen |
|---|---|---|---|---|---|
| Original 1.4/0.5 | 0.1058 | 0.0976 | 0.0821 | 0.0789 | 1.34 |
| Original 1.4/0.7 | 0.0959 | 0.0855 | 0.0746 | 0.0704 | 1.36 |
| Pairwise 1.8/0.8 | 0.0818 | 0.0787 | 0.0507 | 0.0495 | 1.65 |
| Pairwise 1.6/0.7 | 0.0737 | 0.0670 | 0.0539 | 0.0500 | 1.47 |
| Original 3.0/none/0.9999 | 0.0267 | 0.0250 | 0.0171 | 0.0164 | 1.63 |
| Original 3.0/0.3/0.99995 | 0.0245 | 0.0230 | 0.0162 | 0.0154 | 1.59 |
| Pairwise 3.5/0.3/0.998 | 0.0420 | 0.0387 | 0.0199 | 0.0190 | 2.21 |
| Pairwise 3.5/0.5/0.9995 | 0.0205 | 0.0196 | 0.0165 | 0.0158 | 1.30 |

(Figure 14, `mc_statistics_decomposition.csv`. "QCD terms off" sets QCD errors to 10⁻⁴ relative. With exactly zero QCD error Combine also drops the signal term in that bin, so that variant equals "all frozen".)

QCD statistics dominate everywhere. The comparison measures the cost of the *assigned* uncertainty. It cannot show that a template is unbiased: pairwise 0.9995 has the smallest nominal/frozen ratio and the worst coverage. A ratio test alone would therefore approve the least supported point.

## 6. Which QCD requirement?

Figures 11–13; `prescription_comparison.csv`, `leave_one_category_out.csv`, `J_versus_min_QCD_Neff.csv`. All rows require signal N_eff ≥ 25 at each mass over the fitted categories.

### 6.1 Prescriptions, with classification

| Prescription | Best original | J | Best pairwise | J | Ratio |
|---|---|---|---|---|---|
| No QCD minimum | 3.0/0.3/0.99995 | 0.0245 | 3.5/0.5/0.9995 | 0.0205 | 1.197 |
| A: each α ≥ 5 | same | 0.0245 | same | 0.0205 | 1.197 |
| A: ≥ 10 | same | 0.0245 | 3.0/none/0.999 | 0.0298 | 0.823 |
| A: ≥ 12, 15 | same | 0.0245 | 3.5/0.3/0.998 | 0.0420 | 0.584 |
| A: ≥ 20, 25 | 3.0/none/0.9999 | 0.0267 | 3.5/0.3/0.998 | 0.0420 | 0.635 |
| A: ≥ 30 | 3.0/none/0.9999 | 0.0267 | 3.5/0.6/0.998 | 0.0421 | 0.633 |
| A: ≥ 45 | 3.0/none/0.9998 | 0.0281 | 2.5/0.3/0.995 | 0.0554 | 0.508 |
| B: drop α below 10, 12, 15 | 3.0/0.3/0.99995 | 0.0245 | 3.5/0.5/0.9995, α 0.35–0.50 only | 0.0244 | 1.007 |
| B: below 20, 25, 30 | 3.0/none/0.9999 | 0.0267 | same | 0.0244 | 1.095 |
| B: below 45 | 3.0/none/0.9998 | 0.0281 | same | 0.0244 | 1.154 |
| C: merge to ≤ 50% QCD error per bin | 3.0/0.3/0.99995 | 0.0270 | 3.5/0.5/0.9995 | 0.0236 | 1.145 |
| C: ≤ 30% | 3.0/none/0.99995 | 0.0350 | same | 0.0255 | 1.373 |
| C: ≤ 20% | 3.0/0.5/0.9999 | 0.0376 | same | 0.0305 | 1.236 |
| D: nominal/frozen < 1.5 | 3.0/0.5/0.99998 | 0.0253 | same | 0.0205 | 1.234 |
| D: < 1.75, 2.0, 2.5 | 3.0/0.3/0.99995 | 0.0245 | same | 0.0205 | 1.197 |
| E: total N_eff ≥ 5 to 45 | 3.0/0.3/0.99995 | 0.0245 | same | 0.0205 | 1.197 |
| E: total ≥ 100 | 3.0/0.5/0.99995 | 0.0255 | 3.0/none/0.999 | 0.0298 | 0.856 |

D uses Combine points only. For assignment only the ratio is 1.301 without a minimum, 1.189 to 1.367 under A, 1.271 to 1.301 under B, 1.243 to 1.272 under C, and 1.301 under D and E up to 45.

| Prescription | Strength | Weakness |
|---|---|---|
| A | Simple | Vetoes a point because of a category that may not matter; the result depends strongly on a provisional number |
| B | Removes unsupported regions | Discards signal; a 500 GeV signal can lose all its bins |
| C | Acts where the likelihood is built | Changes the official binning; still blind to empty slices |
| D | Measures the actual cost | Rewards templates whose missing slices carry no error |
| E | Few arbitrary effects | Total N_eff is dominated by α 0.35–0.50 |

25 is a provisional value corresponding to a 20% relative uncertainty. It is not a CMS requirement.

### 6.2 Leave one category out

I_c = limit without the category / full limit − 1, geometric mean over masses, from Combine.

| Point | without 0.15–0.25 | without 0.25–0.35 | without 0.35–0.50 |
|---|---|---|---|
| Pairwise 3.5/0.5/0.9995 | +0.2% (N_eff 5.4) | +19% (7.4) | no limit at 500 GeV; +164% on the other ten |
| Pairwise 3.5/0.3/0.998 | +12% (25.9) | +11% (97) | +87% |
| Original 3.0/0.3/0.99995 | +10% (19.8) | +26% (30.9) | +64% |
| Original 3.0/none/0.9999 | +13% (39.5) | +18% (60.4) | +70% |

**Does pairwise 0.9995 stay competitive? [V]** Yes. Without α 0.15–0.25 its J is 0.02055, against 0.0245 for the original optimum with all categories. Using only α 0.35–0.50 (N_eff 66.9) it is 0.0244, level with the original.

**Signal support of the two pairwise points [V].** Raw signal events at 500, 600, …, 1500 GeV:

- 0.9995: 27, 90, 193, 340, 639, 989, 1344, 1513, 1710, 1709, 1643
- 0.998: 216, 599, 1339, 2508, 4239, 5990, 7433, 8285, 8778, 8962, 8694

At 0.9995 the largest single QCD event is 21%, 23% and 5% of the yield in the three categories; at 0.998 it is 9%, 4% and 1%. As a control, original 3.0/0.3/0.99995 has 13%, 13% and 5% (`tight_versus_loose_points.csv`). At 0.9995 the original J is 0.41 times the pairwise one at 500 GeV and 1.04 to 1.64 times at higher masses.

### 6.3 Is a QCD minimum needed?

**[I]** Not to account for the fluctuation of populated bins, since the likelihood does that. A check is still needed for unpopulated phase space, which the likelihood cannot see. A fixed per-category N_eff is a poor proxy for it.

**[R]** Candidate nominal prescription: signal N_eff ≥ 25 at each mass (provisional), all simulation-statistics nuisances kept, no explicit QCD minimum, minimise J, and require a **coverage check** on every fitted category that matters. The least restrictive form is:

1. Estimate the QCD yield expected from p̂T slices without survivors, using a looser threshold.
2. If it is a sizeable share of the category yield, either remove the category, with one rule for all masses and both networks, or add an uncertainty for the missing yield.
3. Accept the point only if J is stable against that step.

The share that counts as "sizeable" must be fixed before the limits are recomputed. By this check pairwise 0.9995 is not yet acceptable as built, because α 0.25–0.35 contributes 19% and has about 44% of its extrapolated yield missing. The original points pass more comfortably.

## 7. Origin of the reversal

`ranking_reversal_points.csv`, `tight_versus_loose_points.csv`, `identical_numerical_points.csv`, `qcd_extrapolation_all_points.csv`. The first file lists efficiencies, raw and effective counts and yields at every threshold.

| Effect | Evidence | Role |
|---|---|---|
| Score calibration | 1−P(S) differs by 10 to 130 times at equal QCD yield | Makes equal thresholds incomparable. No effect on J when each network is scanned finely |
| Discrimination | Signal at equal QCD yield 0.73–1.02 | Small; does not explain a factor of 1.9 |
| QCD depletion | At ΔR 3.0, DP 0.3 the lowest pairwise category falls below 25 near P(S) 0.998, the original one near 0.99995 | Triggers the requirement for pairwise |
| Scan resolution | N_eff 25.9 → 5.5 in one step | Amplifies it: the best pairwise J jumps from 0.031 to 0.042 |
| Mass shapes | One bin per category weakens the frozen limit by 2.4 (pairwise 0.9995), 5.0 (0.998), 3.5 and 3.9 (original) | Shape information matters more at looser points |
| Simulation-statistics nuisances | Nominal/frozen 1.30 at pairwise 0.9995, 2.21 at 0.998 | **Dominant** cost of moving to the looser point |

**Filled templates, no simulation-statistics terms [V].** J is 0.0217 (pairwise 0.9995), 0.0214 (pairwise 0.998), 0.0215 (original 0.99995) and 0.0221 (original 0.9999). The best eligible points give 0.0200 and 0.0207, a ratio of 1.04; the other slope assumptions give 1.04 and 0.97. Where direct templates have N_eff ≥ 100, the filled J is a median factor of 1.05 above the direct one. The shapes in α 0.35–0.50 are described poorly, so about 20% should be allowed.

**[I]** Nearly the whole step between the pairwise optima is therefore a finite-simulation effect. With enough simulation the pairwise optimum would be broad in P(S) from about 0.998 to 0.9995.

**Identical working points (diagnostic only) [V].** At 113 common numerical points with signal N_eff ≥ 25, pairwise has the lower J every time, with a median ratio of 1.69 (1.15–2.84). This mostly reflects calibration: at 3.5/0.5/0.9995 the original QCD yield is 113 times larger. It must not be quoted as an architecture gain.

## 8. Mispairing

Figures 15 and 16; `signal_pairing_by_mass.csv`, `sensitivity_by_pairing_and_peak.csv`, `classifier_efficiency_by_m4j_and_pairing.csv`, `classifier_efficiency_by_alpha_and_pairing.csv`. "Correct" means that both dijets match the generated octets.

| Mass [GeV] | Correct pairs lost below threshold, before P(S) (orig / pair) | Correct fraction in fit range before P(S) | Correct fraction after P(S) | Within 15% of the mass, after P(S) |
|---|---|---|---|---|
| 500 | 90% / 93% | 7.2% / 3.6% | 0% / 0.5% | 2% / 1% |
| 600 | 86% / 89% | 12.5% / 8.3% | 3.7% / 1.0% | 51% / 39% |
| 700 | 52% / 57% | 25.0% / 22.5% | 11.0% / 3.4% | 68% / 66% |
| 800 | 19% / 20% | 28.2% / 28.9% | 18.5% / 10.3% | 51% / 54% |
| 1000 | 4% / 3% | 25.1% / 26.9% | 17.3% / 15.2% | 30% / 32% |
| 1500 | 0.1% / 0.1% | 22.1% / 27.0% | 12.9% / 15.2% | 5% / 3% |

(Signal+QCD optima.)

- **Cause at low mass [V].** Correct pairs reconstruct slightly below the generated mass, under the thresholds. At 500 GeV, 81% (original) and 91% (pairwise) of the events left in the fit range lie more than 15% above the generated mass before the P(S) cut.
- **The classifier prefers wrong pairs [V].** This holds at fixed four-jet mass and at fixed α, so it is not only kinematics. At 700 GeV and four-jet mass 1000–1500 GeV the pairwise efficiency is 2.4% for correct and 9.3% for wrong pairs; for the original it is 5.4% and 8.8%. At 1000 GeV it holds above a four-jet mass of 1500 GeV; below that the two efficiencies are equal within a few percent for pairwise.
- **Kinematic region [V].** The P(S) cut favours α 0.35–0.50. For the pairwise point at 1000 GeV it keeps 3.6%, 6.9% and 20.0% of the signal in the three categories. The efficiency falls at high four-jet mass.
- **Where the sensitivity comes from [V, approximate likelihood].** With classification, using only correct pairs weakens the limit by about 2 to 4 at 800 GeV and above, and by 4 to 66 at 600 and 700 GeV. Using only wrong pairs weakens it by at most 1.5. For assignment only the opposite holds: correct pairs alone reproduce the limit within 8–74%, except for pairwise 1.6/0.7 at 500 GeV (a factor of 4), where one wrongly paired event in a nearly background-free bin sets the limit.
- **[I]** With classification the search is mainly an excess search in the combinatorial shape, not a resonance-peak search. The expected limits remain valid for this signal model, but they depend on the modelling of wrongly paired signal. Quoted mass resolution or peak arguments apply to the assignment-only result. No minimum purity is proposed.

## 9. Answers to the specific questions

**Statistical requirement**

1. *Is a per-α requirement justified?* Not as a hard cut. It is a reasonable warning flag.
2. *Should a sparse category invalidate a point?* Only if the category contributes to the limit and its phase space is not covered. Removing it uniformly is sufficient otherwise.
3. *Most defensible criterion?* Signal N_eff ≥ 25, full nuisances, and the coverage check in section 6.3.
4. *Does the ranking survive alternatives?* Assignment only: yes. Classification: no.
5. *Minimum computation for Sec. 5.C?* See section 10.

**Likelihood**

1. *Are simulation errors correctly incorporated?* Yes, for populated bins.
2. *Are sparse non-empty bins adequately treated?* Statistically yes, by Poisson terms. They remain sensitive to weight spread.
3. *Remaining limitations?* Empty slices, a fluctuating Asimov dataset, and removal of signal-free categories.
4. *Can the QCD minimum be omitted?* Yes, if the coverage check replaces it.
5. *What does it prevent?* Backgrounds that are too low because heavy slices have no survivors. The least restrictive guard is the coverage check.
6. *Robust conclusion on the networks?* Pairwise attention lowers the assignment-only J by 16–27%, depending on the prescription. With classification the two are compatible within the simulation and method uncertainties; the original is better at 500 GeV.

## 10. Minimum next steps [R]

1. **Fix the rule first.** Adopt section 6.3, including the size of an acceptable uncovered share, before looking at new limits.
2. **Small scan only.** Pairwise P(S) between 0.998 and 0.9998 in finer steps at ΔR 3.0, 3.5 and none, DP none, 0.3 and 0.5. Add the no-classifier points to the classification grid. The original grid needs nothing more.
3. **Binning.** Keep the Figure-9 bins, and test one predeclared minimum, for example at most 50% QCD error per bin. It changes J by 10% (original) and 15% (pairwise) and keeps the ratio at 1.15.
4. **Simulation.** Needed for a classification ranking or a precise absolute classification limit; not needed for the assignment-only ranking. The useful range is p̂T 300–700 GeV. Rough estimate: pairwise 0.9995 expects well under one simulated event in each low slice of α 0.15–0.35, so about ten times the present sample is required there.
5. **Until then,** base Sec. 5.C on the assignment-only comparison and describe classification as a supporting study without an architecture ranking.

## 11. Computation and files

**Combine jobs for this study (all small, on existing selections):** 394 nominal and 394 frozen category-removal limits, 132 with QCD errors set to zero, 132 with QCD errors at 10⁻⁴, 22 additional signal-errors-off, and 3 without `autoMCStats`. Everything else reuses existing limits or the approximate likelihood, which agrees with Combine within 0.4% on the category-removal tests.

One Combine value was discarded: original 1.4/0.5 without α 0.15–0.25 at 500 GeV hit the search boundary, and is treated as "no limit".

The CMS slice table is a recount. In 4 of 100 bins one event on a bin edge falls in the neighbouring bin compared with the official template.

`scripts/` holds the analysis and plotting code, `data/` its inputs, `figures/` the figures as PDF and PNG. Run a script from inside `scripts/`, and see [README.md](README.md) for the order.

| Figure | Content |
|---|---|
| 1, 2 | Scores: linear and −log₁₀(1−P(S)) axes, weighted and raw |
| 3, 4 | Signal by mass; QCD by p̂T slice |
| 5, 6, 7 | Cumulative efficiencies; ROC; equal-background comparison |
| 8, 9 | Scan heatmaps for three requirements |
| 10 | Final templates by slice, with signal and N_eff per bin |
| 11, 12 | J against QCD N_eff; prescriptions |
| 13, 14 | Leave one category out; simulation-statistics decomposition |
| 15, 16 | Pairing and sensitivity; mass and score by pairing |
| 17 | p̂T-slice coverage against the extrapolation |
