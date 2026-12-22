---
title: "Lab: the map of a magnet"
---

Your phone can test a law of nature. The law says that the divergence of $\mathbf{B}$ is zero everywhere (@eq:dvc-div-b), and that away from currents its curl is zero too. The compass of the phone uses a magnetometer, a sensor that reads the three components of the magnetic field in the axes of the phone. In this lab you move the phone over a grid on squared paper beside a small magnet, and read the field at every point. You do this in two layers at different heights. The central differences of @eq:dvc-central then give the divergence and the curl at the inner points of the grid. You will not get exactly zero. The task is to see how close you come, and what stops you from coming closer. @fig:dvc-lab-setup shows the set-up.

::: figure fig:dvc-lab-setup {fig=f3-06-lab-setup width=1}
The set-up, to scale in centimetres. (a) From above: the 25 points of the grid with the step \qty{2}{cm} on squared paper, the disc magnet on its edge at the origin with its north face to $+x$, and the phone with its sensor on the point $(12, 2)$. (b) From the side: the magnet on the table and, for the second layer, on a block \qty{2.0}{cm} high; the sensor is \qty{0.5}{cm} above the table, level with the centre of the magnet on the table.
:::

::: lab lab:dvc-magnet-map (The map of a magnet) {kind=home kit=phone}
*Goal.* Measure the three components of the magnetic field of a small magnet at the 25 points of a grid of step \qty{2.0}{cm}, in two layers \qty{2.0}{cm} apart. Estimate the divergence and the vertical component of the curl at the nine inner points, each with its uncertainty, and compare them with zero.

*Kit.* A phone with a magnetometer and the free app phyphox [@staacks2018], or another app that shows the three components of the field. A disc magnet of neodymium, \qty{10}{mm} across and \qty{5}{mm} thick. A sheet of squared paper with lines every \qty{1}{cm}, a block \qty{2.0}{cm} high (a stack of card or a piece of wood), tape and a ruler. A wooden table with no iron, no steel and no cables within \qty{20}{cm} of the grid.

*Steps.*

1. Find the sensor. Open "Magnetometer" in phyphox, lay the phone flat on the table, and move the magnet slowly round the phone, about \qty{10}{cm} from it. The field is largest when the magnet is nearest the sensor. Mark the place of the sensor with a strip of tape on a long edge of the phone and one on a short edge. Note the axes: $x$ to the right of the screen, $y$ up the screen, $z$ out of the screen.
2. Tape the paper to the table and draw the axes on it. Mark the 25 points $x = 8, 10, 12, 14, 16$ cm and $y = -4, -2, 0, 2, 4$ cm. In every reading the phone lies face up, with its $x$ axis along the $x$ of the paper.
3. Take the magnet more than \qty{1}{m} away. Put the sensor on each of the four corners of the grid in turn, and record the mean of each component over \qty{5}{s}. The mean of the four readings is the field of the Earth and of the room. You will take it away from every reading later.
4. Stand the magnet on its edge at the origin and hold it with a loop of tape. Turn it so that $B_x$ at $(12, 0)$ is large and positive: then its north face points to $+x$.
5. The layer "table": put the sensor on each of the 25 points in turn and record the \qty{5}{s} means of $B_x$, $B_y$ and $B_z$.
6. The layer "block": lift the magnet onto the block, at the same $x$ and $y$, and repeat step 5. Lift the magnet, not the phone, so that the sensor stays on the paper. Seen from the magnet, the second layer is \qty{2.0}{cm} lower.
7. Take the field of the Earth away from every reading. At each inner point, find $\partial B_x/\partial x$, $\partial B_y/\partial y$ and the curl by @eq:dvc-central in each layer, and take the mean of the two layers. Find $\partial B_z/\partial z$ from the two layers, as the difference of $B_z$ over \qty{2.0}{cm}.

::: safety
A neodymium magnet snaps onto steel, or onto a second magnet, hard enough to pinch skin and to chip itself. Handle one magnet at a time. Keep it away from small children, since two swallowed magnets can join through the gut. Keep it at least \qty{15}{cm} from a pacemaker or another implant, and away from bank cards. Do not put the magnet on the phone, and keep it at least \qty{5}{cm} from the sensor: some phones saturate near \qty{1}{mT}, and a strong field can upset the compass until you calibrate it again.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. We computed them from the field of a dipole, @eq:dvc-dipole with the moment $m = \qty{0.50}{A.m^2}$ along $x$. Then we added the errors of a phone to each reading: a noise of \qty{0.3}{\mu T} in each component, an error of \qty{0.1}{cm} in the place of the phone and a turn of the phone by $0.5^\circ$. The results are rounded to \qty{0.1}{\mu T}. Make your own run and use your own numbers.

