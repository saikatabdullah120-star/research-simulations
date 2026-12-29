# Nanophotonics

## Uric-acid biosensor

**Question:** Which stack of thin films gives a sensitive surface plasmon resonance sensor for uric acid?

**Method:** Lumerical FDTD simulation of a prism-coupled sensor. The layer thicknesses were optimized one at a time.

**My part:** Co-author.

**Result:** Adding silicon, palladium and CsPbI₃ layers to silver raises the sensitivity from 126.46 to 318.4 deg/RIU.

![Sensitivity and quality factor of the silver-only and full sensor stacks](../figures/uric_acid_sensor.png)

*New plot of the simulated values printed in the paper. Script: [published_results.py](../scripts/published_results.py).*

**Paper:** P. Biswas, D. Banik, S. K. Arnob and A. Al Soykot, "Highly sensitive SPR biosensor based on Ag/Pd bimetallic films and halide perovskite for uric acid detection," IEEE QPAIN, 2025. [doi: 10.1109/QPAIN66474.2025.11172083](https://doi.org/10.1109/QPAIN66474.2025.11172083)

## Optical binding of gold nanospheres

**Question:** Can the color of light make gold nanoparticles in water cluster, without a surface to hold them?

**Method:** Finite-element simulation of light scattering and optical forces.

**My part:** Co-author.

**Result:** For wavelengths of 630 to 700 nm, the simulated force between the particles is attractive, so they gather into a cluster.

**Paper:** S. K. Arnob, A. Al Soykot, D. Banik and P. Biswas, "Wavelength-controlled far-field optical binding for substrate-independent clustering of plasmonic gold nanospheres in fluidic environment," IEEE QPAIN, 2025. [doi: 10.1109/QPAIN66474.2025.11171907](https://doi.org/10.1109/QPAIN66474.2025.11171907)

## Sideways optical forces

**Question:** Can a simple structure push nanoparticles sideways under light that shines straight down?

**Method:** 3D simulation in COMSOL, with forces from the Maxwell stress tensor.

**My part:** Co-first author.

**Status:** Manuscript under review. Results will be added after publication.

![Gradient and scattering force on a small sphere against its radius](../figures/optical_forces.png)

*Textbook illustration of optical forces on a small sphere, not a result from this project. Script: [optical_forces.py](../scripts/optical_forces.py).*

Reference: Y. Harada and T. Asakura, [Opt. Commun. 124, 529 (1996)](https://doi.org/10.1016/0030-4018(95)00753-9)
