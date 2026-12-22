---
title: Solutions
---

## Check yourself

::: answer chk:smy-ready
1. $\dim(\eta/\rho) = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}/(\mathsf{M}\mathsf{L}^{-3}) = \mathsf{L}^{2}\mathsf{T}^{-1}$.
2. $\dim(v^{2}/(gL)) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}) = 1$.
3. $50^{1/2} = 7.07$, $50^{3/2} = 354$ and $8^{1/9} = 1.26$.
:::

::: answer chk:smy-similarity
1. The areas are in the ratio $4^{2} = 16$ and the volumes in the ratio $4^{3} = 64$.
2. By @eq:smy-force-ratio with one fluid, $F/F_\text{m} = (1/3)^{2} \times 10^{2} = 11.1$, so $F = \qty{22.2}{N}$.
3. The same shape is geometric similarity only. The flows are similar only when the groups of the flow, such as $\mathrm{Re}$, also have the same values.
:::

::: answer chk:smy-reynolds
1. $\mathrm{Re} = 0.02 \times 0.05/(7 \times 10^{-3}) = 0.14$. It is less than 1, so viscosity wins.
2. $\mathrm{Re} = 5.0 \times 3.0 \times 10^{-4}/(1.503 \times 10^{-5}) = 99.8$. This is between 49 and 190, so the wire sheds a vortex street.
3. The lengths and the speeds in the two forces are rough. The speed changes over a length of the order of $L$, not over $L$ itself, and the factors of order 1 are dropped.
:::

::: answer chk:smy-froude
1. $v = \sqrt{0.5 \times 9.80665 \times 0.50} = \qty{1.57}{m/s}$.
2. $v_\text{hull} = \sqrt{9.80665 \times 0.30/(2\pi)} = \qty{0.684}{m/s}$.
3. A full pipe has no free surface. Gravity only adds the weight of the water to the pressure and does not change the pattern of the flow, so $g$ is not on the list.
:::

::: answer chk:smy-model-tests
1. $v_\text{m} = 8.0/\sqrt{16} = \qty{2.0}{m/s}$.
2. $C_\mathrm{R}$ depends on $\mathrm{Fr}$ only, and the two have one $\mathrm{Fr}$. $C_\mathrm{F}$ depends on $\mathrm{Re}$, and the ship has a $\mathrm{Re}$ 298 times larger.
3. $C_\mathrm{F} = 0.075/(8 - 2)^{2} = 0.00208$.
:::

::: answer chk:smy-rowing
1. $(4/2)^{1/9} = 2^{1/9} = 1.080$.
2. The power of the crew is proportional to $v^{3}$ at one $n$, so the speed changes by the factor $1.1^{1/3} = 1.032$.
3. A planing boat rises out of the water as it goes faster, so its wetted area depends on its speed and not only on its mass. The assumptions on the mass and on the drag both fail.
:::

## Exercises

::: answer exr:smy-scale-ratios
Times $\lambda^{1/2}$, flows $\lambda^{5/2}$, forces $\lambda^{3}$, powers $\lambda^{7/2}$, all smaller in the model.
:::

::: solution exr:smy-scale-ratios
The same $\mathrm{Fr}$ under the same $g$ gives $v/v_\text{m} = \lambda^{1/2}$, by @eq:smy-froude-speed. A time is a length over a speed, so $t/t_\text{m} = \lambda/\lambda^{1/2} = \lambda^{1/2}$. A flow of volume per second is a speed times an area, so $Q/Q_\text{m} = \lambda^{1/2}\lambda^{2} = \lambda^{5/2}$. By @eq:smy-force-ratio with one fluid, $F/F_\text{m} = (\lambda^{1/2})^{2}\lambda^{2} = \lambda^{3}$. A power is a force times a speed, so $P/P_\text{m} = \lambda^{3}\lambda^{1/2} = \lambda^{7/2}$. The force scales as the volume, as a weight does, because gravity sets the flow.
:::

::: answer exr:smy-spillway
(a) $\qty{389}{m^3/s}$, 12 s and $\qty{7.0e5}{N}$.
:::