Without the magnet, the mean of the four readings is $(18.4, -6.1, -43.7)$ in \unit{\mu T}. This is the field of the Earth in the axes of the phone. With it taken away, the readings at the five points of the stencil round $(12, 0)$ are these, in \unit{\mu T}:

| Point (cm) | $B_x$ table | $B_y$ table | $B_z$ table | $B_x$ block | $B_y$ block | $B_z$ block |
| --- | --- | --- | --- | --- | --- | --- |
| $(10, 0)$ | 105.7 | 0.1 | 0.0 | 89.3 | -3.4 | -27.2 |
| $(14, 0)$ | 36.7 | 1.5 | -0.2 | 33.5 | -0.3 | -7.3 |
| $(12, 2)$ | 52.1 | 15.8 | -0.4 | 48.5 | 11.8 | -12.3 |
| $(12, -2)$ | 54.2 | -14.1 | 0.2 | 48.0 | -11.9 | -12.4 |
| $(12, 0)$ | 58.7 | 0.3 | -0.1 | 53.0 | -1.3 | -13.9 |

@fig:dvc-lab-field shows all 50 readings. In the table layer the sensor is level with the magnet, and $B_z$ is near zero. In the block layer the magnet is above the sensor, and its field has a downward component.

::: figure fig:dvc-lab-field {fig=f3-06-lab-field width=1}
The simulated readings of @lab:dvc-magnet-map with the field of the Earth taken away, as arrows of $(B_x, B_y)$ at \qty{1}{cm} for \qty{50}{\mu T}; the arrows nearest the magnet are cut at \qty{1.8}{cm}. (a) The table layer. (b) The block layer, with an open circle at each point whose area grows with $-B_z$.
:::

*The divergence at $(12, 0)$.* The estimates lie at the mid height between the two layers, \qty{1.0}{cm} below the centre of the magnet. Each term along the grid is the mean of the two layers, with $2h = \qty{4.0}{cm}$:
$$ \frac{\partial B_x}{\partial x} \approx \frac12\left(\frac{36.7 - 105.7}{4.0} + \frac{33.5 - 89.3}{4.0}\right)\unit{\mu T/cm} = \frac{-17.25 - 13.95}{2}\,\unit{\mu T/cm} = \qty{-15.60}{\mu T/cm} , $$
$$ \frac{\partial B_y}{\partial y} \approx \frac12\left(\frac{15.8 + 14.1}{4.0} + \frac{11.8 + 11.9}{4.0}\right)\unit{\mu T/cm} = \frac{7.475 + 5.925}{2}\,\unit{\mu T/cm} = \qty{6.70}{\mu T/cm} . $$
The table layer is \qty{2.0}{cm} above the block layer, seen from the magnet, so
$$ \frac{\partial B_z}{\partial z} \approx \frac{-0.1 + 13.9}{2.0}\,\unit{\mu T/cm} = \qty{6.90}{\mu T/cm} , $$
and the divergence is $-15.60 + 6.70 + 6.90 = \qty{-2.00}{\mu T/cm}$. Along $x$ the field weakens at \qty{15.6}{\mu T/cm}, and the spreading along $y$ and $z$ makes up for almost all of it. The sum is 13 percent of the largest term.

*The curl at $(12, 0)$.* By @eq:dvc-central, the table layer gives $(1.5 - 0.1)/4.0 - (52.1 - 54.2)/4.0 = \qty{0.875}{\mu T/cm}$, and the block layer gives $(-0.3 + 3.4)/4.0 - (48.5 - 48.0)/4.0 = \qty{0.650}{\mu T/cm}$. Their mean is \qty{0.76}{\mu T/cm}.

*The uncertainty.* One reading near $(12, 0)$ has three errors. The noise is \qty{0.3}{\mu T}. An error of \qty{0.1}{cm} in the place of the phone, along the steepest change of the field, \qty{15.6}{\mu T/cm}, gives \qty{1.56}{\mu T}. A turn of the phone by $0.5^\circ$, which is \qty{0.0087}{rad}, turns the whole horizontal reading with the field of the Earth, here about \qty{77.3}{\mu T}, and changes it by \qty{0.67}{\mu T}. Together, $\sigma = \sqrt{0.3^2 + 1.56^2 + 0.67^2}\ \unit{\mu T} = \qty{1.73}{\mu T}$, if the three are independent. In the divergence, eight readings enter with the factor $1/(4h) = 1/(\qty{8.0}{cm})$ and the two values of $B_z$ with $1/h = 1/(\qty{2.0}{cm})$, so
$$ \sigma_\mathrm{div} = \sigma\sqrt{\frac{8}{16h^2} + \frac{2}{h^2}} = \sqrt{\frac52}\,\frac{\sigma}{h} = \qty{1.36}{\mu T/cm} , $$
and in the curl eight readings enter with $1/(4h)$, so $\sigma_\mathrm{curl} = \sigma/(\sqrt2\,h) = \qty{0.61}{\mu T/cm}$. The divergence at $(12, 0)$ is \qty{-2.0(14)}{\mu T/cm}, and the curl \qty{0.8(6)}{\mu T/cm}.

