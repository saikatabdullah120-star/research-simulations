"""Optical forces on a small dielectric sphere in a Gaussian beam.

Rayleigh (dipole) formulas for the scattering force and the largest sideways gradient force.
Reference: Y. Harada and T. Asakura, Opt. Commun. 124, 529 (1996).
Textbook illustration. It is not the aperture geometry from my research.
"""
import numpy as np
from plot_style import BLUE, ORANGE, plt, save

C0 = 2.998e8
N_WATER, N_SPHERE = 1.33, 1.59          # water, polystyrene
WAVELENGTH, POWER, WAIST = 1064e-9, 0.1, 1e-6


def forces(a):
    """Return (gradient, scattering) force in newtons for radius a in metres."""
    m = N_SPHERE / N_WATER
    k = 2 * np.pi * N_WATER / WAVELENGTH
    cm = (m**2 - 1) / (m**2 + 2)
    i0 = 2 * POWER / (np.pi * WAIST**2)
    max_slope = i0 * (2 / WAIST) * np.exp(-0.5)   # at r = waist / 2
    grad = 2 * np.pi * N_WATER * a**3 / C0 * cm * max_slope
    scat = N_WATER / C0 * (8 / 3) * np.pi * k**4 * a**6 * cm**2 * i0
    return grad, scat


def main():
    a = np.linspace(5, 50, 200) * 1e-9
    grad, scat = forces(a)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.loglog(a * 1e9, grad * 1e15, color=BLUE, label=r"gradient force, grows as $a^3$")
    ax.loglog(a * 1e9, scat * 1e15, color=ORANGE, label=r"scattering force, grows as $a^6$")
    ax.set(title="Optical forces on a polystyrene sphere in water",
           xlabel="Sphere radius $a$ (nm)", ylabel="Force (fN)",
           xticks=[5, 10, 20, 50], xticklabels=["5", "10", "20", "50"])
    ax.minorticks_off()
    ax.legend(loc="upper left")
    save(fig, "optical_forces.png",
         r"Textbook illustration (1064 nm, 100 mW, 1 $\mu$m waist), not a research result. Harada and Asakura (1996).")


if __name__ == "__main__":
    main()
