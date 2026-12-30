# Projected sensitivity: original vs pairwise attention, colour-octet dijet pairs

Projected 95% CL upper limits on the colour-octet scalar cross section times branching fraction for paired dijets, 355 fb-1 at 13.6 TeV, Delphes simulation. Three strategies are compared at eleven generated masses from 500 to 1500 GeV: the CMS geometric pairing of EXO-21-010, SPA-Net with the original attention, and SPA-Net with the pairwise-attention module. Each is shown with assignment only, and again with SPA-Net's event-classification head. The limits come from Combine's asymptotic CLs with the same three strict alpha categories, the same binning and the same nuisances in every arm; the CMS arm is byte-for-byte the same histogram set in each card set, which is why its curve is identical in every figure.

## 1. Working points

| branch | strategy | selection | card set |
| --- | --- | --- | --- |
| assignment only | CMS geometric pairing | four leading selected jets, pairing minimises sum \|dR_i - 0.8\|, both dR < 2.0, \|d-eta(D1,D2)\| < 1.1, mass asymmetry < 0.10 | `ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7 (method cms_dr)` |
| assignment only | SPA-Net, original attention | both within-dijet dR < 1.4, min detection probability > 0.7, no d-eta cut, no mass-asymmetry cut | `ak4_run3_presel_vanilla_9M_assignment_only_no_deta_asym_dr1p4_det0p7` |
| assignment only | SPA-Net, pairwise attention | both within-dijet dR < 1.6, min detection probability > 0.7, no d-eta cut, no mass-asymmetry cut | `ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7` |
| with classification | CMS geometric pairing | as above; the baseline has no event-level tagger | `ak4_run3_presel_pairwise_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p995 (method cms_dr)` |
| with classification | SPA-Net, original attention | both dR < 1.8, min detection probability > 0.7, signal-class probability > 0.995 | `ak4_run3_presel_vanilla_9M_clsscore_no_deta_asym_dr1p8_det0p7_cls0p995` |
| with classification | SPA-Net, pairwise attention | both dR < 2.0, min detection probability > 0.7, signal-class probability > 0.995 | `ak4_run3_presel_pairwise_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p995` |

Each architecture's working point was chosen by one rule applied to both arms, over the same candidate list: among the points put through Combine, take the most masses at which the SPA-Net limit beats the CMS geometric baseline; break ties by the fewest steps at which the median limit on the signal strength falls as the mass rises (a falling r-limit between adjacent masses is a thin-MC fit instability, not a physical gain); break what remains by the geometric mean of limit(CMS)/limit(SPA-Net) over the eleven masses. The rule reproduces the pairwise arm's existing assignment-only choice (dR < 1.6, DP > 0.7). In the classification branch it moves the pairwise arm from the earlier choice of P(S) > 0.99 to P(S) > 0.995, which is the one place where these figures depart from the working point behind the earlier pairwise limit PDFs sitting in the Overleaf project; `main.tex` includes none of those, so nothing typeset depends on the earlier choice. The original arm was evaluated at 20 working points and the pairwise arm at 45, with the original arm built at every leading pairwise point so that neither arm is favoured by having been searched harder. The two pairwise classifier points are not separated by the simulated statistics now available: with the bin-by-bin MC-statistics nuisances frozen their order reverses (2.248 at P(S) > 0.99 against 2.214 at P(S) > 0.995), so the nominal 2.772 against 2.592 is a preference of the rule, not a measured improvement. P(S) > 0.995 is kept because the rule was fixed before the sets were ranked.

## 2. Assignment-only branch

**Assignment only** — median expected 95% CL upper limit on σ×B [pb].

| $M_S$ [GeV] | 500 | 600 | 700 | 800 | 900 | 1000 | 1100 | 1200 | 1300 | 1400 | 1500 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| generated σ×B | 4.12 | 1.41 | 0.548 | 0.232 | 0.105 | 0.0499 | 0.0248 | 0.0127 | 0.00669 | 0.0036 | 0.00197 |
| CMS geometric pairing | 1.19 | 0.832 | 0.451 | 0.277 | 0.166 | 0.121 | 0.0789 | 0.0603 | 0.0418 | 0.0296 | 0.023 |
| SPA-Net, original attention | 2.97 | 0.894 | 0.357 | 0.185 | 0.0875 | 0.0568 | 0.0336 | 0.0292 | 0.0216 | 0.0202 | 0.0168 |
| SPA-Net, pairwise attention | 0.673 | 0.512 | 0.309 | 0.147 | 0.088 | 0.0561 | 0.034 | 0.0272 | 0.0207 | 0.017 | 0.0139 |

