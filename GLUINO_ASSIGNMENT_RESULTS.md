# Gluino jet assignment — numerical results for Sec. 4.B

Generated 2026-12-29 02:52 UTC by `src/analysis/maad/gluino/make_results_md.py` from the CSVs in
`maad_plots/gluino_sec4b/`, which are also the only input to the two figures.
Every number below is computed from those files; none is typed in by hand.

The two figures this accompanies:

* `gluino_resonance_efficiency_vs_mass.pdf`
* `gluino_event_efficiency_vs_mass.pdf`

---

## 1. Experimental setup

### Training

| | SPA-Net, original attention | SPA-Net, pairwise attention |
|---|---|---|
| Training run | `ak4_qcd_gluino_run3_presel_500_2500_vanilla` | `ak4_qcd_gluino_run3_presel_500_2500_pairwise` |
| Log version | `version_2` | `version_2` |
| Selected epoch | 79 | 38 |
| Best validation jet accuracy | 0.132891 | 0.197887 |
| Parameters | 12,003,029 | 12,003,296 |
| Training status | running (epoch ~105 at freeze time) | running (epoch ~122 at freeze time) |
| Epoch reached at freeze time | 105 | 122 |

Checkpoints:

```
original : /maad-vol/logs/ak4_qcd_gluino_run3_presel_500_2500_vanilla/version_2/checkpoints/epoch=79-step=194960-validation_average_jet_accuracy=0.133.ckpt
pairwise : /maad-vol/logs/ak4_qcd_gluino_run3_presel_500_2500_pairwise/version_2/checkpoints/epoch=38-step=95043-validation_average_jet_accuracy=0.198.ckpt
```

Both are the **best validation checkpoint of the whole run**, selected on
`validation_average_jet_accuracy` with `find_best_ckpt.py`, which globs every
`version_*` directory. That matters here: each pod replacement opens a new
version directory with a fresh top-k, so `best_model_path` out of the newest
`last.ckpt` points at a worse file. The original-attention run is exactly that
case — its true best is in `version_2` while `version_5` is the newest.
No checkpoint was selected on test performance. Only one seed per architecture
exists; there is no seed ensemble, and the intervals below are finite-test-sample
uncertainties, not training-seed uncertainties.

**Both trainings were still running when these checkpoints were frozen.**
Neither best-validation value had moved for tens of epochs at that point.

### Training configuration

| | value |
|---|---|
| Benchmark | RPV gluino pair production, $\tilde{g} \to qqq$ (u d s) |
| Mass points | 21 points, 500-2500 GeV, 100 GeV spacing |
| Production | AK4 Run 3, Delphes, 13.6 TeV |
| Training file | `/maad-vol/data/combined_ak4_qcd_gluino_run3_after_pre_selection_dataset/combined_train_ak4_qcd_gluino_run3_after_preselection_trijet.h5` |
| Training / validation events | 19,971,147 / 1,051,114 (last 5% of the training file, contiguous) |
| Background in training | QCD multijet, included |
| Heads | jet assignment + detection + event classification (QCD vs signal) |
| Explicit mass input | none — the network is mass-agnostic |
| Jet inputs | `pt`, `eta`, `sinphi`, `cosphi`, `mass`, `ptd`, `ncharged`, `nneutrals`, `meansqdeltar` |
| Jets seen | all 10 stored jets; `limit_to_num_jets = 0` |
| Batch size | 2048 per process x 4 GPUs |
| Optimiser | AdamW, lr 0.0005, 10.0 warm-up epochs, cosine over 500 |
| Loss scales | assignment 20.0, detection 1.0, classification 1.0 |

### The only difference between the two architectures

The two option files differ in **exactly one line**, verified by `diff` on the
`options.json` each run recorded in its own log directory:

```
"use_pairwise_interactions": 1   (pairwise)
"use_pairwise_interactions": 0   (original)
```

Nothing else differs — not the architecture dimensions, the optimiser, the
learning rate, the dropout, the loss scales, nor `dataset_randomization: 0`,
so both runs see the same events in the same order.

Pairwise attention adds a **267-parameter** module (12,003,296 against 12,003,029 in total): the
four ParT-style two-body features of every jet pair

$$\ln k_T,\quad \ln z,\quad \ln \Delta R,\quad \ln m^2$$

embedded by a 1x1-convolution stack into a per-head additive attention bias
(`spanet/network/jet_reconstruction_pairwise/pairwise_features.py`).
**These are the same four features the octet model uses**:
`num_pairwise_features` is 4 by default and is overridden in neither the octet
nor the gluino option file. **There is no explicit three-body feature** — the
module computes pair quantities only, and the trijet structure is left for the
attention stack to assemble.

### Evaluation sample

```
/maad-vol/data/combined_ak4_qcd_gluino_run3_after_pre_selection_dataset/combined_test_ak4_qcd_gluino_run3_after_preselection_trijet.h5
```

The held-out test split: the last 5%% of every input file, split by event in file
order before any shuffling, so no training or validation event can appear here.
Training and test come from two different files written by the same split.

