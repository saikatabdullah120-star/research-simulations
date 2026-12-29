"""Transmon energy levels from the Cooper-pair-box Hamiltonian.

H = 4 Ec (n - ng)^2 - (Ej/2) (|n><n+1| + h.c.), solved in the charge basis.
Reference: J. Koch et al., Phys. Rev. A 76, 042319 (2007).
Textbook illustration. It uses no device data.
"""
import numpy as np
from plot_style import AQUA, BLUE, ORANGE, MUTED, plt, save


def levels(ej_ec, ng=0.0, n_levels=3, cutoff=20):
    """Lowest eigenvalues in units of Ec."""
    n = np.arange(-cutoff, cutoff + 1)
    h = np.diag(4.0 * (n - ng) ** 2)
    off = -0.5 * ej_ec * np.ones(n.size - 1)
    h += np.diag(off, 1) + np.diag(off, -1)
    return np.linalg.eigvalsh(h)[:n_levels]


def main():
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.8))
    ng = np.linspace(-1, 1, 201)
    for ax, ratio in zip(axes[:2], (1, 50)):
        e = np.array([levels(ratio, x) for x in ng])
        e01 = levels(ratio, 0.5)[1] - levels(ratio, 0.5)[0]
        e = (e - e[:, 0].min()) / e01
        for k, c in enumerate((BLUE, ORANGE, AQUA)):
            ax.plot(ng, e[:, k], color=c, label=f"level {k}")
        ax.set(title=f"$E_J/E_C$ = {ratio}", xlabel="Offset charge $n_g$", ylabel="Energy / $E_{01}$")
    axes[0].legend(loc="upper center", ncols=3, fontsize=8, handlelength=1.2, columnspacing=0.8)
    axes[0].set_ylim(top=axes[0].get_ylim()[1] * 1.15)

    ratios = np.linspace(5, 100, 96)
    alpha = []
    for r in ratios:
        e = levels(r, 0.5)
        alpha.append(((e[2] - e[1]) - (e[1] - e[0])) / (e[1] - e[0]) * 100)
    axes[2].plot(ratios, alpha, color=BLUE)
    axes[2].axhline(0, color=MUTED, lw=0.8)
    axes[2].set(title="Relative anharmonicity", xlabel="$E_J/E_C$", ylabel=r"$\alpha / E_{01}$ (%)")
    save(fig, "transmon_levels.png",
         "Textbook illustration, not a device result. Model: Koch et al., Phys. Rev. A 76, 042319 (2007).")


if __name__ == "__main__":
    main()
