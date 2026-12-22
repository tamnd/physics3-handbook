---
title: "Lab: the phone as a vector meter"
---

The accelerometer of a phone gives three numbers, the components of one vector in the axes of the phone (@sec:vec-dot-product). At rest, the vector is the push of the support per unit mass, $-\mathbf{g}$, of length $g$ and pointing up. This lab uses that vector to test two ideas of the chapter. First, the length of a vector does not depend on the axes: in every position of the phone, $\sqrt{a_x^2 + a_y^2 + a_z^2}$ must give the same $g$. Second, the dot product gives the angle between two directions. The angle between two readings must equal the angle through which you tilted the phone, as a protractor measures it (@fig:vec-lab-setup). The lab also tests the phone. A real accelerometer has a small offset and a small error of scale on each axis, and the lengths show them.

::: figure fig:vec-lab-setup {fig=f3-01-lab-setup width=1}
The five positions of the phone, seen from the side. P1: flat, screen up. P2: on its left edge. P3: on its bottom edge, screen to you. P4 and P5: on its bottom edge, leaning back on a book at the angle $\alpha$ from the table, near $30^\circ$ and near $60^\circ$. A protractor measures $\alpha$. The arrow in each drawing is the reading, which always points up.
:::

::: lab lab:vec-phone-vectors (The phone as a vector meter) {kind=home kit=phone}
*Goal.* Read the vector $-\mathbf{g}$ with the accelerometer of a phone in five positions. Check that its length is the same in each position to 1 percent. Check also that the angle between two positions from @eq:vec-angle agrees with a protractor to about $1^\circ$.

*Kit.* A phone with the free app phyphox [@staacks2018]. A protractor. A firm, level table. A thick book and a second book or a box as a stop, to hold the phone at a tilt. A small spirit level helps, but a glass of water serves: its surface is level.

*Steps.*

1. Take the phone out of a thick case, so that it lies flat on its back and stands on its edges. Check with the spirit level, or with phyphox in position P1, that the table is level: $a_x$ and $a_y$ must be below \qty{0.1}{m/s^2}.
2. Open "Acceleration with g" in phyphox. Note the axes: $x$ to the right of the screen, $y$ up the screen, $z$ out of the screen.
3. Put the phone in position P1 (@fig:vec-lab-setup). Start the measurement, keep your hands off the phone and the table, and stop after about \qty{10}{s}. Read the mean of each component. Phyphox shows it in its "Simple" view; or export the data and compute the means.
4. Repeat step 3 in P2 and P3. Hold the phone upright with a book on each side, so that it does not touch your hand.
5. For P4, stand the phone on its bottom edge with its back on the edge of a book, so that the screen faces up at an angle. Measure the angle $\alpha$ between the back of the phone and the table with the protractor, to the nearest half degree. Aim for about $30^\circ$. Then take the reading as in step 3.
6. For P5, move the book so that $\alpha$ is near $60^\circ$, measure $\alpha$, and take the reading.
7. For each position, compute the length $\sqrt{a_x^2 + a_y^2 + a_z^2}$. For the pairs P1 and P4, P1 and P5, P3 and P4, P3 and P5, and P4 and P5, compute the angle between the readings with @eq:vec-angle. Find the angle that the protractor gives for each pair: for example, between P1 and P4 it is $\alpha_4$, and between P3 and P4 it is $90^\circ - \alpha_4$.

::: safety
Work on a table with a soft cloth near the edge, so that the phone does not fall to the floor when it slips from a tilt. Do not stand the phone on its edge on a high shelf.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for $g = \const{g}$ and for a phone with small errors, as real phones have. Each axis has an offset of a few hundredths of $\mathrm{m/s^2}$ and an error of scale of a few tenths of a percent. Make your own runs and use your own numbers.

The five simulated readings, each the mean of \qty{10}{s} of data, are these:

| Position | $\alpha$ (protractor) | $a_x$ (m/s²) | $a_y$ (m/s²) | $a_z$ (m/s²) | length (m/s²) |
| --- | --- | --- | --- | --- | --- |
| P1 | flat | 0.03 | -0.05 | 9.93 | 9.93 |
| P2 | on the left edge | 9.86 | -0.05 | 0.08 | 9.86 |
| P3 | on the bottom edge | 0.03 | 9.74 | 0.08 | 9.74 |
| P4 | $30.5^\circ$ | 0.03 | 4.92 | 8.57 | 9.88 |
| P5 | $59.5^\circ$ | 0.02 | 8.38 | 5.10 | 9.81 |

*The lengths.* The five lengths lie between 9.74 and \qty{9.93}{m/s^2}, with the mean \qty{9.84}{m/s^2} (@fig:vec-lab-results a). Each is within 1.1 percent of the mean, and the mean is within 0.4 percent of the $g$ of the simulation. The spread is not noise: the noise of a mean over \qty{10}{s} is less than \qty{0.01}{m/s^2}. It comes from the axes. The reading along $z$ (P1) is 1.2 percent above $g$, and the reading along $y$ (P3) is 0.7 percent below it. A vector meter with an error of scale that differs from axis to axis gives different lengths for the same vector in different directions. @exr:vec-lab-calibrate shows how to find the offset and the scale of one axis from two readings, with the phone the right way up and upside down.

*The angles.* By @eq:vec-angle, the readings of P1 and P4 give
$$ \cos\theta = \frac{(0.03)(0.03) + (-0.05)(4.92) + (9.93)(8.57)}{(9.93)(9.88)} = 0.8649 , \qquad \theta = 30.1^\circ . $$
The protractor gave $30.5^\circ$. The table below gives the five pairs. The angles from the dot product agree with the protractor to about $0.5^\circ$, inside the uncertainty of about $1^\circ$ of a protractor held against a phone (@fig:vec-lab-results b).

| Pair | Protractor | Dot product |
| --- | --- | --- |
| P1, P4 | $30.5^\circ$ | $30.1^\circ$ |
| P1, P5 | $59.5^\circ$ | $59.0^\circ$ |
| P3, P4 | $59.5^\circ$ | $59.7^\circ$ |
| P3, P5 | $30.5^\circ$ | $30.9^\circ$ |
| P4, P5 | $29.0^\circ$ | $28.8^\circ$ |

::: figure fig:vec-lab-results {fig=f3-01-lab-results width=1}
Simulated readings of @lab:vec-phone-vectors. (a) The length of the reading in the five positions, with the band of $\pm 1$ percent about the mean. The bars of the noise are smaller than the dots. (b) The angle between two readings from the dot product against the angle from the protractor, for five pairs, with the line of equal angles. The horizontal bars are $\pm 1^\circ$.
:::

*What the lab shows.* The length of a vector is a property of the arrow, not of the axes: to the accuracy of the phone, the five lengths agree. The dot product turns six components into an angle that a protractor confirms. And the method finds the limit of the instrument: an error of scale of about 1 percent, which is enough for this lab but not for a measurement of $g$ to better than 1 percent. A measurement of $g$ to 0.1 percent needs a pendulum and a clock, as in M1, Chapter 11, or a calibration of each axis.