Preselection, already applied in the file — CMS-EXO-17-030 (arXiv:1810.10092),
Table 2, **region 1**, the least restrictive region and a strict superset of
regions 2-4:

* at least six AK4 jets with $p_T > 30$ GeV and $|\eta| < 2.4$
* $H_T > 650$ GeV over those jets
* sixth-hardest such jet $p_T > 40$ GeV

This evaluation applies **no further event selection**. In particular it does
**not** apply the paired-dijet preselection of CMS-EXO-21-010 ($H_T > 1050$ GeV
or AK8 $p_T > 550$ GeV, four jets above 80 GeV), which the earlier gluino
plotting pipeline layered on top of the test file and which is the wrong
selection for a trijet search; and it applies no mass-dependent region cut,
because the network is mass-agnostic and the four methods must be compared on
one common sample. No jet is ever removed from an event: the preselection
removes whole events only, so stored jet indices and truth assignments are
never remapped.

QCD events (%s of the %s preselected events) carry no gluino and no
reconstruction target; they are excluded from both metrics.

### Traditional baselines

Both are the existing repository implementations, used unchanged:

* **Mass asymmetry $A_m$** (`mass_agnostic_baseline_gluino.py`): of the 10 ways
  to split the six candidate jets into two unordered triplets, take the one
  minimising $A_m = |m_1 - m_2| / (m_1 + m_2)$ (CMS-EXO-17-030 Eq. 5). No mass
  hypothesis enters.
* **Dalitz distance $D^2_{[3,2]}$** (`dalitz_d2_baseline_gluino.py`): over the
  same 10 splits, minimise $D^2(t_1) + D^2(t_2)$ with
  $D^2_{[3,2]} = \sum_{ab} (\hat{m}_{ab} - 1/\sqrt{3})^2$ (Eqs. 1-2). It judges
  each triplet on its internal shape alone and says nothing about the two
  triplets having equal mass.

**Candidate jet collection — a discrepancy to be aware of.** Both baselines use
the **six highest-$p_T$ stored jets**, not the six highest-$p_T$ jets satisfying
the trijet preselection requirements ($p_T > 30$ GeV, $|\eta| < 2.4$). The
stored collection keeps jets down to $p_T \approx 20$ GeV with no $\eta$ cut, so
the two differ whenever a jet outside the analysis acceptance outranks a jet
inside it. Measured on this sample, the two collections coincide in
**92.79%** of preselected signal events.
The implementations were **not** changed; this is reported so the manuscript can
state the convention it actually used.

SPA-Net, by contrast, reads **all 10 stored jets**. Restricting the candidate set
to six leading jets is a combinatorics-management choice intrinsic to the
cut-based methods, and its cost is part of their performance.

### Candidate multiplicity

Every method emits **exactly two trijet candidates in every preselected event**.
For SPA-Net this is the fixed-multiplicity readout (`assume_all_acceptable`):
the top assignment of each of the two event particles, kept whatever the
detection probability says. Not applied: detection-probability thresholds,
DP-based candidate rejection or event categorisation, event-classification
thresholds, $A_m$ or $D^2$ working-point cuts, and any downstream search
selection. The two baselines always emit two triplets by construction.

Verified on every prediction file: the three jet indices of a candidate are
distinct and in range, and the two candidates of an event share no jet.

### Metric definitions

**Resonance-level efficiency** $\varepsilon_\mathrm{res} = N_\mathrm{correct} / N_\mathrm{target}$.
$N_\mathrm{target}$ counts every truth gluino whose three decay jets were matched
to stored jets (`TARGETS/go*/mask`). A candidate is correct when its three jet
indices equal a target's three jet indices **as a set**: the three quarks within
a gluino are interchangeable and the two gluinos are interchangeable. A target
can be found at most once. The denominator is **method-independent by
construction** — it includes targets whose jets lie outside the six leading jets
a traditional algorithm ever looks at.

**Event-level efficiency**
$\varepsilon_\mathrm{evt} = N_\mathrm{both\ correct} / N_\mathrm{both\ reconstructible}$,
over preselected signal events in which **both** gluinos are matched, counting
events where both predicted triplets recover the two targets. This is the direct
analogue of `event_efficiency_2_targets` in the octet figures of Sec. 4.A
(`src/analysis/utils.calc_event_efficiency`), and is not `avg_event_purity`.

### Statistical treatment

68%% Clopper-Pearson intervals throughout, the same construction as the octet
figures. One caveat carried over from Sec. 4.A: at resonance level an event
contributes up to two correlated trials, so the binomial interval can understate
the true one by at most $\sqrt{2}$.

For the pairwise-minus-original difference a **paired bootstrap over events** is
also given (2000 replicas, seed 20261229), resampling the same event indices for both
models so that the shared sample cancels and the difference is tested directly.
These are finite-test-sample uncertainties. They say nothing about
training-seed variation, which is not measured: one seed per architecture exists.

---

## 2. Complete numerical results