Ratio to the CMS geometric baseline (above 1 means the stronger limit):

| $M_S$ [GeV] | 500 | 600 | 700 | 800 | 900 | 1000 | 1100 | 1200 | 1300 | 1400 | 1500 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CMS / original | 0.4 | 0.931 | 1.26 | 1.5 | 1.89 | 2.14 | 2.35 | 2.07 | 1.93 | 1.47 | 1.37 |
| CMS / pairwise | 1.77 | 1.62 | 1.46 | 1.89 | 1.88 | 2.17 | 2.32 | 2.22 | 2.02 | 1.74 | 1.65 |
| original / pairwise | 4.42 | 1.74 | 1.16 | 1.26 | 0.994 | 1.01 | 0.989 | 1.07 | 1.04 | 1.19 | 1.21 |

* **SPA-Net, original attention** against the CMS geometric baseline: geometric mean **1.436**, stronger at **9/11** masses (per-mass range 0.400–2.345).
* **SPA-Net, pairwise attention** against the CMS geometric baseline: geometric mean **1.868**, stronger at **11/11** masses (per-mass range 1.459–2.320).
* **Pairwise against original attention**: geometric mean **1.301**, pairwise stronger at **9/11** masses (per-mass range 0.989–4.418).
* Exclusion reach, CMS geometric pairing: **752 GeV**.
* Exclusion reach, SPA-Net, original attention: **958 GeV**.
* Exclusion reach, SPA-Net, pairwise attention: **960 GeV**.

## 3. With the event-classification head

The CMS geometric baseline has no event-level tagger, so this branch is **not** a like-for-like comparison with it; it is reported separately for exactly that reason. The two SPA-Net curves are directly comparable with each other.

**With classification** — median expected 95% CL upper limit on σ×B [pb].

| $M_S$ [GeV] | 500 | 600 | 700 | 800 | 900 | 1000 | 1100 | 1200 | 1300 | 1400 | 1500 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| generated σ×B | 4.12 | 1.41 | 0.548 | 0.232 | 0.105 | 0.0499 | 0.0248 | 0.0127 | 0.00669 | 0.0036 | 0.00197 |
| CMS geometric pairing | 1.19 | 0.832 | 0.451 | 0.277 | 0.166 | 0.121 | 0.0789 | 0.0603 | 0.0418 | 0.0296 | 0.023 |
| SPA-Net, original attention | 2.4 | 0.721 | 0.282 | 0.134 | 0.0696 | 0.0382 | 0.0204 | 0.0126 | 0.00914 | 0.0056 | 0.00478 |
| SPA-Net, pairwise attention | 0.859 | 0.469 | 0.202 | 0.114 | 0.063 | 0.034 | 0.02 | 0.0169 | 0.0111 | 0.00906 | 0.00678 |

Ratio to the CMS geometric baseline (above 1 means the stronger limit):

| $M_S$ [GeV] | 500 | 600 | 700 | 800 | 900 | 1000 | 1100 | 1200 | 1300 | 1400 | 1500 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CMS / original | 0.496 | 1.15 | 1.6 | 2.08 | 2.38 | 3.18 | 3.87 | 4.79 | 4.57 | 5.29 | 4.82 |
| CMS / pairwise | 1.39 | 1.77 | 2.23 | 2.43 | 2.63 | 3.57 | 3.95 | 3.57 | 3.78 | 3.27 | 3.4 |
| original / pairwise | 2.8 | 1.54 | 1.4 | 1.17 | 1.11 | 1.12 | 1.02 | 0.746 | 0.826 | 0.618 | 0.705 |

