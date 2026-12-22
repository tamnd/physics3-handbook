---
title: "Lab: the field where you are"
---

The model has a number for the field at your own front door, and your phone can test it. Its magnetometer reads the field along the axes of the phone: $x$ to the right of the screen, $y$ up the screen and $z$ out of it. Lay the phone flat with its top to magnetic north, and it reads $H$ along $y$ and $-Z$ along $z$. But the phone also has iron and currents of its own. They add an offset of a few microtesla to each reading, and this offset turns with the phone. That gives us a way to remove it. Turn the phone half round about the vertical, and $H$ changes its sign in the reading while the offset stays. Turn it onto its face, and $Z$ changes its sign in the same way. @fig:crv-lab-setup shows the three positions. At the end you compare the result with the model of @sec:crv-earth-field.

::: figure fig:crv-lab-setup {fig=f3-09-lab-setup width=1}
The three positions of the phone. (a) From above: A lies face up with its top to magnetic north, B face up with its top to the south. (b) From the side: the field $\mathbf{B}$ with its parts $H$ and $Z$ and the inclination $I$, and the phone face up (A) and face down with its top to the north (C), with its $z$ axis.
:::

::: lab lab:crv-field-here (The field where you are) {kind=home kit=phone}
*Goal.* Measure the horizontal part $H$, the down part $Z$ and the inclination $I$ of the magnetic field at two spots \qty{2}{m} apart, each with its uncertainty. Compare them with the World Magnetic Model at your place and date.

*Kit.* A phone with a magnetometer and the free app phyphox [@staacks2018], or another app that shows the three components of the field. A chair or a box of wood or plastic with a flat top, a book to level the phone on, masking tape, and a pen. The latitude and longitude of your place, from a map.

*Steps.*

1. Compute $X$, $Y$ and $Z$ of the model at your place and date from the coefficients of `wmm2025`. The function `geodetic` in the program `fetch.py` of the data set does it, or use your own program of @exr:crv-dip-go. Write down $H$, $Z$ and $I$.
2. Calibrate the compass: open "Magnetometer" in phyphox and move the phone through a figure eight in the air several times, turning it over as you go.
3. Go outdoors, well away from cars, and keep at least \qty{1}{m} from steel, the rebar in a floor of concrete, loudspeakers and laptops. Put the chair there, and level the phone on the book, with a bubble level app or a marble that must not roll.
4. Find magnetic north: with the phone face up, turn it about the vertical until $B_y$ is largest and $B_x$ is near zero. Stick two strips of tape along its left and right edges, so that you can put it back in the same place.
5. Position A: face up, top to the north, between the strips. Record the means of $B_x$, $B_y$ and $B_z$ over \qty{5}{s}.
6. Position B: face up, turned half a turn, top to the south. Record the means.
7. Position C: turn the phone over onto its face about its long axis, so that its top still points north. Record the means.
8. Lift the phone and do A, B and C again, three times in all.
9. Move the chair \qty{2}{m} and do steps 3 to 8 again.

::: safety
Choose a spot away from traffic: a car park or a roadside is a bad place for the reading and for you. Do not leave the phone on the ground where people walk or cycle. On a hot day keep the phone out of the sun between readings, since a hot phone shuts itself down.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed from the model at Hanoi at the start of 2027, with $H = \qty{38.79}{\mu T}$, $Z = \qty{24.17}{\mu T}$ and $I = 31.93^\circ$ (@ex:crv-field-hanoi). The field of nearby iron was added, \qty{0.9}{\mu T} to $H$ and \qty{-1.1}{\mu T} to $Z$ at spot 1, and \qty{0.1}{\mu T} and \qty{-0.1}{\mu T} at spot 2. Each reading has an offset of the phone of $(2.1, -3.7, 4.4)$ in \unit{\mu T}, a turn of the phone about the vertical with a spread of $4^\circ$, a tilt with a spread of $1^\circ$, and a noise of \qty{0.1}{\mu T}. Then it is rounded to \qty{0.1}{\mu T}. Do the lab yourself and use your own numbers.