### 2.1 Sample composition

| $m_{\tilde{g}}$ [GeV] | preselected events | reconstructible gluinos | events with two | fraction with two | within the six leading jets |
|---|---|---|---|---|---|
| 500 | 34806 | 51273 | 18441 | 0.5298 | 0.6285 |
| 600 | 39023 | 58157 | 21268 | 0.5450 | 0.6468 |
| 700 | 41594 | 62828 | 23319 | 0.5606 | 0.6669 |
| 800 | 43281 | 65977 | 24725 | 0.5713 | 0.6770 |
| 900 | 44437 | 68035 | 25584 | 0.5757 | 0.6916 |
| 1000 | 45235 | 69814 | 26495 | 0.5857 | 0.7002 |
| 1100 | 45852 | 70842 | 26900 | 0.5867 | 0.7169 |
| 1200 | 46275 | 71769 | 27349 | 0.5910 | 0.7282 |
| 1300 | 46687 | 72636 | 27803 | 0.5955 | 0.7330 |
| 1400 | 46906 | 73410 | 28277 | 0.6028 | 0.7459 |
| 1500 | 46948 | 73470 | 28321 | 0.6032 | 0.7536 |
| 1600 | 47262 | 73959 | 28459 | 0.6022 | 0.7608 |
| 1700 | 47365 | 74445 | 28802 | 0.6081 | 0.7692 |
| 1800 | 47531 | 74829 | 28999 | 0.6101 | 0.7756 |
| 1900 | 47588 | 74998 | 29156 | 0.6127 | 0.7843 |
| 2000 | 47604 | 75207 | 29286 | 0.6152 | 0.7867 |
| 2100 | 47836 | 75362 | 29202 | 0.6105 | 0.7975 |
| 2200 | 47777 | 75643 | 29405 | 0.6155 | 0.7988 |
| 2300 | 47769 | 75689 | 29528 | 0.6181 | 0.8037 |
| 2400 | 47901 | 75918 | 29595 | 0.6178 | 0.8110 |
| 2500 | 47963 | 76087 | 29654 | 0.6183 | 0.8128 |
| **total** | **957640** | **1490348** | **570568** | 0.5958 | 0.7469 |

The last column is the ceiling the two traditional algorithms work under: the
fraction of reconstructible gluinos whose three jets all lie among the six
leading stored jets, the only jets those algorithms ever consider. The
remaining **25.31%** are unreachable for them at any working point, while
SPA-Net reads all 10 stored jets. It is a property of the sample, not of any
method, and it is in the denominator of every curve by design.

### 2.2 Resonance-level efficiency

Uncertainties are 68%% Clopper-Pearson.

