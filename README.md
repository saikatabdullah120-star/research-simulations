# Research simulations

Simulation research by **Abdullah Al Soykot** on superconducting qubits, tunnel transistors, nanophotonics and first-principles materials modeling.

[CV](CV.md) · [Google Scholar](https://scholar.google.com/citations?user=MA-onYMAAAAJ) · [abdsaikat119@gmail.com](mailto:abdsaikat119@gmail.com)

## Projects

| Project | Question | Methods | Status |
|---|---|---|---|
| [Superconducting qubits](projects/superconducting-qubits.md) | How do junction materials and geometry set a qubit's behavior? | HFSS, COMSOL, Palace, Qiskit Metal | Ongoing |
| [Tunnel transistors](projects/tunnel-transistors.md) | Can new channels and gates make better switches and gas sensors? | Silvaco ATLAS, MATLAB | One paper published, one manuscript under review |
| [Nanophotonics](projects/nanophotonics.md) | How can light move nanoparticles or detect molecules? | COMSOL, Lumerical FDTD | Two papers published, one manuscript under review |
| [First-principles modeling](projects/first-principles-modeling.md) | Which reaction paths and defects explain what is observed? | ORCA, VASP | Thesis complete, manuscript in preparation |

## Selected result

![OFF-current sensitivity of a palladium-gate tunnel FET against gate work-function shift](figures/hydrogen_sensor_sensitivity.png)

This simulated hydrogen sensor compares a SiGe channel with a silicon one. The two are nearly equal for a small work-function shift. At 200 meV, SiGe reaches a sensitivity of 1441 against 580 for silicon. [Paper (IEEE EICT 2025)](https://doi.org/10.1109/EICT68394.2025.11355504)

## Reproduce the figures

```bash
pip install -r requirements.txt
python scripts/published_results.py
```

The script reads the published numbers in [`data`](data) and writes the two result figures. The background figures come from [device-physics-tools](https://github.com/saikatabdullah120-star/-device-physics-tools), a separate set of tested textbook models.

Unpublished data and figures from work under review or shared with collaborators are not in this repository.

## Reuse

The scripts are under the [MIT License](scripts/LICENSE). The published results belong to their papers, so please cite those. Claude (Anthropic) wrote the plotting scripts and helped edit these pages.
