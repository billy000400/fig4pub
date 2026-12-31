# Frozen prescription and candidate grid

Written 2026-12-31T06:02:32Z, before any candidate of the refined grid was evaluated. The earlier scan was already known.

## Prescription

1. Signal N_eff ≥ 25 at every mass, summed over the three fitted α categories. N_eff = (Σw)²/Σw².
2. No minimum on QCD N_eff, per category or in total.
3. All simulation-statistics nuisances, signal and QCD, stay in the nominal Combine likelihood.
4. Each of the four strategies is optimized on its own by minimizing J = exp[(1/11) Σ_m ln σ95_expected(m)] over 500–1500 GeV in steps of 100 GeV.
5. The CMS baseline is used only for the comparison after the selection.

Nothing else enters the selection: no purity, coverage, monotonicity, win-count or nominal/frozen condition, and no reference to which architecture is better.

## Technical requirements (unchanged)

- Every α category has a non-empty QCD template; otherwise the official card builder stops.
- Valid Combine limits at all 11 masses: five ordered quantiles, none at the limit of the scanned range (0 < r < 100).
- Selection uses Combine values of J. The approximate likelihood is only for screening. Every candidate whose approximate J is within 5% of the best Combine J of its strategy is run in Combine, as are the neighbours of each optimum.
- Exact ties in J (relative difference < 1e-12): larger ΔR, then lower DP, then lower P(S).

## Candidates, identical for both architectures

- All 1052 configurations evaluated earlier (526 per architecture).
- Refined classification grid, full product: ΔR 2.5, 3.0, 3.5, none; DP none, 0.3, 0.5, 0.6; P(S) 0.9982, 0.9984, 0.9986, 0.9988, 0.9991, 0.9992, 0.9993, 0.9994, 0.99955, 0.9996, 0.99965, 0.9997, 0.99975, 0.99985, 0.999925, 0.999975.
- Assignment only: DP 0.85, 0.90, 0.95 at ΔR 1.4, 1.6, 1.8, 2.0, 2.2, 2.5; and the combinations missing from the earlier product, plus ΔR 3.5 and none, with DP none, 0.3, 0.5, 0.6, 0.7, 0.8.
- Every assignment-only selection is also a candidate of the classification optimization ("no P(S) cut"), so J(classification) ≤ J(assignment only) must hold for each architecture.

## Boundary rule

If the best eligible point of a strategy, for either architecture, lies on the edge of the tested values of ΔR, DP or P(S), and the next value is technically buildable, one further local extension is made, with the same candidates for both architectures. There is at most one such extension per strategy type.

## Order of work

The selected points are saved in `refined_nominal_working_points.csv` before the robustness checks and are not changed afterwards.