| $m_{\tilde{g}}$ [GeV] | reconstructible gluinos | Mass asymmetry $A_m$ | Dalitz distance $D^2_{[3,2]}$ | SPA-Net, original | SPA-Net, pairwise |
|---|---|---|---|---|---|
| 500 | 51273 | 0.1267$^{+0.0015}_{-0.0015}$ | 0.0694$^{+0.0011}_{-0.0011}$ | 0.1805$^{+0.0017}_{-0.0017}$ | 0.2751$^{+0.0020}_{-0.0020}$ |
| 600 | 58157 | 0.1376$^{+0.0014}_{-0.0014}$ | 0.0701$^{+0.0011}_{-0.0011}$ | 0.1911$^{+0.0016}_{-0.0016}$ | 0.2924$^{+0.0019}_{-0.0019}$ |
| 700 | 62828 | 0.1497$^{+0.0014}_{-0.0014}$ | 0.0677$^{+0.0010}_{-0.0010}$ | 0.1869$^{+0.0016}_{-0.0015}$ | 0.2857$^{+0.0018}_{-0.0018}$ |
| 800 | 65977 | 0.1535$^{+0.0014}_{-0.0014}$ | 0.0678$^{+0.0010}_{-0.0010}$ | 0.1864$^{+0.0015}_{-0.0015}$ | 0.2815$^{+0.0018}_{-0.0017}$ |
| 900 | 68035 | 0.1611$^{+0.0014}_{-0.0014}$ | 0.0681$^{+0.0010}_{-0.0010}$ | 0.1851$^{+0.0015}_{-0.0015}$ | 0.2818$^{+0.0017}_{-0.0017}$ |
| 1000 | 69814 | 0.1691$^{+0.0014}_{-0.0014}$ | 0.0639$^{+0.0009}_{-0.0009}$ | 0.1807$^{+0.0015}_{-0.0015}$ | 0.2844$^{+0.0017}_{-0.0017}$ |
| 1100 | 70842 | 0.1734$^{+0.0014}_{-0.0014}$ | 0.0656$^{+0.0009}_{-0.0009}$ | 0.1886$^{+0.0015}_{-0.0015}$ | 0.2912$^{+0.0017}_{-0.0017}$ |
| 1200 | 71769 | 0.1811$^{+0.0014}_{-0.0014}$ | 0.0625$^{+0.0009}_{-0.0009}$ | 0.1930$^{+0.0015}_{-0.0015}$ | 0.2975$^{+0.0017}_{-0.0017}$ |
| 1300 | 72636 | 0.1801$^{+0.0014}_{-0.0014}$ | 0.0614$^{+0.0009}_{-0.0009}$ | 0.1925$^{+0.0015}_{-0.0015}$ | 0.3008$^{+0.0017}_{-0.0017}$ |
| 1400 | 73410 | 0.1858$^{+0.0014}_{-0.0014}$ | 0.0588$^{+0.0009}_{-0.0009}$ | 0.1991$^{+0.0015}_{-0.0015}$ | 0.3069$^{+0.0017}_{-0.0017}$ |
| 1500 | 73470 | 0.1918$^{+0.0015}_{-0.0014}$ | 0.0581$^{+0.0009}_{-0.0009}$ | 0.2058$^{+0.0015}_{-0.0015}$ | 0.3157$^{+0.0017}_{-0.0017}$ |
| 1600 | 73959 | 0.1951$^{+0.0015}_{-0.0015}$ | 0.0586$^{+0.0009}_{-0.0009}$ | 0.2100$^{+0.0015}_{-0.0015}$ | 0.3191$^{+0.0017}_{-0.0017}$ |
| 1700 | 74445 | 0.1956$^{+0.0015}_{-0.0014}$ | 0.0557$^{+0.0008}_{-0.0008}$ | 0.2236$^{+0.0015}_{-0.0015}$ | 0.3378$^{+0.0017}_{-0.0017}$ |
| 1800 | 74829 | 0.1985$^{+0.0015}_{-0.0015}$ | 0.0572$^{+0.0009}_{-0.0008}$ | 0.2349$^{+0.0016}_{-0.0015}$ | 0.3506$^{+0.0017}_{-0.0017}$ |
| 1900 | 74998 | 0.2032$^{+0.0015}_{-0.0015}$ | 0.0527$^{+0.0008}_{-0.0008}$ | 0.2517$^{+0.0016}_{-0.0016}$ | 0.3636$^{+0.0018}_{-0.0018}$ |
| 2000 | 75207 | 0.2044$^{+0.0015}_{-0.0015}$ | 0.0527$^{+0.0008}_{-0.0008}$ | 0.2639$^{+0.0016}_{-0.0016}$ | 0.3786$^{+0.0018}_{-0.0018}$ |
| 2100 | 75362 | 0.2069$^{+0.0015}_{-0.0015}$ | 0.0547$^{+0.0008}_{-0.0008}$ | 0.2767$^{+0.0016}_{-0.0016}$ | 0.3929$^{+0.0018}_{-0.0018}$ |
| 2200 | 75643 | 0.2061$^{+0.0015}_{-0.0015}$ | 0.0493$^{+0.0008}_{-0.0008}$ | 0.2841$^{+0.0016}_{-0.0016}$ | 0.4030$^{+0.0018}_{-0.0018}$ |
| 2300 | 75689 | 0.2087$^{+0.0015}_{-0.0015}$ | 0.0499$^{+0.0008}_{-0.0008}$ | 0.2890$^{+0.0016}_{-0.0016}$ | 0.4164$^{+0.0018}_{-0.0018}$ |
| 2400 | 75918 | 0.2105$^{+0.0015}_{-0.0015}$ | 0.0493$^{+0.0008}_{-0.0008}$ | 0.2789$^{+0.0016}_{-0.0016}$ | 0.4133$^{+0.0018}_{-0.0018}$ |
| 2500 | 76087 | 0.2129$^{+0.0015}_{-0.0015}$ | 0.0483$^{+0.0008}_{-0.0008}$ | 0.2578$^{+0.0016}_{-0.0016}$ | 0.3905$^{+0.0018}_{-0.0018}$ |

### 2.3 Event-level efficiency

