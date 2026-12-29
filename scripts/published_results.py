"""Replot numbers printed in two published IEEE papers. No new data.

Hydrogen sensor: doi 10.1109/EICT68394.2025.11355504
Uric-acid sensor: doi 10.1109/QPAIN66474.2025.11172083
Run:  python scripts/published_results.py
"""
import csv
from pathlib import Path

from plot_style import BLUE, ORANGE, plt, save

DATA = Path(__file__).resolve().parents[1] / "data"


def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def hydrogen_sensor():
    rows = read("hydrogen_sensor.csv")
    shift = [float(r["work_function_shift_meV"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    for key, name, color, line in (("sensitivity_SiGe", "SiGe channel", BLUE, "o-"),
                                   ("sensitivity_Si", "Si channel", ORANGE, "s--")):
        values = [float(r[key]) for r in rows]
        ax.semilogy(shift, values, line, color=color, ms=8)
        ax.annotate(f"{name}\n{values[-1]:g}", (shift[-1], values[-1]), xytext=(10, 0),
                    textcoords="offset points", va="center", color=color)
    ax.set(title="The SiGe advantage appears above 100 meV", xlabel="Gate work-function shift (meV)",
           ylabel="OFF-current sensitivity", xticks=shift, xlim=(42, 238))
    save(fig, "hydrogen_sensor_sensitivity.png",
         "Simulated values from the published paper, doi 10.1109/EICT68394.2025.11355504. New plot.")


def uric_acid_sensor():
    rows = read("uric_acid_sensor.csv")
    names = [r["stack"].replace("CsPbI3", "CsPbI$_3$") for r in rows]
    fig, axes = plt.subplots(1, 2, figsize=(8.5, 4.2))
    for ax, key, title in ((axes[0], "sensitivity_deg_per_RIU", "Sensitivity (deg/RIU)"),
                           (axes[1], "quality_factor_per_RIU", "Quality factor (1/RIU)")):
        values = [float(r[key]) for r in rows]
        ax.bar_label(ax.bar(names, values, width=0.5, color=BLUE), fmt="%.1f", padding=3)
        ax.set(title=title, ylim=(0, max(values) * 1.15))
        ax.grid(axis="x", visible=False)
    save(fig, "uric_acid_sensor.png",
         "Simulated values from the published paper, doi 10.1109/QPAIN66474.2025.11172083. New plot.")


if __name__ == "__main__":
    hydrogen_sensor()
    uric_acid_sensor()