Each position gives the mean of its three readings, with the standard error of the mean, in \unit{\mu T}:

| Spot | $B_y$ in A | $B_y$ in B | $B_z$ in A | $B_z$ in C |
| --- | --- | --- | --- | --- |
| 1 | $35.73 \pm 0.09$ | $-43.20 \pm 0.36$ | $-19.03 \pm 0.13$ | $27.37 \pm 0.34$ |
| 2 | $34.97 \pm 0.35$ | $-42.60 \pm 0.31$ | $-19.63 \pm 0.38$ | $28.70 \pm 0.35$ |

*The parts.* In A the phone reads $H + o_y$ along $y$ and in B it reads $-H + o_y$, with the same offset $o_y$. So $H = (B_{y,\mathrm{A}} - B_{y,\mathrm{B}})/2$ and $o_y = (B_{y,\mathrm{A}} + B_{y,\mathrm{B}})/2$, and in the same way $Z = (B_{z,\mathrm{C}} - B_{z,\mathrm{A}})/2$. At spot 1, $H = (35.733 + 43.200)/2 = \qty{39.47}{\mu T}$ and $Z = (27.367 + 19.033)/2 = \qty{23.20}{\mu T}$, with the offsets $o_y = \qty{-3.73}{\mu T}$ and $o_z = \qty{4.17}{\mu T}$. Spot 2 gives the offsets \qty{-3.82}{\mu T} and \qty{4.53}{\mu T}. The two spots agree within the errors of the readings, as they should: the offset belongs to the phone, not to the place.

*The errors.* The two means in each part are independent. So the error of $H$ is half the root of the sum of their squared errors, $\sqrt{0.088^2 + 0.361^2}/2 = \qty{0.19}{\mu T}$, and $Z$ goes the same way. The error of $I = \arctan(Z/H)$ follows from its partial derivatives, $\sigma_I = \sqrt{H^2\sigma_Z^2 + Z^2\sigma_H^2}/(H^2 + Z^2)$ in radians, which is $0.0040$ or $0.23^\circ$ at spot 1.

| | $H$ (\unit{\mu T}) | $Z$ (\unit{\mu T}) | $I$ |
| --- | --- | --- | --- |
| spot 1 | $39.47 \pm 0.19$ | $23.20 \pm 0.18$ | $30.45^\circ \pm 0.23^\circ$ |
| spot 2 | $38.78 \pm 0.23$ | $24.17 \pm 0.26$ | $31.93^\circ \pm 0.32^\circ$ |
| model | $38.79$ | $24.17$ | $31.93^\circ$ |

::: figure fig:crv-lab-results {fig=f3-09-lab-results width=0.8}
The down part $Z$ against the horizontal part $H$ from the simulated readings of @lab:crv-field-here, with their errors. Spot 2 is the filled dot and spot 1 the open one. The cross is the World Magnetic Model at Hanoi at the start of 2027, and the dashed line is its inclination, $31.93^\circ$.
:::

*What the lab shows.* Spot 2 agrees with the model within its errors in all three numbers. Spot 1 does not: $H$ is \qty{0.68}{\mu T} high, 3.6 times its error, $Z$ is \qty{0.97}{\mu T} low, 5.4 times its error, and $I$ is $1.48^\circ$ low (@fig:crv-lab-results). Turning the phone removes its own offset, but not a field that is fixed to the place. So something at spot 1 has a field of its own, about \qty{1.2}{\mu T}: here it is nearby iron. The rocks of the crust cannot explain it. They change the field by up to a few hundred nanotesla, which the model leaves out [@chulliat2025]. But two spots \qty{2}{m} apart see the same crust. That is the reason for step 9: when two spots disagree, at least one has iron near it.

The errors come mostly from the tilt of the phone. A tilt of $1^\circ$ moves \qty{0.42}{\mu T} of $Z$ into $B_y$. A turn of $4^\circ$ about the vertical changes $B_y$ by only $H(1 - \cos 4^\circ) = \qty{0.09}{\mu T}$. The reason is that you turn the phone to the largest $B_y$, and near a maximum a small turn changes little. So take most care with the level.