| $m_{\tilde{g}}$ [GeV] | events with two | Mass asymmetry $A_m$ | Dalitz distance $D^2_{[3,2]}$ | SPA-Net, original | SPA-Net, pairwise |
|---|---|---|---|---|---|
| 500 | 18441 | 0.1022$^{+0.0023}_{-0.0022}$ | 0.0343$^{+0.0014}_{-0.0013}$ | 0.1304$^{+0.0025}_{-0.0025}$ | 0.2260$^{+0.0031}_{-0.0031}$ |
| 600 | 21268 | 0.1076$^{+0.0022}_{-0.0021}$ | 0.0356$^{+0.0013}_{-0.0013}$ | 0.1411$^{+0.0024}_{-0.0024}$ | 0.2422$^{+0.0030}_{-0.0029}$ |
| 700 | 23319 | 0.1205$^{+0.0022}_{-0.0021}$ | 0.0346$^{+0.0012}_{-0.0012}$ | 0.1396$^{+0.0023}_{-0.0023}$ | 0.2387$^{+0.0028}_{-0.0028}$ |
| 800 | 24725 | 0.1236$^{+0.0021}_{-0.0021}$ | 0.0372$^{+0.0012}_{-0.0012}$ | 0.1412$^{+0.0022}_{-0.0022}$ | 0.2370$^{+0.0027}_{-0.0027}$ |
| 900 | 25584 | 0.1341$^{+0.0022}_{-0.0021}$ | 0.0394$^{+0.0012}_{-0.0012}$ | 0.1441$^{+0.0022}_{-0.0022}$ | 0.2438$^{+0.0027}_{-0.0027}$ |
| 1000 | 26495 | 0.1398$^{+0.0022}_{-0.0021}$ | 0.0370$^{+0.0012}_{-0.0012}$ | 0.1392$^{+0.0021}_{-0.0021}$ | 0.2477$^{+0.0027}_{-0.0026}$ |
| 1100 | 26900 | 0.1467$^{+0.0022}_{-0.0022}$ | 0.0399$^{+0.0012}_{-0.0012}$ | 0.1494$^{+0.0022}_{-0.0022}$ | 0.2570$^{+0.0027}_{-0.0027}$ |
| 1200 | 27349 | 0.1564$^{+0.0022}_{-0.0022}$ | 0.0385$^{+0.0012}_{-0.0012}$ | 0.1536$^{+0.0022}_{-0.0022}$ | 0.2659$^{+0.0027}_{-0.0027}$ |
| 1300 | 27803 | 0.1537$^{+0.0022}_{-0.0022}$ | 0.0383$^{+0.0012}_{-0.0011}$ | 0.1546$^{+0.0022}_{-0.0022}$ | 0.2691$^{+0.0027}_{-0.0027}$ |
| 1400 | 28277 | 0.1608$^{+0.0022}_{-0.0022}$ | 0.0368$^{+0.0011}_{-0.0011}$ | 0.1623$^{+0.0022}_{-0.0022}$ | 0.2801$^{+0.0027}_{-0.0027}$ |
| 1500 | 28321 | 0.1684$^{+0.0022}_{-0.0022}$ | 0.0385$^{+0.0012}_{-0.0011}$ | 0.1682$^{+0.0022}_{-0.0022}$ | 0.2864$^{+0.0027}_{-0.0027}$ |
| 1600 | 28459 | 0.1724$^{+0.0023}_{-0.0022}$ | 0.0387$^{+0.0012}_{-0.0011}$ | 0.1728$^{+0.0023}_{-0.0022}$ | 0.2909$^{+0.0027}_{-0.0027}$ |
| 1700 | 28802 | 0.1738$^{+0.0022}_{-0.0022}$ | 0.0362$^{+0.0011}_{-0.0011}$ | 0.1883$^{+0.0023}_{-0.0023}$ | 0.3114$^{+0.0027}_{-0.0027}$ |
| 1800 | 28999 | 0.1775$^{+0.0023}_{-0.0022}$ | 0.0398$^{+0.0012}_{-0.0011}$ | 0.1990$^{+0.0024}_{-0.0023}$ | 0.3241$^{+0.0028}_{-0.0027}$ |
| 1900 | 29156 | 0.1825$^{+0.0023}_{-0.0023}$ | 0.0370$^{+0.0011}_{-0.0011}$ | 0.2195$^{+0.0024}_{-0.0024}$ | 0.3397$^{+0.0028}_{-0.0028}$ |
| 2000 | 29286 | 0.1847$^{+0.0023}_{-0.0023}$ | 0.0374$^{+0.0011}_{-0.0011}$ | 0.2317$^{+0.0025}_{-0.0025}$ | 0.3536$^{+0.0028}_{-0.0028}$ |
| 2100 | 29202 | 0.1922$^{+0.0023}_{-0.0023}$ | 0.0400$^{+0.0012}_{-0.0011}$ | 0.2491$^{+0.0025}_{-0.0025}$ | 0.3735$^{+0.0028}_{-0.0028}$ |
| 2200 | 29405 | 0.1907$^{+0.0023}_{-0.0023}$ | 0.0363$^{+0.0011}_{-0.0011}$ | 0.2560$^{+0.0026}_{-0.0025}$ | 0.3833$^{+0.0028}_{-0.0028}$ |
| 2300 | 29528 | 0.1928$^{+0.0023}_{-0.0023}$ | 0.0370$^{+0.0011}_{-0.0011}$ | 0.2658$^{+0.0026}_{-0.0026}$ | 0.3998$^{+0.0029}_{-0.0028}$ |
| 2400 | 29595 | 0.1973$^{+0.0023}_{-0.0023}$ | 0.0369$^{+0.0011}_{-0.0011}$ | 0.2567$^{+0.0026}_{-0.0025}$ | 0.4014$^{+0.0029}_{-0.0028}$ |
| 2500 | 29654 | 0.1993$^{+0.0023}_{-0.0023}$ | 0.0359$^{+0.0011}_{-0.0011}$ | 0.2385$^{+0.0025}_{-0.0025}$ | 0.3779$^{+0.0028}_{-0.0028}$ |