::: solution exr:smy-spillway
(a) By @exr:smy-scale-ratios, $Q = 0.050 \times 36^{5/2} = 0.050 \times 7776 = \qty{389}{m^3/s}$. The time is $2.0 \times 36^{1/2} = \qty{12}{s}$. The force is $15 \times 36^{3} = \qty{7.0e5}{N}$. (b) The layer of water on the face of a small model is thin and slow. Then $\mathrm{Re}$ becomes small, the viscosity slows the layer, and the surface tension forms ripples and drops. The model then has the same $\mathrm{Fr}$ but other values of $\mathrm{Re}$ and $\mathrm{We}$ that matter.
:::

::: answer exr:smy-three-re
(a) 865, inertia. (b) $1.13 \times 10^{6}$, inertia. (c) $6.7 \times 10^{-3}$, viscosity.
:::

::: solution exr:smy-three-re
(a) $\mathrm{Re} = 6.5 \times 2.0 \times 10^{-3}/(1.503 \times 10^{-5}) = 865$. (b) $\mathrm{Re} = 10 \times 1.7/(1.503 \times 10^{-5}) = 1.13 \times 10^{6}$. (c) $\mathrm{Re} = 10^{-3} \times 8 \times 10^{-6}/(1.2 \times 10^{-6}) = 6.7 \times 10^{-3}$. Inertia wins for the drop and the cyclist, and viscosity wins for the cell.
:::

::: answer exr:smy-honey-swimmer
(a) $\qty{2.3e-7}{m/s}$. (b) About 50 days.
:::

::: solution exr:smy-honey-swimmer
(a) $v = \mathrm{Re}\,\nu/L = 6.0 \times 10^{-5} \times 7 \times 10^{-3}/1.8 = \qty{2.3e-7}{m/s}$. (b) $t = 1/(2.33 \times 10^{-7}) = \qty{4.3e6}{s}$, about 50 days. (c) The swimmer in honey would have the flow of the bacterium. Each motion would stop at once when the swimmer stops, and no glide would be possible. A bacterium lives in that flow all the time.
:::

::: answer exr:smy-kayak
(a) 2.85 m/s, 5.54 knots. (b) $\mathrm{Fr} = 0.490$, 3.08 times the value at the hull speed.
:::

::: solution exr:smy-kayak
(a) $v_\text{hull} = \sqrt{9.80665 \times 5.2/(2\pi)} = \qty{2.85}{m/s}$, or $2.85/0.5144 = 5.54$ knots. (b) $\mathrm{Fr} = 5.0^{2}/(9.80665 \times 5.2) = 0.490$, which is $0.490/0.159 = 3.08$ times the value of @eq:smy-hull. (c) At the hull speed the boat must climb the wave at its bow. The height of that wave depends on how much water the hull pushes aside. A narrow hull makes a low wave, so the climb costs little power, and most of its drag is friction. A wide hull makes a high wave, and its drag rises fast at the hull speed.
:::

::: answer exr:smy-ferry-drag
$F = \qty{4.40e5}{N}$ and $P = \qty{4.40}{MW}$. The scaling with $\rho\lambda^{3}$ gives $\qty{6.93e5}{N}$, 1.57 times too much.
:::

::: hint exr:smy-ferry-drag
Follow @ex:smy-froude-method. The model moves at $10/\sqrt{30} = \qty{1.826}{m/s}$, is 4.0 m long and has $S_\text{m} = \qty{3.33}{m^2}$. Its $\mathrm{Re}$ is $7.27 \times 10^{6}$, and the ferry has $1.01 \times 10^{9}$. Find $C_\mathrm{T}$ of the model, subtract its $C_\mathrm{F}$, and add $C_\mathrm{F}$ of the ferry.
:::

::: answer exr:smy-mars-walk
(a) 1.28 m/s. (b) Mars has 0.38 of the gravity of the Earth, slightly below the range where the rule held. The measured speed is likely a little higher.
:::

