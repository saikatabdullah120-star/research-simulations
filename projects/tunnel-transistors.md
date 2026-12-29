# Tunnel transistors

Tunnel FETs switch by quantum tunneling through a barrier, so they can turn on more sharply than ordinary transistors and use less power.

## Hydrogen sensor

**Question:** Does a SiGe channel make a tunnel FET a better hydrogen sensor than silicon?

**Method:** TCAD simulation in Silvaco of a double-gate junctionless vertical tunnel FET. Hydrogen on the palladium gate shifts its work function, and this strongly lowers the OFF current.

**My part:** Co-author of the comparative simulation study.

**Result:** At a 200 meV shift, the OFF-current sensitivity is 1441 for SiGe and 580 for silicon.

![OFF-current sensitivity for SiGe and silicon channels](../figures/hydrogen_sensor_sensitivity.png)

*New plot of the simulated values printed in the paper. Script: [published_results.py](../scripts/published_results.py).*

**Paper:** D. Chakma, M. S. Hossain, A. Al Soykot and M. N. K. Alam, "Catalytic gate-engineered double-gate junction-less vertical TFET for sensing hydrogen gas: A comparative study," IEEE EICT, 2025. [doi: 10.1109/EICT68394.2025.11355504](https://doi.org/10.1109/EICT68394.2025.11355504)

## Negative-capacitance tunnel FET

**Question:** Can a ferroelectric gate lower the leakage of a tunnel FET and raise its ON current?

**Method:** Silvaco ATLAS device simulation, with a Landau model of the ferroelectric layer in MATLAB.

**My part:** I proposed the idea, designed the device and did the TCAD and MATLAB work.

**Status:** Manuscript under review. Results will be added after publication.

![Free energy of a ferroelectric and its polarization-field curve](../figures/negative_capacitance.png)

*Textbook illustration with example values, not a device result. The orange part of the curve is the negative-capacitance region. Script: [negative_capacitance.py](../scripts/negative_capacitance.py).*

Reference: S. Salahuddin and S. Datta, [Nano Lett. 8, 405 (2008)](https://doi.org/10.1021/nl071804g)
