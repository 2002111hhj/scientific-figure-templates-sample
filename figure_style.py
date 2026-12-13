"""Scientific Figure Templates v2 — one import, journal-ready output.

Four themes: journal (default), nature, dark, mono.
Usage:
    from figure_style import apply_style, save
    apply_style("nature")          # or "journal" / "dark" / "mono"
    ... build figure ...
    save(fig, "fig1")              # writes fig1.png (300 dpi) + fig1.pdf
"""
import matplotlib as mpl

THEMES = {
    "journal": {
        "colors": ["#1b4f72", "#c0392b", "#1e8449", "#b7950b", "#6c3483", "#117a65"],
        "bg": "white", "fg": "#1a1a1a", "grid": "#1a1a1a", "grid_alpha": 0.18,
        "cmap": "RdBu_r", "seq_cmap": "viridis",
    },
    "nature": {  # muted editorial palette, serif-free, print friendly
        "colors": ["#0b7285", "#e8590c", "#2b8a3e", "#862e9c", "#1971c2", "#a61e4d"],
        "bg": "white", "fg": "#212529", "grid": "#212529", "grid_alpha": 0.12,
        "cmap": "coolwarm", "seq_cmap": "cividis",
    },
    "dark": {  # slides / posters / dashboards
        "colors": ["#4dabf7", "#ff8787", "#69db7c", "#ffd43b", "#da77f2", "#3bc9db"],
        "bg": "#14181d", "fg": "#e9ecef", "grid": "#e9ecef", "grid_alpha": 0.14,
        "cmap": "coolwarm", "seq_cmap": "magma",
    },
    "mono": {  # grayscale-safe for B/W print
        "colors": ["#212529", "#868e96", "#495057", "#adb5bd", "#343a40", "#ced4da"],
        "bg": "white", "fg": "#212529", "grid": "#212529", "grid_alpha": 0.15,
        "cmap": "Greys", "seq_cmap": "Greys",
    },
}

_current = THEMES["journal"]


def palette():
    return _current["colors"]


def cmap(name="diverging"):
    return _current["cmap"] if name == "diverging" else _current["seq_cmap"]


def apply_style(theme="journal", font_size=9):
    global _current
    if theme not in THEMES:
        raise ValueError(f"theme must be one of {list(THEMES)}, got {theme!r}")
    _current = t = THEMES[theme]
    mpl.rcParams.update({
        "figure.dpi": 200, "savefig.dpi": 300, "savefig.bbox": "tight",
        "figure.facecolor": t["bg"], "axes.facecolor": t["bg"],
        "savefig.facecolor": t["bg"],
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "font.size": font_size, "axes.labelsize": font_size + 1,
        "axes.titlesize": font_size + 2, "axes.titleweight": "bold",
        "xtick.labelsize": font_size - 0.5, "ytick.labelsize": font_size - 0.5,
        "legend.fontsize": font_size - 0.5,
        "text.color": t["fg"], "axes.labelcolor": t["fg"],
        "axes.edgecolor": t["fg"], "xtick.color": t["fg"], "ytick.color": t["fg"],
        "axes.linewidth": 0.8, "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True, "grid.color": t["grid"],
        "grid.alpha": t["grid_alpha"], "grid.linewidth": 0.5,
        "lines.linewidth": 1.8, "lines.markersize": 5,
        "axes.prop_cycle": mpl.cycler(color=t["colors"]),
        "legend.frameon": False, "legend.labelcolor": t["fg"],
        "errorbar.capsize": 3,
    })
    return t


def panel_label(ax, label):
    """(a) / (b) panel label, top-left outside the axes."""
    ax.text(-0.14, 1.06, label, transform=ax.transAxes,
            fontsize=11, fontweight="bold", va="bottom", ha="left")


def save(fig, name, formats=("png", "pdf")):
    """Save 300 dpi PNG + vector PDF (journal submission pair)."""
    for fmt in formats:
        fig.savefig(f"{name}.{fmt}")
    print(f"saved {name}." + " / ".join(formats))
