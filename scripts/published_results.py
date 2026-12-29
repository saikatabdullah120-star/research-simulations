"""Replot numbers printed in two published IEEE papers. No new data.

Hydrogen sensor: doi 10.1109/EICT68394.2025.11355504
Uric-acid sensor: doi 10.1109/QPAIN66474.2025.11172083
"""
from plot_style import BLUE, ORANGE, plt, save

SHIFT_MEV = [50, 100, 150, 200]
SIGE = [6.82, 46.27, 291.15, 1441]
SI = [6.7, 43.11, 205.26, 580]


def hydrogen_sensor():
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.semilogy(SHIFT_MEV, SIGE, "o-", color=BLUE, ms=8, label="SiGe channel")
    ax.semilogy(SHIFT_MEV, SI, "s-", color=ORANGE, ms=8, label="Si channel")
    ax.annotate("1441", (200, 1441), xytext=(8, 0), textcoords="offset points", va="center")
    ax.annotate("580", (200, 580), xytext=(8, 0), textcoords="offset points", va="center")
    ax.set(title="OFF-current sensitivity of a palladium-gate tunnel FET",
           xlabel="Gate work-function shift (meV)", ylabel="Sensitivity (log scale)",
           xticks=SHIFT_MEV, xlim=(40, 218))
    ax.legend(loc="upper left")
    save(fig, "hydrogen_sensor_sensitivity.png",
         "Simulated values from the published paper, doi 10.1109/EICT68394.2025.11355504. New plot.")


def uric_acid_sensor():
    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    names = ["Ag only", "Si/Ag/Pd/CsPbI$_3$"]
    for ax, vals, title in ((axes[0], [126.46, 318.4], "Sensitivity (deg/RIU)"),
                            (axes[1], [31.47, 69.479], "Quality factor (1/RIU)")):
        bars = ax.bar(names, vals, width=0.5, color=BLUE)
        ax.bar_label(bars, fmt="%.1f", padding=3)
        ax.set(title=title, ylim=(0, max(vals) * 1.15))
        ax.grid(axis="x", visible=False)
    save(fig, "uric_acid_sensor.png",
         "Simulated values from the published paper, doi 10.1109/QPAIN66474.2025.11172083. New plot.")


if __name__ == "__main__":
    hydrogen_sensor()
    uric_acid_sensor()
