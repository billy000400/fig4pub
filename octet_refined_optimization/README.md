# Octet refined optimization

Start with [OCTET_REFINED_OPTIMIZATION.md](OCTET_REFINED_OPTIMIZATION.md). The prescription fixed before the evaluation is [PROTOCOL.md](PROTOCOL.md). Draft text for the paper is [SECTION_5C_DRAFT.tex](SECTION_5C_DRAFT.tex).

Units: masses and p̂T in GeV, limits and J in pb, yields for 355 fb⁻¹. `none`: no requirement. `J_ratio`, `*_ratio_*`: variant / nominal. `impact_*`, `*change*`: variant / nominal − 1.

| File | Content |
|---|---|
| `refined_nominal_working_points.csv` | The four selected points, J, N_eff, limits at 11 masses |
| `all_working_points.csv` | All 1638 candidates: eligibility, reason for rejection, reliability note, Combine and approximate J |
| `prescription_comparison.csv` | Configurations A, B and C |
| `signal_statistics_and_limits.csv` | Limits, signal counts, efficiencies and yields by method and mass |
| `limit_ratios_by_mass.csv` | Improvements at each mass, for the main scenarios |
| `qcd_slice_samples.csv` | Cross section, filter efficiency, available and preselected events by slice |
| `qcd_slice_coverage.csv` | Slice × α category: counts, weights, N_eff, fractions, binomial bounds |
| `qcd_statistics_by_alpha.csv`, `qcd_statistics_by_mass_bin.csv`, `qcd_bin_population_summary.csv` | The same by category and by final bin |
| `robustness_summary.csv`, `robustness_limits_all_variants.csv` | J and ratios of every test; the limits behind them (Combine) |
| `mc_statistics_comparison.csv` | Nominal, signal term off, QCD term negligible, all frozen |
| `leave_one_alpha_out.csv`, `zero_signal_category_treatment.csv` | Category tests |
| `alternative_binning.csv` | Bins with QCD N_eff ≥ 4 |
| `missing_slice_limits.csv`, `missing_slice_bounds_by_category.csv`, `extrapolation_validation.csv`, `filled_background_landscape.csv` | Empty-slice tests |
| `single_event_removal.csv`, `single_event_removal_combine.csv`, `single_event_summary.csv`, `signal_event_removal.csv`, `sensitive_bins.csv` | Single-event and single-bin tests |
| `low_mass_pairing.csv`, `mass_shape_correct_wrong.csv` | Correct and incorrect pairings |
| `near_optimum_configurations.csv`, `stability_summary.csv`, `one_dimensional_scans.csv`, `fine_threshold_scan.csv` | Stability of the optima |
| `qcd_simulation_need.csv` | Estimated need for more QCD events |
| `data/` | Counts of the new grid and of the fine threshold scan, Combine limits, approximate J |

In `missing_slice_limits.csv`, `fill_*` and `bound95_*` add the yield with the statistical error of that slice; `fillsim_*` and `boundsim95_*` add the yield only.

**Figures.** `pub_*` are candidates for the paper. `exp_*` are diagnostics. Lines join computed points and are not smoothed.

## Reproduction

Run inside `scripts/`. The scripts also read `../octet_optimization_diagnostics/` and `../octet_final_optimization/`. Steps marked * need Combine; their results are already stored here.

```
python3 screen.py                         # approximate J, list of candidates for Combine
python3 nominal.py build <dir>/s          # * cards; then: nominal.py ingest <raw.csv>
python3 nominal.py select refined_nominal_working_points.csv
python3 tables.py && python3 coverage.py && python3 pairing_wp.py && python3 influence.py
python3 variants.py build <dir>/s         # * cards; also build_events; then: variants.py ingest <raw.csv>
python3 signal_event.py                   # * then: build <dir>/s, ingest <raw.csv>
python3 robustness_tables.py && python3 summary_tables.py
python3 bounds.py && python3 extrap_check.py && python3 filled_landscape.py && python3 fine_threshold.py && python3 simulation_need.py
python3 figures.py
```

`<raw.csv>` has the columns set, mode, mass, five expected quantiles of the signal strength, number of quantiles.
