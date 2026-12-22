---
title: "Lab: the speed of light from a microwave oven"
---

Take the turntable out of a [microwave oven]{.idx}, and a bar of chocolate melts in spots, with hard chocolate between them. The oven is a metal box filled with a wave of about \qty{12}{cm}. Its walls reflect the wave, and the waves that go back and forth make a [standing wave]{.idx sub="in a microwave oven"}, as in @exr:emw-standing. Where the field is large, food heats fast; where it is small, food stays cold. That is why an oven has a [turntable]{.idx key="microwave oven!turntable of"}: it carries the food through the hot and the cold places. The spots are half a wavelength apart, and the label of the oven gives the frequency. Together they give the speed of light.

## Hot spots half a wavelength apart

By @exr:emw-standing, two equal waves that move in opposite directions add up to $E_x = 2E_0\cos(kz)\cos(\omega t)$. The field swings largest where $|\cos kz| = 1$, at $kz = 0, \pi, 2\pi, \dots$, and the distance between two such places is $\pi/k = \lambda/2$. The heating goes as $E^2$, so the hot spots are half a wavelength apart (@fig:emw-oven-modes a). With the frequency $f$ from the label, $c = f\lambda$ gives
$$ c = 2df , $$ {#eq:emw-oven-c}
where $d$ is the distance between two neighbouring spots.

::: figure fig:emw-oven-modes {fig=e1-13-oven-modes width=1}
(a) A standing wave between two metal walls. The curve is the largest value of $|E|$ at each place; it is zero at the walls and largest halfway between, every half wavelength. (b) The mean of $E^2$ over a period, seen from above, for one pattern that fits in a box $\qty{33.0}{cm}$ by $\qty{32.6}{cm}$ at $\qty{2.45}{GHz}$. Dark is hot. Compare the spacing of the spots in the two directions with $\lambda/2 = \qty{6.1}{cm}$.
:::

An oven is a box, not a pair of walls, and the standing wave has a pattern in all three directions. A wave that bounces between two walls at the angle $\alpha$ to their normal makes spots that are $\lambda/(2\cos\alpha)$ apart along that normal, which is never less than $\lambda/2$. In @fig:emw-oven-modes (b) the spots are \qty{6.6}{cm} apart along one side and \qty{16.3}{cm} along the other. So measure along the line where the spots are closest together. Even there the spacing may be a few percent larger than $\lambda/2$, so @eq:emw-oven-c tends to give a value of $c$ that is a little too large.

::: lab lab:emw-microwave-c (The speed of light from chocolate in a microwave oven) {kind=home kit=kitchen}
*Kit.* A microwave oven with a turntable that you can lift out, and an adult who knows the oven. A flat plate that is safe in the oven, with no metal rim or pattern. Three bars of plain chocolate, flat and at least \qty{20}{cm} long, or slices of cheese laid edge to edge. A cup of water. A ruler in millimetres, a toothpick and a pen.

*Steps.*

1. Find the label of the oven, on the back or inside the door frame. Write down the frequency. Most ovens work at \qty{2450}{MHz}, but use the number on your label.
2. Take out the glass turntable and the ring with wheels under it, so that nothing turns. Turn the plate upside down and put it on the floor of the oven, clear of the drive in the middle. Put the cup of water in a corner. The oven must never run empty: the water takes up the power that the chocolate does not.
3. Lay a bar of chocolate flat on the plate, near the middle, along the width of the oven. Close the door and heat at full power for \qty{15}{s}. Look through the door: if no spot looks soft or shiny, heat for another \qty{5}{s}, but never more than \qty{20}{s} in all.
4. Take out the plate with an oven glove. Find the soft spots with the toothpick, and mark the middle of each spot on the plate or the wrapper. Measure the place of each mark from one end of the bar, to the millimetre.
5. Let the oven stand for a minute. Repeat steps 3 and 4 with a fresh bar in another place along the width, and with a third bar along the depth of the oven, from front to back.
6. Put the turntable back when you finish.

::: safety
Do this lab with an adult. Never run the oven empty, and keep the cup of water in it for every run. Take the turntable out or make sure that it cannot turn, and use short runs of \qty{15}{s} to \qty{20}{s}. Melted chocolate, the plate and the water can be hot: use an oven glove and let them cool before you touch them. Put no metal in the oven: no foil, no spoon, no plate with a metal rim. Never open, take apart or modify the oven, and never try to run it with the door open or to defeat the switch of the door. If you see sparks, smell burning or the oven makes a strange noise, stop it at once and unplug it. Eat the chocolate only after it has cooled.
:::
:::

## Analysis

From the places $x_1, x_2, \dots, x_n$ of the spots in one bar, take $d = (x_n - x_1)/(n - 1)$. The distance from the first to the last spot is read with the same error as one gap, so it gives a smaller error per gap than the gaps one by one. Then @eq:emw-oven-c gives $c$.

*A sample record.* The numbers below come from a simulated run, made with spots \qty{6.2}{cm} apart and random errors of a few millimetres in each place. They are not a measurement. Use your own numbers. @fig:emw-lab-chocolate shows bar 1.

| Bar | Direction | Places of the spots (cm) | $d$ (cm) |
| --- | --- | --- | --- |
| 1 | width | 2.1, 8.4, 14.3, 20.9 | 6.27 |
| 2 | width | 3.2, 9.1, 15.6 | 6.20 |
| 3 | depth | 1.6, 7.6, 13.8 | 6.10 |

::: figure fig:emw-lab-chocolate {fig=e1-13-lab-chocolate width=1}
Bar 1 of the simulated run, to scale, with the ruler under it. The shaded patches are the soft spots, and the ticks mark their middles. Each place is read to about \qty{3}{mm}, because a spot is more than a centimetre wide.
:::

The mean of the three values is $d = \qty{6.19}{cm}$. With the label frequency \qty{2.45}{GHz},
$$ c = 2df = 2 \times \qty{0.0619}{m} \times \qty{2.45e9}{Hz} = \qty{3.03e8}{m/s} . $$

## Uncertainty

Three errors add up. The middle of a soft spot can be found to about \qty{3}{mm}, because a spot is more than a centimetre wide. In bar 1 this gives $\sqrt{2} \times \qty{0.3}{cm}/3 = \qty{0.14}{cm}$ for $d$, and in bars 2 and 3 it gives \qty{0.21}{cm}. The mean of the three has the error $\sqrt{0.14^2 + 0.21^2 + 0.21^2}/3 = \qty{0.11}{cm}$, which is 1.8 percent. The frequency of a [magnetron]{.idx} can differ from the label by about 1 percent, and it shifts as the oven warms and with the food in it. These two add in squares to 2.0 percent, so the simulated run gives
$$ c = (3.03 \pm 0.06) \times 10^{8}\ \mathrm{m/s} . $$
The exact value \const{c} lies inside this range (@fig:emw-lab-result). The third error is the one of the box: as shown above, the spacing can be larger than $\lambda/2$, and this error makes $c$ too large, never too small. If your value is too large by more than the error, look for a direction in which the spots are closer together.

::: figure fig:emw-lab-result {fig=e1-13-lab-result width=0.85}
The speed of light from each bar of the simulated run and from their mean, with the error bars of the reading and the frequency. The vertical line is the exact value $c$.
:::

An oven with a flat floor and no turntable has a turning paddle or antenna under the floor that moves the pattern all the time, and the chocolate melts all over. This lab needs an oven with a turntable.
