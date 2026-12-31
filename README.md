# fig4pub — provenance

Figures collected for publication/presentation, with the exact command, model and
input files that produced each one. Assembled 2026-12-18 (UTC 2026-12-19). Updated the same day: the CMS-format
Brazil-band limit figures were added and the directory was renamed
`figures4pub` -> `fig4pub`.

Everything here is **expected / blind**: there are no collision data in any
sensitivity figure. The only measured data that appear anywhere are the published
CMS points in the background-validation figures.

| file | what it shows |
|---|---|
| `octet_assignment_{purity,efficiency}_vs_mass.pdf` | **Supporting study.** Octet jet-assignment purity & efficiency vs mass — CMS geometric pairing vs the two SPA-Net detection-probability readouts. The multiplicity procedure comes from the earlier JHEP paper and is not this paper's methodological novelty |
| `octet_resonance_efficiency_vs_mass.pdf` | **Sec. 4.A, left panel.** Resonance-level efficiency vs mass: the fraction of reconstructible octet scalars correctly reconstructed, for CMS geometric pairing vs SPA-Net (original attention) vs SPA-Net (pairwise attention) |
| `octet_event_efficiency_vs_mass.pdf` | **Sec. 4.A, right panel.** Event-level efficiency vs mass: of the events with two reconstructible scalars, the fraction in which both are correctly reconstructed. Same three methods. Matched to the left panel in every dimension |
| `octet_assignment_{purity,efficiency}_vs_mass_three_methods.pdf` | **LEVEL 1, the primary Sec. 4.A comparison.** Octet jet-assignment purity & efficiency vs mass for CMS geometric pairing vs SPA-Net (original attention) vs SPA-Net (pairwise attention), two dijet candidates per event for all three |
| `octet_assignment_{purity,efficiency}_vs_mass_vanilla_vs_pairwise.pdf` | **Byte-identical alias** of the `_three_methods` pair above, kept because `main.tex` still includes this name. `_three_methods` is the preferred name |
| `octet_limit_assignment_only_spanet_vs_cms.pdf` | **LEVEL 3, assignment-only comparison.** Both pairing methods in one CMS-format Brazil-band panel. The component study, *not* the primary sensitivity result; the complete SPA-Net strategy including event classification is `octet_limit_with_classifier_spanet_vs_cms.pdf` |
| `octet_limit_assignment_only_spanet.pdf` | The SPANet arm alone, with its own bands |
| `octet_limit_assignment_only_cms_pairing.pdf` | The CMS geometric pairing alone, with its own bands |
| `octet_limit_with_classifier_spanet_vs_cms.pdf` | The same, for the working point that **does** use the SPANet classification head |
| `octet_limit_architecture_assignment_only.pdf` | **LEVEL 3, architecture comparison, assignment only.** CMS geometric pairing vs SPA-Net original attention vs SPA-Net pairwise attention, each at its own working point. Geometric mean of limit(CMS)/limit(SPA-Net) over the 11 masses: **1.436** (original, stronger at 9/11) and **1.868** (pairwise, 11/11); pairwise over original **1.301**. Reach 752 / 958 / 960 GeV. New name, added 2026-12-29; nothing it replaces |
| `octet_limit_architecture_with_classification.pdf` | **LEVEL 3, architecture comparison, with the event-classification head.** Same three strategies. Geometric means **2.561** (original, 10/11) and **2.772** (pairwise, 11/11); pairwise over original **1.082**. Reach 752 / 1203 / 1143 GeV. The CMS baseline has no event-level tagger, so this branch compares the two SPA-Net curves with each other, not with the baseline |
| `octet_limit_architecture_*_same_wp.pdf` | **Control for the two above.** Both architectures read at one and the same selection (assignment: dR < 1.6, DP > 0.7; classifier: dR < 2.0, DP > 0.7, P(S) > 0.99 — the pairwise arm's published points), so only the network differs. Pairwise over original **1.347** and **1.308** |
| `OCTET_ARCHITECTURE_SENSITIVITY.md` | Per-mass limit tables, ratios, the working-point selection rule, model provenance and the caveats behind the four figures above. Every number in it is computed from the four CSVs beside it |
| `gluino_resonance_efficiency_vs_mass.pdf` | **LEVEL 1, trijet benchmark. Sec. 4.B left panel.** Fraction of reconstructible gluinos correctly reconstructed, against gluino mass, for four methods: mass asymmetry A_m, Dalitz distance D2, SPA-Net original attention, SPA-Net pairwise attention. Two trijet candidates per event for every method |
| `gluino_event_efficiency_vs_mass.pdf` | **LEVEL 1, trijet benchmark. Sec. 4.B right panel.** Fraction of events with two reconstructible gluinos in which both are correctly reconstructed, same four methods, same events |
| `gluino_assignment_{purity,efficiency}_vs_mass.pdf` | **SUPERSEDED 2026-12-29**, moved to `_superseded_20261229/`. They used the 500-1500 GeV models and, worse, the *dijet* preselection; and their two SPA-Net curves differed in training set, not architecture |
| `background_validation_alpha_*.pdf` | **Sec. 5.B.** QCD MC at **13 TeV** vs the published CMS dijet-search spectrum (13 TeV data), three alpha categories. Replaced 2026-12-29; the earlier 14 TeV versions are in `_superseded_20261229/`. Full report: `QCD_BACKGROUND_VALIDATION.md` |

**Publication style.** Every figure regenerated from 2026-12-25 onward is drawn
through `/maad-vol/hhh_analysis/src/analysis/publication_style.py`, which owns the
canvas size, typography, colours, markers, ticks, legend and PDF export for the
whole paper. It reproduces the *visual grammar* of CMS figures (Helvetica-metric
sans via TeX Gyre Heros, inward major and minor ticks mirrored on all four spines,
no plot title, annotation block inside the axes) and **never draws a CMS
endorsement label** — no logo, no "CMS", no "Preliminary", no "Simulation". This is
an independent phenomenological study on simulated events. Fonts are embedded and
no Type 3 font is produced.

**This directory holds only the PDFs and this README.** Nothing is duplicated here:
each section below gives the canonical path, on this volume, of the data file the
figure was drawn from and of the script that produced it.

---

## Octet jet assignment purity and efficiency vs mass

**Files:** `octet_assignment_purity_vs_mass.pdf`,
`octet_assignment_efficiency_vs_mass.pdf`
The original raster output of the same two figures is kept at
`/maad-vol/hhh_analysis/maad_plots/jet_assignment_eff_pur/ak4_run3_presel_pairwise/after_preselection/summary/{purity,efficiency}_vs_mass.png`.

**Curves**
- `CMS (min Sigma|Delta R - 0.8|, 4 leading jets)` — the geometric pairing of arXiv:2206.09997
- `SPANet (pairs from detection prob.)` — a dijet is emitted only when its detection probability passes
- `SPANet (both pairs always)` — both dijets are always emitted, so the denominator matches CMS

**Produced by** `/maad-vol/hhh_analysis/src/analysis/maad/jet_assignment_eff_pur_after_preselection.py`
(run 2026-10-26), output at
`/maad-vol/hhh_analysis/maad_plots/jet_assignment_eff_pur/ak4_run3_presel_pairwise/after_preselection/`

| | |
|---|---|
| model | `ak4_run3_presel_pairwise` (pairwise attention) |
| checkpoint | `logs/combined_ak4_run3_qcd_octet_pairwise_balanced/version_1`, epoch 105 |
| signal predictions | `/maad-vol/spanet_predictions/ak4_run3_combined_presel_pairwise_on_octet` |
| truth | `/maad-vol/mathias/combined_ak4_run3_eval/inputs/octet_ak4_run3_test_with_class` |
| preselection | HLT (HT > 1050 GeV **or** AK8 pT > 550 GeV), >= 4 jets with pT > 80 GeV and abs(eta) < 2.5 |
| definitions | `src/analysis/utils.calc_pur` / `calc_eff` on lookup tables from `src/analysis/resolved.parse_resolved_w_target_from_event` |

**IMPORTANT — these two PDFs were regenerated, not taken from the original run.**
The 2026-10-26 run wrote **PNG only**. The PDFs here were re-plotted from that run's
own `eff_pur_summary.csv` by `/maad-vol/hhh_analysis/maad_plots/jet_assignment_eff_pur/ak4_run3_presel_pairwise/after_preselection/regenerate_summary_pdf.py`,
using the method labels stored in that run's `configuration.json` and the asymmetric
error bars from the `*_low` / `*_high` columns. Both inputs are in `/maad-vol/hhh_analysis/maad_plots/jet_assignment_eff_pur/ak4_run3_presel_pairwise/after_preselection/`. The regenerated figures were checked against the
original PNGs and agree. The underlying numbers are untouched; only the rendering
is new. To get a true vector original instead, re-run the generating script above.

**Note on the curve set.** Both SPANet curves here come from the *same* pairwise
model and differ only in readout, so this figure is **not** an architecture
comparison. For vanilla vs pairwise SPANet see
`octet_assignment_{purity,efficiency}_vs_mass_vanilla_vs_pairwise.pdf` and the
section below.

---

## LEVEL 1 — Octet jet assignment: CMS vs SPA-Net vs pairwise SPA-Net

**Files:** `octet_assignment_purity_vs_mass_three_methods.pdf`,
`octet_assignment_efficiency_vs_mass_three_methods.pdf`
Restyled and re-validated 2026-12-25 (first built 2026-12-18); outputs and
`configuration.json` at
`/maad-vol/hhh_analysis/maad_plots/jet_assignment_eff_pur/three_models_vanilla_vs_pairwise/after_preselection/`.

**This is the primary comparison of Sec. 4.A.** Three curves: the CMS geometric
pairing, SPA-Net with the original attention, and SPA-Net with pairwise attention.
**All three reconstruct exactly two dijet candidates in every preselected event**,
so no detection-probability candidate rejection, no reconstruction-dependent event
selection and no event-classification requirement enters. The denominators of both
metrics are identical for the three methods and the only thing that varies is which
jets are paired.

The superseded `_vanilla_vs_pairwise.pdf` pair carries the *same numbers* in the
pre-`publication_style` rendering.

### Why it is a fair comparison

| | |
|---|---|
| training options | the two runs differ in **exactly one** option, `use_pairwise_interactions` (0 vs 1). Same `training_file`, `testing_file`, `event_info_file`, `train_validation_split` = 0.95, `epochs` = 500, `num_attention_heads` = 6, everything else |
| checkpoints | each model's **own best-validation** checkpoint: vanilla `combined_ak4_run3_qcd_octet_balanced/version_0`, epoch 84, val jet accuracy 0.463 (best of 0.463 / 0.459 / 0.460 over its three versions); pairwise `combined_ak4_run3_qcd_octet_pairwise_balanced/version_1`, epoch 105, 0.495 (best of 0.492 / 0.495 / 0.494) |
| inference | both run on 2026-10-13 in the same session, same 11 octet test files, same order. Logs, naming the checkpoint on their first line: `/maad-vol/mathias/combined_ak4_run3_eval/predict_presel_vanilla.log` and `predict_presel_pairwise.log` |
| inputs | identical row counts at all 11 masses, and byte-identical `Jets/pt`, `Jets/eta`, `Jets/phi` |
| readout | **the same for both**: "both pairs always", so the denominator also matches the CMS baseline's. The detection-probability readout is not used here, because its threshold would confound the architecture difference |
| cross-check | the CMS baseline was recomputed from the vanilla predictions and came out **byte-identical** to the one from the pairwise run, at all 11 masses. The plotting script re-checks this and aborts if it ever fails |

### Produced by

`jet_assignment_eff_pur_after_preselection.py` run a second time with the vanilla
predictions substituted:

```bash
cd /maad-vol/hhh_analysis && python -m src.analysis.maad.jet_assignment_eff_pur_after_preselection \
  --model ak4_run3_presel_pairwise \
  --signal-pred-dir /maad-vol/spanet_predictions/ak4_run3_combined_presel_vanilla_on_octet \
  --truth-dir /maad-vol/mathias/combined_ak4_run3_eval/inputs/octet_ak4_run3_test_with_class \
  --formats png pdf
```

then merged into one figure by `plot_three_models.py`, kept next to the outputs in
the directory above. Uncertainties are 68% Clopper-Pearson.

### Result

Pairwise attention is ahead of plain attention at **all 11 masses**, in both
purity and efficiency.

| m_S [GeV] | purity: CMS / vanilla / pairwise | efficiency: CMS / vanilla / pairwise |
|---|---|---|
| 500 | 0.209 / 0.186 / 0.213 | 0.285 / 0.255 / 0.291 |
| 700 | 0.126 / 0.291 / 0.319 | 0.177 / 0.409 / 0.449 |
| 1000 | 0.102 / 0.341 / 0.362 | 0.144 / 0.485 / 0.515 |
| 1300 | 0.088 / 0.389 / 0.416 | 0.125 / 0.551 / 0.589 |
| 1500 | 0.082 / 0.373 / 0.401 | 0.116 / 0.529 / 0.568 |

**Report this honestly: at 500 GeV the vanilla model is *worse than the CMS
geometric pairing*** in both purity (0.186 vs 0.209) and efficiency (0.255 vs
0.285); only the pairwise model gets ahead there, and only barely. The SPANet
advantage at the lowest mass is thin and belongs to the pairwise architecture.
From 600 GeV upward both SPANet models beat CMS by a wide margin, and the gap
grows with mass because the CMS geometric pairing degrades while SPANet improves.

The relative pairwise-over-vanilla gain in purity runs from about +4% at 1400 GeV
to about +14% at 500 GeV; in efficiency, roughly +7% to +14%.

---

## Octet sensitivity, SPANet assignment only vs CMS — the fits

**This section holds no figures of its own.** It documents the fits behind the
Brazil-band figures in the next section. The earlier two-curve comparison PDFs,
`octet_sensitivity_spanet_vs_cms.pdf` and `octet_sensitivity_limit_ratio.pdf`, were
**removed on 2026-12-18**, superseded by the CMS-format figures; the originals are
still on uaf-2 at
`~/maad_datacards/sets/<set>/results/{limit_comparison,limit_ratio}.pdf`.

The limits are 95% CL **expected** upper limits on sigma x B in pb; where a curve
crosses the generated sigma x B is the exclusion reach.

**Card set** `ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7`
- on uaf-2: `~/maad_datacards/sets/<set>/`
- on this volume: `/maad-vol/maad_datacards/sets/<set>/`
- full provenance: `metadata/config.json` inside that set (both copies)

**Selection.** SPANet arm: assignment only, both within-dijet `dR < 1.6`,
`min(detection score) > 0.7`, **no** `|dEta(D1,D2)|` cut, **no** mass-asymmetry cut,
and the classification head deliberately unused. CMS arm: the frozen baseline —
geometric pairing, `dR < 2.0`, `|dEta| < 1.1`, asymmetry `< 0.10`. Both arms are
computed from the **same rows of the same prediction files**, so no sample or
normalisation difference can leak into the comparison.

**Background.** Weighted QCD MC, 20 exclusive pt-hat samples, 10 prediction groups
(1 eval + 9 extra 2M-per-bin groups), 242,998,606 rows read, identical for both arms.
Per-bin MC statistics enter through `autoMCStats 10 0 1` (include-signal = 0).
Two inclusive samples (`pthatmin_20_pthatmax_-1`, `pthatmin_200_pthatmax_-1`) are
excluded to avoid double counting. No smooth parameterisation is fitted.

**Fit.** `combine -M AsymptoticLimits -t -1 --expectSignal 0 --run blind`, `RMAX=100`,
one datacard per mass holding the alpha categories as separate channels in a joint
likelihood (shared POI `r`; `lumi_13p6TeV` lnN 1.016 and `qcd_norm` lnN 1.20
correlated across channels). `r = 1` is the generated cross section.
L = 355 /fb at 13.6 TeV is an **assumption**, flagged in the card header.

**Result.** Geometric mean of CMS/SPANet over the 11 masses = **1.868**, SPANet
stronger at **11/11** masses. Exclusion reach 752 -> **960 GeV**. Freezing the
MC-stat nuisances (`--freezeParameters 'rgx{prop_bin.*}'`) gives 1.562, still 11/11,
so about 84% of the margin survives with the MC error removed.

**Caveat.** At this working point the `alpha_0p35_0p50` channel has exactly zero
signal at 7 of 11 masses and was dropped by `trim_card.py` (a zero-signal channel is
`r`-independent, and Combine otherwise aborts with `Null norm`). Those masses are
therefore a 2-channel SPANet arm against a 3-channel CMS arm. Disclose this.

---

## Octet expected limit, CMS-format Brazil-band figures

**Files**

| file | working point | bands | median curves |
|---|---|---|---|
| `octet_limit_assignment_only_spanet_vs_cms.pdf` | assignment only | SPANet | SPANet **and** CMS pairing |
| `octet_limit_assignment_only_spanet.pdf` | assignment only | SPANet | SPANet |
| `octet_limit_assignment_only_cms_pairing.pdf` | assignment only | CMS pairing | CMS pairing |
| `octet_limit_with_classifier_spanet_vs_cms.pdf` | **classification score used** | SPANet | SPANet **and** CMS pairing |

### Unified format

All four were redrawn on 2026-12-18 to share one format, so curves can be read
**across** figures and not only within one:

| | |
|---|---|
| x axis | `m_S [GeV]`, fixed range **500-1500 GeV** (not TeV) |
| y axis | `95% CL sigma B [pb]`, log, fixed range **1e-3 to 6 pb** |
| bands | 95% expected (yellow), 68% expected (green) — they belong to the **band method** only |
| curves | band method dashed black; overlaid method blue dash-dot; generated cross section a solid red "theory" line |
| labels | **Delphes** *Simulation*, 355 fb^-1 (13.6 TeV) |

The y range is fixed rather than data-driven, which is what makes the figures
comparable; the plotting script prints a warning and says so if a band would be
clipped by it. Nothing was clipped in any of these four.

**No observed limit** appears on any of them: the fits were run blind, so Combine
wrote only the five expected quantiles (0.025, 0.16, 0.5, 0.84, 0.975) and no
`quantileExpected = -1` entry.

### Produced by

`plot_brazil.py`, which imports `plot_limits_pr1.py` for the quantile reading and
the card-driven r -> sigma x B conversion, so it cannot disagree with it:

```bash
python3 plot_brazil.py --bundle <set> --outdir <out> --name <stem> \
  --band spanet --line cms_dr          # combined
python3 plot_brazil.py --bundle <set> --outdir <out> --name <stem> --band spanet
python3 plot_brazil.py --bundle <set> --outdir <out> --name <stem> \
  --band cms_dr --band-label "CMS pairing"
```

**The r -> sigma x B conversion is not assumed.** For each mass the signal template
integral of the card is divided by lumi x filter efficiency x the selected fraction
of the test split, with raw entry counts from `tables/yields.csv`. In every set used
here r = 1 came out exactly equal to the generated sigma x B, so the y axis is the
physical cross section and the theory line is where r = 1.

`mplhep` is not installed on uaf-2 and there is no `uv` there, so each bundle
(cards, shapes, `metadata/`, `tables/`, `results/`; about 6-11 MB) was copied to a
scratch directory and the plotting itself was run off-cluster.

### The two working points

| | assignment only | with classifier |
|---|---|---|
| card set | `ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7` | `ak4_run3_presel_pairwise_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p99` |
| SPANet selection | assignment only, within-dijet dR < 1.6, min detection prob > 0.7 | assignment **plus** classification score log(P_octet/P_QCD) > 4.59512, within-dijet dR < 2.0, min detection prob > 0.7 |
| classification head | **not used** | **used** |
| SPANet median at 500 GeV | 0.673 pb | 0.698 pb |
| SPANet median at 1500 GeV | 0.0139 pb | 0.00634 pb |
| SPANet exclusion reach | **960 GeV** | **1058 GeV** |
| CMS pairing reach | 752 GeV | 752 GeV (same frozen baseline) |

Both share the identical frozen CMS baseline, which is why its curve is the same in
both figures — a useful consistency check when reading them side by side.

**The main study deliberately excludes the classification head**, so
`octet_limit_assignment_only_*` are the figures that back its claims. The
with-classifier figure is kept to show what the head buys (reach 960 -> 1058 GeV),
not as a result of the assignment-only study. Do not mix them in one claim.

**Provenance caveat on the with-classifier figure.** It was requested from a
rendering whose source file was not on uaf-2 and whose generating script is not in
`$HOME` there, so the card set was identified by matching the plotted curve rather
than from a record: SPANet median 0.698 pb at 500 GeV and 0.00634 pb at 1500 GeV,
against 0.724 / 0.00761 for the nearest alternative
(`..._clsscore_no_deta_asym_dr1p8_det0p7_cls0p99`). The figure here is a fresh draw
from the named set, so it is internally correct whatever the original was; if the
original came from a different set, this figure should be regenerated from that one.

### Crossings

Computed by `plot_brazil.py` from the plotted curves themselves, and equal to what
`reach.py` tabulated from the same fits — an independent check of the conversion:
assignment-only SPANet **960 GeV**, with-classifier SPANet **1058 GeV**, CMS pairing
**752 GeV**.

The `alpha_0p35_0p50` caveat of the previous section applies to the assignment-only
figures: they are drawn from the same fits.

---

## Gluino jet assignment purity and efficiency vs mass (SUPERSEDED 2026-12-29)

> **Superseded.** These two figures were replaced on 2026-12-29 by
> `gluino_resonance_efficiency_vs_mass.pdf` and
> `gluino_event_efficiency_vs_mass.pdf`; see the Sec. 4.B section at the end of
> this file. The PDFs are kept at `_superseded_20261229/`. Three things were
> wrong with them for the manuscript: the models were the 500-1500 GeV
> production, not the 21-point 500-2500 GeV one; the evaluation layered the
> **dijet** preselection of CMS-EXO-21-010 on top of the trijet test file,
> giving neither selection; and their two SPA-Net curves differed in training
> set rather than in architecture, so they were not an attention comparison.
> The description below is kept as the record of what they were.

**Files:** `gluino_assignment_purity_vs_mass.pdf`,
`gluino_assignment_efficiency_vs_mass.pdf`

Sources:
`/maad-vol/hhh_analysis/maad_plots/gluino_jet_assignment_eff_pur/gluino_{purity,efficiency}_vs_mass_spanet_both_with_chi2_d2_after_preselection.pdf`
(run 2026-12-04; logs `run.log`, `run_am.log`, `run_d2.log` in that directory)

**Produced by** `python -m src.analysis.maad.gluino.jet_assignment_eff_pur_after_preselection_gluino`

**Curves** (`g -> qqq`, both triplets always, after preselection)
- `SPANet with JMHA, trained after preselection` — `ak4_gluino_run3_presel_500_1500_pairwise`
- `SPANet with JMHA, trained on all events` — `ak4_gluino_run3_full_500_1500_pairwise`
- `Mass asymmetry A_m (6 leading jets)` — the mass-agnostic chi2 pairing (key `chi2_mass_agnostic`)
- `Dalitz D2_[3,2] (6 leading jets)`

Mean values per mass are in `/maad-vol/hhh_analysis/maad_plots/gluino_jet_assignment_eff_pur/gluino_avg_eff_pur_after_preselection.json`.

**Caveat, same as for the octet figures.** The two SPANet curves are both the JMHA (pairwise)
architecture and differ only in **training set**, not in architecture. There is no
vanilla-SPANet gluino model on the volume, so a true "SPANet vs pairwise SPANet"
gluino figure does not exist and cannot be made from what is stored.

A three-curve variant without the Dalitz baseline is available at
`.../three_methods/ak4_gluino_run3_presel_500_1500_pairwise/after_preselection/{purity,efficiency}_vs_mass.pdf`
(one SPANet + A_m + D2).

---

## Background validation against the CMS dijet search

**Files:** `background_validation_alpha_{0p15_0p25,0p25_0p35,0p35_0p50}.pdf`

> **Replaced 2026-12-29.** The simulation is now at **13 TeV**, the energy of the
> CMS Run 2 data it is compared with. The earlier PDFs used a **14 TeV** sample
> (`/maad-vol/data/qcd_ak4`); they are kept at `_superseded_20261229/` and their
> simulation/data ratios must not be quoted. The projected sensitivity uses
> separate 13.6 TeV samples and is not affected.

Integrated simulation/data, absolute normalization, simulation statistics only:
**0.99 +- 0.01**, **1.21 +- 0.03**, **1.06 +- 0.11** for low, middle and high alpha.
The middle-alpha excess is not a simulation fluctuation and its cause is unknown.
Details, per-bin values and suggested caption: `QCD_BACKGROUND_VALIDATION.md`.

Source: `~/qcd13_validation/` on uaf-2 (`run13.py`, `scripts/merge13.py`,
`scripts/plot13.py`, `tables/`; run 2026-12-29). The selection code is the unchanged
`background_validation.py`. The 14 TeV run is at
`/maad-vol/hhh_analysis/maad_plots/background_validation_ak4/` (run 2026-09-24).

Orange histogram = our QCD multijet MC. Black points = the **published CMS
measurement**, read from `/maad-vol/data/CMS-EXO-21-010/figure_9.json`
(cross-section in pb/TeV with total uncertainty). This is the one figure here that
contains real data.

| | |
|---|---|
| QCD input | `qcd_ak4_run2` (13 TeV, 4.0 M generated per bin), 20 exclusive pt-hat samples |
| header | `Delphes simulation`, `sqrt(s) = 13 TeV` |
| excluded | any `qcd_pthatmin_20.0_pthatmax_-1.0`, `qcd_pthatmin_200.0_pthatmax_-1.0` (inclusive, would double count) |
| event weight | `sigma_pb * filter_efficiency * k / N_stored`, with `k = 1.0` (no k-factor applied) |
| jets | pre-reconstructed `INPUTS/Jets` AK4 (anti-kT R = 0.4) |
| trigger | applied: HT > 1050 GeV (jets pT > 30, abs(eta) < 3) **or** leading AK8 pT > 550 GeV, before the offline jet cut |
| observable | `m_2j = (m_1 + m_2)/2`, Figure-9 variable-width binning from HEPData |
| categories | alpha in (0.15,0.25) above 350 GeV, (0.25,0.35) above 530 GeV, (0.35,0.50) above 610 GeV |
| axes | log-log, pb/TeV |

`target_or_model_information_used = false` in the config: this validation uses no
SPANet output at all. It tests the sample and the weighting, not the assignment.

A `background_validation_ak4_notrigger` variant exists next to the 14 TeV run,
for the no-HLT cross-check (14 TeV sample).

---

## Reproducing

The assignment figures come from scripts in `/maad-vol/hhh_analysis` and need only this
volume. The 13 TeV background validation runs on uaf-2 (`~/qcd13_validation/`), where
its input sample lives. The sensitivity figures need Combine and currently live on uaf-2
(`~/maad_datacards/`, helper scripts `run_set.sh`, `freeze.sh`, `trim_card.py`,
`getlim2.py`, `reach.py`, `mkplots.sh` in `$HOME`); the card set itself is mirrored
on this volume.

Two things to know before re-running anything on NRP: the cluster silently rewrites
`activeDeadlineSeconds` down to 21600 (6 h), so long pods die mid-job without an
error; and pods scheduled on distant nodes stall on CephFS, so pin `nodeAffinity`
to the San Diego nodes (`nrp-ai-100-01.sdsc`, `k8s-haosu-17.sdsc`, `patternlab.calit2`).


---

## Restyling pass, 2026-12-25

The four assignment figures above were re-plotted from their own stored summary
CSVs through `src/analysis/publication_style.py`. **The numbers did not change**;
only the rendering did. Each new script re-validates its inputs before drawing and
aborts if a check fails (stored ratios vs raw counts, candidate counts per event,
common efficiency denominator, baselines identical across runs).

| figure | script |
|---|---|
| `octet_assignment_*_vs_mass_three_methods.pdf` (= `*_vanilla_vs_pairwise.pdf`) | `src/analysis/maad/plot_assignment_three_methods.py` |
| `octet_assignment_*_vs_mass.pdf` | `src/analysis/maad/plot_assignment_dp_readout.py` |
| `gluino_assignment_*_vs_mass.pdf` (superseded) | `src/analysis/maad/plot_gluino_assignment_methods.py` |
| `gluino_resonance_efficiency_vs_mass.pdf`, `gluino_event_efficiency_vs_mass.pdf` (Sec. 4.B, 2026-12-29) | `src/analysis/maad/gluino/plot_gluino_sec4b.py` via `src/analysis/maad/sec4b_panel.py` |
| `background_validation_alpha_*.pdf` | `src/analysis/maad/plot_background_validation.py` (14 TeV versions); `~/qcd13_validation/scripts/plot13.py` on uaf-2 (current 13 TeV versions, same style) |
| `octet_limit_*.pdf` (all four) | `src/analysis/maad/plot_octet_limits.py` |
| `octet_jet_accessibility_vs_mass.pdf`, `octet_conditional_efficiency_vs_mass.pdf` | `src/analysis/maad/plot_octet_accessibility.py` |
| `octet_resonance_efficiency_vs_mass.pdf`, `octet_event_efficiency_vs_mass.pdf` (Sec. 4.A, 2026-12-28) | `src/analysis/maad/sec4a_panel.py`, called from `plot_assignment_three_methods.py` and `plot_octet_accessibility.py` |
| the shared panel template behind all four of those | `src/analysis/maad/paper_panel.py` |

The previous renderings are kept at `/maad-vol/fig4pub/_superseded_20261225/`.

**All eleven figures are now on the shared style.** Nothing is left on the old one.

### The background-validation figures

> This describes the 2026-12-25 restyling of the **14 TeV** versions, now in
> `_superseded_20261229/`. The current 13 TeV figures use the same style and checks,
> with their own tables; their x axes end at 2.231 / 3.019 / 2.659 TeV.

Replotted from the cached histogram tables
`maad_plots/background_validation_ak4/spectrum_alpha_*.csv`, which are already in
pb/TeV, so no MC was re-read. The published points are parsed by
`background_validation.py`'s own `load_figure9_data`, imported rather than
reimplemented. The HEPData record holds **both** an event-yield and a
cross-section variable per category; the loader takes the cross-section one and
enforces `units == "pb/TeV"`, so **no yield-to-cross-section conversion happens
anywhere** — an earlier note in this file claiming one was needed was wrong.

Checks, each of which aborts: cached bin edges equal `EDGES_BY_ALPHA_GEV`; the
stored `dsigma_dm2j_pb_per_tev` reproduces `cross_section_pb / width` (max
relative deviation 5.5e-12 over the three categories); every filled bin carries
both raw events and a statistical error; the published binning matches the
simulated one.

Two deliberate changes from the earlier rendering: the empty high-mass tail is
trimmed to the last bin either side fills (1.945 / 2.775 / 2.895 TeV instead of
4.010 TeV for all three), and the minor-tick labels are suppressed, which
previously printed `4x10^-1` beside the `0.5` major label. The simulated
histogram carries the paper's `cms` orange because what it shows **is** our
emulation of the CMS Fig.-9 selection; no method comparison appears in this
figure, so the colour cannot be read as "CMS geometric pairing".

**Resolved 2026-12-29:** the beam energy was not in the run record, so these
versions had no `sqrt(s)` header. The production logs show 14 TeV simulation against
13 TeV data. The current figures use 13 TeV simulation and say so in the header.

### The limit figures

Not refitted. The five expected quantiles come straight from the
`AsymptoticLimits` trees Combine already wrote, which live on uaf-2 under
`~/maad_datacards/sets/<set>/results/` and were copied onto the volume at the
same paths. `read_limits`, `reference_xsec` and `to_arrays` are imported from
the `plot_limits.py` inside the card set, so this script cannot disagree with
the earlier rendering about either the quantiles or the r -> sigma x B
conversion.

That it does not disagree was checked against the numbers recorded above, and
every one reproduces exactly:

| | SPA-Net | CMS pairing |
|---|---|---|
| assignment-only median at 500 / 1500 GeV | 0.6733 / 0.01394 pb | 1.191 / 0.02305 pb |
| assignment-only reach | **960 GeV** | **752 GeV** |
| with-classifier median at 500 / 1500 GeV | 0.6984 / 0.006339 pb | 1.191 / 0.02305 pb |
| with-classifier reach | **1058 GeV** | **752 GeV** |

Checks, each of which aborts: 11 mass points with all five expected quantiles;
quantiles monotonic at every mass; `r = 1` equals the generated sigma x B (max
relative deviation 6.9e-14, so the y axis really is the physical cross section);
nothing falls outside the fixed 1e-3 to 6 pb axis; the CMS arm is **bit-identical
between the two working points** (max relative deviation 0.0), which is the
frozen-baseline check the format was designed to make readable; and no observed
limit is present, since the fits were blind.

The green/yellow expected bands are the field's convention and are kept as they
were. The overlaid CMS median carries the paper's `cms` orange, so it is the
same colour as the CMS curve in every other figure; the band owner's median
stays black dashed, which is the convention and the only thing that reads on a
green band; the theory line is a darker crimson so it cannot be mistaken for the
orange.


---

## Accessibility and conditional efficiency, 2026-12-25

`main.tex` carried commented-out `\includegraphics` lines at 488 and 490 for
two files that did not exist. They exist now, under the names it expects.

| file | what it shows |
|---|---|
| `octet_jet_accessibility_vs_mass.pdf` | **Truth only, no method.** Of the two scalars generated in every preselected event, the fraction with all decay jets reconstructed, and the fraction of events in which *both* are reconstructible |
| `octet_conditional_efficiency_vs_mass.pdf` | Among those fully reconstructible events, the fraction in which a method gets **both** resonances right. Three curves: CMS, original attention, pairwise attention |

### Why the second one is an event-level number

The efficiency already in the paper is `truth_resonances_found /
truth_resonances`, and `truth_resonances` counts **only** resonances whose decay
jets were matched — `targets[parent]["mask"]` in
`resolved.parse_resolved_w_target_from_event`. That efficiency is therefore
*already* conditioned on accessibility, and a per-resonance "conditional
efficiency" figure would be a duplicate of
`octet_assignment_efficiency_vs_mass_three_methods.pdf`.

The event-level quantity (`event_efficiency_2_targets`) is the one that is
genuinely new, and it is the stricter and more physical requirement: a
paired-dijet search needs both resonances, not one.

### The numbers

| m_S [GeV] | resonance accessible | both accessible | CMS | original | pairwise |
|---|---|---|---|---|---|
| 500 | 0.7310 | 0.5261 | 0.1752 | 0.1785 | 0.2268 |
| 1000 | 0.7037 | 0.4875 | 0.0781 | 0.4236 | 0.4606 |
| 1500 | 0.7062 | 0.4927 | 0.0605 | 0.4835 | 0.5288 |

**Accessibility is nearly flat in mass** — 0.731 down to 0.706 over a factor of
three in mass — so it is a ceiling, not a trend, and it cannot explain any of
the mass dependence in the method curves.

**The event-level separation is far larger than the per-resonance one.** At
1500 GeV pairwise SPA-Net gets both resonances right in 52.9% of solvable
events against the CMS pairing's 6.1%, a factor **8.7**; the per-resonance
efficiency ratio at the same mass is only 4.9. Getting one dijet right and the
other wrong is common for the geometric pairing and rare for SPA-Net, and only
the event-level figure shows that.

At 500 GeV the original attention (0.1785) is level with the CMS pairing
(0.1752) and pairwise attention (0.2268) is ahead of both — the same ordering
the Level-1 figures show at that mass.

### Checks, each of which aborts

- `truth_resonances`, `events_preselected` and `event_fraction_2_targets` are
  **identical across every method and both runs**, which they must be, being
  truth quantities — exact equality, not a tolerance
- the CMS baseline's `event_efficiency_2_targets` is identical in both runs
- `efficiency x accessibility = found / generated` at every mass and method,
  max deviation 5.6e-17, which is what proves the decomposition
- every count reconstructed from a stored ratio comes back a whole number, and
  every recomputed ratio reproduces the stored one to 1e-9

Error bars are 68% Clopper-Pearson. The same correlation caveat as the other
assignment figures applies: there are at most two resonances per event, so the
binomial assumption can understate the interval by at most sqrt(2).


---

## Sec. 4.A finalised, 2026-12-28

Terminology, labels and layout only. **No number changed**: the two panels are
drawn from the same `eff_pur_summary.csv` files as before, every guard in both
scripts still runs and still passes, and the values below reproduce the ones
recorded on 2026-12-25 exactly.

### The two panels

| final file | y axis | what the metric counts |
|---|---|---|
| `octet_resonance_efficiency_vs_mass.pdf` | Resonance-level efficiency | the fraction of **reconstructible** octet scalars that are correctly reconstructed (`truth_resonances_found / truth_resonances`) |
| `octet_event_efficiency_vs_mass.pdf` | Event-level efficiency | the fraction of events **with two reconstructible octet scalars** in which both are correctly reconstructed (`event_efficiency_2_targets`) |

Both carry `$M_S$ [GeV]` on the x axis, `Delphes simulation` and `13.6 TeV`
above the axes, and the single annotation `Color-octet scalars, $S \to gg$`.
Everything else that used to sit inside the axes — "Two dijet candidates per
event", "Events where both are reconstructible", "Truth level, before any
pairing" — has been removed; it belongs in the caption.

"Conditional efficiency" is gone as a term. The quantity it named is the
event-level efficiency.

### Old names still work

`main.tex` is not edited. The names it already includes are written with the
**new** content, so the manuscript picks up the finalised figures either way:

| name in main.tex | now byte-identical to |
|---|---|
| `octet_assignment_efficiency_vs_mass_vanilla_vs_pairwise.pdf` | `octet_resonance_efficiency_vs_mass.pdf` |
| `octet_assignment_efficiency_vs_mass_three_methods.pdf` | `octet_resonance_efficiency_vs_mass.pdf` |
| `octet_conditional_efficiency_vs_mass.pdf` | `octet_event_efficiency_vs_mass.pdf` |

### Matched geometry

Both panels come out of one function,
`src/analysis/maad/sec4a_panel.py::efficiency_panel`, which fixes the canvas and
states the four margins in inches, and exports with `save(..., tight=False)`.
A tight bounding box would crop each panel to its own content — the two y labels
have different widths — and the axes would no longer line up.

| property | both panels |
|---|---|
| canvas | 7.2 x 6.4 in |
| `/MediaBox` | `[0 0 518.4 460.8]` pt, identical in both files |
| `/CropBox` | absent in both, so it defaults to the MediaBox (PDF 32000-1:2008, 14.11.2) |
| axes rectangle | `(0.131944444, 0.1328125, 0.845833333, 0.8046875)` in figure fractions |
| margins | left 0.95, right 0.16, bottom 0.85, top 0.40 in |
| white border in the exported file | left 0.137, right 0.150, top 0.123, bottom 0.137 in — measured, identical in both |
| x limits / ticks | 440-1560 GeV; major 250, minor 50 |
| y limits / ticks | 0-1; major 0.2, minor 0.05 |
| legend | upper left, anchored (0.035, 0.88), 16 pt, same in both |
| fonts | `TeXGyreHeros-Regular` and `-Italic`, embedded, Type0; no Type 3 |
| raster content | none; no image XObjects in either file |

At `width=0.49\textwidth` in a REVTeX `figure*` (textwidth 7.0 in) each panel is
3.430 x 3.049 in on the page and the axes box is 2.901 x 2.453 in. Previews:
`previews/sec4a_side_by_side.png`, and `previews/sec4a_side_by_side_guides.png`,
which draws guide lines across both panels at the axes edges.

### Resonance-level efficiency, all 11 mass points

| $M_S$ [GeV] | CMS geometric pairing | SPA-Net, original attention | SPA-Net, pairwise attention | pairwise - original |
|---:|---:|---:|---:|---:|
| 500 | 0.2854 | 0.2551 | 0.2907 | +0.0356 |
| 600 | 0.2095 | 0.3651 | 0.4027 | +0.0376 |
| 700 | 0.1771 | 0.4094 | 0.4487 | +0.0393 |
| 800 | 0.1625 | 0.4355 | 0.4735 | +0.0380 |
| 900 | 0.1525 | 0.4596 | 0.4911 | +0.0314 |
| 1000 | 0.1443 | 0.4846 | 0.5150 | +0.0304 |
| 1100 | 0.1382 | 0.5084 | 0.5379 | +0.0295 |
| 1200 | 0.1339 | 0.5314 | 0.5631 | +0.0317 |
| 1300 | 0.1248 | 0.5514 | 0.5889 | +0.0375 |
| 1400 | 0.1204 | 0.5555 | 0.5939 | +0.0384 |
| 1500 | 0.1160 | 0.5286 | 0.5679 | +0.0393 |

### Event-level efficiency, all 11 mass points

| $M_S$ [GeV] | CMS geometric pairing | SPA-Net, original attention | SPA-Net, pairwise attention | pairwise - original |
|---:|---:|---:|---:|---:|
| 500 | 0.1752 | 0.1785 | 0.2268 | +0.0483 |
| 600 | 0.1221 | 0.2980 | 0.3459 | +0.0479 |
| 700 | 0.0993 | 0.3441 | 0.3940 | +0.0499 |
| 800 | 0.0899 | 0.3711 | 0.4188 | +0.0477 |
| 900 | 0.0857 | 0.3982 | 0.4390 | +0.0408 |
| 1000 | 0.0781 | 0.4236 | 0.4606 | +0.0370 |
| 1100 | 0.0751 | 0.4536 | 0.4911 | +0.0375 |
| 1200 | 0.0727 | 0.4767 | 0.5140 | +0.0372 |
| 1300 | 0.0654 | 0.5047 | 0.5497 | +0.0450 |
| 1400 | 0.0651 | 0.5132 | 0.5587 | +0.0456 |
| 1500 | 0.0605 | 0.4835 | 0.5288 | +0.0453 |

### Does pairwise attention beat the original everywhere?

**Yes, at all 11 mass points, in both metrics.**

| metric | pairwise > original | smallest margin |
|---|---|---|
| resonance-level | 11/11 | +0.0295 at 1100 GeV |
| event-level | 11/11 | +0.0370 at 1000 GeV |

So the proposed caption sentence — "The inclusion of pairwise attention improves
both reconstruction efficiencies across the entire mass range" — is supported.

**A separate claim that is not true at every mass:** at 500 GeV the *original*
SPA-Net is **worse** than CMS geometric pairing at resonance level, 0.2551
against 0.2854. Original attention beats the CMS baseline at 10/11 masses
on that metric, not 11. Pairwise attention does beat CMS at all 11 on both
metrics, but at 500 GeV only by +0.0053 in resonance-level efficiency, which is
comparable to the statistical interval. Nothing in the caption should say SPA-Net
beats the baseline everywhere without that qualification.

Error bars are 68% Clopper-Pearson, unchanged. They are drawn and are smaller
than the markers at every point; the same correlation caveat applies (at most two
resonances per event, so the binomial assumption can understate the interval by
at most sqrt(2)).

### Also re-rendered, for terminology only

Not part of Sec. 4.A, but they are octet figures in the same region of the
manuscript and would otherwise disagree with it:

- `octet_assignment_purity_vs_mass_{three_methods,vanilla_vs_pairwise}.pdf` —
  now on the same panel template, `$M_S$`, American spelling. Not referenced by
  `main.tex`.
- `octet_jet_accessibility_vs_mass.pdf` — `$M_S$`, American spelling, and the
  "Truth level, before any pairing" line dropped. Layout otherwise unchanged.

**Still on the lowercase `$m_S$` label:** `octet_assignment_purity_vs_mass.pdf`,
`octet_assignment_efficiency_vs_mass.pdf` (the DP-readout supporting study) and
the four `octet_limit_*.pdf` figures. They were not re-rendered. The gluino
figures keep `$m_{\tilde{g}}$`, which is correct for that section.

The previous renderings are at `/maad-vol/fig4pub/_superseded_20261228/`.


---

## Sec. 4.B: the two gluino efficiency panels, 2026-12-29

**Files**

| file | what it is |
|---|---|
| `gluino_resonance_efficiency_vs_mass.pdf` | left panel: resonance-level efficiency |
| `gluino_event_efficiency_vs_mass.pdf` | right panel: event-level efficiency |
| `gluino_resonance_efficiency_vs_mass.png`, `gluino_event_efficiency_vs_mass.png` | 300 dpi renders |
| `gluino_assignment_preview.png` | the two panels side by side at the final publication size |
| `previews/gluino_assignment_preview_guides.png` | the same with alignment guides on the axes edges |
| `gluino_resonance_efficiency_vs_mass.csv`, `gluino_event_efficiency_vs_mass.csv` | the plotted numbers with their intervals and the integer counts behind them |
| `gluino_counts.csv` | events, reconstructible gluinos, events with two, and the baselines' six-leading-jet ceiling, per mass |
| `gluino_pairwise_gain_bootstrap.json` | paired-bootstrap sigma of the pairwise-minus-original difference |
| `GLUINO_ASSIGNMENT_RESULTS.md` | the full manuscript-facing summary: setup, both complete tables, the comparisons, suggested observations |

They are included side by side in one REVTeX `figure*` at `width=0.49\textwidth`.

**Produced by**

```
python -m src.analysis.maad.gluino.sec4b_assignment_eval     # the numbers
python -m src.analysis.maad.gluino.plot_gluino_sec4b         # the figures
python -m src.analysis.maad.gluino.make_results_md           # the summary
```

Inference beforehand: `kube/jobs/gluino_qcd_ak4_run3/predict_presel_500_2500.yaml`,
which runs `/maad-vol/billy/sec4b/predict_sec4b.py` on both frozen checkpoints.
The two traditional baselines are the existing repository scripts, pointed at the
new test file and otherwise unchanged:

```
python -m src.analysis.maad.gluino.mass_agnostic_baseline_gluino --input-file <test> --output-pred <out>
python -m src.analysis.maad.gluino.dalitz_d2_baseline_gluino     --input-file <test> --output-pred <out>
```

**Models.** Both are the best-validation checkpoint of their run, selected on
`validation_average_jet_accuracy` across every `version_*` directory (the newest
directory's `best_model_path` is wrong after a restart, and the original-attention
run is exactly that case). The two option files differ in **one line**,
`use_pairwise_interactions`.

| | original attention | pairwise attention |
|---|---|---|
| run | `ak4_qcd_gluino_run3_presel_500_2500_vanilla` | `ak4_qcd_gluino_run3_presel_500_2500_pairwise` |
| checkpoint | `version_2`, epoch 79 | `version_2`, epoch 38 |
| best validation jet accuracy | 0.132891 | 0.197887 |
| parameters | 12,003,029 | 12,003,296 |
| status when frozen | still training, ~epoch 105 | still training, ~epoch 122 |

Pairwise attention is the four ParT-style two-body features ln k_T, ln z,
ln dR, ln m^2 of every jet pair, embedded into a per-head attention bias. The
**same four** the octet model uses (`num_pairwise_features` is 4 by default and
overridden in neither option file), and **no explicit three-body feature**.

**Events.** `/maad-vol/data/combined_ak4_qcd_gluino_run3_after_pre_selection_dataset/combined_test_ak4_qcd_gluino_run3_after_preselection_trijet.h5`
— the held-out test split, after the CMS trijet preselection of arXiv:1810.10092
Table 2 **region 1** (>=6 AK4 jets with pT > 30 GeV and |eta| < 2.4, HT > 650 GeV,
sixth jet pT > 40 GeV), already applied in the file. **No** further selection:
not the dijet preselection the old pipeline layered on, and no mass-dependent
region cut. QCD events are excluded from both metrics. Every method emits
exactly two trijet candidates per event; no DP threshold, no working-point cut,
no event classification.

**Resonance-level efficiency** — correctly reconstructed gluinos over all
reconstructible gluinos. Uncertainties in the CSV; values here to 4 decimals.

| m_gluino [GeV] | reconstructible | A_m | D2 | original | pairwise |
|---|---|---|---|---|---|
| 500 | 51273 | 0.1267 | 0.0694 | 0.1805 | 0.2751 |
| 600 | 58157 | 0.1376 | 0.0701 | 0.1911 | 0.2924 |
| 700 | 62828 | 0.1497 | 0.0677 | 0.1869 | 0.2857 |
| 800 | 65977 | 0.1535 | 0.0678 | 0.1864 | 0.2815 |
| 900 | 68035 | 0.1611 | 0.0681 | 0.1851 | 0.2818 |
| 1000 | 69814 | 0.1691 | 0.0639 | 0.1807 | 0.2844 |
| 1100 | 70842 | 0.1734 | 0.0656 | 0.1886 | 0.2912 |
| 1200 | 71769 | 0.1811 | 0.0625 | 0.1930 | 0.2975 |
| 1300 | 72636 | 0.1801 | 0.0614 | 0.1925 | 0.3008 |
| 1400 | 73410 | 0.1858 | 0.0588 | 0.1991 | 0.3069 |
| 1500 | 73470 | 0.1918 | 0.0581 | 0.2058 | 0.3157 |
| 1600 | 73959 | 0.1951 | 0.0586 | 0.2100 | 0.3191 |
| 1700 | 74445 | 0.1956 | 0.0557 | 0.2236 | 0.3378 |
| 1800 | 74829 | 0.1985 | 0.0572 | 0.2349 | 0.3506 |
| 1900 | 74998 | 0.2032 | 0.0527 | 0.2517 | 0.3636 |
| 2000 | 75207 | 0.2044 | 0.0527 | 0.2639 | 0.3786 |
| 2100 | 75362 | 0.2069 | 0.0547 | 0.2767 | 0.3929 |
| 2200 | 75643 | 0.2061 | 0.0493 | 0.2841 | 0.4030 |
| 2300 | 75689 | 0.2087 | 0.0499 | 0.2890 | 0.4164 |
| 2400 | 75918 | 0.2105 | 0.0493 | 0.2789 | 0.4133 |
| 2500 | 76087 | 0.2129 | 0.0483 | 0.2578 | 0.3905 |

**Event-level efficiency** — events with both gluinos correct over events with
both reconstructible.

| m_gluino [GeV] | events with two | A_m | D2 | original | pairwise |
|---|---|---|---|---|---|
| 500 | 18441 | 0.1022 | 0.0343 | 0.1304 | 0.2260 |
| 600 | 21268 | 0.1076 | 0.0356 | 0.1411 | 0.2422 |
| 700 | 23319 | 0.1205 | 0.0346 | 0.1396 | 0.2387 |
| 800 | 24725 | 0.1236 | 0.0372 | 0.1412 | 0.2370 |
| 900 | 25584 | 0.1341 | 0.0394 | 0.1441 | 0.2438 |
| 1000 | 26495 | 0.1398 | 0.0370 | 0.1392 | 0.2477 |
| 1100 | 26900 | 0.1467 | 0.0399 | 0.1494 | 0.2570 |
| 1200 | 27349 | 0.1564 | 0.0385 | 0.1536 | 0.2659 |
| 1300 | 27803 | 0.1537 | 0.0383 | 0.1546 | 0.2691 |
| 1400 | 28277 | 0.1608 | 0.0368 | 0.1623 | 0.2801 |
| 1500 | 28321 | 0.1684 | 0.0385 | 0.1682 | 0.2864 |
| 1600 | 28459 | 0.1724 | 0.0387 | 0.1728 | 0.2909 |
| 1700 | 28802 | 0.1738 | 0.0362 | 0.1883 | 0.3114 |
| 1800 | 28999 | 0.1775 | 0.0398 | 0.1990 | 0.3241 |
| 1900 | 29156 | 0.1825 | 0.0370 | 0.2195 | 0.3397 |
| 2000 | 29286 | 0.1847 | 0.0374 | 0.2317 | 0.3536 |
| 2100 | 29202 | 0.1922 | 0.0400 | 0.2491 | 0.3735 |
| 2200 | 29405 | 0.1907 | 0.0363 | 0.2560 | 0.3833 |
| 2300 | 29528 | 0.1928 | 0.0370 | 0.2658 | 0.3998 |
| 2400 | 29595 | 0.1973 | 0.0369 | 0.2567 | 0.4014 |
| 2500 | 29654 | 0.1993 | 0.0359 | 0.2385 | 0.3779 |

**What the numbers say**

- Pairwise attention wins at **21 of 21** masses in **both** metrics. Resonance
  level +9.46 to +13.44 percentage points, event level
  +9.56 to +14.47. The smallest gain is tens of paired-bootstrap
  sigmas.
- Pairwise SPA-Net beats the better traditional algorithm (always A_m) at 21 of
  21 masses in both metrics. **Original** SPA-Net does not: at event level it is
  at or below A_m at 1000, 1200 and 1500 GeV.
- D2 alone is far the weakest method and is the only curve that falls with mass.
- Both networks peak near 2300-2400 GeV and fall at 2500, the top of the
  training range. Stated as an observation; no cause investigated.

**Two conventions worth stating in the manuscript**

1. The two traditional algorithms use the **six highest-pT stored jets**, not
   the six highest-pT jets passing the trijet preselection. The two collections
   coincide in 92.79% of preselected signal events. The implementations
   were not changed.
2. 25.3% of reconstructible gluinos have at least one decay jet outside
   those six leading jets and are unreachable by either baseline at any working
   point. SPA-Net reads all 10 stored jets. The denominator counts those
   gluinos for every method, so the cost is measured rather than hidden.

**Geometry.** Identical to the Sec. 4.A octet panels, because all four are drawn
by `src/analysis/maad/paper_panel.py`: canvas 7.2 x 6.4 in, MediaBox
`0 0 518.4 460.8`, no CropBox in any of them, axes rect
`(0.131944444, 0.1328125, 0.845833333, 0.8046875)`, y range 0-1 with majors
every 0.2. The gluino pair differs only in x range (440-2560 GeV, majors every
500, minors every 100) and in carrying four curves. Verified programmatically:
no raster image XObject, no Type 3 font, both fonts Type0 with an embedded
`/FontFile`.

**Caveat.** Both trainings were still running when these checkpoints were
frozen. Neither best-validation value had moved for tens of epochs, but if
either run eventually improves, these figures should be regenerated — the three
commands above reproduce everything from the checkpoints.

## Architecture sensitivity comparison, 2026-12-29

**Files**

`octet_limit_architecture_assignment_only.{pdf,png,csv}`,
`octet_limit_architecture_with_classification.{pdf,png,csv}`,
`octet_limit_architecture_assignment_only_same_wp.{pdf,png,csv}`,
`octet_limit_architecture_with_classification_same_wp.{pdf,png,csv}`,
`OCTET_ARCHITECTURE_SENSITIVITY.md`.

All five names are new. Nothing `main.tex` references was touched.

**What was missing.** The projected-sensitivity study existed for the CMS
geometric baseline and for SPA-Net with pairwise attention, with and without the
event-classification head, but not for SPA-Net with the **original** attention.
These four figures close that gap: strategy 2 (original, assignment only) and
strategy 4 (original, assignment plus classification).

**Models.** Identical runs but for one flag.

| strategy | run | checkpoint | val. avg. jet accuracy |
|---|---|---|---|
| original attention | `combined_ak4_run3_qcd_octet_balanced` | `version_0/epoch=84-step=102680` | **0.463067** |
| pairwise attention | `combined_ak4_run3_qcd_octet_pairwise_balanced` | `version_1/epoch=105-step=128048` | **0.494527** |

For both, the best validation checkpoint is **not** in the newest version
directory, and both were chosen on `validation_average_jet_accuracy`, never on
test performance. The two `options.json` differ only in
`use_pairwise_interactions`. The original-attention checkpoint was pinned by
replaying each candidate against the stored evaluation file: version_0 epoch 84
reproduced 49,993 of 49,993 assignments exactly; no other candidate exceeded 76%.

**Produced by**

```
# nine extra QCD groups through the original-attention model (70,822,489 rows)
PREDICT_DEVICE=gpu python3 /maad-vol/billy/predict_octet_extra.py \
  /maad-vol/SPANet/spanet_output/combined_ak4_run3_qcd_octet_balanced \
  version_0/checkpoints/epoch=84-step=102680-validation_average_jet_accuracy=0.463.ckpt

# cached observables, then one card set per working point
cd /maad-vol/spanet_cut_study_vanilla
bash scripts/build_wp9v.sh     1.4 0.7 dr1p4_det0p7
bash scripts/build_wp9v_cls.sh 1.8 0.7 5.2933048 dr1p8_det0p7_cls0p995

# limits on uaf-2, inside the el8 container
JOBS=16 RMAX=100 bash ship_and_run.sh <set> [<set> ...]

# the four figures, their CSVs and the summary
python3 -m src.analysis.maad.plot_octet_limits_architecture \
  --assignment-vanilla  ak4_run3_presel_vanilla_9M_assignment_only_no_deta_asym_dr1p4_det0p7 \
  --assignment-pairwise ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7 \
  --classifier-vanilla  ak4_run3_presel_vanilla_9M_clsscore_no_deta_asym_dr1p8_det0p7_cls0p995 \
  --classifier-pairwise ak4_run3_presel_pairwise_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p995
```

**How each working point was chosen.** One rule, applied to both architectures
over the same candidate list: most masses at which the SPA-Net limit beats the
CMS geometric baseline; then fewest steps at which the median limit on the signal
strength *falls* as the mass rises (a thin-MC fit instability, not a physical
gain); then the highest geometric mean of limit(CMS)/limit(SPA-Net) over the 11
masses. The original arm was evaluated at 20 working points and the pairwise arm
at 45, and the original arm was built at every leading pairwise point so neither
arm is favoured by having been searched harder.

The rule reproduces the pairwise arm's existing assignment-only choice
(dR < 1.6, DP > 0.7). In the classification branch it moves the pairwise arm from
P(S) > 0.99 to **P(S) > 0.995** — the one place where these figures use a working
point different from the pairwise limit figure already in the manuscript. The
`_same_wp` controls hold both architectures at the published points instead.

**What the numbers say**

| branch | original | pairwise | pairwise / original |
|---|---|---|---|
| assignment only, own working points | 1.436 (9/11) | 1.868 (11/11) | **1.301** |
| assignment only, same working point | 1.387 (8/11) | 1.868 (11/11) | **1.347** |
| with classification, own working points | 2.561 (10/11) | 2.772 (11/11) | **1.082** |
| with classification, same working point | 1.983 (9/11) | 2.592 (11/11) | **1.308** |

Numbers are the geometric mean of limit(CMS)/limit(SPA-Net) over the 11 masses,
with the count of masses at which that arm beats the baseline. Pairwise attention
is ahead in every row. Held at one selection it is worth a consistent ~1.31-1.35
times in limit; allowed its own working point in the classification branch, the
original architecture closes most of that gap, because its optimum sits at a
looser dR and a different score cut.

**Caveat on the margins.** Freezing the bin-by-bin MC-statistics nuisances
(`--freezeParameters rgx{prop_bin.*}`) keeps every arm above 1 but moves the
numbers: assignment only 1.436 -> 1.109 and 1.868 -> 1.562; with classification
2.561 -> 2.186 and 2.772 -> 2.214. The ordering between the architectures does
not change in any branch. At 500 GeV the original-attention arm is far worse than
both the baseline and the pairwise arm (2.97 pb against 1.19 and 0.673), and that
point is included in every geometric mean quoted here.

## Octet working-point optimization study, 2026-12-30

[`octet_final_optimization/`](octet_final_optimization/OCTET_FINAL_OPTIMIZATION.md) — extended working-point scan and MC statistical validation for
both attention architectures. Its working points are reference configurations, **not final
publication choices**. No existing figure or result in this repository was replaced.

## Octet optimization diagnostics, 2026-12-30

[`octet_optimization_diagnostics/`](octet_optimization_diagnostics/OCTET_OPTIMIZATION_DIAGNOSTICS.md) — why the architecture ranking with event classification
depends on the QCD statistics requirement: score distributions, scan coverage, bin-level
templates, the Combine statistical model, and signal mispairing. It selects no final working point.

## Octet refined optimization, 2026-12-30

[`octet_refined_optimization/`](octet_refined_optimization/OCTET_REFINED_OPTIMIZATION.md) — nominal working points of the four SPA-Net strategies under one
frozen prescription, and their robustness: QCD slice coverage, simulation statistics, category removal,
binning, empty slices, single events and low-mass pairing. It includes a separate draft for Section 5.C.
No existing figure or result in this repository was replaced.
