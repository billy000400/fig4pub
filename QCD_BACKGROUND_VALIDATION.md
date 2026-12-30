# QCD multijet background validation: technical summary for Section 5.B

Updated 2026-12-29. First version: read-only investigation of the existing figures. This version: the validation has been recomputed at 13 TeV from an existing sample. No sample was generated, no inference was run, and the manuscript is unchanged. The three validation PDFs in this repository were replaced with the 13 TeV versions on the same day.

## 0. Read this first

1. **Decision: the validation uses 13 TeV simulation, because the CMS reference is 13 TeV Run 2 data. The projected sensitivity stays at 13.6 TeV (Run 3).** The generator and detector setup is the same for both.
2. **Result at 13 TeV, absolute normalization, nothing fitted.** Simulation/data is **0.99 ± 0.01, 1.21 ± 0.03 and 1.06 ± 0.11** in the low, middle and high α categories (simulation statistics only).
3. **The three `background_validation_alpha_*.pdf` files in this repository now show the 13 TeV simulation** and carry a "√s = 13 TeV" header. The earlier versions used 14 TeV simulation; they are archived in `_superseded_20261229/`. Their ratios (1.32, 1.55, 5.4) must not be quoted as the validation result. "Old PDFs" below means these archived files.
4. **The validation sample is not the sensitivity background.** The projection uses separate 13.6 TeV samples, and no correction factor is carried over.
5. **The 20% QCD normalization uncertainty is an assumption** made before this comparison. The 13 TeV offsets turn out to be of that size or smaller, but the value was not derived from them.

## 1. Three procedures that must not be conflated

| | Published CMS analysis | Our background validation | Our projected sensitivity |
|---|---|---|---|
| Purpose | search in data | check simulated QCD against published data | expected limits |
| Energy, luminosity | 13 TeV, 138 fb⁻¹ | **13 TeV** simulation, no luminosity used (old PDFs: 14 TeV) | 13.6 TeV, 355 fb⁻¹ (assumed) |
| Background | **smooth function fitted to data** (modified dijet function is the primary one) | absolute LO Pythia 8 + Delphes histogram | LO Pythia 8 + Delphes histogram, no fit |
| Role of QCD simulation | optimization and qualitative comparison | the object being tested | **is** the background prediction |
| Data | observed | CMS observed points, from HEPData | none; background-only Asimov |
| Pairing | geometric | the same geometric rule | geometric baseline **and** SPA-Net |
| Normalization uncertainty | from the fit | none shown | 20% log-normal, assumed |

## 2. QCD sample generation

All settings below were read from the production cards and logs.