Source data: `gluino_resonance_efficiency_vs_mass.csv`,
`gluino_event_efficiency_vs_mass.csv`, `gluino_counts.csv`.

---

## 3. Comparison with the traditional methods

### Resonance level

$A_m$ is the stronger traditional algorithm at **21 of 21** mass points, $D^2$ at 0.
The ranking never changes across the mass range.

$A_m$ runs 0.1267 (500 GeV) to 0.2129 (2500 GeV); $D^2$ runs 0.0483 (2500 GeV) to 0.0701 (600 GeV).

* SPA-Net original beats the better traditional method at **21 of 21** mass points. Absolute margin +0.0116 to +0.0803; relative 1.07x to 1.42x.
* SPA-Net pairwise beats the better traditional method at **21 of 21** mass points. Absolute margin +0.1153 to +0.2077; relative 1.64x to 2.17x.

Shape: the better traditional curve is non-monotonic with mass (0.1267 at 500 GeV to 0.2129 at 2500 GeV); SPA-Net pairwise is non-monotonic (0.2751 at 500 GeV to 0.3905 at 2500 GeV, peak 0.4164 at 2300 GeV).

### Event level

$A_m$ is the stronger traditional algorithm at **21 of 21** mass points, $D^2$ at 0.
The ranking never changes across the mass range.

$A_m$ runs 0.1022 (500 GeV) to 0.1993 (2500 GeV); $D^2$ runs 0.0343 (500 GeV) to 0.0400 (2100 GeV).

* SPA-Net original beats the better traditional method at **18 of 21** mass points. Absolute margin -0.0028 to +0.0730; relative 0.98x to 1.38x.
  It does **not** at 1000, 1200, 1500 GeV.
* SPA-Net pairwise beats the better traditional method at **21 of 21** mass points. Absolute margin +0.1080 to +0.2070; relative 1.69x to 2.25x.

Shape: the better traditional curve is non-monotonic with mass (0.1022 at 500 GeV to 0.1993 at 2500 GeV); SPA-Net pairwise is non-monotonic (0.2260 at 500 GeV to 0.3779 at 2500 GeV, peak 0.4014 at 2400 GeV).

---

## 4. Contribution of pairwise attention

### Resonance level

| $m_{\tilde{g}}$ [GeV] | original | pairwise | absolute gain [pp] | relative gain [%] |
|---|---|---|---|---|
| 500 | 0.1805 | 0.2751 | +9.46 | +52.4 |
| 600 | 0.1911 | 0.2924 | +10.12 | +53.0 |
| 700 | 0.1869 | 0.2857 | +9.88 | +52.9 |
| 800 | 0.1864 | 0.2815 | +9.51 | +51.0 |
| 900 | 0.1851 | 0.2818 | +9.67 | +52.2 |
| 1000 | 0.1807 | 0.2844 | +10.37 | +57.4 |
| 1100 | 0.1886 | 0.2912 | +10.26 | +54.4 |
| 1200 | 0.1930 | 0.2975 | +10.44 | +54.1 |
| 1300 | 0.1925 | 0.3008 | +10.83 | +56.2 |
| 1400 | 0.1991 | 0.3069 | +10.78 | +54.1 |
| 1500 | 0.2058 | 0.3157 | +10.99 | +53.4 |
| 1600 | 0.2100 | 0.3191 | +10.92 | +52.0 |
| 1700 | 0.2236 | 0.3378 | +11.42 | +51.1 |
| 1800 | 0.2349 | 0.3506 | +11.57 | +49.3 |
| 1900 | 0.2517 | 0.3636 | +11.19 | +44.5 |
| 2000 | 0.2639 | 0.3786 | +11.47 | +43.5 |
| 2100 | 0.2767 | 0.3929 | +11.61 | +42.0 |
| 2200 | 0.2841 | 0.4030 | +11.90 | +41.9 |
| 2300 | 0.2890 | 0.4164 | +12.74 | +44.1 |
| 2400 | 0.2789 | 0.4133 | +13.44 | +48.2 |
| 2500 | 0.2578 | 0.3905 | +13.27 | +51.5 |

Paired-bootstrap standard deviation of the difference, by mass:

| $m_{\tilde{g}}$ [GeV] | gain [pp] | bootstrap $\sigma$ [pp] | gain / $\sigma$ |
|---|---|---|---|
| 500 | +9.46 | 0.24 | +39.0 |
| 600 | +10.12 | 0.24 | +42.8 |
| 700 | +9.88 | 0.23 | +43.6 |
| 800 | +9.51 | 0.22 | +43.5 |
| 900 | +9.67 | 0.22 | +43.9 |
| 1000 | +10.37 | 0.22 | +47.9 |
| 1100 | +10.26 | 0.21 | +48.2 |
| 1200 | +10.44 | 0.23 | +46.2 |
| 1300 | +10.83 | 0.22 | +49.8 |
| 1400 | +10.78 | 0.22 | +48.4 |
| 1500 | +10.99 | 0.22 | +49.0 |
| 1600 | +10.92 | 0.23 | +47.3 |
| 1700 | +11.42 | 0.23 | +49.6 |
| 1800 | +11.57 | 0.23 | +49.3 |
| 1900 | +11.19 | 0.24 | +47.4 |
| 2000 | +11.47 | 0.23 | +49.2 |
| 2100 | +11.61 | 0.23 | +49.5 |
| 2200 | +11.90 | 0.24 | +49.8 |
| 2300 | +12.74 | 0.23 | +54.9 |
| 2400 | +13.44 | 0.23 | +57.8 |
| 2500 | +13.27 | 0.23 | +58.2 |