* **SPA-Net, original attention** against the CMS geometric baseline: geometric mean **2.561**, stronger at **10/11** masses (per-mass range 0.496–5.292).
* **SPA-Net, pairwise attention** against the CMS geometric baseline: geometric mean **2.772**, stronger at **11/11** masses (per-mass range 1.386–3.952).
* **Pairwise against original attention**: geometric mean **1.082**, pairwise stronger at **7/11** masses (per-mass range 0.618–2.795).
* Exclusion reach, CMS geometric pairing: **752 GeV**.
* Exclusion reach, SPA-Net, original attention: **1203 GeV**.
* Exclusion reach, SPA-Net, pairwise attention: **1143 GeV**.

## 4. Control: both architectures at one working point

The working points above are each architecture's own optimum, so part of the difference between them is the difference in where the optimum sits. These two control comparisons remove that: both architectures are read at one and the same selection, so only the network differs. Both use the pairwise arm's published working points, which is also the diagnostic the brief asked for.

### 4.1 Assignment only, both dR < 1.6, DP > 0.7

* **SPA-Net, original attention** against the CMS geometric baseline: geometric mean **1.387**, stronger at **8/11** masses (per-mass range 0.246–2.530).
* **SPA-Net, pairwise attention** against the CMS geometric baseline: geometric mean **1.868**, stronger at **11/11** masses (per-mass range 1.459–2.320).
* **Pairwise against original attention**: geometric mean **1.347**, pairwise stronger at **6/11** masses (per-mass range 0.742–7.194).
* Exclusion reach, CMS geometric pairing: **752 GeV**.
* Exclusion reach, SPA-Net, original attention: **773 GeV**.
* Exclusion reach, SPA-Net, pairwise attention: **960 GeV**.

### 4.2 With classification, both dR < 2.0, DP > 0.7, P(S) > 0.99

* **SPA-Net, original attention** against the CMS geometric baseline: geometric mean **1.983**, stronger at **9/11** masses (per-mass range 0.377–5.333).
* **SPA-Net, pairwise attention** against the CMS geometric baseline: geometric mean **2.592**, stronger at **11/11** masses (per-mass range 1.705–3.678).
* **Pairwise against original attention**: geometric mean **1.308**, pairwise stronger at **6/11** masses (per-mass range 0.682–4.518).
* Exclusion reach, CMS geometric pairing: **752 GeV**.
* Exclusion reach, SPA-Net, original attention: **769 GeV**.
* Exclusion reach, SPA-Net, pairwise attention: **1058 GeV**.

| branch | card set, original | card set, pairwise |
| --- | --- | --- |
| assignment only | `ak4_run3_presel_vanilla_9M_assignment_only_no_deta_asym_dr1p6_det0p7` | `ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7` |
| with classification | `ak4_run3_presel_vanilla_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p99` | `ak4_run3_presel_pairwise_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p99` |

## 5. Model provenance

| # | strategy | run | checkpoint | epoch | val. avg. jet accuracy | classification head | signal predictions | QCD predictions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CMS geometric pairing | — | — | — | — | — | — | — |
| 2, 4 | SPA-Net, original attention | `combined_ak4_run3_qcd_octet_balanced` | `version_0/checkpoints/epoch=84-step=102680-validation_average_jet_accuracy=0.463.ckpt` | 84 | 0.463067 | 2 classes (QCD, octet) | `/maad-vol/billy/spanet_cut_study_vanilla/predictions` (11 masses) | 9 extra groups, 70,822,489 rows, produced 2026-12-28/29 |
| 3, 5 | SPA-Net, pairwise attention | `combined_ak4_run3_qcd_octet_pairwise_balanced` | `version_1/checkpoints/epoch=105-step=128048-validation_average_jet_accuracy=0.495.ckpt` | 105 | 0.494527 | 2 classes (QCD, octet) | existing | existing |

The two runs' `options.json` differ only in `use_pairwise_interactions`; every other hyper-parameter, the training file and the event selection are identical, so the comparison isolates the attention module. For both runs the best validation checkpoint is not in the newest version directory, and was selected on `validation_average_jet_accuracy`, never on test performance. The original-attention checkpoint was identified by comparing each candidate's predictions against the stored evaluation file: version_0 epoch 84 reproduced 49,993 of 49,993 assignments exactly, while every other candidate agreed on at most 76%.

