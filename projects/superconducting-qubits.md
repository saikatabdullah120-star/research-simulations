# Superconducting qubits

**Question:** How do the materials and geometry of a Josephson junction set the behavior of a transmon qubit?

**Methods:** Electromagnetic modeling of qubits and readout resonators in Ansys HFSS, COMSOL and Palace. Chip layout in Qiskit Metal and GDSII. The model follows a chain: the junction barrier sets the critical current, which sets the Josephson energy, which sets the qubit frequency.

**My part:** Device and electromagnetic modeling, as a remote collaborator with a University of Rochester group since 2025. I also study Josephson junctions made from layered (van der Waals) materials.

**Status:** Ongoing. Results will be added after publication.

## Background

![Transmon energy levels against offset charge, and the trade-off between charge noise and anharmonicity](../figures/background/transmon.png)

*Textbook illustration, not a device result. A larger ratio of Josephson energy to charging energy lowers the charge sensitivity exponentially, while the anharmonicity falls only slowly. [Model and code](https://github.com/saikatabdullah120-star/-device-physics-tools/blob/main/docs/transmon.md)*

How fine a mesh a resonator simulation needs is shown in a [convergence study](https://github.com/saikatabdullah120-star/-device-physics-tools/blob/main/docs/cpw.md) against an exact solution.

Reference: J. Koch et al., [Phys. Rev. A 76, 042319 (2007)](https://doi.org/10.1103/PhysRevA.76.042319)
