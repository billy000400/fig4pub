# Octet optimization diagnostics

Read [OCTET_OPTIMIZATION_DIAGNOSTICS.md](OCTET_OPTIMIZATION_DIAGNOSTICS.md) first. This is a diagnostic study; it selects no final working point.

To reproduce from the files in `data/`, run inside `scripts/`:

1. `scan_coverage.py`, `template_bins.py`, `cms_bins.py`, `score_analysis.py`, `qcd_extrapolation.py`
2. `prescriptions.py`, then `prescription_tables.py`
3. `reversal.py`, `pairing.py`, `pairing_sensitivity.py`, `likelihood_checks.py`
4. `fig_scores.py`, `fig_scan.py`, `fig_bins.py`, `fig_physics.py`

`common.py` and `likelihood.py` are shared modules. The scripts also read `../octet_final_optimization/octet_final_working_points.csv`. Files named `scripts/_*.pkl` are local caches.
