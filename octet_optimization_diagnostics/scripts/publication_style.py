"""Common publication style for every figure of the mass-agnostic SPA-Net paper.

One module owns the look of the whole paper: dimensions, typography, colours,
markers, ticks, legend and PDF export.  Plotting scripts import it and never set
``rcParams`` of their own, so a change here reaches every figure.

    from src.analysis.publication_style import (
        use_style, canvas, annotate, legend, save, PALETTE, MARKERS,
    )

    use_style()
    fig, ax = canvas()
    ax.errorbar(x, y, yerr=err, **series("pairwise"), label="SPA-Net, pairwise attention")
    annotate(ax, header_left="Delphes simulation", header_right="13.6 TeV",
             inside=["Colour-octet scalar, $S \\to gg$"])
    legend(ax)
    save(fig, out_dir / "octet_assignment_purity_vs_mass", title="...")

**This is an independent phenomenological study on simulated events, not an
official CMS result.**  None of the CMS endorsement labels ("CMS", "Preliminary",
"Simulation", "Internal", the CMS logo) is ever drawn, and this module provides
no way to draw them.  What it reproduces is only the *visual grammar* of CMS
figures: Helvetica-metric sans typography, inward major and minor ticks mirrored
on all four spines, heavy spines, no plot title, and a compact annotation block
placed inside or just above the axes.

mplhep's CMS style is used as the starting point when it is importable; every
value this module cares about is then set explicitly, so the result does not
depend on the mplhep version.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

__all__ = [
    "use_style",
    "canvas",
    "panel",
    "panel_rect",
    "PANEL_FIGSIZE",
    "PANEL_MARGINS_IN",
    "annotate",
    "legend",
    "save",
    "series",
    "PALETTE",
    "MARKERS",
    "LABELS",
    "MASS_LABEL",
]

# --------------------------------------------------------------------------
# Typography
# --------------------------------------------------------------------------

# Helvetica metric-compatible, best first.  Nimbus Sans and TeX Gyre Heros are
# URW's Helvetica clones; Liberation Sans and Arimo are Arial clones.  DejaVu Sans
# is matplotlib's own fallback and is only there so nothing ever fails to render.
SANS_STACK = [
    "TeX Gyre Heros",
    "Nimbus Sans",
    "Helvetica",
    "Arial",
    "Liberation Sans",
    "Arimo",
    "DejaVu Sans",
]


def _first_available(candidates: list[str]) -> str:
    """The first font in ``candidates`` that is actually installed."""
    installed = {f.name for f in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in installed:
            return name
    return "DejaVu Sans"


# --------------------------------------------------------------------------
# Colours and markers
# --------------------------------------------------------------------------

# One palette for the whole paper, so a method keeps its colour in every figure.
# Chosen to stay distinguishable in greyscale and under deuteranopia: the orange
# and the blue differ in lightness as well as hue, and the green is darker than
# both.
PALETTE = {
    "cms": "#e4701e",        # traditional / cut-based baseline (orange)
    "vanilla": "#2a6fdb",    # SPA-Net, original architecture (blue)
    "pairwise": "#107f5a",   # SPA-Net, pairwise attention (dark green)
    "spanet": "#2a6fdb",     # a single SPA-Net curve reads as the blue one
    "alt": "#8456c8",        # a fourth series when one is needed (purple)
    "amass": "#e4701e",      # mass asymmetry A_m, the trijet mass baseline (orange)
    "dalitz": "#8456c8",     # Dalitz distance D^2_[3,2], the trijet shape baseline (purple)
    "grey": "#5c5c5c",
}

MARKERS = {
    "cms": "^",
    "vanilla": "o",
    "pairwise": "s",
    "spanet": "o",
    "alt": "D",
    "amass": "^",
    "dalitz": "D",
}

# Canonical curve labels, so wording cannot drift between figures.
LABELS = {
    "cms": r"CMS geometric pairing",
    "vanilla": r"SPA-Net, original attention",
    "pairwise": r"SPA-Net, pairwise attention",
    # The two traditional trijet algorithms of CMS-EXO-17-030.
    "amass": r"Mass asymmetry, $A_m$",
    "dalitz": r"Dalitz distance, $D^2_{[3,2]}$",
}

# The manuscript writes the octet mass with an uppercase M, so the figures do
# too.  The gluino keeps the lowercase form the gluino section uses.
MASS_LABEL = {
    "octet": r"$M_S$ [GeV]",
    "gluino": r"$m_{\tilde{g}}$ [GeV]",
}


def series(key: str, **overrides):
    """Keyword arguments that give one method its paper-wide colour and marker."""
    style = {
        "color": PALETTE[key],
        "marker": MARKERS.get(key, "o"),
        "markersize": plt.rcParams["lines.markersize"],
        "linewidth": plt.rcParams["lines.linewidth"],
        "markeredgecolor": "none",
    }
    style.update(overrides)
    return style


# --------------------------------------------------------------------------
# Style
# --------------------------------------------------------------------------

# Starting values for a 7.5 x 6.3 inch canvas.  A figure that is scaled into a
# double-column layout at 0.49\textwidth is reduced by roughly 2x, which is why
# the absolute sizes look large here.
BASE_FIGSIZE = (7.5, 6.3)
SIZE_AXIS_LABEL = 21
SIZE_TICK_LABEL = 17
SIZE_LEGEND = 16
SIZE_ANNOTATION = 16
WIDTH_SPINE = 1.4
WIDTH_LINE = 2.2
SIZE_MARKER = 7.0


def use_style() -> str:
    """Apply the paper style. Returns the font family actually resolved."""
    try:  # a starting point, not a dependency
        import mplhep as hep

        hep.style.use("CMS")
    except Exception:  # pragma: no cover - mplhep is optional
        pass

    font = _first_available(SANS_STACK)

    plt.rcParams.update(
        {
            # -- canvas -------------------------------------------------
            "figure.figsize": BASE_FIGSIZE,
            "figure.dpi": 100,
            "savefig.dpi": 300,
            "figure.facecolor": "white",
            "savefig.facecolor": "white",
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.03,
            # -- typography ---------------------------------------------
            "font.family": "sans-serif",
            "font.sans-serif": [font] + SANS_STACK,
            "font.size": SIZE_TICK_LABEL,
            "mathtext.fontset": "custom",
            "mathtext.rm": font,
            "mathtext.it": f"{font}:italic",
            "mathtext.bf": f"{font}:bold",
            "mathtext.sf": font,
            "mathtext.default": "regular",
            "axes.labelsize": SIZE_AXIS_LABEL,
            "axes.titlesize": SIZE_AXIS_LABEL,
            "xtick.labelsize": SIZE_TICK_LABEL,
            "ytick.labelsize": SIZE_TICK_LABEL,
            "legend.fontsize": SIZE_LEGEND,
            # -- axes ---------------------------------------------------
            "axes.linewidth": WIDTH_SPINE,
            "axes.labelpad": 8,
            "axes.formatter.use_mathtext": True,
            "axes.unicode_minus": False,
            "axes.prop_cycle": plt.cycler(
                color=[PALETTE[k] for k in ("cms", "vanilla", "pairwise", "alt", "grey")]
            ),
            # -- ticks: CMS grammar, inward and mirrored on all four sides
            "xtick.direction": "in",
            "ytick.direction": "in",
            "xtick.top": True,
            "ytick.right": True,
            "xtick.bottom": True,
            "ytick.left": True,
            "xtick.major.size": 11,
            "ytick.major.size": 11,
            "xtick.minor.size": 6,
            "ytick.minor.size": 6,
            "xtick.major.width": WIDTH_SPINE,
            "ytick.major.width": WIDTH_SPINE,
            "xtick.minor.width": WIDTH_SPINE * 0.75,
            "ytick.minor.width": WIDTH_SPINE * 0.75,
            "xtick.minor.visible": True,
            "ytick.minor.visible": True,
            "xtick.major.pad": 7,
            "ytick.major.pad": 7,
            # -- data ---------------------------------------------------
            "lines.linewidth": WIDTH_LINE,
            "lines.markersize": SIZE_MARKER,
            "lines.markeredgewidth": 0,
            "errorbar.capsize": 0,
            # -- legend -------------------------------------------------
            "legend.frameon": False,
            "legend.handlelength": 1.6,
            "legend.handletextpad": 0.6,
            "legend.labelspacing": 0.45,
            "legend.borderaxespad": 0.0,
            # -- export: TrueType, never Type 3 -------------------------
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "pdf.compression": 6,
            "svg.fonttype": "none",
        }
    )
    return font


# --------------------------------------------------------------------------
# Building blocks
# --------------------------------------------------------------------------


def canvas(figsize=None, **kwargs):
    """A single-panel figure in the paper's canvas size."""
    return plt.subplots(figsize=figsize or BASE_FIGSIZE, **kwargs)