*The error of the grid.* Exact readings would not give zero either, because the central differences have the error of @sec:dvc-grids, which falls as $h^2$. To find its size, apply the same stencil to the exact field of the dipole. At $(12, 0)$ it gives the three terms $-14.76$, $6.54$ and $6.75$, with the sum \qty{-1.47}{\mu T/cm}. The derivatives themselves, at the mid height, are $-13.97$, $7.11$ and $6.86$, with the sum zero. The graph of each component is curved, and a difference over \qty{4}{cm} misses the curve. So $\partial B_x/\partial x$ comes out too steep by 0.79, $\partial B_y/\partial y$ too small by 0.57 and $\partial B_z/\partial z$ by 0.11. The table gives this error for the nine inner points, computed from the formula with no noise, next to the values from the readings. All are in \unit{\mu T/cm}:

| Point (cm) | $\partial B_x/\partial x$ | $\nabla \cdot \mathbf{B}$ | grid error | $(\nabla \times \mathbf{B})_z$ | grid error |
| --- | --- | --- | --- | --- | --- |
| $(10, -2)$ | -23.9 | $-1.4 \pm 2.1$ | -2.3 | $2.1 \pm 0.9$ | 2.9 |
| $(12, -2)$ | -13.0 | $-1.3 \pm 1.2$ | -1.0 | $1.3 \pm 0.5$ | 0.9 |
| $(14, -2)$ | -6.9 | $-0.1 \pm 0.7$ | -0.4 | $0.4 \pm 0.3$ | 0.3 |
| $(10, 0)$ | -28.9 | $-1.9 \pm 2.4$ | -4.3 | $0.4 \pm 1.1$ | 0.0 |
| $(12, 0)$ | -15.6 | $-2.0 \pm 1.4$ | -1.5 | $0.8 \pm 0.6$ | 0.0 |
| $(14, 0)$ | -7.9 | $-0.5 \pm 0.8$ | -0.6 | $-0.1 \pm 0.3$ | 0.0 |
| $(10, 2)$ | -24.7 | $-2.4 \pm 2.1$ | -2.3 | $-2.2 \pm 0.9$ | -2.9 |
| $(12, 2)$ | -12.2 | $-0.7 \pm 1.1$ | -1.0 | $-0.6 \pm 0.5$ | -0.9 |
| $(14, 2)$ | -6.9 | $-0.4 \pm 0.7$ | -0.4 | $-0.6 \pm 0.3$ | -0.3 |

@fig:dvc-lab-results plots the divergence and the curl against $x$. Compare each one with the error of the grid beside it. Every divergence agrees with it to within 1.0 times its uncertainty, and every curl to within 1.3 times.

::: figure fig:dvc-lab-results {fig=f3-06-lab-results width=1}
The divergence (a) and the curl (b) from the simulated readings of @lab:dvc-magnet-map at the nine inner points, with their uncertainties, against $x$: the middle row $y = 0$ as filled dots, the rows $y = \mp\qty{2}{cm}$ as open dots drawn \qty{0.2}{cm} to the left and to the right. The lines are the same stencil applied to the exact field of the dipole, solid for $y = 0$ and dashed for the other rows.
:::

*What the lab shows.* Near the magnet, the terms of the divergence are as large as \qty{29}{\mu T/cm}, but at no point is their sum more than 13 percent of the largest term. The error of the grid and the errors of the readings explain what is left. No source of $\mathbf{B}$ shows anywhere on the grid, as @eq:dvc-div-b says. The curl agrees. Near the magnet, at $(10, \mp 2)$, the stencil gives a curl of $\pm\qty{2.9}{\mu T/cm}$ for a field that has none, and the readings follow it.

To do better, you could halve the step. That cuts the error of the grid by a factor of four, but it doubles the effect of the errors in the readings, and @exr:dvc-lab-step finds the best step. The sensor itself is not the limit. The limit is the step, and the care with which you place and turn the phone. Chapter 8 uses readings like these for the flow of $\mathbf{B}$ out of a box.
