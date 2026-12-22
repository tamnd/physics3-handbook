---
title: "Lab: Snell's law in a water tank"
---

This lab tests Snell's law with a laser pointer and a box of water. You send the beam into the water at eight angles of incidence and read the angle of refraction on a protractor behind the box. A straight line through the sines gives the index of water, and you compare it with the index from the data set `refractive-index`. Then you send the beam up from inside the water and find the critical angle, and last you trap the beam in a jet. @fig:rfr-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:rfr-lab-setup {fig=e3-02-lab-setup width=1}
(a) The set-up seen from the front. A protractor printed on paper is taped to the back wall of a clear box, with its centre on the water surface. The beam of the pointer comes down through the air at the angle $\theta_1$. It grazes the paper and meets the surface at the centre of the protractor. In the slightly milky water it shows as a red line at the angle $\theta_2$. A matte card catches the beam that the surface reflects. (b) For the critical angle the beam enters through the side wall and goes up to the centre from inside the water. The drawing is not to scale.
:::

## A straight line from Snell's law

For light that goes from air into water, Snell's law reads $\sin\theta_1 = n\sin\theta_2$, where $n$ is the index of water relative to air. So
$$ \sin\theta_2 = \frac{1}{n}\,\sin\theta_1 . $$ {#eq:rfr-lab-line}
A plot of $\sin\theta_2$ against $\sin\theta_1$ is a straight line through the origin with the slope $1/n$. A plot of $\theta_2$ against $\theta_1$ would be a curve, and its shape would be hard to test by eye. The line also tests the law. If the ratio of the sines changed with the angle, the points would not lie on one line through the origin.

::: lab lab:rfr-water-tank (Snell's law in a water tank) {kind=home kit=optics}
*Goal.* Measure the angle of refraction in water at eight angles of incidence from $10^\circ$ to $80^\circ$. Find the index of water from the slope of $\sin\theta_2$ against $\sin\theta_1$. Measure the critical angle from inside the water and compare the two values of the index. Guide the beam along a jet of water.

*Kit.* A red laser pointer of class 2, with a power below 1 mW and a label that says so. A clamp or a stack of books to hold it. A clear plastic box with flat walls, about \qty{20}{cm} long and \qty{15}{cm} high, such as a food box. Water, a few drops of milk, a protractor printed on paper about \qty{15}{cm} across, tape and a matte white card. For the jet, a clear plastic bottle and a nail to make a hole of about \qty{4}{mm} near its bottom.

*Steps.*

1. Tape the protractor to the outside of the back wall of the box. Put its zero line horizontal and its centre at about half the height of the box. Draw the vertical line through the centre on the paper: this is the normal.
2. Fill the box with water exactly up to the zero line of the protractor. Add milk one drop at a time and stir, until the beam shows as a thin red line in the water. Too much milk blurs the line.
3. Put the box on a table below the height of your eyes when you sit. Hold the matte card above the box, on the far side of the normal from the pointer, so that the reflected beam falls on it.
4. Clamp the pointer above the water, close to the back wall. Aim it at the centre of the protractor so that the beam grazes the paper and draws a red line on it. Set the line in the air at $\theta_1 = 10^\circ$ from the normal.
5. Look straight through the front wall, with your eye at the height of the point that you read. Read the angle $\theta_2$ of the line in the water from the normal, to $0.5^\circ$. A photograph taken straight on, with the phone below the height of your eyes, helps.
6. Do the same at $\theta_1 = 20^\circ$, 30, 40, 50, 60, 70 and $80^\circ$.
7. For the critical angle, move the pointer to the side of the box. Aim it up through the side wall at the centre of the surface (@fig:rfr-lab-setup b). Catch the beam that leaves the water on the card at every step. Tilt the pointer slowly, so that the beam in the water meets the surface at larger angles from the normal. The beam that leaves bends down towards the surface and fades. At one angle it runs along the surface and goes out, and the beam reflected into the water becomes bright. Read this angle $\theta_\mathrm{c}$ in the water on the protractor.
8. For the jet, make the hole in the bottle, cover it with a finger and fill the bottle with water and a drop of milk. Stand the bottle at the edge of a sink and make the room dark. Aim the pointer through the bottle from the far side, horizontally at the hole. Nobody may stand in front of the hole. Take the finger away. Watch the light follow the jet down to the sink.

::: safety
Use only a red pointer of class 2 with a power below 1 mW and a label that says so. Never use a green, blue or "high power" pointer. Never look into the beam. Never look at a reflection of it from the water surface, the walls of the box, the bottle or a glass. The surface of the water reflects a part of the beam upward. So keep the matte card over the box, and keep your head out of the plane of the beam. Read the angles from in front, through the wall, never from above the water. Never point the beam at a person, an animal, a vehicle, an aircraft or the sky. Point it only at the card, a matte wall or the sink, and keep it below the height of your eyes. Switch it off whenever you move it. In a dark room, clear the floor first and keep a lamp at hand. Wipe up spilt water at once, and keep the water away from sockets and from the laptop.
:::
:::

## The analysis

*Simulated readings.* The readings in the tables of this section are simulated readings, not a measurement. They were computed from Snell's law with $n = 1.3313$, with a random error of $0.3^\circ$ in each angle of refraction, and rounded to $0.5^\circ$. Make your own runs and use your own numbers.

The table gives the angles of refraction at the eight angles of incidence, their sines, and the ratio $\sin\theta_1/\sin\theta_2$ for each row.

| $\theta_1$ (°) | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\theta_2$ (°) | 7.5 | 15.0 | 22.0 | 29.0 | 35.0 | 40.5 | 44.5 | 48.0 |
| $\sin\theta_1$ | 0.1736 | 0.3420 | 0.5000 | 0.6428 | 0.7660 | 0.8660 | 0.9397 | 0.9848 |
| $\sin\theta_2$ | 0.1305 | 0.2588 | 0.3746 | 0.4848 | 0.5736 | 0.6494 | 0.7009 | 0.7431 |
| ratio | 1.330 | 1.321 | 1.335 | 1.326 | 1.336 | 1.333 | 1.341 | 1.325 |

The ratios scatter between 1.321 and 1.341. The rows at small angles give the least precise ratio. At $\theta_1 = 10^\circ$, an error of $0.5^\circ$ in $\theta_2$ changes the ratio by about 0.08, and at $80^\circ$ only by 0.010. So the plain mean of the ratios is not the best value. The straight line through the origin weights the rows in a better way. Its slope is the sum of $\sin\theta_1\sin\theta_2$ over the rows, divided by the sum of $\sin^2\theta_1$. For these readings the slope is $0.7506$, with a standard error of $0.0013$ from the scatter of the points about the line. So
$$ n = \frac{1}{0.7506} = 1.3323 \pm 0.0023 . $$
@fig:rfr-lab-record shows the points and the line.

::: figure fig:rfr-lab-record {fig=e3-02-lab-record width=1}
Simulated readings of the lab, not a measurement. (a) $\sin\theta_2$ against $\sin\theta_1$ for the eight angles, with the straight line through the origin that fits best. Its slope is $1/n$. (b) The residuals, the distance of each point from the line, against $\sin\theta_1$. They scatter about zero, with no trend.
:::

A red pointer has a wavelength of about \qty{650}{nm}. At this wavelength and \qty{20}{°C}, the data set `refractive-index` gives the index of water as 1.3317 relative to vacuum, or 1.3313 relative to air. The fitted value agrees with it to within half its standard error. The residuals in @fig:rfr-lab-record show no curve, so Snell's law holds from $10^\circ$ to $80^\circ$ within the errors of the reading.

The critical angle gives a second value. A reading of $\theta_\mathrm{c} = 48.5^\circ$ with an error of $0.5^\circ$ gives, by @eq:rfr-critical, $n = 1/\sin 48.5^\circ = 1.335$, with an error of 0.010. It agrees with the fit, but it is four times less precise. The slope predicts $\theta_\mathrm{c} = \arcsin 0.7506 = 48.6^\circ$.

## The uncertainty

The fit gives $n$ to 0.2 percent, but three systematic errors can be larger. First, the centre of the protractor may not lie on the surface. Then the beam meets the surface away from the centre, and both angles are read from the wrong point. A shift of \qty{1}{mm} at a radius of \qty{7}{cm} moves a reading by up to $0.8^\circ$. Check that the beam in the air and in the water both pass through the centre. Second, the front wall refracts the light on its way to your eye. Seen at a slant, the line in the water seems moved, as the straw of @fig:rfr-straw. Read straight on. Last, the water wets the walls of the box and curves up at them. So the surface near the paper is not quite level. Read the zero line in the middle of the box, away from the wall.

The temperature does not matter at this precision. The index of water falls by about $1 \times 10^{-4}$ for each degree [@daimon2007]. So tap water at \qty{15}{°C} differs from water at \qty{20}{°C} only in the fourth decimal place.

::: check chk:rfr-tank-lab
1. Why does the lab plot $\sin\theta_2$ against $\sin\theta_1$, and not $\theta_2$ against $\theta_1$?
2. Why does the row at $\theta_1 = 10^\circ$ give the least precise value of $n$?
3. Use the fitted index to predict $\theta_2$ at $\theta_1 = 45^\circ$.
:::
