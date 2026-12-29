# QCD multijet background validation: technical summary for Section 5.B

Read-only investigation, 2026-12-29. No sample was generated, no inference was run, and no figure or manuscript file was changed. Covers `background_validation_alpha_{0p15_0p25,0p25_0p35,0p35_0p50}.pdf` in this repository.

## 0. Read this first

1. **The published figures compare 14 TeV simulation with 13 TeV CMS data.** The Pythia logs of all 400 runs of the validation sample state a CM energy of 14 TeV. Neither the figures nor their configuration files say so. A caption or text that calls this a like-for-like comparison would be wrong.
2. **With the same absolute normalization, simulation/data is 1.32 ± 0.06, 1.55 ± 0.12 and 5.4 ± 3.6** in the low, middle and high α categories (simulation statistics only).
3. **An existing 13 TeV sample with the same generator setup gives 1.05 ± 0.06, 1.27 ± 0.11 and 0.81 ± 0.17.** This is a diagnostic made for this report from already-selected files. It is not a published figure.
4. **The validation sample is not the sensitivity background.** The projection uses separate 13.6 TeV samples. No correction factor was carried from the validation to the projection.
5. **The 20% QCD normalization uncertainty is an assumption.** It was not derived from this validation, and the 14 TeV offsets and the middle-α 13 TeV offset are larger than 20%.

Recommendation: remake the three figures with the 13 TeV sample before publication. If they stay as they are, the caption must state 14 TeV versus 13 TeV.

## 1. Three procedures that must not be conflated

| | Published CMS analysis | Our background validation | Our projected sensitivity |
|---|---|---|---|
| Purpose | search in data | check simulated QCD against published data | expected limits |
| Energy, luminosity | 13 TeV, 138 fb⁻¹ | **14 TeV** simulation, no luminosity used | 13.6 TeV, 355 fb⁻¹ (assumed) |
| Background | **smooth function fitted to data** (modified dijet function is the primary one) | absolute LO Pythia 8 + Delphes histogram | LO Pythia 8 + Delphes histogram, no fit |
| Role of QCD simulation | optimization and qualitative comparison | the object being tested | **is** the background prediction |
| Data | observed | CMS observed points, from HEPData | none; background-only Asimov |
| Pairing | geometric | the same geometric rule | geometric baseline **and** SPA-Net |
| Normalization uncertainty | from the fit | none shown | 20% log-normal, assumed |

## 2. QCD sample generation

All settings below were read from the production cards and logs.