* Pairwise attention improves the metric at **21 of 21** mass points.
* There is **no** mass point at which the original architecture is ahead.
* Smallest absolute gain +9.46 pp at 500 GeV; largest +13.44 pp at 2400 GeV.
* Smallest relative gain +41.9% at 2200 GeV; largest +57.4% at 1000 GeV.
* Mean gain +9.84 pp below 1000 GeV against +12.41 pp above 2000 GeV, so the advantage grows with mass over this range.

### Event level

| $m_{\tilde{g}}$ [GeV] | original | pairwise | absolute gain [pp] | relative gain [%] |
|---|---|---|---|---|
| 500 | 0.1304 | 0.2260 | +9.56 | +73.3 |
| 600 | 0.1411 | 0.2422 | +10.12 | +71.7 |
| 700 | 0.1396 | 0.2387 | +9.91 | +71.0 |
| 800 | 0.1412 | 0.2370 | +9.59 | +67.9 |
| 900 | 0.1441 | 0.2438 | +9.97 | +69.2 |
| 1000 | 0.1392 | 0.2477 | +10.86 | +78.0 |
| 1100 | 0.1494 | 0.2570 | +10.76 | +72.1 |
| 1200 | 0.1536 | 0.2659 | +11.24 | +73.2 |
| 1300 | 0.1546 | 0.2691 | +11.45 | +74.0 |
| 1400 | 0.1623 | 0.2801 | +11.78 | +72.6 |
| 1500 | 0.1682 | 0.2864 | +11.81 | +70.2 |
| 1600 | 0.1728 | 0.2909 | +11.81 | +68.4 |
| 1700 | 0.1883 | 0.3114 | +12.31 | +65.4 |
| 1800 | 0.1990 | 0.3241 | +12.51 | +62.9 |
| 1900 | 0.2195 | 0.3397 | +12.02 | +54.8 |
| 2000 | 0.2317 | 0.3536 | +12.19 | +52.6 |
| 2100 | 0.2491 | 0.3735 | +12.44 | +49.9 |
| 2200 | 0.2560 | 0.3833 | +12.73 | +49.7 |
| 2300 | 0.2658 | 0.3998 | +13.40 | +50.4 |
| 2400 | 0.2567 | 0.4014 | +14.47 | +56.4 |
| 2500 | 0.2385 | 0.3779 | +13.94 | +58.5 |

Paired-bootstrap standard deviation of the difference, by mass:

| $m_{\tilde{g}}$ [GeV] | gain [pp] | bootstrap $\sigma$ [pp] | gain / $\sigma$ |
|---|---|---|---|
| 500 | +9.56 | 0.30 | +31.8 |
| 600 | +10.12 | 0.28 | +36.2 |
| 700 | +9.91 | 0.26 | +38.3 |
| 800 | +9.59 | 0.26 | +36.6 |
| 900 | +9.97 | 0.26 | +38.4 |
| 1000 | +10.86 | 0.26 | +41.4 |
| 1100 | +10.76 | 0.26 | +41.6 |
| 1200 | +11.24 | 0.25 | +44.6 |
| 1300 | +11.45 | 0.26 | +44.2 |
| 1400 | +11.78 | 0.27 | +44.0 |
| 1500 | +11.81 | 0.26 | +44.8 |
| 1600 | +11.81 | 0.27 | +44.5 |
| 1700 | +12.31 | 0.28 | +44.3 |
| 1800 | +12.51 | 0.28 | +44.7 |
| 1900 | +12.02 | 0.28 | +42.9 |
| 2000 | +12.19 | 0.29 | +42.7 |
| 2100 | +12.44 | 0.29 | +43.1 |
| 2200 | +12.73 | 0.29 | +44.3 |
| 2300 | +13.40 | 0.28 | +47.2 |
| 2400 | +14.47 | 0.28 | +51.5 |
| 2500 | +13.94 | 0.27 | +52.1 |

* Pairwise attention improves the metric at **21 of 21** mass points.
* There is **no** mass point at which the original architecture is ahead.
* Smallest absolute gain +9.56 pp at 500 GeV; largest +14.47 pp at 2400 GeV.
* Smallest relative gain +49.7% at 2200 GeV; largest +78.0% at 1000 GeV.
* Mean gain +10.00 pp below 1000 GeV against +13.20 pp above 2000 GeV, so the advantage grows with mass over this range.

