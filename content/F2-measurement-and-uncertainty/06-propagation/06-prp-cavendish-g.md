---
title: G from the density of the Earth
---

Cavendish set out to weigh the Earth, not to measure $G$ [@cavendish1798]. His torsion balance compared the pull of two lead spheres on two small balls with the pull of the whole Earth on them. What came out was the mean density of the Earth. Chapter 3 found it from his 23 values of the second wire as 5.483 times that of water, with $s(\bar{q}) = 0.040$ and 22 degrees of freedom (@sec:rep-cavendish). The constant $G$ came later, as a quantity derived from that density. The law of propagation turns one into the other, with an uncertainty.

## The model

A spherically symmetric Earth of mass $M$ and radius $R$ pulls a body at its surface with $g = GM/R^2$. Its mass is its volume times its mean density, $M = \tfrac{4}{3}\pi R^3 \rho$. So $g = \tfrac{4}{3}\pi G R \rho$, and
$$ G = \frac{3g}{4\pi R \rho} . $$ {#eq:prp-big-g}
The model holds if the density depends only on the depth, not on the direction. Then the shell theorem lets the whole mass act from the centre. The $g$ in it is the pull of the mass, without the spin. A scale on the ground reads less, because the Earth spins. The spin takes 0.034 m/s² at the equator and nothing at the poles.

## The inputs

The inputs are independent, since they come from different measurements:

- *The density,* $\rho = \qty{5483.5}{kg/m^3}$ with $u(\rho) = \qty{39.7}{kg/m^3}$, from the mean of Chapter 3 with water taken as 1000 kg/m³. Water at room temperature is 999 kg/m³, a difference of 0.1 percent, small beside the uncertainty.
- *The pull at the surface.* Without the spin, $g$ runs from about 9.81 m/s² at the equator to 9.83 m/s² at the poles, because the Earth is flattened. A sphere has one $g$, so take $g = \qty{9.82}{m/s^2}$ with this range as a rectangle: $u(g) = \qty{0.01}{m/s^2}/\sqrt{3} = \qty{0.00577}{m/s^2}$.
- *The radius.* It runs from 6357 km at the poles to 6378 km at the equator. Take the mean radius $R = \qty{6371}{km}$ with the range as a rectangle: $u(R) = \qty{10.5}{km}/\sqrt{3} = \qty{6.06}{km}$.

## The propagation

@eq:prp-big-g is a product of powers, with the power 1 for $g$ and $-1$ for $R$ and $\rho$. By @eq:prp-power, the relative uncertainties add in quadrature:
$$ u_\mathrm{r}(G) = \sqrt{(0.7240\ \%)^2 + (0.0588\ \%)^2 + (0.0952\ \%)^2} = 0.7326\ \% . $$
With the unrounded inputs, $G = \qty{6.7105e-11}{N m^2/kg^2}$ and $u_\mathrm{c}(G) = \qty{0.0492e-11}{N m^2/kg^2}$. The density gives 97.7 percent of $u_\mathrm{c}^2(G)$. The shape of the Earth gives the rest, and better values of $g$ and $R$ would change almost nothing.

CODATA 2022 gives $G = \qty{6.67430e-11}{N m^2/kg^2}$ with $u = \qty{0.00015e-11}{N m^2/kg^2}$ [@mohr2025]. Cavendish's value lies 0.54 percent above it. The difference is 0.74 times the combined standard uncertainty of the two, so the values agree. @fig:prp-cavendish shows the apparatus and the comparison.

::: figure fig:prp-cavendish {fig=f2-06-cavendish width=1}
$G$ from Cavendish's density of the Earth. (a) A schematic of the torsion balance from above, not to scale. A rod with a small ball at each end hangs on a wire, and two large lead spheres sit near the balls on opposite sides. (b) The relative contributions to $u_\mathrm{r}(G)$ as bars, in percent: the density, 0.724; the radius, 0.095; the pull at the surface, 0.059. (c) $G$ with error bars of one standard uncertainty: Cavendish's value, 6.7105, and the CODATA 2022 value, 6.67430, in units of $10^{-11}$ N m²/kg²; the CODATA bar is too short to see.
:::

The uncertainty of $G$ has fallen by a factor of about 300 since 1798, but $G$ is still the least well known of the fundamental constants. Its relative standard uncertainty in CODATA 2022 is 22 parts per million. Chapter 12 tells how the modern measurements disagree with each other by more than their stated uncertainties.

::: check chk:prp-cavendish
1. Derive @eq:prp-big-g from $g = GM/R^2$ and the mean density.
2. If $u(\rho)$ were halved, what would $u_\mathrm{r}(G)$ become?
3. All 29 values of Cavendish give the density 5.448. Find $G$ from it with the same $g$ and $R$.
:::
