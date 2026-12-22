---
title: Tests of models
---

Now return to the ship of 300 m at 12 m/s and its model of 6.0 m. The drag $F$ on a hull of one shape depends on $\rho$, $v$, $L$, $\eta$ and $g$. The list has six quantities and the rank 3, so it has three groups. With the wetted area $S$ of the hull, the area under the water, a good choice is
$$ C_\mathrm{T} = \frac{F}{\frac{1}{2}\rho v^{2} S} = f(\mathrm{Re}, \mathrm{Fr}) . $$ {#eq:smy-ship-law}
The law holds for a hull of one shape at one depth in the water, in water much deeper than the hull and far from walls. By the law of similarity, the model gives the drag of the ship if it has the same $\mathrm{Re}$ and the same $\mathrm{Fr}$.

## Two conditions that cannot both hold

The model and the ship are under the same $g$. The same $\mathrm{Fr}$ then needs $v_\text{m}^{2}/L_\text{m} = v^{2}/L$, so
$$ v_\text{m} = \frac{v}{\sqrt{\lambda}} . $$ {#eq:smy-froude-speed}
For $\lambda = 50$ this gives $v_\text{m} = 12/\sqrt{50} = \qty{1.70}{m/s}$. The model must move slower than the ship, by the factor 7.07.

The same $\mathrm{Re}$ needs $v_\text{m}L_\text{m}/\nu_\text{m} = vL/\nu$. In fresh water with $\nu_\text{m} = \qty{1.004e-6}{m^2/s}$ and sea water with $\nu = \qty{1.19e-6}{m^2/s}$, this gives $v_\text{m} = \qty{506}{m/s}$. That is faster than sound in air. @fig:smy-model-speeds shows the two conditions for every scale factor: one line rises and the other falls, and they meet only at $\lambda = 1$.

::: figure fig:smy-model-speeds {fig=f1-06-model-speeds width=1 interactive=smy-model-ship}
The speed of a model over the speed of its body against the scale factor, for a model in the same fluid. One line keeps $\mathrm{Re}$ the same, and the other keeps $\mathrm{Fr}$ the same. The dots are at the scale factor of the model of the ship.
:::

At the speed of 1.70 m/s, the model has $\mathrm{Re}_\text{m} = 1.697 \times 6.0/(1.004 \times 10^{-6}) = 1.01 \times 10^{7}$, and the ship has $\mathrm{Re} = 3.03 \times 10^{9}$, 298 times more. A fluid that matches both groups at the speed of 1.70 m/s would need $\nu_\text{m} = \nu/\lambda^{3/2} = \qty{3.4e-9}{m^2/s}$, 354 times less than sea water. No liquid comes near it: even mercury has about $\qty{1.1e-7}{m^2/s}$. So no model in a tank has both groups of its ship.

## Froude's method

In the 1870s William Froude compared the drag of models in his tank at Torquay, in England, with the drag of a full-size ship, HMS Greyhound [@froude1874]. He split the drag of a hull into two parts:
$$ C_\mathrm{T} = C_\mathrm{F}(\mathrm{Re}) + C_\mathrm{R}(\mathrm{Fr}) . $$ {#eq:smy-froude-split}
The friction part $C_\mathrm{F}$ is the drag of the water that rubs along the surface. It is taken to be the drag of a flat plate of the same length and the same wetted area, which depends on $\mathrm{Re}$ only. Froude measured it on planks that he towed. The residual part $C_\mathrm{R}$ is the rest, mainly the making of waves, and it is taken to depend on $\mathrm{Fr}$ only.

The split is an assumption, not a result of the pi theorem. The theorem allows any function of the two groups, and @eq:smy-froude-split is a sum of two functions of one group each. The assumption works well enough that towing tanks still use it, with corrections for the shape of the hull and the roughness of its surface.

Today the friction part comes from the ITTC 1957 line, a correlation for the friction of models and ships based on flat plates [@ittc2021]:
$$ C_\mathrm{F} = \frac{0.075}{(\log_{10}\mathrm{Re} - 2)^{2}} . $$ {#eq:smy-ittc}
The method has five steps (@fig:smy-ship-drag).

1. Tow the model at the speed of @eq:smy-froude-speed, measure the force, and find $C_\mathrm{T}$ of the model.
2. Find $C_\mathrm{F}$ of the model from @eq:smy-ittc at its $\mathrm{Re}$.
3. Subtract: $C_\mathrm{R} = C_\mathrm{T} - C_\mathrm{F}$ for the model.
4. Use the same $C_\mathrm{R}$ for the ship, since the ship has the same $\mathrm{Fr}$. Add $C_\mathrm{F}$ of the ship at its own $\mathrm{Re}$.
5. Find the force on the ship from its $C_\mathrm{T}$ and its own $\rho$, $v$ and $S$.

::: figure fig:smy-ship-drag {fig=f1-06-ship-drag width=1}
Froude's method on the ITTC 1957 line. The model and the ship have one residual part, so each total sits the same step above the line, at its own Reynolds number.
:::

::: example ex:smy-froude-method (The drag of the container ship)
The ship has the wetted area $S = \qty{12500}{m^2}$, so the model has $S_\text{m} = S/\lambda^{2} = \qty{5.0}{m^2}$. In fresh water with $\rho_\text{m} = \qty{998}{kg/m^3}$ at the speed $v_\text{m} = 12/\sqrt{50} = \qty{1.697}{m/s}$, the model has the drag $F_\text{m} = \qty{29.0}{N}$. Find the drag and the power against the drag of the ship in sea water with $\rho = \qty{1025}{kg/m^3}$.

*Step 1.* $C_\mathrm{T} = 29.0/(\frac{1}{2} \times 998 \times 1.697^{2} \times 5.0) = 0.004036$.

*Step 2.* At $\mathrm{Re}_\text{m} = 1.01 \times 10^{7}$, @eq:smy-ittc gives $C_\mathrm{F} = 0.002993$.

*Step 3.* $C_\mathrm{R} = 0.004036 - 0.002993 = 0.001043$.

*Step 4.* At $\mathrm{Re} = 3.03 \times 10^{9}$, $C_\mathrm{F} = 0.001340$. So the ship has $C_\mathrm{T} = 0.001340 + 0.001043 = 0.002383$.

*Step 5.* $F = 0.002383 \times \frac{1}{2} \times 1025 \times 12^{2} \times 12500 = \qty{2.20e6}{N}$. The power is $Fv = \qty{26.4}{MW}$.

*Check.* If the whole drag of the model followed $\mathrm{Fr}$, the force would scale as $\rho\lambda^{3}$ by @eq:smy-force-ratio and @eq:smy-froude-speed. That gives $29.0 \times (1025/998) \times 50^{3} = \qty{3.72e6}{N}$, 1.69 times too much. The friction part of the ship is smaller than that of the model, because $C_\mathrm{F}$ falls as $\mathrm{Re}$ grows.
:::

## Other groups

A model must match every group that matters for its body, and only those. Two more groups often appear. The Mach number $\mathrm{Ma} = v/c$, the speed over the speed of sound $c$, matters when the fluid is squeezed: in air, above about $\mathrm{Ma} = 0.3$. The Weber number $\mathrm{We} = \rho v^{2} L/\gamma_\mathrm{s}$ compares inertia with the surface tension $\gamma_\mathrm{s}$. It matters for drops, sprays and ripples, and for very small models in tanks, where the ripples of @sec:dan-waves appear on the model but not on the ship.

| Group | Form | Ratio of forces | Matters for |
|---|---|---|---|
| Reynolds | $\rho v L/\eta$ | inertia to viscosity | every flow with walls |
| Froude | $v^{2}/(gL)$ | inertia to gravity | free surfaces, walking |
| Mach | $v/c$ | inertia to compression | fast flows of gas |
| Weber | $\rho v^{2} L/\gamma_\mathrm{s}$ | inertia to surface tension | drops, ripples, small models |

::: check chk:smy-model-tests
1. A model of a ship with $\lambda = 16$ is towed in a tank. The ship sails at 8.0 m/s. Find the speed of the model.
2. Why may the model and the ship of @ex:smy-froude-method use one value of $C_\mathrm{R}$ but not one value of $C_\mathrm{F}$?
3. Find $C_\mathrm{F}$ of @eq:smy-ittc at $\mathrm{Re} = 10^{8}$.
:::
