# Suggested text for Section 5.C

> **Draft, not a final choice.** Written before the diagnostic study in [`../octet_optimization_diagnostics`](../octet_optimization_diagnostics/OCTET_OPTIMIZATION_DIAGNOSTICS.md). The working points are provisional.

Choose version A (recommended) or add the optional classification paragraph. Numbers are from `octet_final_limits.csv` and `octet_precision_scan.csv`.

## Working-point selection

> For each strategy we select a single working point, common to all resonance masses, by minimizing the geometric mean of the median expected 95% CL upper limits on σ×B over the eleven simulated masses between 500 and 1500 GeV. The limits include the statistical uncertainties of the simulated samples. Both architectures are scanned over the same grid. To avoid working points supported by too few simulated events, we require an effective number of simulated events N_eff = (Σw)²/Σw² of at least 25, corresponding to a relative statistical uncertainty of at most 20%, for the signal at every mass and for the QCD background in each of the three α categories. This is an analysis-specific choice. The procedure was developed retrospectively: an earlier scan of part of the grid was available when it was defined, and the background requirement was adopted after we found that a requirement on the signal alone admits working points with depleted background templates. The final grid was then evaluated with fixed rules.

## Assignment-only results

> The selected working points are ΔR < 1.4 and detection probability above 0.5 for the original architecture, and ΔR < 1.8 and detection probability above 0.8 for the pairwise architecture. Averaged geometrically over mass, the expected limits improve on the geometric pairing baseline by factors of 1.30 and 1.68, respectively. The pairwise architecture improves on the original one by a factor of 1.29, and by 1.33 when both use the same working point. This factor stays between 1.23 and 1.37 for all statistical-precision requirements that we tested. The baseline remains more sensitive at 500 GeV than both networks, and at 600 GeV than the original architecture. At low mass the two architectures differ mainly in the rejection of QCD background, and the size of the difference is limited by the number of simulated events.

## Optional: event classification

> Adding the event-classification output improves the expected limits further for both architectures. The optimum lies at very high classification scores, where few simulated QCD events remain, and the relative performance of the two architectures depends on the required background precision. We therefore quote these results as an indication of the potential gain and do not rank the architectures in this configuration. At 500 GeV the selected signal events are almost entirely incorrectly paired, so the corresponding limit should not be interpreted as sensitivity to a reconstructed resonance.

If numbers are wanted: at ΔR < 3.0, no detection-probability cut and P(S) > 0.9999 (original), and ΔR < 3.5, detection probability above 0.3 and P(S) > 0.998 (pairwise), the gains over the baseline are 5.2 and 3.3.

## Limitation sentence

> These projections rely on simulated background templates of finite size. Without the simulation statistical uncertainties the improvement of the original architecture over the baseline in the assignment-only configuration vanishes (0.99), while that of the pairwise architecture remains (1.58).

## Do not write

- That N_eff ≥ 25 is an official or standard CMS requirement.
- That the working points were fixed before the results were known.
- That pairwise attention is better, or worse, than the original architecture when classification is used.
- That the SPA-Net strategies beat the baseline at every mass in the assignment-only configuration.
- That the earlier factor 1.30 at 1.4/0.7 and 1.6/0.7 is robust: part of it comes from one simulated signal event at 500 GeV.