| Item | Validation sample `qcd_ak4` |
|---|---|
| Process | Pythia 8.313 standalone, `HardQCD:all = on` (LO 2→2). No MadGraph, no matching or merging |
| Beam energy | **pp, 14 TeV** |
| PDF | NNPDF3.1 NNLO, α_s = 0.118 (LHAPDF 303600), used by Pythia |
| Tune | `Tune:pp 14` with explicit overrides whose values match CMS tune CP5 |
| Shower, MPI, hadronization | Pythia 8 defaults plus the tune; none switched off |
| Detector | Delphes `3.5.1pre09`, CMS-style card with particle flow, anti-kT R = 0.4 jets (R = 0.8 for the trigger leg), parametric jet-energy-scale correction |
| Pileup | none (no pileup merger in the card's execution path) |
| Ntuple filter | ≥4 AK4 jets with pT > 20 GeV; up to 10 jets stored |
| Statistics | 20 runs × 20,000 = **400,000 generated per pT-hat bin**, 8.0 M total; 5,002,946 stored |
| Seeds | 400 runs, 400 distinct seeds |

The manuscript currently quotes Delphes 3.5.1 for the signals. The QCD job script names the `3.5.1pre09` build.

**Weights.** w = σ · ε_filter · k / N_stored, which equals σ / N_generated, with k = 1.0. σ is the Pythia cross section, combined over the 20 runs with inverse-variance weights. ε_filter is stored/generated. The script stops if the stored row count disagrees with the efficiency table.

**Overlap.** The 20 bins are exclusive. Two inclusive samples (pT-hat 20–∞ and 200–∞) existed in an older AK5 production and are excluded by name, so nothing is double counted.

| pT-hat [GeV] | σ 14 TeV [pb] (validation) | ε_filter (14 TeV) | σ 13.6 TeV [pb] (sensitivity) | σ 13 TeV [pb] | 14/13 |
|---|---|---|---|---|---|
| 20–100 | 5.752e+08 | 0.0119 | 5.534e+08 | 5.223e+08 | 1.10 |
| 100–200 | 1.24e+06 | 0.3710 | 1.174e+06 | 1.077e+06 | 1.15 |
| 200–300 | 5.355e+04 | 0.5329 | 5.012e+04 | 4.532e+04 | 1.18 |
| 300–400 | 7027 | 0.6022 | 6535 | 5828 | 1.21 |
| 400–500 | 1500 | 0.6405 | 1384 | 1223 | 1.23 |
| 500–600 | 423 | 0.6619 | 388.3 | 339.5 | 1.25 |
| 600–700 | 143.3 | 0.6786 | 130.9 | 113.5 | 1.26 |
| 700–800 | 55.36 | 0.6887 | 50.28 | 43.2 | 1.28 |
| 800–900 | 23.54 | 0.6945 | 21.28 | 18.11 | 1.30 |
| 900–1000 | 10.8 | 0.6976 | 9.699 | 8.186 | 1.32 |
| 1000–1100 | 5.258 | 0.7013 | 4.69 | 3.921 | 1.34 |
| 1100–1200 | 2.682 | 0.7012 | 2.382 | 1.971 | 1.36 |
| 1200–1300 | 1.426 | 0.6999 | 1.259 | 1.033 | 1.38 |
| 1300–1400 | 0.7838 | 0.6977 | 0.6879 | 0.5574 | 1.41 |
| 1400–1500 | 0.4429 | 0.6963 | 0.386 | 0.31 | 1.43 |
| 1500–1600 | 0.256 | 0.6964 | 0.2219 | 0.1763 | 1.45 |
| 1600–1700 | 0.1514 | 0.6926 | 0.1301 | 0.1023 | 1.48 |
| 1700–1800 | 0.09085 | 0.6878 | 0.0776 | 0.06026 | 1.51 |
| 1800–1900 | 0.05538 | 0.6831 | 0.04694 | 0.03604 | 1.54 |
| 1900–∞ | 0.09286 | 0.6714 | 0.07701 | 0.05695 | 1.63 |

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

Applied in this order, with strict inequalities:

| Step | Requirement | Events | Weighted σ [pb] |
|---|---|---|---|
| Input | stored ntuple | 5,002,946 | 7.34 × 10⁶ |
| Trigger emulation | HT > 1050 GeV (jets pT > 30 GeV, \|η\| < 3.0) **or** AK8 jet pT > 550 GeV | 4,208,652 | 1093 |
| Jets | ≥4 AK4 jets with pT > 80 GeV, \|η\| < 2.5; keep the four leading in pT | 1,603,517 | 508.6 |
| Pairing | minimize \|ΔR₁ − 0.8\| + \|ΔR₂ − 0.8\| over the three pairings | 1,603,517 | 508.6 |
| Dijet ΔR | both ΔR < 2.0 | 627,009 | 145.1 |
| Dijet Δη | \|η(D₁) − η(D₂)\| < 1.1 | 397,140 | 78.9 |
| Mass asymmetry | \|m₁ − m₂\| / (m₁ + m₂) < 0.10 | 87,830 | 16.7 |
| 0.15 < α < 0.25 | m₂ⱼ > 350 GeV | 35,451 | 0.840 |
| 0.25 < α < 0.35 | m₂ⱼ > 530 GeV | 9,439 | 0.671 |
| 0.35 < α < 0.50 | m₂ⱼ > 610 GeV | 244 | 0.204 |

m₂ⱼ = (m₁ + m₂)/2 and α = m₂ⱼ/m₄ⱼ. No SPA-Net output or truth information is used.

- **α boundaries confirmed:** 0.15–0.25, 0.25–0.35, 0.35–0.50, matching the CMS Figure 9 labels and HEPData.
- **Thresholds confirmed:** 350, 530 and 610 GeV **were applied** as explicit cuts.
- **Bin-edge effect:** the HEPData bins start at 354, 526 and 606 GeV. In the middle and high categories our cut therefore removes part of the first bin. In the 14 TeV sample this lowers that bin by about 11% (middle) and 5% (high, very few events). The CMS first bins look fully populated (inferred from the smooth spectrum).

**Differences from CMS:** simulation rather than data; 14 rather than 13 TeV; Delphes rather than the full detector; no pileup; no CMS jet identification; Delphes rather than CMS jet calibration; the trigger is an idealized threshold. CMS states that its trigger is fully efficient in the search region.

## 5. Normalization and comparison

- **y-axis:** dσ/dm₂ⱼ in pb/TeV, the sum of weights in a bin divided by its width.
- **Simulation:** absolute generator cross section, k = 1. **Data:** as published.
- **This is an absolute comparison.** No shape normalization, luminosity scaling, global factor or per-category factor is applied to either side.
- **No correction** is made for beam energy, trigger efficiency or detector response.
- **Simulation errors:** √(Σw²)/width. Statistical only: no scale, PDF, tune, cross-section or jet-energy uncertainty.
- **Ratio panel:** the published figures **have none**. All ratios in this report were computed separately from the stored tables.
- The simulation is drawn in the paper's "CMS" orange because it uses the CMS selection. The histogram is our simulation; the black points are the CMS data.

## 6. Results

### 6.1 Integrated and coarse-bin simulation/data

Errors are simulation statistics only. "Data stat." is the relative error of the CMS sum.

| α | m₂ⱼ [GeV] | Data stat. | **14 TeV (published figures)** | 13 TeV (diagnostic) | 13.6 TeV sensitivity template (diagnostic) |
|---|---|---|---|---|---|
| 0.15–0.25 | 354–740 | 0.4% | 1.32 ± 0.06 | 1.05 ± 0.06 | 1.16 ± 0.01 |
| | 740–1000 | 3.5% | 1.28 ± 0.05 | 0.85 ± 0.04 | 1.09 ± 0.01 |
| | > 1000 | 18% | 1.78 ± 0.11 | 0.98 ± 0.05 | 1.40 ± 0.01 |
| | **all** | 0.3% | **1.32 ± 0.06** | **1.05 ± 0.06** | **1.16 ± 0.01** |
| 0.25–0.35 | 526–740 | 0.4% | 1.54 ± 0.14 | 1.28 ± 0.12 | 1.44 ± 0.02 |
| | 740–1000 | 1.3% | 1.57 ± 0.13 | 1.20 ± 0.15 | 1.51 ± 0.03 |
| | > 1000 | 4.2% | 2.01 ± 0.28 | 1.23 ± 0.13 | 1.69 ± 0.02 |
| | **all** | 0.4% | **1.55 ± 0.12** | **1.27 ± 0.11** | **1.45 ± 0.02** |
| 0.35–0.50 | 606–740 | 1.6% | 6.7 ± 5.0 | 0.74 ± 0.22 | 1.48 ± 0.09 |
| | 740–1000 | 2.8% | 2.16 ± 0.64 | 0.88 ± 0.22 | 1.52 ± 0.09 |
| | > 1000 | 8.7% | 1.44 ± 0.31 | 1.90 ± 0.56 | 1.77 ± 0.10 |
| | **all** | 1.4% | **5.4 ± 3.6** | **0.81 ± 0.17** | **1.50 ± 0.07** |

Integrated cross sections in the plotted range:

| α | CMS data [pb] | CMS events | 14 TeV sim. [pb] | sim. events (effective) | 13 TeV sim. [pb] | sim. events (effective) |
|---|---|---|---|---|---|---|
| 0.15–0.25 | 0.5939 ± 0.0021 | 81,668 | 0.781 ± 0.035 | 35,291 (494) | 0.623 ± 0.035 | 33,636 (316) |
| 0.25–0.35 | 0.4326 ± 0.0018 | 59,481 | 0.671 ± 0.053 | 9,439 (159) | 0.551 ± 0.047 | 8,993 (139) |
| 0.35–0.50 | 0.0377 ± 0.0005 | 5,189 | 0.204 ± 0.135 | 244 (2.3) | 0.031 ± 0.006 | 221 (24) |

Effective events = (Σw)²/Σw². They are far below the raw counts because low-pT-hat events carry large weights.

### 6.2 Shape below 1 TeV

χ² uses data and simulation statistical errors only. With so few effective events the simulation errors are themselves uncertain, so treat these as indicative.

| α | Sample | χ²/bins at ratio = 1 | χ²/dof with free normalization | fitted ratio |
|---|---|---|---|---|
| 0.15–0.25 | 14 TeV | 110.5/15 | 8.4/14 | 1.24 |
| | 13 TeV | 23.3/15 | 15.5/14 | 0.93 |
| 0.25–0.35 | 14 TeV | 60.0/10 | 4.3/9 | 1.53 |
| | 13 TeV | 20.9/10 | 20.8/9 | 1.02 |
| 0.35–0.50 | 14 TeV | 8.1/8 | 4.8/7 | 1.62 |
| | 13 TeV | 28.3/8 | 8.4/7 | 0.53 |

The fitted ratio is not the integrated ratio: the fit is pulled down by bins that happen to lack high-weight events and so also have small assigned errors.

### 6.3 Where the figures disagree with data

- **Low α:** simulation is high by a roughly constant 17–46% below 1 TeV. One offset describes the shape. Above 1 TeV the ratio rises to 1.3–2.1, but each data bin has 21 events or fewer. CMS has one event at 1856–1945 GeV where our sample has none.
- **Middle α:** simulation is high by 26–73% below 1 TeV, and by about 2.2–2.4 at 1058–1181 GeV, where the data dip.
- **High α:** no quantitative statement is possible. One event from the 200–300 GeV pT-hat bin carries 65% of the integrated cross section (0.134 of 0.204 pb), leaving 2.3 effective events.

### 6.4 Explanations

**Established**
- Beam energies differ. The generator cross section is 10–63% larger at 14 than at 13 TeV, rising with pT-hat (Section 2).
- Changing only the sample energy to 13 TeV lowers the low-α ratio from 1.32 to 1.05. Energy therefore accounts for most of that offset.
- The high-α result in the published figure is driven by a single large-weight event.

**Supported but not conclusive**
- A middle-α excess remains at 13 TeV (1.27 ± 0.11, about 2.5σ statistical). It also appears in the high-statistics 13.6 TeV template (1.45, versus 1.16 at low α). Energy alone does not appear to explain it.
- At 13 TeV the low-α ratio falls from 1.05 to 0.85 between 354–740 and 740–1000 GeV, which hints at a slightly too steep spectrum. Part of this is probably a fluctuation: the 14/13 TeV ratio of the two samples there is about 1.5, while the generator cross sections differ by about 1.3–1.4.

**Speculation: do not state as fact**
- Missing higher-order or multi-jet matrix elements, tune choice, Delphes jet response, missing pileup, or CMS trigger and jet-identification efficiency. None has been tested.

### 6.5 What the validation supports

It supports:
- The chain of cross sections, weights, selection, pairing and binning reproduces a spectrum falling over about four orders of magnitude, on an absolute scale.
- At matched energy (diagnostic), the low-α normalization agrees within about 5% overall and 15% in the coarse bins; the middle-α one within about 30%.

It does not establish:
- The accuracy of the 13.6 TeV samples used in the projection, which have no 13.6 TeV data comparison.
- Backgrounds after SPA-Net pairing or after a classifier cut. Only the geometric selection was tested.
- The high-α category at useful precision.
- A 20% normalization uncertainty.
- Anything about signal modelling or signal efficiency.

## 7. Connection to the projected sensitivity

| Question | Answer |
|---|---|
| Same QCD samples? | **No.** Validation: 14 TeV, 0.4 M generated per bin. Projection: 13.6 TeV, about 19.6 M generated-equivalent per bin (243.0 M stored events) |
| Were extra QCD samples added later? | **Yes.** Only 5% (held out from training) of the first 0.4 M per bin is used, plus 1.6 M per bin, plus nine further sets of 2 M per bin. None entered the validation figures |
| Same selection? | Geometric baseline: same trigger emulation, jets, pairing, ΔR, Δη, asymmetry and α. The mass threshold is the first bin edge (354/526/606 GeV) instead of 350/530/610 GeV. SPA-Net arms: different pairing and cuts, with no Δη or asymmetry cut |
| Same normalization? | Same formula and k = 1, then multiplied by 355 fb⁻¹. Cross sections are the 13.6 TeV ones |
| Same binning? | Same HEPData edges, but the empty high-mass tail is trimmed or merged separately for each method |
| Same templates? | **No.** Templates are rebuilt from the 13.6 TeV samples. They are simulated histograms with bin-by-bin statistical uncertainties, not fits |
| Were validation corrections propagated? | **No.** No k-factor, per-α factor or reweighting |
| Motivation of the 20%? | **None documented.** It is a configurable default labelled `ASSUMPTION` in the card metadata; the code notes that it is not a repository-derived value. One log-normal, fully correlated across the three α categories |

Because it is a single correlated parameter, the 20% term cannot absorb a *relative* offset between α categories. The validation hints at one (middle versus low α). Its effect on the limits has not been evaluated.

QCD yields in the geometric-baseline cards at 355 fb⁻¹: 245,157 / 222,545 / 20,106 events for the three α categories.

The last column of Section 6.1 divides these 13.6 TeV templates by 13 TeV data. Part of the excess is expected from the energy difference, so it is not a validation of the templates.

## 8. Suggested wording

**Safe now, for the existing figures:**

> We compare the simulated QCD multijet background, after the CMS geometric selection, with the average-dijet-mass spectra published by CMS at 13 TeV [EXO-21-010]. The simulation is generated at 14 TeV and is normalized to the leading-order Pythia 8 cross section, with no factor fitted to data. It exceeds the data by about 30% and 55% in the first two α categories; part of this excess is expected from the higher beam energy. The high-α category is limited by the simulated sample size.

**Avoid:**
- "the CMS background" for the orange histogram, or "CMS simulation" for the black points;
- "validated at 13 TeV" for the existing figures;
- "good agreement" without the numbers;
- "the 20% uncertainty is motivated by the validation";
- any suggestion that we use the CMS data-driven fit.

## 9. Reproducibility

`/maad-vol` is the project's cluster volume.

| Item | Location |
|---|---|
| Validation script | `/maad-vol/hhh_analysis/src/analysis/maad/background_validation.py` |
| Figure styling (reads stored tables only) | `/maad-vol/hhh_analysis/src/analysis/maad/plot_background_validation.py` |
| QCD input, σ and filter efficiencies | `/maad-vol/data/qcd_ak4/` (`xsec_err_*.dat`, `efficiency-t2.csv`) |
| CMS points | `/maad-vol/data/CMS-EXO-21-010/figure_9.json` |
| Output tables and settings | `/maad-vol/hhh_analysis/maad_plots/background_validation_ak4/` (`spectrum_alpha_*.csv`, `cutflow*.csv`, `configuration.json`, `REPRODUCE.md`) |
| Published PDFs | `.../background_validation_ak4/publication/`, byte-identical (MD5) to the three PDFs here |
| Production cards and logs (all three energies) | sample producer's area on uaf-2 ceph: `qcd_ak4` (14 TeV), `qcd_ak4_run2` (13 TeV), `qcd_ak4_run3` (13.6 TeV) |
| Sensitivity QCD input | `/maad-vol/mathias/combined_ak4_run3_eval/inputs/qcd_ak4_run3_eval` |
| Sensitivity card builder | `/maad-vol/spanet_cut_study/analysis_wp/make_datacards.py` |
| Sensitivity cards inspected | `/maad-vol/maad_datacards/sets/ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7/` |

```bash
cd /maad-vol/hhh_analysis
python -m src.analysis.maad.background_validation \
  --qcd-dir /maad-vol/data/qcd_ak4 \
  --output-dir /maad-vol/hhh_analysis/maad_plots/background_validation_ak4
python -m src.analysis.maad.plot_background_validation
```

Both path options are needed: the defaults point to the older AK5 sample. These commands were read from the stored records, not rerun.

**How the 13 TeV diagnostic was made.** Input: the sample producer's already-selected `qcd_dijet_pair_analysis_*` files (400 runs; 400,000 generated events per bin) and the matching cross-section files. Their selection code applies the same trigger, jet, pairing, ΔR, Δη and asymmetry requirements. We added the α and 350/530/610 GeV cuts, weighted by σ/400,000, and filled the HEPData bins. The short script was ad hoc and is not in the repository.

**Checks made for this report**
- The producer's independent selection, run on the same 14 TeV sample, gives 34,714 / 9,393 / 246 events against our 35,291 / 9,439 / 244. Integrated cross sections agree within 2.4%, 0.3% and 0.1%. The small low-α difference was not traced.
- Beam energy was read from the Pythia log of each of the 400 validation runs (14 TeV) and of the 400 13 TeV runs used here. For the 13.6 TeV production, one run was checked.
- Simulation and HEPData bin edges are identical, and the integrated 14 TeV ratios reproduce the stored `REPRODUCE.md`.

## 10. Open items

1. Remake the three figures with the 13 TeV sample. The producer's area holds 200 run directories per pT-hat bin; the diagnostic uses 20, so more statistics may be available.
2. Decide how to justify the 20% uncertainty, and whether it should be decorrelated across α.
3. Correct stored metadata that describes the pre-Run-3 QCD samples as 13 TeV. The card metadata also records as "unexplained" that the Run 3 cross sections are lower than the earlier AK4 ones; 13.6 versus 14 TeV explains the direction.

## Appendix: per-bin simulation/data (bins with CMS events)

Errors are simulation statistics only. A value of 0.00 ± 0.00 means that no simulated event fell in the bin or that the ratio rounds to zero; it is not a precise zero.

| α | m₂ⱼ [GeV] | CMS events | CMS dσ/dm₂ⱼ [pb/TeV] | 14 TeV (published) | 13 TeV (diagnostic) | 13.6 TeV template (diagnostic) |
|---|---|---|---|---|---|---|
| 0.15–0.25 | 354–386 | 28744 | 6.53 | 1.46 ± 0.15 | 1.12 ± 0.14 | 1.16 ± 0.02 |
| 0.15–0.25 | 386–419 | 18715 | 4.12 | 1.23 ± 0.09 | 1.00 ± 0.08 | 1.16 ± 0.01 |
| 0.15–0.25 | 419–453 | 11784 | 2.52 | 1.27 ± 0.11 | 1.13 ± 0.19 | 1.19 ± 0.01 |
| 0.15–0.25 | 453–489 | 8116 | 1.64 | 1.22 ± 0.07 | 1.02 ± 0.08 | 1.14 ± 0.01 |
| 0.15–0.25 | 489–526 | 5183 | 1.02 | 1.19 ± 0.08 | 0.97 ± 0.10 | 1.16 ± 0.01 |
| 0.15–0.25 | 526–565 | 3345 | 0.624 | 1.19 ± 0.06 | 0.92 ± 0.06 | 1.15 ± 0.01 |
| 0.15–0.25 | 565–606 | 2232 | 0.396 | 1.33 ± 0.11 | 0.85 ± 0.07 | 1.11 ± 0.01 |
| 0.15–0.25 | 606–649 | 1316 | 0.223 | 1.21 ± 0.07 | 0.97 ± 0.06 | 1.19 ± 0.01 |
| 0.15–0.25 | 649–693 | 863 | 0.143 | 1.23 ± 0.07 | 0.90 ± 0.06 | 1.12 ± 0.01 |
| 0.15–0.25 | 693–740 | 505 | 0.0781 | 1.39 ± 0.10 | 1.02 ± 0.10 | 1.22 ± 0.01 |
| 0.15–0.25 | 740–788 | 348 | 0.0527 | 1.17 ± 0.07 | 0.77 ± 0.07 | 1.09 ± 0.01 |
| 0.15–0.25 | 788–838 | 205 | 0.0298 | 1.42 ± 0.13 | 1.03 ± 0.08 | 1.17 ± 0.02 |
| 0.15–0.25 | 838–890 | 133 | 0.0186 | 1.30 ± 0.08 | 0.78 ± 0.05 | 1.04 ± 0.01 |
| 0.15–0.25 | 890–944 | 82 | 0.011 | 1.30 ± 0.09 | 0.82 ± 0.07 | 1.01 ± 0.01 |
| 0.15–0.25 | 944–1000 | 47 | 0.0061 | 1.33 ± 0.09 | 0.86 ± 0.08 | 1.07 ± 0.01 |
| 0.15–0.25 | 1000–1058 | 21 | 0.00263 | 1.84 ± 0.23 | 0.94 ± 0.06 | 1.39 ± 0.02 |
| 0.15–0.25 | 1058–1118 | 12 | 0.00145 | 1.74 ± 0.12 | 1.10 ± 0.13 | 1.46 ± 0.02 |
| 0.15–0.25 | 1118–1181 | 10 | 0.00115 | 1.30 ± 0.14 | 0.67 ± 0.06 | 1.03 ± 0.02 |
| 0.15–0.25 | 1181–1246 | 4 | 0.000448 | 2.09 ± 0.22 | 0.87 ± 0.09 | 1.45 ± 0.03 |
| 0.15–0.25 | 1246–1313 | 2 | 0.000217 | 1.77 ± 0.17 | 1.22 ± 0.13 | 1.60 ± 0.03 |
| 0.15–0.25 | 1856–1945 | 1 | 8.17e-05 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.02 ± 0.00 |
| 0.25–0.35 | 526–565 | 21449 | 4 | 1.64 ± 0.27 | 1.31 ± 0.23 | 1.38 ± 0.03 |
| 0.25–0.35 | 565–606 | 13706 | 2.43 | 1.53 ± 0.28 | 1.35 ± 0.23 | 1.45 ± 0.03 |
| 0.25–0.35 | 606–649 | 8891 | 1.5 | 1.47 ± 0.18 | 1.15 ± 0.25 | 1.48 ± 0.04 |
| 0.25–0.35 | 649–693 | 5487 | 0.907 | 1.26 ± 0.19 | 1.29 ± 0.19 | 1.50 ± 0.04 |
| 0.25–0.35 | 693–740 | 3594 | 0.556 | 1.68 ± 0.25 | 1.13 ± 0.15 | 1.60 ± 0.05 |
| 0.25–0.35 | 740–788 | 2304 | 0.349 | 1.43 ± 0.27 | 1.44 ± 0.33 | 1.50 ± 0.05 |
| 0.25–0.35 | 788–838 | 1407 | 0.205 | 1.73 ± 0.21 | 0.97 ± 0.17 | 1.62 ± 0.06 |
| 0.25–0.35 | 838–890 | 981 | 0.137 | 1.69 ± 0.22 | 0.74 ± 0.08 | 1.45 ± 0.04 |
| 0.25–0.35 | 890–944 | 613 | 0.0826 | 1.58 ± 0.21 | 1.51 ± 0.32 | 1.51 ± 0.05 |
| 0.25–0.35 | 944–1000 | 439 | 0.057 | 1.48 ± 0.23 | 1.24 ± 0.39 | 1.39 ± 0.05 |
| 0.25–0.35 | 1000–1058 | 254 | 0.0318 | 1.85 ± 0.60 | 1.12 ± 0.28 | 1.44 ± 0.04 |
| 0.25–0.35 | 1058–1118 | 129 | 0.0156 | 2.38 ± 0.50 | 1.06 ± 0.12 | 1.86 ± 0.06 |
| 0.25–0.35 | 1118–1181 | 73 | 0.00843 | 2.20 ± 0.42 | 1.89 ± 0.36 | 2.17 ± 0.07 |
| 0.25–0.35 | 1181–1246 | 68 | 0.00761 | 1.51 ± 0.22 | 0.77 ± 0.13 | 1.52 ± 0.06 |
| 0.25–0.35 | 1246–1313 | 37 | 0.00402 | 1.85 ± 0.36 | 1.91 ± 0.61 | 1.65 ± 0.06 |
| 0.25–0.35 | 1313–1383 | 22 | 0.00229 | 2.11 ± 0.46 | 1.12 ± 0.21 | 1.61 ± 0.05 |
| 0.25–0.35 | 1383–1455 | 12 | 0.00121 | 2.15 ± 0.45 | 1.06 ± 0.28 | 2.09 ± 0.09 |
| 0.25–0.35 | 1455–1530 | 3 | 0.000291 | 4.02 ± 1.29 | 4.53 ± 1.02 | 5.31 ± 0.25 |
| 0.25–0.35 | 1530–1607 | 7 | 0.000661 | 1.83 ± 0.61 | 0.86 ± 0.23 | 1.57 ± 0.15 |
| 0.25–0.35 | 1607–1687 | 3 | 0.000273 | 1.62 ± 0.32 | 1.01 ± 0.22 | 1.89 ± 0.15 |
| 0.25–0.35 | 1945–2037 | 1 | 7.91e-05 | 0.73 ± 0.25 | 0.19 ± 0.09 | 0.61 ± 0.07 |
| 0.25–0.35 | 2037–2132 | 1 | 7.66e-05 | 0.28 ± 0.09 | 0.22 ± 0.08 | 0.41 ± 0.05 |
| 0.35–0.50 | 606–649 | 1782 | 0.301 | 11.36 ± 10.34 | 0.35 ± 0.14 | 1.50 ± 0.14 |
| 0.35–0.50 | 649–693 | 1171 | 0.194 | 3.51 ± 2.16 | 0.70 ± 0.39 | 1.49 ± 0.15 |
| 0.35–0.50 | 693–740 | 774 | 0.12 | 0.94 ± 0.68 | 1.73 ± 0.82 | 1.43 ± 0.16 |
| 0.35–0.50 | 740–788 | 505 | 0.0765 | 2.39 ± 1.18 | 0.81 ± 0.41 | 1.59 ± 0.16 |
| 0.35–0.50 | 788–838 | 319 | 0.0464 | 2.67 ± 1.70 | 0.82 ± 0.41 | 1.65 ± 0.25 |
| 0.35–0.50 | 838–890 | 233 | 0.0326 | 1.05 ± 0.67 | 0.54 ± 0.25 | 1.26 ± 0.13 |
| 0.35–0.50 | 890–944 | 155 | 0.0209 | 2.05 ± 0.74 | 1.19 ± 0.77 | 1.17 ± 0.14 |
| 0.35–0.50 | 944–1000 | 84 | 0.0109 | 2.11 ± 0.91 | 1.88 ± 0.83 | 1.96 ± 0.25 |
| 0.35–0.50 | 1000–1058 | 55 | 0.0069 | 1.00 ± 0.52 | 1.31 ± 0.78 | 1.84 ± 0.20 |
| 0.35–0.50 | 1058–1118 | 40 | 0.00485 | 1.52 ± 0.72 | 1.39 ± 1.00 | 1.77 ± 0.22 |
| 0.35–0.50 | 1118–1181 | 30 | 0.00346 | 2.03 ± 0.96 | 1.48 ± 1.30 | 1.26 ± 0.15 |
| 0.35–0.50 | 1181–1246 | 17 | 0.0019 | 0.52 ± 0.26 | 6.87 ± 3.48 | 1.81 ± 0.28 |
| 0.35–0.50 | 1246–1313 | 11 | 0.00119 | 1.15 ± 0.53 | 0.91 ± 0.60 | 1.81 ± 0.21 |
| 0.35–0.50 | 1313–1383 | 7 | 0.000727 | 0.35 ± 0.20 | 0.52 ± 0.28 | 1.78 ± 0.26 |
| 0.35–0.50 | 1383–1455 | 1 | 0.000101 | 5.46 ± 2.71 | 7.12 ± 6.26 | 8.79 ± 1.57 |
| 0.35–0.50 | 1455–1530 | 2 | 0.000194 | 2.55 ± 1.92 | 0.11 ± 0.05 | 2.11 ± 0.32 |
| 0.35–0.50 | 1607–1687 | 3 | 0.000273 | 4.38 ± 2.85 | 0.26 ± 0.23 | 0.54 ± 0.09 |