# --------------------------------------------------------------------------
# Side-by-side panels
# --------------------------------------------------------------------------

# Two figures that sit next to each other in one REVTeX figure* environment have
# to agree in every dimension, or the reader sees two axes boxes of different
# heights with their baselines out of step.  `canvas()` cannot give that: it
# leaves the axes rectangle to the layout engine, and `savefig` then crops to a
# tight bounding box whose size depends on how wide the tick labels happen to
# be.  Two panels made that way differ by a few points in both directions.
#
# `panel()` fixes the canvas and states the four margins in inches, so the axes
# rectangle is decided here and not by the content.  Exported with
# `save(..., tight=False)`, the PDF is exactly PANEL_FIGSIZE and the axes sit at
# exactly the same place in both panels, whatever the labels say.
#
# The margins are sized for a y label at SIZE_AXIS_LABEL with three-character
# tick labels, an x label on one line, and one header line above the axes.
PANEL_FIGSIZE = (7.2, 6.4)
PANEL_MARGINS_IN = {"left": 0.95, "right": 0.16, "bottom": 0.85, "top": 0.40}

# The smallest white border any side may have in the exported file.  Below
# this a label is about to be clipped; the verification script asserts it.
PANEL_MIN_WHITE_IN = 0.05


def panel_rect(figsize=None, margins=None):
    """The axes rectangle, in figure fractions, for the given margins."""
    width_in, height_in = figsize or PANEL_FIGSIZE
    m = margins or PANEL_MARGINS_IN
    return (
        m["left"] / width_in,
        m["bottom"] / height_in,
        1.0 - (m["left"] + m["right"]) / width_in,
        1.0 - (m["bottom"] + m["top"]) / height_in,
    )