::: solution exr:smy-mars-walk
(a) $v = \sqrt{0.5 \times 3.71 \times 0.89} = \qty{1.28}{m/s}$. (b) $3.71/9.81 = 0.38$. In @fig:smy-walk-run the dots follow the curve of $\mathrm{Fr} = 0.5$ down to 0.4 of the gravity of the Earth and rise above it at lower gravity. Mars is at the edge of the range, so the prediction should hold roughly, with a real speed a little higher.
:::

::: answer exr:smy-rowing-sculls
(a) 5.118, 5.560 and 6.024 m/s. (b) 0.117. (c) 4.676, 5.034 and 5.478 m/s, and the slope 0.114. (d) Both are near $\frac{1}{9} = 0.111$ and above the fits of the boats with one oar for each rower.
:::

::: solution exr:smy-rowing-sculls
(a) The times 390.74, 359.72 and 332.03 s give $v = 2000/t$: 5.118, 5.560 and 6.024 m/s. (b) $\log_{10}(6.024/5.118)/\log_{10} 4 = 0.117$. (c) The times 427.71, 397.31 and 365.13 s give 4.676, 5.034 and 5.478 m/s, and the slope $\log_{10}(5.478/4.676)/\log_{10} 4 = 0.114$. (d) The slopes of the sculls are 0.006 and 0.003 above $\frac{1}{9}$. The fits of @fig:smy-rowing are below it, at 0.102 and 0.098. The eight carries a cox, who adds mass but no power, and this breaks the first two assumptions. The sculls have no cox, and each rower pulls two oars in every boat of the series.
:::

::: answer exr:smy-rowing-friction
(a) $v \propto n^{1/7}$. (b) $\frac{1}{7} = 0.143$ is 7.4 standard uncertainties above the fit for men and 4.6 above the fit for women. (c) Away from it.
:::

::: hint exr:smy-rowing-friction
With $L \propto n^{1/3}$, $\mathrm{Re} \propto vL$, so $C_\mathrm{F} \propto v^{-1/5}n^{-1/15}$. Put this into $P = C_\mathrm{F}\frac{1}{2}\rho v^{3} S$ with $S \propto n^{2/3}$ and $P \propto n$, and solve for $v$. For (c), ask whether the cox makes the eight faster or slower than the model.
:::

::: answer exr:smy-case-height
(a) 0.22 m, 0.88 m and 1.98 m. (b) 2.98 m.
:::

::: solution exr:smy-case-height
(a) Solve @eq:smy-cases-speed for $y$: $y = -\frac{v_\text{t}^{2}}{2g}\ln\left(1 - 0.99^{2}\right) = 3.92\,\frac{v_\text{t}^{2}}{2g}$. With $v_\text{t} = 1.05$, 2.10 and 3.15 m/s, this gives 0.22 m, 0.88 m and 1.98 m (@fig:smy-exr-cases). (b) The stack must fall 1.98 m before the strip at 1.00 m, so it starts at $1.98 + 1.00 = \qty{2.98}{m}$.
:::

::: answer exr:smy-case-size
(a) Both are 4 times larger. (b) The same $W/(\rho v_\text{t}^{2} D^{2})$ gives the same $v_\text{t}$. (c) $C_\mathrm{D}$ must be flat over the range of $\mathrm{Re}$ of the two sizes.
:::

::: solution exr:smy-case-size
(a) The paper has one thickness, so the mass grows as the area of paper, $2^{2} = 4$ times. The area of the front also grows 4 times. (b) If $f$ in @eq:smy-cases-law is a constant, $v_\text{t}^{2} \propto W/D^{2}$. Both $W$ and $D^{2}$ grow 4 times, so $v_\text{t}$ stays the same. (c) The large case has twice the $\mathrm{Re}$ of the small one, about $9 \times 10^{3}$ in place of $4.7 \times 10^{3}$. The result holds if $C_\mathrm{D}$ is the same at the two values. The thickness of the paper does not scale with $D$, so the cases are not exactly similar, but the thin paper has little effect on the drag.
:::
