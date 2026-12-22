---
title: "Lab: the size of the Sun with a pinhole"
---

The Sun is $10^{9}$ m across, on the rung of the ladder of lengths between the Earth and the orbit of the Earth. This lab finds that rung with a pin, a piece of foil and a ruler. A small hole makes an image of the Sun on a card. The image is a few millimetres across, and its size gives the angle of the Sun in the sky. With the distance to the Sun, the angle gives the diameter.

## The similar triangles

A ray from the top edge of the Sun goes through the pinhole and lands at the bottom of the image. A ray from the bottom edge lands at the top (@fig:oom-lab-setup). The two rays cross at the pinhole, so they make two similar triangles. One has the diameter $D$ of the Sun as its base and the distance $r$ to the Sun as its height. The other has the diameter $d$ of the image as its base and the distance $L$ from the pinhole to the card as its height. So
$$ \frac{d}{L} = \frac{D}{r} = \theta , $$ {#eq:oom-pinhole}
where $\theta$ is the angle of the Sun in radians. The rule needs a small angle and a hole much smaller than the image.

::: figure fig:oom-lab-setup {fig=f1-02-lab-setup width=1 interactive=oom-pinhole}
The kit of @lab:oom-pinhole-sun. (a) A pinhole in foil over a hole in a card. Rays from the two edges of the Sun cross at the pinhole and make the image of diameter $d$ on a second card at the distance $L$. The two shaded triangles are similar; the angles are not to scale. (b) The observer stands with the back to the Sun and looks only at the image on the card.
:::

::: example ex:oom-sun-diameter (The diameter of the Sun from its image)
An image of the Sun is $d = \qty{9.3}{mm}$ across on a card at $L = \qty{1.00}{m}$ from the pinhole. Find the diameter of the Sun.

*The angle.* By @eq:oom-pinhole, the angle is $\theta = d/L = 0.0093$ rad.

*The diameter.* The distance to the Sun is $r = \const{au}$. So
$$ D = \frac{d}{L} r = \qty{1.39e9}{m} . $$
*Check.* The order of magnitude is $10^{9}$ m. The diameter of the Sun is 109 times that of the Earth [@williams2024sun], and $109 \times 1.276 \times 10^{7}$ m is $1.39 \times 10^{9}$ m.
:::

A real pinhole has a size $p$, so the image of a point is a disc of diameter about $p$. The image of the Sun is then $d = \theta L + p$. One reading at one distance cannot separate $\theta$ from $p$. Readings at several distances can: on a plot of $d$ against $L$, the slope is $\theta$ and the intercept is $p$. That is the plan of the lab.

::: lab lab:oom-pinhole-sun (The size of the Sun with a pinhole) {kind=home kit=kitchen}
*Goal.* Measure the angle of the Sun from its image through a pinhole at four distances, and find the diameter of the Sun. Measure the thickness of a sheet of paper from a stack.

*Kit.* Two sheets of card. A square of aluminium foil of 5 cm. A pin. Tape. A 1 m ruler or a tape measure, and a 30 cm ruler with millimetre marks. 100 sheets of printer paper of one kind.

*Steps.*

1. Cut a square hole of 2 cm in the middle of one card. Tape the foil over the hole, and make one round hole in the foil with the tip of the pin. Keep the hole small, near 1 mm.
2. On a sunny day, stand with your back to the Sun. Hold the card with the foil so that its shadow falls on the second card, on the ground or on a box.
3. Find the bright disc of the image in the shadow. Hold the two cards at $L = 0.50$ m, with the tape measure from the foil to the second card.
4. Mark the two edges of the image with a pencil across its widest part. Measure the distance between the marks with the 30 cm ruler, to 0.5 mm. Do it three times, and take the mean.
5. Do step 4 at $L = 1.00$, 1.50 and 2.00 m. A second person helps at the larger distances.
6. Plot $d$ against $L$, draw the best line, and find its slope $\theta$ and its intercept $p$.
7. Measure the thickness of the stack of 100 sheets with the 30 cm ruler, pressed flat under a book. Divide by 100.

::: safety
Never look at the Sun, not through the pinhole and not through any lens, binoculars or phone camera. Look only at the image on the card, with your back to the Sun. The pin is sharp: push it into the foil on a board, and put it away after use.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. Use your own readings.

| $L$ (m) | $d$ (mm) | $d/L$ (mm/m) |
| --- | --- | --- |
| 0.50 | 5.5 | 11.0 |
| 1.00 | 10.0 | 10.0 |
| 1.50 | 15.0 | 10.0 |
| 2.00 | 19.0 | 9.5 |

The ratio $d/L$ falls as $L$ grows. That is the sign of the size of the pinhole, which adds the same $p$ at each distance. The fit of a line by least squares to the four points (@fig:oom-lab-readings) gives the slope $\theta = 9.10 \pm 0.26$ mm/m and the intercept $p = 1.0 \pm 0.4$ mm. The intercept is the size of a hole made with a pin, as it should be. The uncertainties come from the scatter of the four points about the line.

::: figure fig:oom-lab-readings {fig=f1-02-lab-readings width=0.8}
Simulated readings of @lab:oom-pinhole-sun: the diameter $d$ of the image of the Sun against the distance $L$ from the pinhole to the card. The dots are the four readings, and the line is the fit by least squares, with the slope 9.10 mm/m and the intercept 1.0 mm. The dashed line through zero has the slope of the true angle of the Sun, 9.30 mm/m. The readings are simulated.
:::

The slope is the angle: $\theta = 9.10 \times 10^{-3}$ rad. With $r = 1.496 \times 10^{11}$ m, the diameter of the Sun is
$$ D = \theta r = (1.361 \pm 0.040) \times 10^{9} \ \mathrm{m} . $$
The true diameter is $2 R_\odot = 1.391 \times 10^{9}$ m. The result is 0.978 of it, and the difference is less than one uncertainty. The slope and the intercept of a fit have correlated errors, here with the correlation $-0.91$. The diameter uses the slope only, so it needs no covariance term. A value of $d$ predicted at one distance from both would need it.

The single ratio at 1.00 m, 10.0 mm/m, gives $1.50 \times 10^{9}$ m, 8 % too large. The fit removes the error of the pinhole. That is why the lab uses four distances.

*The sheet.* The stack of 100 sheets was 10.4 mm thick (simulated), so one sheet is 0.104 mm, or $1.04 \times 10^{-4}$ m. A ream of 500 sheets of office paper is near 50 mm, or 0.10 mm a sheet, so the reading agrees. The same trick measures any thin thing that you can stack or count: a coin, a hair wound on a pencil, or a grain of rice in a line.

*What the lab shows.* A pin and a ruler reach the rung of $10^{9}$ m to within 3 %. The method has two parts that recur in this volume. Similar triangles turn a length that you cannot reach into a ratio that you can measure. A fit at several distances separates the quantity that you want from a constant error of the kit.
