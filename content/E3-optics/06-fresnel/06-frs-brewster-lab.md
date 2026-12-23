---
title: "Lab: Brewster's angle from a screen"
---

Brewster measured the polarizing angles of many bodies by eye [@brewster1815]. This lab repeats his measurement with a laptop screen, a sheet of glass and a polarizer sheet. The reflection of the white screen in the glass goes dark at one height of your eye, and two lengths then give the index. A second part measures the same index from the light that the sheet passes along its normal. The tables of this section show simulated readings, not a measurement, and @fig:frs-lab-setup shows the set-up.

::: figure fig:frs-lab-setup {fig=e3-06-lab-setup width=1 interactive=frs-brewster}
The set-up seen from the side, not to scale. A sheet of glass lies flat on black cloth. The laptop stands behind it with a white window on its screen. The eye looks at the reflection of the screen through a polarizer sheet with its axis vertical. The ray reflects at the point O, at the angle $\theta_1$ from the normal. The eye is at the height $h$ above the glass and at the distance $x$ from O along the table. In the moving figure, raise and lower the eye and turn the polarizer. The reflected light dies at Brewster's angle when the polarizer passes only p light.
:::

## The model

The surface of the glass is level, so the plane of incidence is vertical. A polarizer with its axis vertical passes only the p part of the reflected light. At Brewster's angle this part is zero, from either face of the sheet (@sec:frs-brewster). So the reflection seen through the polarizer is darkest at $\theta_\mathrm{B}$, whatever the polarization of the screen. Seen from the eye, the point O lies at the angle $\theta_1$ from the vertical, with $\tan\theta_1 = x/h$. At the darkest point, @eq:frs-brewster gives
$$ n = \tan\theta_\mathrm{B} = \frac{x}{h} . $$ {#eq:frs-lab-model}

The dark angle is broad: for glass with $n = 1.52$, $R_\mathrm{p}$ stays below $0.0008$ from $54^\circ$ to $59^\circ$, while $R_\mathrm{s}$ is about 0.15 (@fig:frs-lab-dark). The eye cannot tell such small values apart, so each reading is uncertain by a degree or two. Many readings and their mean shrink this error.

The second part needs no angle, since along the normal a sheet passes $T_\text{sheet} = (1 - R)/(1 + R)$ of the light, by @eq:frs-sheet. Solve for $R$, and then @eq:frs-normal-rt gives the index,
$$ R = \frac{1 - T_\text{sheet}}{1 + T_\text{sheet}} , \qquad n = \frac{1 + \sqrt{R}}{1 - \sqrt{R}} . $$ {#eq:frs-lab-t}

::: lab lab:frs-brewster-screen (Brewster's angle from a laptop screen) {kind=home kit=optics}
*Goal.* Find the height of the eye at which the reflection of a screen in a glass sheet is darkest through a polarizer. Find the index of the glass from @eq:frs-lab-model. Measure the light that the sheet passes along its normal, and find the index again from @eq:frs-lab-t.

*Kit.* A laptop. A sheet of glass from a picture frame, about \qty{15}{cm} by \qty{20}{cm}, with its edges covered by tape. A dark cloth or a sheet of black paper larger than the glass. The polarizer sheet of the kit. A tape measure, a small sticker, and a helper if you can find one. For the second part: a phone with the free app phyphox, which reads the light sensor near the front camera.

*Steps.*

1. Lay the cloth on a table, and the glass flat on the cloth near the edge of the table. Put the sticker at the middle of the glass to mark the point O.
2. Stand the laptop behind the glass, with its screen tilted back a little. Show a white window over the whole screen at full brightness, and switch off the automatic brightness.
3. Close one eye, and hold the polarizer sheet in front of the open eye with one edge vertical. Look at the reflection of the screen in the glass next to the sticker.
4. Turn the sheet about the line of sight until the reflection is darkest, and hold it there. Its axis is now vertical, since $R_\mathrm{p}$ is smaller than $R_\mathrm{s}$ at every angle.
5. Keep the eye at the distance $x = \qty{40}{cm}$ from O along the table. Move the eye slowly up and down, and find the height at which the reflection near the sticker is darkest. Let the helper measure the height $h$ of the eye above the glass.
6. Repeat step 5 eight times, coming from above and from below in turn, and do not look at the earlier readings.
7. Turn the polarizer by $90^\circ$ at the dark height, and compare the brightness of the reflection.
8. For the second part, lay the phone face up on the table under a lamp, and open the *Light* measurement of phyphox. Read the illuminance three times. Hold the glass level \qty{5}{cm} above the sensor, and read it three times again. Do not let your hands shade the sensor.

::: safety
The lab uses no laser and no mains power apart from the charger of the laptop. Glass edges cut: keep the tape on all four edges, and do not press on the sheet. If the sheet breaks, pick up the pieces with a thick cloth, not with bare fingers. Keep liquids away from the laptop.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:frs-lab-readings and of the second part are simulated readings, not a measurement. They come from glass with $n = 1.52$ and a random error of about $1.5^\circ$ in each dark angle, and the heights are rounded to \qty{0.5}{cm}. Make your own runs and use your own numbers.

| Reading | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ (cm) | 26.0 | 29.0 | 28.0 | 26.0 | 24.0 | 26.0 | 29.0 | 26.0 |

: Simulated heights of the eye above the glass at which the reflection was darkest, at the distance $x = \qty{40.0}{cm}$ from O. {#tbl:frs-lab-readings}

The mean height is $\bar h = \qty{26.75}{cm}$, and the readings scatter with the standard deviation \qty{1.75}{cm}. The error of the mean is $1.75/\sqrt{8} = \qty{0.62}{cm}$. @eq:frs-lab-model gives $n = 40.0/26.75 = 1.495$, and $\theta_\mathrm{B} = 56.2^\circ$. The height adds a relative error of $0.62/26.75 = 2.3$ percent to $n$, and the distance, read to \qty{0.5}{cm}, adds 1.3 percent. Together they give $n = 1.50 \pm 0.04$ (@fig:frs-lab-dark).

::: figure fig:frs-lab-dark {fig=e3-06-lab-dark width=1}
The simulated readings of @tbl:frs-lab-readings, not a measurement. (a) $R_\mathrm{p}$ against $\theta_1$ for glass with $n = 1.52$, on a scale that shows the broad dark valley near $56.7^\circ$. (b) The eight dark angles $\arctan(x/h)$, the angle $56.2^\circ$ at the mean height, and the band of the error of the mean.
:::

Window glass has $n \approx 1.52$, so the result agrees within its error. At the dark height, turning the polarizer by $90^\circ$ makes the reflection bright: now it passes the s light, with $R_\mathrm{s} \approx 0.15$ at each face.

In the second part, the simulated phone read \qty{352}{lx}, \qty{354}{lx} and \qty{351}{lx} without the glass, and \qty{324}{lx}, \qty{325}{lx} and \qty{323}{lx} with it. So $T_\text{sheet} = 324.0/352.33 = 0.9196$, and @eq:frs-lab-t gives $R = 0.0419$ and $n = 1.515$. A change of 0.003 in $T_\text{sheet}$, the size of the rounding of the readings, moves $n$ by about 0.013.

*Uncertainty.* The two methods have different weak points. The dark angle is broad, so the eye finds it only to a degree or two, but the absorption of the glass does not matter. The second part is more precise, but it treats all of the lost light as reflected. Window glass with a green edge absorbs a little light. An absorption of 1 percent lowers $T_\text{sheet}$ by 0.009 and raises the index of @eq:frs-lab-t by about 0.04. If the two results disagree by this much, the glass absorbs. The lamp light also reaches the sensor from many directions, not only along the normal.
