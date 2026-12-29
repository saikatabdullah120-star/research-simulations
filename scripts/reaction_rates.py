"""How a reaction barrier sets the reaction rate (Eyring equation).

k = (kB T / h) exp(-dG / (R T))
Reference: H. Eyring, J. Chem. Phys. 3, 107 (1935).
The barriers are round example values, not results from my thesis.
"""
import numpy as np
from plot_style import AQUA, BLUE, ORANGE, plt, save

KB, H, R = 1.380649e-23, 6.62607015e-34, 1.987204e-3  # J/K, J s, kcal/(mol K)


def rate(barrier, temperature):
    """Rate in 1/s for a barrier in kcal/mol."""
    return KB * temperature / H * np.exp(-barrier / (R * temperature))


def main():
    t = np.linspace(25, 180, 200)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for g, c in ((15, BLUE), (20, ORANGE), (25, AQUA)):
        y = rate(g, t + 273.15)
        ax.semilogy(t, y, color=c)
        ax.annotate(f"{g} kcal/mol", (t[-1], y[-1]), xytext=(6, 0), textcoords="offset points", va="center")
    ax.set(title="Reaction rate for three energy barriers", xlabel="Temperature (°C)",
           ylabel="Rate constant (1/s)", xlim=(25, 215), xticks=[25, 60, 100, 140, 180])
    save(fig, "reaction_rates.png",
         "Textbook illustration with example barriers, not a research result. Eyring, J. Chem. Phys. 3, 107 (1935).")


if __name__ == "__main__":
    main()
