"""Landau model of a ferroelectric and its negative-capacitance region.

U = a P^2 + b P^4 - E P, so the static field is E = 2 a P + 4 b P^3.
a and b follow from the remnant polarization Pr and the coercive field Ec.
Reference: S. Salahuddin and S. Datta, Nano Lett. 8, 405 (2008).
Pr and Ec below are round example values, not fitted or measured ones.
"""
import numpy as np
from plot_style import BLUE, ORANGE, plt, save

PR = 0.20   # C/m^2 (20 uC/cm^2)
EC = 1.0e8  # V/m (1 MV/cm)


def landau_coefficients(pr=PR, ec=EC):
    a = -3 * np.sqrt(3) * ec / (4 * pr)
    b = 3 * np.sqrt(3) * ec / (8 * pr**3)
    return a, b


def main():
    a, b = landau_coefficients()
    p = np.linspace(-1.35 * PR, 1.35 * PR, 801)
    u = a * p**2 + b * p**4
    e = 2 * a * p + 4 * b * p**3
    nc = np.abs(p) < PR / np.sqrt(3)  # dE/dP < 0

    fig, axes = plt.subplots(1, 2, figsize=(9, 4))
    for ax, x, y in ((axes[0], p * 100, u / 1e6), (axes[1], e / 1e8, p * 100)):
        ax.plot(x, y, color=BLUE, label="stable or metastable")
        ax.plot(x[nc], y[nc], color=ORANGE, lw=3, label="negative capacitance")
    axes[0].set(title="Free energy at zero field", xlabel=r"Polarization ($\mu$C/cm$^2$)",
                ylabel=r"Energy density (MJ/m$^3$)")
    axes[1].set(title="Polarization and field", xlabel="Electric field (MV/cm)",
                ylabel=r"Polarization ($\mu$C/cm$^2$)")
    axes[0].set_ylim(top=5)
    axes[0].legend(loc="upper center", fontsize=9)
    save(fig, "negative_capacitance.png",
         r"Textbook illustration with example values ($P_r$ = 20 $\mu$C/cm$^2$, $E_c$ = 1 MV/cm), not a device result.")


if __name__ == "__main__":
    main()