| Item | 13 TeV validation sample `qcd_ak4_run2` |
|---|---|
| Process | Pythia 8.313 standalone, `HardQCD:all = on` (LO 2→2). No MadGraph, no matching or merging |
| Beam energy | **pp, 13 TeV** (old PDFs: `qcd_ak4`, 14 TeV) |
| PDF | NNPDF3.1 NNLO, α_s = 0.118 (LHAPDF 303600), used by Pythia |
| Tune | `Tune:pp 14` with explicit overrides whose values match CMS tune CP5 |
| Shower, MPI, hadronization | Pythia 8 defaults plus the tune; none switched off |
| Detector | Delphes `3.5.1pre09`, CMS-style card with particle flow, anti-kT R = 0.4 jets (R = 0.8 for the trigger leg), parametric jet-energy-scale correction |
| Pileup | none (no pileup merger in the card's execution path) |
| Ntuple filter | ≥4 AK4 jets with pT > 20 GeV; up to 10 jets stored |
| Statistics | 200 runs × 20,000 = **4.0 M generated per pT-hat bin**, 80 M total; 48,736,249 stored. Old 14 TeV sample: 0.4 M per bin, 5,002,946 stored |
| Seeds | 4,000 runs, 4,000 distinct seeds |

The manuscript currently quotes Delphes 3.5.1 for the signals. The QCD job script names the `3.5.1pre09` build.

**Weights.** w = σ · ε_filter · k / N_stored, which equals σ / N_generated, with k = 1.0. σ is the Pythia cross section, combined over the runs of a bin with inverse-variance weights. ε_filter is stored/generated.

**Overlap.** The 20 bins are exclusive. Two inclusive samples (pT-hat 20–∞ and 200–∞) existed in an older AK5 production and are excluded by name, so nothing is double counted.

| pT-hat [GeV] | σ 13 TeV [pb] (validation) | ε_filter (13 TeV) | σ 13.6 TeV [pb] (sensitivity) | σ 14 TeV [pb] (old PDFs) | 14/13 |
|---|---|---|---|---|---|
| 20–100 | 5.225e+08 | 0.0107 | 5.534e+08 | 5.752e+08 | 1.10 |
| 100–200 | 1.078e+06 | 0.3610 | 1.174e+06 | 1.24e+06 | 1.15 |
| 200–300 | 4.53e+04 | 0.5221 | 5.012e+04 | 5.355e+04 | 1.18 |
| 300–400 | 5832 | 0.5898 | 6535 | 7027 | 1.20 |
| 400–500 | 1223 | 0.6266 | 1384 | 1500 | 1.23 |
| 500–600 | 339.7 | 0.6495 | 388.3 | 423 | 1.25 |
| 600–700 | 113.4 | 0.6637 | 130.9 | 143.3 | 1.26 |
| 700–800 | 43.17 | 0.6733 | 50.28 | 55.36 | 1.28 |
| 800–900 | 18.09 | 0.6788 | 21.28 | 23.54 | 1.30 |
| 900–1000 | 8.178 | 0.6822 | 9.699 | 10.8 | 1.32 |
| 1000–1100 | 3.921 | 0.6835 | 4.69 | 5.258 | 1.34 |
| 1100–1200 | 1.973 | 0.6833 | 2.382 | 2.682 | 1.36 |
| 1200–1300 | 1.032 | 0.6823 | 1.259 | 1.426 | 1.38 |
| 1300–1400 | 0.5582 | 0.6800 | 0.6879 | 0.7838 | 1.40 |
| 1400–1500 | 0.3103 | 0.6776 | 0.386 | 0.4429 | 1.43 |
| 1500–1600 | 0.1763 | 0.6741 | 0.2219 | 0.256 | 1.45 |
| 1600–1700 | 0.1022 | 0.6699 | 0.1301 | 0.1514 | 1.48 |
| 1700–1800 | 0.06026 | 0.6660 | 0.0776 | 0.09085 | 1.51 |
| 1800–1900 | 0.03602 | 0.6616 | 0.04694 | 0.05538 | 1.54 |
| 1900–∞ | 0.05691 | 0.6481 | 0.07701 | 0.09286 | 1.63 |

The three productions use the same Pythia card template, Delphes card, job script and ntuple converter. They differ in beam energy and event count.

## 3. CMS reference

- **Source:** CMS-EXO-21-010, arXiv:2206.09997, JHEP 07 (2023) 161, Figure 9.
- **What the points are:** observed CMS **data**. They are not a fit and not simulated QCD.
- **How obtained:** the HEPData Figure 9 record (doi:10.17182/hepdata.130817), stored as `figure_9.json`. The "Cross-section" variable in pb/TeV is used directly. Nothing was digitized. The date and URL of the download were not recorded.
- **Conditions:** 13 TeV, 138 fb⁻¹, 2016–2018. In every non-empty bin the tabulated yield / (cross section × width) is 137.5 fb⁻¹.
- **Level (inferred):** because of that constant, the points are observed counts / (luminosity × bin width), i.e. detector level. We found no unfolding or efficiency correction described.
- **Errors (inferred):** labelled "Total" in HEPData, but their size matches Poisson statistics of the counts.

CMS's own Figure 9 lower panel shows (data − fit)/uncertainty for its fitted function. That is not a simulation/data ratio. The arXiv version consulted is later than the journal article; we did not check whether Figure 9 changed between versions.

## 4. Event selection used in the validation

Applied in this order, with strict inequalities. Counts are for the 13 TeV sample; the old 14 TeV figures used the same code and cuts.

| Step | Requirement | Events | Weighted σ [pb] |
|---|---|---|---|
| Input | stored ntuple | 48,736,249 | 6.01 × 10⁶ |
| Trigger emulation | HT > 1050 GeV (jets pT > 30 GeV, \|η\| < 3.0) **or** AK8 jet pT > 550 GeV | 40,942,208 | 846.6 |
| Jets | ≥4 AK4 jets with pT > 80 GeV, \|η\| < 2.5; keep the four leading in pT | 15,261,079 | 393.4 |
| Pairing | minimize \|ΔR₁ − 0.8\| + \|ΔR₂ − 0.8\| over the three pairings | 15,261,079 | 393.4 |
| Dijet ΔR | both ΔR < 2.0 | 6,034,871 | 114.5 |
| Dijet Δη | \|η(D₁) − η(D₂)\| < 1.1 | 3,901,429 | 62.55 |
| Mass asymmetry | \|m₁ − m₂\| / (m₁ + m₂) < 0.10 | 865,321 | 13.66 |
| 0.15 < α < 0.25 | m₂ⱼ > 350 GeV | 346,533 | 0.624 |
| 0.25 < α < 0.35 | m₂ⱼ > 530 GeV | 89,723 | 0.522 |
| 0.35 < α < 0.50 | m₂ⱼ > 610 GeV | 2,125 | 0.0398 |

m₂ⱼ = (m₁ + m₂)/2 and α = m₂ⱼ/m₄ⱼ. No SPA-Net output or truth information is used.

- **α boundaries confirmed:** 0.15–0.25, 0.25–0.35, 0.35–0.50, matching the CMS Figure 9 labels and HEPData.
- **Thresholds confirmed:** 350, 530 and 610 GeV **were applied** as explicit cuts.
- **Bin-edge effect:** the HEPData bins start at 354, 526 and 606 GeV. In the middle and high categories our cut therefore removes part of the first bin. In a 13 TeV subsample (20 of 200 runs) this lowers the first middle-α bin by about 11%; the high-α effect was too small to measure with so few events. This explains part of the low first middle-α ratio (1.08). The CMS first bins look fully populated (inferred from the smooth spectrum).

**Differences from CMS:** simulation rather than data; Delphes rather than the full detector; no pileup; no CMS jet identification; Delphes rather than CMS jet calibration; the trigger is an idealized threshold. CMS states that its trigger is fully efficient in the search region.

## 5. Normalization and comparison

- **y-axis:** dσ/dm₂ⱼ in pb/TeV, the sum of weights in a bin divided by its width.
- **Simulation:** absolute generator cross section, k = 1. **Data:** as published.
- **This is an absolute comparison.** No shape normalization, luminosity scaling, global factor or per-category factor is applied to either side.
- **Beam energy** is 13 TeV on both sides. **No correction** is made for trigger efficiency or detector response.
- **Simulation errors:** √(Σw²)/width. Statistical only: no scale, PDF, tune, cross-section or jet-energy uncertainty.
- **Ratio panel:** the figures **do not have one**. All ratios in this report were computed separately from the stored tables.
- The simulation is drawn in the paper's "CMS" orange because it uses the CMS selection. The histogram is our simulation; the black points are the CMS data.

## 6. Results

### 6.1 Simulation/data

Errors are simulation statistics only. "Data stat." is the relative error of the CMS sum.

| α | m₂ⱼ [GeV] | Data stat. | **13 TeV (validation)** | 14 TeV (old PDFs) | 13.6 TeV sensitivity template vs 13 TeV data |
|---|---|---|---|---|---|
| 0.15–0.25 | 354–740 | 0.4% | 0.99 ± 0.01 | 1.32 ± 0.06 | 1.16 ± 0.01 |
|  | 740–1000 | 3.5% | 0.84 ± 0.01 | 1.28 ± 0.05 | 1.09 ± 0.01 |
|  | > 1000 | 18.1% | 1.04 ± 0.02 | 1.78 ± 0.11 | 1.40 ± 0.01 |
|  | **all** | 0.3% | **0.99 ± 0.01** | 1.32 ± 0.06 | 1.16 ± 0.01 |
| 0.25–0.35 | 526–740 | 0.4% | 1.21 ± 0.03 | 1.54 ± 0.14 | 1.44 ± 0.02 |
|  | 740–1000 | 1.3% | 1.19 ± 0.04 | 1.57 ± 0.13 | 1.51 ± 0.03 |
|  | > 1000 | 4.2% | 1.46 ± 0.09 | 2.01 ± 0.28 | 1.69 ± 0.02 |
|  | **all** | 0.4% | **1.21 ± 0.03** | 1.55 ± 0.12 | 1.45 ± 0.02 |
| 0.35–0.50 | 606–740 | 1.6% | 1.02 ± 0.13 | 6.73 ± 4.99 | 1.48 ± 0.09 |
|  | 740–1000 | 2.8% | 1.08 ± 0.18 | 2.16 ± 0.64 | 1.52 ± 0.09 |
|  | > 1000 | 8.7% | 1.64 ± 0.21 | 1.44 ± 0.31 | 1.77 ± 0.10 |
|  | **all** | 1.4% | **1.06 ± 0.11** | 5.42 ± 3.59 | 1.50 ± 0.07 |

| α | CMS data [pb] | CMS events | 13 TeV simulation [pb] | simulated events (effective) |
|---|---|---|---|---|
| 0.15–0.25 | 0.5939 ± 0.0021 | 81,668 | 0.588 ± 0.008 | 344,798 (5,557) |
| 0.25–0.35 | 0.4326 ± 0.0018 | 59,481 | 0.522 ± 0.013 | 89,723 (1,568) |
| 0.35–0.50 | 0.0377 ± 0.0005 | 5,189 | 0.040 ± 0.004 | 2,125 (99) |

These sums start at the first plotted bin edge, so the low-α count is slightly below the cut-flow count. Effective events = (Σw)²/Σw². They are far below the raw counts because low-pT-hat events carry large weights.

### 6.2 Shape below 1 TeV, 13 TeV simulation

χ² uses data and simulation statistical errors only.

| α | χ²/bins at ratio = 1 | χ²/dof with free normalization | fitted ratio |
|---|---|---|---|
| 0.15–0.25 | 41.0/15 | 30.1/14 | 0.97 |
| 0.25–0.35 | 82.2/10 | 11.9/9 | 1.20 |
| 0.35–0.50 | 11.6/8 | 9.8/7 | 0.91 |

### 6.3 Where simulation and data differ (13 TeV)

- **Low α:** the overall normalization agrees within about 1%, but the simulated spectrum is slightly too steep. The ratio is 0.91–1.01 per bin below 740 GeV and 0.80–0.89 at 740–1000 GeV (average 0.84 ± 0.01 simulation ± 0.03 data). Above 1 TeV each data bin has 21 events or fewer.
- **Low-α tail:** CMS has one event at 1856–1945 GeV where the simulation predicts about 1% of the measured cross section.
- **Middle α:** the simulation is high by a nearly constant 21%. Per bin the ratio is 1.08–1.32 below 1 TeV. A single factor of 1.20 describes the shape well. The largest upward deviation with useful data statistics is 2.4 ± 0.6 at 1118–1181 GeV, where the data also dip.
- **High α:** consistent with the data within a 10% simulation error. Individual bins scatter by 17% or more, and five pT-hat 300–400 GeV events still carry 18% of the cross section. Above 1 TeV the ratio is 1.64 ± 0.21.

### 6.4 Explanations

**Established**
- The large excess in the old figures was mainly the beam-energy mismatch. The generator cross section is 10–63% larger at 14 than at 13 TeV. Matching the energy moves the low-α ratio from 1.32 to 0.99 and the middle-α one from 1.55 to 1.21.
- The old high-α value (5.4 ± 3.6) was a statistical artifact: one large-weight event carried 65% of the cross section.
- The middle-α excess is **not** a simulation fluctuation (about 7σ in simulation statistics; 1.21 in both independent halves of the sample) and **not** a beam-energy effect.
- Going from 13 to 13.6 TeV raises the ratio by 1.18 (low α) and 1.20 (middle α), in line with the change in generator cross section. The same relative offset between the two categories is therefore present in the sensitivity templates.

**Speculation: do not state as fact**
- The causes of the middle-α excess and of the low-α slope are unknown. Candidates are missing higher-order or multi-jet matrix elements, tune choice, Delphes jet response, missing pileup, and CMS trigger or jet-identification efficiency. None has been tested.

### 6.5 What the validation supports

It supports:
- With no fitted factor, the chain of cross sections, weights, selection, pairing and binning reproduces the measured spectra at the same beam energy: within about 1% in total rate at low α, 21% at middle α, and 6% (± 11%) at high α.
- The shape is reproduced over about four orders of magnitude, with local deviations of up to about 20% at low α below 1 TeV.

It does not establish:
- The accuracy of the 13.6 TeV samples used in the projection, which have no 13.6 TeV data comparison.
- Backgrounds after SPA-Net pairing or after a classifier cut. Only the geometric selection was tested.
- The high-α category to better than about 10% overall, or its shape above 1 TeV.
- That 20% is the right normalization uncertainty. The observed offsets are of similar size or smaller, which makes it plausible, not derived.
- Anything about signal modelling or signal efficiency.

## 7. Connection to the projected sensitivity

| Question | Answer |
|---|---|
| Same QCD samples? | **No.** Validation: 13 TeV, 4.0 M generated per bin. Projection: 13.6 TeV, about 19.6 M generated-equivalent per bin (243.0 M stored events) |
| Were extra QCD samples added later? | **Yes.** Only 5% (held out from training) of the first 0.4 M per bin is used, plus 1.6 M per bin, plus nine further sets of 2 M per bin. None entered the validation |
| Same selection? | Geometric baseline: same trigger emulation, jets, pairing, ΔR, Δη, asymmetry and α. The mass threshold is the first bin edge (354/526/606 GeV) instead of 350/530/610 GeV. SPA-Net arms: different pairing and cuts, with no Δη or asymmetry cut |
| Same normalization? | Same formula and k = 1, then multiplied by 355 fb⁻¹. Cross sections are the 13.6 TeV ones |
| Same binning? | Same HEPData edges, but the empty high-mass tail is trimmed or merged separately for each method |
| Same templates? | **No.** Templates are rebuilt from the 13.6 TeV samples. They are simulated histograms with bin-by-bin statistical uncertainties, not fits |
| Were validation corrections propagated? | **No.** No k-factor, per-α factor or reweighting |
| Motivation of the 20%? | **None documented.** It is a configurable default labelled `ASSUMPTION` in the card metadata; the code notes that it is not a repository-derived value. One log-normal, fully correlated across the three α categories |

Because it is a single correlated parameter, the 20% term cannot absorb a *relative* offset between α categories. The validation finds one: middle over low α is 1.22 ± 0.03 at 13 TeV. Its effect on the limits has not been evaluated.

QCD yields in the geometric-baseline cards at 355 fb⁻¹: 245,157 / 222,545 / 20,106 events for the three α categories.

The last column of Section 6.1 divides these 13.6 TeV templates by 13 TeV data. An excess is expected from the energy difference alone, so it is not a validation of the templates.

## 8. Suggested wording

**Text, to be used with the 13 TeV figures:**

> We validate the simulated QCD multijet background against the average-dijet-mass spectra measured by CMS at √s = 13 TeV [EXO-21-010]. For this comparison we use a dedicated 13 TeV sample, produced with the same generator and detector-simulation setup as the 13.6 TeV samples used for the projection, and apply the CMS geometric selection. The simulation is normalized to the leading-order Pythia 8 cross section, with no factor fitted to data. The integrated simulated rate agrees with the data within about 1% for 0.15 < α < 0.25 and exceeds it by 21% for 0.25 < α < 0.35. For 0.35 < α < 0.50 it agrees within the 10% statistical precision of the simulation. In the lowest α category the simulated spectrum is somewhat steeper than the data, falling about 16% below it between 0.74 and 1 TeV.

**Caption:**

> Average dijet mass spectra after the CMS geometric selection for the three α categories. Orange: simulated QCD multijet background at √s = 13 TeV (Pythia 8 and Delphes), normalized to the leading-order cross section; vertical bars show the simulation statistical uncertainty. Points: CMS data at 13 TeV from Ref. [EXO-21-010].

This text matches the current PDFs. Do not pair it with the archived 14 TeV ones.

**Avoid:**
- "the CMS background" for the orange histogram, or "CMS simulation" for the black points;
- "validated at 13.6 TeV": there is no 13.6 TeV data comparison;
- "good agreement" without the numbers, or without mentioning the middle-α excess;
- "the 20% uncertainty is motivated by the validation";
- any suggestion that we use the CMS data-driven fit.

## 9. Reproducibility

`/maad-vol` is the project's cluster volume.

| Item | Location |
|---|---|
| **13 TeV validation**: scripts, tables, per-run results | `~/qcd13_validation/` on uaf-2: `run13.py`, `scripts/merge13.py`, `scripts/plot13.py`, `tables/`, `runs13.pkl` |
| 13 TeV QCD input | sample producer's area on uaf-2 ceph, `qcd_ak4_run2` (4,000 run directories) |
| Selection code, used unchanged for both energies | `/maad-vol/hhh_analysis/src/analysis/maad/background_validation.py` |
| Figure styling | `/maad-vol/hhh_analysis/src/analysis/maad/plot_background_validation.py` |
| Old 14 TeV input, σ and filter efficiencies | `/maad-vol/data/qcd_ak4/` (`xsec_err_*.dat`, `efficiency-t2.csv`) |
| CMS points | `/maad-vol/data/CMS-EXO-21-010/figure_9.json` |
| Old 14 TeV tables and settings | `/maad-vol/hhh_analysis/maad_plots/background_validation_ak4/` (`spectrum_alpha_*.csv`, `cutflow*.csv`, `configuration.json`, `REPRODUCE.md`) |
| Old 14 TeV PDFs | `.../background_validation_ak4/publication/`, byte-identical (MD5) to the three PDFs archived in `_superseded_20261229/` |
| Production cards and logs (all three energies) | sample producer's area on uaf-2 ceph: `qcd_ak4` (14 TeV), `qcd_ak4_run2` (13 TeV), `qcd_ak4_run3` (13.6 TeV) |
| Sensitivity QCD input | `/maad-vol/mathias/combined_ak4_run3_eval/inputs/qcd_ak4_run3_eval` |
| Sensitivity card builder | `/maad-vol/spanet_cut_study/analysis_wp/make_datacards.py` |
| Sensitivity cards inspected | `/maad-vol/maad_datacards/sets/ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7/` |

**13 TeV validation**, as run:

```bash
cd ~/qcd13_validation          # on uaf-2; contains a copy of the src/ modules
python run13.py                # selection on all 4,000 runs, about 16 min on 24 processes
python scripts/merge13.py      # weights, spectra, cut flow, comparison with CMS
python scripts/plot13.py tables fig13 '$\sqrt{s}$ = 13 TeV'
```

The last two steps were run on a local copy, with `figure_9.json` and `runs13.pkl` in the working directory and the `src/` copy in a folder named `v13/`; paths need adjusting to rerun them elsewhere.

**Old 14 TeV figures:**

```bash
cd /maad-vol/hhh_analysis
python -m src.analysis.maad.background_validation \
  --qcd-dir /maad-vol/data/qcd_ak4 \
  --output-dir /maad-vol/hhh_analysis/maad_plots/background_validation_ak4
python -m src.analysis.maad.plot_background_validation
```

Both path options are needed: the defaults point to the older AK5 sample. The 14 TeV commands were read from the stored records, not rerun.

**Checks made for this report**
- All 4,000 runs of the 13 TeV sample were read without failure. Every Pythia log states 13 TeV and 20,000 accepted events, and all seeds differ.
- The two halves of the sample agree: 0.99/0.99, 1.21/1.21 and 1.17 ± 0.16/0.94 ± 0.14 in the three categories.
- The producer's independent selection code was compared with ours on the same runs. At 14 TeV it gives 34,714 / 9,393 / 246 events against our 35,291 / 9,439 / 244. At 13 TeV (first 20 runs) it gives 33,636 / 8,993 / 221 against 34,146 / 9,032 / 217. The integrated cross sections agree within 2.5% at low and middle α. At high α the 13 TeV values differ by 11% on about 220 events. The small differences were not traced.
- Beam energy was read from the logs of all 400 runs of the 14 TeV sample. For 13.6 TeV, one run was checked.
- Simulation and HEPData bin edges are identical. The plotting code reproduces the look of the archived 14 TeV PDFs from the old tables.

## 10. Open items

1. Decide how to justify the 20% uncertainty, and whether it should be decorrelated across α given the 22% middle/low offset.
2. Correct stored metadata that describes the pre-Run-3 QCD samples as 13 TeV. The card metadata also records as "unexplained" that the Run 3 cross sections are lower than the earlier AK4 ones; 13.6 versus 14 TeV explains the direction.

## Appendix: per-bin simulation/data (bins with CMS events)

Errors are simulation statistics only. A value of 0.00 ± 0.00 means that no simulated event fell in the bin or that the ratio rounds to zero; it is not a precise zero.

| α | m₂ⱼ [GeV] | CMS events | CMS dσ/dm₂ⱼ [pb/TeV] | 13 TeV (validation) | 14 TeV (old PDFs) | 13.6 TeV template vs 13 TeV data |
|---|---|---|---|---|---|---|
| 0.15–0.25 | 354–386 | 28744 | 6.53 | 0.99 ± 0.03 | 1.46 ± 0.15 | 1.16 ± 0.02 |
| 0.15–0.25 | 386–419 | 18715 | 4.12 | 1.00 ± 0.03 | 1.23 ± 0.09 | 1.16 ± 0.01 |
| 0.15–0.25 | 419–453 | 11784 | 2.52 | 1.01 ± 0.03 | 1.27 ± 0.11 | 1.19 ± 0.01 |
| 0.15–0.25 | 453–489 | 8116 | 1.64 | 1.01 ± 0.02 | 1.22 ± 0.07 | 1.14 ± 0.01 |
| 0.15–0.25 | 489–526 | 5183 | 1.02 | 0.93 ± 0.02 | 1.19 ± 0.08 | 1.16 ± 0.01 |
| 0.15–0.25 | 526–565 | 3345 | 0.624 | 0.99 ± 0.03 | 1.19 ± 0.06 | 1.15 ± 0.01 |
| 0.15–0.25 | 565–606 | 2232 | 0.396 | 0.91 ± 0.02 | 1.33 ± 0.11 | 1.11 ± 0.01 |
| 0.15–0.25 | 606–649 | 1316 | 0.223 | 1.01 ± 0.02 | 1.21 ± 0.07 | 1.19 ± 0.01 |
| 0.15–0.25 | 649–693 | 863 | 0.143 | 0.94 ± 0.02 | 1.23 ± 0.07 | 1.12 ± 0.01 |
| 0.15–0.25 | 693–740 | 505 | 0.0781 | 1.01 ± 0.03 | 1.39 ± 0.10 | 1.22 ± 0.01 |
| 0.15–0.25 | 740–788 | 348 | 0.0527 | 0.84 ± 0.02 | 1.17 ± 0.07 | 1.09 ± 0.01 |
| 0.15–0.25 | 788–838 | 205 | 0.0298 | 0.89 ± 0.02 | 1.42 ± 0.13 | 1.17 ± 0.02 |
| 0.15–0.25 | 838–890 | 133 | 0.0186 | 0.82 ± 0.02 | 1.30 ± 0.08 | 1.04 ± 0.01 |
| 0.15–0.25 | 890–944 | 82 | 0.011 | 0.80 ± 0.03 | 1.30 ± 0.09 | 1.01 ± 0.01 |
| 0.15–0.25 | 944–1000 | 47 | 0.0061 | 0.80 ± 0.02 | 1.33 ± 0.09 | 1.07 ± 0.01 |
| 0.15–0.25 | 1000–1058 | 21 | 0.00263 | 1.10 ± 0.03 | 1.84 ± 0.23 | 1.39 ± 0.02 |
| 0.15–0.25 | 1058–1118 | 12 | 0.00145 | 1.08 ± 0.03 | 1.74 ± 0.12 | 1.46 ± 0.02 |
| 0.15–0.25 | 1118–1181 | 10 | 0.00115 | 0.69 ± 0.03 | 1.30 ± 0.14 | 1.03 ± 0.02 |
| 0.15–0.25 | 1181–1246 | 4 | 0.000448 | 1.07 ± 0.05 | 2.09 ± 0.22 | 1.45 ± 0.03 |
| 0.15–0.25 | 1246–1313 | 2 | 0.000217 | 1.03 ± 0.04 | 1.77 ± 0.17 | 1.60 ± 0.03 |
| 0.15–0.25 | 1856–1945 | 1 | 8.17e-05 | 0.01 ± 0.00 | 0.00 ± 0.00 | 0.02 ± 0.00 |
| 0.25–0.35 | 526–565 | 21449 | 4 | 1.08 ± 0.06 | 1.64 ± 0.27 | 1.38 ± 0.03 |
| 0.25–0.35 | 565–606 | 13706 | 2.43 | 1.30 ± 0.07 | 1.53 ± 0.28 | 1.45 ± 0.03 |
| 0.25–0.35 | 606–649 | 8891 | 1.5 | 1.26 ± 0.07 | 1.47 ± 0.18 | 1.48 ± 0.04 |
| 0.25–0.35 | 649–693 | 5487 | 0.907 | 1.32 ± 0.09 | 1.26 ± 0.19 | 1.50 ± 0.04 |
| 0.25–0.35 | 693–740 | 3594 | 0.556 | 1.28 ± 0.08 | 1.68 ± 0.25 | 1.60 ± 0.05 |
| 0.25–0.35 | 740–788 | 2304 | 0.349 | 1.20 ± 0.07 | 1.43 ± 0.27 | 1.50 ± 0.05 |
| 0.25–0.35 | 788–838 | 1407 | 0.205 | 1.20 ± 0.07 | 1.73 ± 0.21 | 1.62 ± 0.06 |
| 0.25–0.35 | 838–890 | 981 | 0.137 | 1.10 ± 0.07 | 1.69 ± 0.22 | 1.45 ± 0.04 |
| 0.25–0.35 | 890–944 | 613 | 0.0826 | 1.28 ± 0.08 | 1.58 ± 0.21 | 1.51 ± 0.05 |
| 0.25–0.35 | 944–1000 | 439 | 0.057 | 1.14 ± 0.08 | 1.48 ± 0.23 | 1.39 ± 0.05 |
| 0.25–0.35 | 1000–1058 | 254 | 0.0318 | 1.35 ± 0.11 | 1.85 ± 0.60 | 1.44 ± 0.04 |
| 0.25–0.35 | 1058–1118 | 129 | 0.0156 | 1.34 ± 0.09 | 2.38 ± 0.50 | 1.86 ± 0.06 |
| 0.25–0.35 | 1118–1181 | 73 | 0.00843 | 2.37 ± 0.61 | 2.20 ± 0.42 | 2.17 ± 0.07 |
| 0.25–0.35 | 1181–1246 | 68 | 0.00761 | 1.05 ± 0.07 | 1.51 ± 0.22 | 1.52 ± 0.06 |
| 0.25–0.35 | 1246–1313 | 37 | 0.00402 | 1.39 ± 0.11 | 1.85 ± 0.36 | 1.65 ± 0.06 |
| 0.25–0.35 | 1313–1383 | 22 | 0.00229 | 1.31 ± 0.09 | 2.11 ± 0.46 | 1.61 ± 0.05 |
| 0.25–0.35 | 1383–1455 | 12 | 0.00121 | 1.48 ± 0.13 | 2.15 ± 0.45 | 2.09 ± 0.09 |
| 0.25–0.35 | 1455–1530 | 3 | 0.000291 | 3.97 ± 0.62 | 4.02 ± 1.29 | 5.31 ± 0.25 |
| 0.25–0.35 | 1530–1607 | 7 | 0.000661 | 1.43 ± 0.56 | 1.83 ± 0.61 | 1.57 ± 0.15 |
| 0.25–0.35 | 1607–1687 | 3 | 0.000273 | 1.30 ± 0.23 | 1.62 ± 0.32 | 1.89 ± 0.15 |
| 0.25–0.35 | 1945–2037 | 1 | 7.91e-05 | 0.39 ± 0.07 | 0.73 ± 0.25 | 0.61 ± 0.07 |
| 0.25–0.35 | 2037–2132 | 1 | 7.66e-05 | 0.23 ± 0.04 | 0.28 ± 0.09 | 0.41 ± 0.05 |
| 0.35–0.50 | 606–649 | 1782 | 0.301 | 1.10 ± 0.25 | 11.36 ± 10.34 | 1.50 ± 0.14 |
| 0.35–0.50 | 649–693 | 1171 | 0.194 | 0.67 ± 0.13 | 3.51 ± 2.16 | 1.49 ± 0.15 |
| 0.35–0.50 | 693–740 | 774 | 0.12 | 1.38 ± 0.23 | 0.94 ± 0.68 | 1.43 ± 0.16 |
| 0.35–0.50 | 740–788 | 505 | 0.0765 | 0.83 ± 0.17 | 2.39 ± 1.18 | 1.59 ± 0.16 |
| 0.35–0.50 | 788–838 | 319 | 0.0464 | 1.69 ± 0.67 | 2.67 ± 1.70 | 1.65 ± 0.25 |
| 0.35–0.50 | 838–890 | 233 | 0.0326 | 0.90 ± 0.22 | 1.05 ± 0.67 | 1.26 ± 0.13 |
| 0.35–0.50 | 890–944 | 155 | 0.0209 | 0.94 ± 0.18 | 2.05 ± 0.74 | 1.17 ± 0.14 |
| 0.35–0.50 | 944–1000 | 84 | 0.0109 | 0.98 ± 0.18 | 2.11 ± 0.91 | 1.96 ± 0.25 |
| 0.35–0.50 | 1000–1058 | 55 | 0.0069 | 0.90 ± 0.26 | 1.00 ± 0.52 | 1.84 ± 0.20 |
| 0.35–0.50 | 1058–1118 | 40 | 0.00485 | 1.59 ± 0.41 | 1.52 ± 0.72 | 1.77 ± 0.22 |
| 0.35–0.50 | 1118–1181 | 30 | 0.00346 | 2.72 ± 0.77 | 2.03 ± 0.96 | 1.26 ± 0.15 |
| 0.35–0.50 | 1181–1246 | 17 | 0.0019 | 2.62 ± 0.83 | 0.52 ± 0.26 | 1.81 ± 0.28 |
| 0.35–0.50 | 1246–1313 | 11 | 0.00119 | 0.94 ± 0.20 | 1.15 ± 0.53 | 1.81 ± 0.21 |
| 0.35–0.50 | 1313–1383 | 7 | 0.000727 | 1.53 ± 0.43 | 0.35 ± 0.20 | 1.78 ± 0.26 |
| 0.35–0.50 | 1383–1455 | 1 | 0.000101 | 3.97 ± 1.05 | 5.46 ± 2.71 | 8.79 ± 1.57 |
| 0.35–0.50 | 1455–1530 | 2 | 0.000194 | 1.17 ± 0.46 | 2.55 ± 1.92 | 2.11 ± 0.32 |
| 0.35–0.50 | 1607–1687 | 3 | 0.000273 | 0.47 ± 0.13 | 4.38 ± 2.85 | 0.54 ± 0.09 |
