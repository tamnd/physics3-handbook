---
title: The drag on a sphere
---

@ex:bpi-repeating found two groups for the drag on a smooth sphere. With the drag coefficient of @eq:bpi-cd in place of the first group, the law is
$$ C_\mathrm{D} = f(\mathrm{Re}) . $$ {#eq:bpi-drag-law}
The law holds for a smooth sphere that moves at a steady speed, far from walls and from the surface of the fluid, and much slower than sound in the fluid. The speed of sound is not on the list, so a fast sphere needs one more group. Under these conditions, five quantities become one curve. A ball in air and a bead in oil with one value of $\mathrm{Re}$ have one value of $C_\mathrm{D}$.

The theorem does not give $f$. Experiments give it. @fig:bpi-drag-curve shows the curve from the correlation of Morrison, a single formula fitted to the measured drag of spheres from slow flow up to $\mathrm{Re} = 10^{6}$ [@morrison2016].

::: figure fig:bpi-drag-curve {fig=f1-05-drag-curve width=1 interactive=bpi-drag-curve}
The drag coefficient of a smooth sphere against the Reynolds number, on log-log axes, from the correlation of Morrison. The dashed line is the law of Stokes for slow flow. The dot is the ball of @ex:bpi-same-re, in air or in water.
:::

## The slow limit

When $\mathrm{Re}$ is much smaller than 1, the viscous force is much larger than the force of inertia. Then the density of the fluid cannot change the drag, and $\rho$ leaves the list. The list $F$, $v$, $D$, $\eta$ has the rank 3 and one group, $F/(\eta v D)$, so this group is a constant: $F = C\eta v D$. The full theory of Stokes gives $C = 3\pi$, so
$$ F = 3\pi\eta D v , \qquad C_\mathrm{D} = \frac{24}{\mathrm{Re}} . $$ {#eq:bpi-stokes}
The second form follows from @eq:bpi-cd with $A = \pi D^{2}/4$. On log-log axes it is the line of slope $-1$ in @fig:bpi-drag-curve. At $\mathrm{Re} = 0.1$ the correlation gives 240.2, and the law gives 240. At $\mathrm{Re} = 1$ the law is 3 % low, and at $\mathrm{Re} = 10$ it is 40 % low. Fog drops, dust and the beads of a slow fall in honey are in this range.

## The fast limit

When $\mathrm{Re}$ is large, the viscous force is small next to the force of inertia, and the curve is nearly flat. From $\mathrm{Re} = 10^{3}$ to $2 \times 10^{5}$ the correlation gives $C_\mathrm{D}$ between 0.39 and 0.48. If $C_\mathrm{D}$ does not depend on $\mathrm{Re}$, $\eta$ drops out, and $F = C_\mathrm{D}\frac{1}{2}\rho v^{2} A$. That is the drag law of Chapter 4, $F = C\rho v^{2} A$, and now the range of its condition is known.

Near $\mathrm{Re} = 3 \times 10^{5}$ the curve falls fast, to 0.173 at $3 \times 10^{5}$ in the correlation. This is the drag crisis: the thin layer of fluid next to the surface becomes turbulent, and the flow leaves the back of the sphere later. Volume B1 shows how players use it with a ball. The groups do not predict the crisis. They say only that it comes at one value of $\mathrm{Re}$ for every smooth sphere.

::: example ex:bpi-same-re (A ball in air and in water)
A smooth ball of diameter 0.10 m moves at 15 m/s through air, with $\rho = \qty{1.204}{kg/m^3}$ and $\eta = \qty{1.81e-5}{Pa.s}$. (a) Find $\mathrm{Re}$ and the drag. (b) At what speed in water, $\rho = \qty{998}{kg/m^3}$ and $\eta = \qty{1.002e-3}{Pa.s}$, does the ball have the same $\mathrm{Re}$? (c) Find the drag in water at that speed.

*Reynolds number.* $\mathrm{Re} = 1.204 \times 15 \times 0.10/(1.81 \times 10^{-5}) = 9.98 \times 10^{4}$. The correlation gives $C_\mathrm{D} = 0.426$.

*The drag in air.* $A = \pi (0.05\ \mathrm{m})^{2} = \qty{7.85e-3}{m^2}$. Then $F = 0.426 \times \frac{1}{2} \times 1.204 \times 15^{2} \times 7.85 \times 10^{-3} = \qty{0.453}{N}$.

*The speed in water.* One value of $\mathrm{Re}$ needs one value of $vD\rho/\eta$. The ratio $\eta/\rho$ is $\qty{1.503e-5}{m^2/s}$ for the air and $\qty{1.004e-6}{m^2/s}$ for the water, 15.0 times smaller. So the speed in water is $v = \qty{1.002}{m/s}$.

*The drag in water.* $C_\mathrm{D}$ is again 0.426, so $F = 0.426 \times \frac{1}{2} \times 998 \times 1.002^{2} \times 7.85 \times 10^{-3} = \qty{1.67}{N}$.

*Check.* The ratio of the two forces is $\rho v^{2}$ in water over $\rho v^{2}$ in air, $3.70$. The ball is 15 times slower in water, but water is 829 times denser.
:::

::: example ex:bpi-car-drag (The drag on a car)
A test of a car in a wind tunnel gives $C_\mathrm{D} = 0.30$ for the frontal area $A = \qty{2.2}{m^2}$. The car is 4.5 m long. (a) Find the drag and the power against the drag at 30 m/s in air of @ex:bpi-same-re. (b) Find $\mathrm{Re}$ with the length of the car.

*The drag.* $F = 0.30 \times \frac{1}{2} \times 1.204 \times 30^{2} \times 2.2 = \qty{358}{N}$.

*The power.* $P = F v = 358 \times 30 = \qty{10.7}{kW}$. It grows as $v^{3}$ when $C_\mathrm{D}$ stays the same: at twice the speed the car needs 8 times the power against the drag.

*Reynolds number.* $\mathrm{Re} = 1.204 \times 30 \times 4.5/(1.81 \times 10^{-5}) = 9.0 \times 10^{6}$.

*Condition.* The value 0.30 holds at 30 m/s if the test in the tunnel had the same $\mathrm{Re}$, or if $C_\mathrm{D}$ of the car does not change with $\mathrm{Re}$ in this range. Chapter 6 shows how a test of a model meets this condition.
:::

::: check chk:bpi-drag
1. A drop of water of diameter 10 µm falls through air at $\qty{3.0e-3}{m/s}$. Find $\mathrm{Re}$. Which law of drag holds?
2. In the slow limit, by what factor does the drag change when the diameter doubles at one speed?
3. Two smooth spheres have one value of $\mathrm{Re}$. One has twice the diameter of the other in the same fluid. Find the ratio of their speeds.
:::
