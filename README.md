# Research simulations

Simulation research by **Abdullah Al Soykot** on superconducting qubits, tunnel transistors, nanophotonics and first-principles materials modeling.

[CV](CV.md) · [Google Scholar](https://scholar.google.com/citations?user=MA-onYMAAAAJ) · [abdsaikat119@gmail.com](mailto:abdsaikat119@gmail.com)

## Projects

| Project | Methods | Status |
|---|---|---|
| [Superconducting qubits](projects/superconducting-qubits.md) | HFSS, COMSOL, Palace, Qiskit Metal | Ongoing |
| [Tunnel transistors](projects/tunnel-transistors.md) | Silvaco ATLAS, MATLAB | One paper published, one manuscript under review |
| [Nanophotonics](projects/nanophotonics.md) | COMSOL, Lumerical FDTD | Two papers published, one manuscript under review |
| [First-principles materials modeling](projects/first-principles-modeling.md) | ORCA, VASP | Thesis complete, manuscript in preparation |

## Selected result

![OFF-current sensitivity of a palladium-gate tunnel FET against gate work-function shift](figures/hydrogen_sensor_sensitivity.png)

In simulation, a hydrogen sensor with a SiGe channel reaches an OFF-current sensitivity of 1441 at a 200 meV work-function shift. The same design with a silicon channel reaches 580. [Paper (IEEE EICT 2025)](https://doi.org/10.1109/EICT68394.2025.11355504)

## Run the figures

```bash
pip install -r requirements.txt
cd scripts
python published_results.py
python transmon_levels.py
python negative_capacitance.py
python optical_forces.py
python reaction_rates.py
```

`published_results.py` replots numbers from two published papers. The other scripts draw textbook models that explain the physics behind each project. They are not research results, and each figure says so.

Unpublished data and figures from work under review or shared with collaborators are not in this repository.