### Magnitude against the octet benchmark, 500-1500 GeV

| | gluino (trijets) | octet (dijets) |
|---|---|---|
| mean absolute gain, resonance level | +10.21 pp | +3.53 pp |
| mean relative gain, resonance level | +53.7% | +8.1% |
| mean absolute gain, event level | +10.64 pp | +4.38 pp |
| mean relative gain, event level | +72.1% | +12.1% |

Over the 11 mass points the two benchmarks share, the octet numbers are the
`spanet_both_pairs` readout of the Sec. 4.A summaries, the same
fixed-multiplicity convention used here.

**Do not attribute the difference between the two benchmarks to decay
multiplicity alone.** The two differ in the decay (two jets per resonance against
three), the preselection (CMS-EXO-21-010 against CMS-EXO-17-030 region 1), the
training mass range (500-1500 against 500-2500 GeV), the training sample
composition and the combinatorial size of the assignment problem. None of these
was varied independently, so the comparison is descriptive, not causal.

---

## 5. What the event-level metric adds

Ratio of event-level to resonance-level efficiency, which measures how often the
two gluinos of an event are recovered together rather than independently:

| method | mean ratio | at 500 GeV | at 2500 GeV |
|---|---|---|---|
| Mass asymmetry $A_m$ | 0.871 | 0.807 | 0.936 |
| Dalitz distance $D^2_{[3,2]}$ | 0.642 | 0.495 | 0.743 |
| SPA-Net, original | 0.827 | 0.722 | 0.925 |
| SPA-Net, pairwise | 0.904 | 0.821 | 0.968 |

If the two gluinos of an event were recovered independently the ratio would be
about $\varepsilon_\mathrm{res}$ itself; a larger ratio means the successes are
positively correlated within an event.

* Ranking of the two traditional algorithms: it does not change between the two metrics.
* The pairwise advantage is +11.04 pp at resonance level and +11.66 pp at event level on average, so it grows when both gluinos must be right.
* Masses where the event-level gap between the two architectures exceeds the resonance-level gap by the most: 2400 (resonance 13.44 pp, event 14.47 pp), 1400 (resonance 10.78 pp, event 11.78 pp), 1800 (resonance 11.57 pp, event 12.51 pp) GeV.

These are observations about the numbers. No mechanism is claimed for any of
them; none was investigated.

---

## 6. Suggested observations for Sec. 4.B

Each of these is supported by a number in this document. Which to use, and how
to phrase them, is for the manuscript.

1. **Pairwise SPA-Net beats both traditional algorithms at every simulated
   mass, in both metrics.** At resonance level it runs 0.2751-0.4164 against
   0.1267-0.2129 for the better of the two (always $A_m$), a factor 1.64-2.17;
   at event level a factor 1.69-2.25.
   The original architecture does **not** clear that bar everywhere: at event
   level it is at or below $A_m$ at 1000, 1200, 1500 GeV.

2. **Three of the four curves rise with mass, at very different rates, and the
   two networks turn over near the top of the training range.** $A_m$ goes 0.1267 at
   500 GeV to 0.2129 at 2500 GeV (x1.68) while pairwise SPA-Net goes 0.2751 to a
   peak 0.4164 at 2300 GeV and then falls to 0.3905 at 2500 GeV. $D^2$ alone is the
   outlier: it *falls* from 0.0694 to 0.0483, and sits far below every other method
   at every mass. The turnover at the edge of the training range is stated as
   an observation; no cause was investigated.

3. **Pairwise attention helps at every simulated mass, in both metrics, by far
   more than the statistical uncertainty.** Resonance level +9.46 to +13.44 pp
   (+41.9% to +57.4%); event level +9.56 to +14.47 pp (+49.7% to +78.0%).
   The smallest gain is more than 39 paired-bootstrap standard deviations.
   It costs 267 parameters on a 12,003,029-parameter model.

4. **The gain from pairwise attention is larger at high mass and larger at
   event level.** Mean gain +9.84 pp below 1000 GeV against +12.41 pp above
   2000 GeV at resonance level, and +10.00 pp against +13.20 pp at event level.
   Both are numerical statements; no mechanism is claimed for either.

5. **25.3% of the reconstructible gluinos lie outside the six leading stored
   jets**, and are therefore unreachable by either traditional algorithm at any
   working point, while SPA-Net reads all 10. Restricting the candidate set is
   a combinatorics-management choice intrinsic to the cut-based methods, and
   the common denominator used here counts those gluinos for every method, so
   that cost is part of the measured performance rather than hidden by it.

---

*Figures and CSVs: `gluino_resonance_efficiency_vs_mass.{pdf,png,csv}`,
`gluino_event_efficiency_vs_mass.{pdf,png,csv}`, `gluino_counts.csv`,
`gluino_pairwise_gain_bootstrap.json`. Produced by
`src/analysis/maad/gluino/sec4b_assignment_eval.py` and
`src/analysis/maad/gluino/plot_gluino_sec4b.py`.*
