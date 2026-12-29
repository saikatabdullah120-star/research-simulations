"""Shared figure style. Colours have at least 3:1 contrast on white."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

FIGURES = Path(__file__).resolve().parents[1] / "figures"
BLUE, ORANGE, GREEN = "#1f6fd1", "#c2500a", "#0b7d5e"
INK, MUTED, GRID, AXIS = "#191919", "#5c5c5c", "#e7e7e7", "#b5b5b5"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.edgecolor": AXIS, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "lines.linewidth": 2, "legend.frameon": False, "figure.facecolor": "white",
})


def save(fig, name, note):
    """Write the figure with a line that says what it is."""
    FIGURES.mkdir(exist_ok=True)
    fig.text(0.01, 0.008, note, fontsize=8.5, color=MUTED, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(FIGURES / name, dpi=200, metadata={"Software": None})
    plt.close(fig)