## 6. Caveats

* These are projections from Delphes fast simulation with a parametric detector response, not a CMS result, and carry no CMS endorsement.
* The background is QCD multijet only. No other standard-model process is included, and no data-driven background estimate is made.
* The limits use template histograms with `autoMCStats 10 0 1` on the background. Freezing the bin-by-bin MC-statistics nuisances leaves every arm's advantage over the CMS baseline above 1 but moves the margins: assignment only 1.436 -> 1.109 (original) and 1.868 -> 1.562 (pairwise); with classification 2.561 -> 2.186 (original) and 2.772 -> 2.214 (pairwise). The ordering between the architectures does not change in either branch.
* Within the classification branch the pairwise arm's two candidate thresholds are not separated by the simulated statistics now available. P(S) > 0.995 and P(S) > 0.99 give geometric means of 2.772 and 2.592 against the CMS baseline in the nominal fit, but 2.214 and 2.248 with the bin-by-bin MC-statistics nuisances frozen, so which of the two is preferred is set by the MC-statistics treatment rather than by the selection. The figures use 0.995, the point the working-point rule selects. The lead of pairwise over original attention quoted in this branch is correspondingly soft: 1.082 with each arm at its own optimum, and 1.012 if the pairwise arm is read at 0.99 while the original arm keeps its own. The control figure, which reads both arms at 0.99, gives 1.308.
* After the tightest selections the highest alpha panel can be left with very little simulated QCD; the minimum effective entry count per bin reaches 1 in every arm, the baseline included. Every working point reported here produces a converged fit at all eleven masses with ordered quantiles, but the per-mass numbers at 500-700 GeV are the least stable part of the comparison. At 500 GeV the original-attention arm is the one place where a SPA-Net curve is far worse than both the baseline and the other architecture (2.97 pb against 1.19 and 0.673): the signal there sits at the low edge of the first alpha panel and the arm keeps too little of it. Every geometric mean quoted here includes that point.
* The classification branch cannot be read as a like-for-like comparison against the CMS geometric baseline, which has no event-level tagger. Within that branch the two SPA-Net curves are directly comparable with each other.
* All eleven masses are present in the training sample of both networks. No held-out-mass test has been done, so nothing here supports a claim that either network is mass-agnostic.
* The exclusion reach quoted for each strategy is where the median limit crosses the generated sigma x B, found by log-linear interpolation between adjacent generated masses; with points 100 GeV apart it is a reading of the figure, not a measurement.

## 7. Reproducing

```
# inference, per architecture (nine extra QCD groups plus the eleven signal masses)
PREDICT_DEVICE=gpu python3 /maad-vol/billy/predict_octet_extra.py <model_dir> <ckpt>

# cached observables and the working-point scan
cd /maad-vol/spanet_cut_study_vanilla && python3 scripts/build_cache.py && python3 scripts/build_cls_cache.py 6

# one card set per working point (assignment only, then with the classifier)
bash scripts/build_wp9v.sh      <dr_max> <det_min> <tag>
bash scripts/build_wp9v_cls.sh  <dr_max> <det_min> <log(P_S/P_QCD)> <tag>

# limits, on uaf-2 inside the el8 container
JOBS=16 RMAX=100 bash ship_and_run.sh <set> [<set> ...]

# figures and this summary
python3 -m src.analysis.maad.plot_octet_limits_architecture \
  --assignment-vanilla  ak4_run3_presel_vanilla_9M_assignment_only_no_deta_asym_dr1p4_det0p7 \
  --assignment-pairwise ak4_run3_presel_pairwise_9M_assignment_only_no_deta_asym_dr1p6_det0p7 \
  --classifier-vanilla  ak4_run3_presel_vanilla_9M_clsscore_no_deta_asym_dr1p8_det0p7_cls0p995 \
  --classifier-pairwise ak4_run3_presel_pairwise_9M_clsscore_no_deta_asym_dr2p0_det0p7_cls0p995
python3 /maad-vol/billy/make_architecture_md.py <assignment.csv> <classification.csv> \
  arch_provenance.json OCTET_ARCHITECTURE_SENSITIVITY.md <assignment_same_wp.csv> <classification_same_wp.csv>
```