def panel(figsize=None, margins=None):
    """A figure whose axes rectangle is fixed, for side-by-side panels.

    Every panel built with the same arguments has the same canvas size and the
    same axes rectangle, so the two PDFs line up when placed next to each other.
    Export with ``save(fig, stem, tight=False)``.
    """
    figsize = figsize or PANEL_FIGSIZE
    fig = plt.figure(figsize=figsize)
    ax = fig.add_axes(panel_rect(figsize, margins))
    return fig, ax


def annotate(ax, header_left=None, header_right=None, inside=None, inside_loc="upper left"):
    """Headers just above the axes and a text block inside them.

    ``header_left`` sits above the top-left corner and ``header_right`` above the
    top-right corner, which is where CMS figures carry the sample and the beam
    conditions.  Neither is allowed to be a CMS endorsement label: this study is
    not an official CMS result.

    ``inside`` is a list of lines drawn inside the axes, used for the physics
    process and the selection.
    """
    if header_left:
        ax.text(
            0.0, 1.012, header_left, transform=ax.transAxes,
            ha="left", va="bottom", fontsize=SIZE_ANNOTATION, fontstyle="italic",
        )
    if header_right:
        ax.text(
            1.0, 1.012, header_right, transform=ax.transAxes,
            ha="right", va="bottom", fontsize=SIZE_ANNOTATION,
        )
    if inside:
        x, ha = (0.04, "left") if "left" in inside_loc else (0.96, "right")
        y, va = (0.955, "top") if "upper" in inside_loc else (0.045, "bottom")
        ax.text(
            x, y, "\n".join(inside), transform=ax.transAxes,
            ha=ha, va=va, fontsize=SIZE_ANNOTATION, linespacing=1.45,
        )
    return ax


def legend(ax, loc="upper left", bbox_to_anchor=None, **kwargs):
    """The paper's legend: no frame, no title, one column unless asked."""
    opts = {"loc": loc, "frameon": False, "fontsize": SIZE_LEGEND}
    if bbox_to_anchor is not None:
        opts["bbox_to_anchor"] = bbox_to_anchor
    opts.update(kwargs)
    return ax.legend(**opts)


def save(fig, stem, formats=("pdf", "png"), title=None, provenance=None, tight=True):
    """Write ``stem.pdf`` and ``stem.png``; returns the paths written.

    ``title`` and ``provenance`` go into the PDF metadata, so a stray copy of a
    figure can still be traced back to the script that made it.

    ``tight=False`` exports the full canvas instead of a tight bounding box, so
    the file is exactly ``fig.get_size_inches()``.  Use it for panels built with
    ``panel()``: a tight box would shrink each panel to its own content and the
    two would no longer match.
    """
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    written = []
    # savefig falls back to rcParams["savefig.bbox"] when bbox_inches is None,
    # so the only reliable way to ask for the full canvas is to change the
    # rcParam for the duration of the write.
    context = {"savefig.bbox": None, "savefig.pad_inches": 0.0} if not tight else {}
    for fmt in formats:
        path = stem.with_suffix(f".{fmt}")
        kwargs = {}
        if fmt == "pdf":
            meta = {}
            if title:
                meta["Title"] = title
            if provenance:
                meta["Subject"] = provenance
            meta["Creator"] = "src/analysis/publication_style.py"
            kwargs["metadata"] = meta
        with plt.rc_context(context):
            fig.savefig(path, **kwargs)
        written.append(path)
    return written
