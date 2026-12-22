---
title: Lab
---

A salad spinner and a phone are enough to test the acceleration of circular motion. You put the phone in the basket, turn it slowly, and see whether $a = \omega^2 r$ from @der:centripetal-acceleration holds. This is the second lab of the chapter. In the first, @lab:galileo-ramp in @sec:galileo-folio, a marble leaves a table and you test the parabola against Galileo's numbers.

::: lab lab:salad-spinner (A phone in a salad spinner) {kind=home kit=phone}
*Goal.* Measure the acceleration of a phone that turns on a circle, at several rates of turn. Test $a = \omega^2 r$, and find from the data the distance $r$ of the acceleration sensor from the axis.

*Kit.* A salad spinner with a lid and a basket of radius about $\qty{11}{cm}$, turned by a handle, a cord or a pump. A phone in a soft case, with phyphox [@staacks2018] and its experiment "Centripetal acceleration". A small towel or a soft cloth. A ruler. A second phone or a computer on the same wireless network, for the remote access of phyphox.

*Set-up.* @fig:salad-spinner-setup shows the set-up.

1. Put the spinner on a table, on a damp cloth so that it does not slide.
2. Stand the phone upright in the basket, on one long edge, with its back against the wall of the basket.
3. Pack the cloth round the phone so that it cannot slide or tip. The phone must stay at one place in the basket: the method needs a constant radius.
4. With the ruler, measure the distance $r_\text{ruler}$ from the axis of the basket to the middle of the phone. Close the lid.

::: figure fig:salad-spinner-setup {fig=m1-02-salad-spinner-setup width=1}
The set-up, not to scale. (a) From above: the phone stands on its edge against the wall of the basket, packed in with cloth. The sensor (dot) is somewhere inside the phone, at the distance $r$ from the axis. (b) From the side: the lid is closed, and the handle on the lid turns the basket.
:::

*Method.*

1. In phyphox, start the experiment "Centripetal acceleration", and turn on the remote access. Start and stop the record from the second phone, so that you do not open the lid. Start the record while the basket is at rest.
2. Turn the handle slowly until the basket makes about 3 turns per second, no more. Then let go, and let the basket slow down by itself.
3. Stop the record when the basket stops. phyphox gives the size of the acceleration $a$ (without $g$) and the rate of turn $\omega$ of the gyroscope, each one the mean over $\qty{0.5}{s}$.
4. Repeat the run twice more, and compare the three runs.

*Analysis.*

1. Export the data. Take ten points spread over the slowing down, from the fastest rate to about $\qty{6}{rad/s}$.
2. For each point, take as its uncertainty the scatter of $a$ over a few neighbouring points.
3. Plot $a$ against $\omega^2$. By @der:centripetal-acceleration the points lie on a line through the origin, with the slope $r$.
4. Fit a line $a = r\,\omega^2 + c$, weighted by the error bars. Is the intercept $c$ zero within its uncertainty? Compare the slope with $r_\text{ruler}$.

The basket slows down, so the acceleration also has a small part along the motion, $r\,\mathrm{d}\omega/\mathrm{d}t$, by @eq:circular-acceleration. For a basket that takes about $\qty{20}{s}$ to slow from 18 to $\qty{6}{rad/s}$, this part is below $\qty{0.1}{m/s^2}$, smaller than the error bars.

*A sample record.* The table gives ten points of one run-down. The record is not a measurement: it is computed from a model of such a run. In the model the sensor is at $\qty{0.083}{m}$ from the axis, and each value of $a$ has a random error with the uncertainty $\sigma_a$ of the last column. The ruler gives $r_\text{ruler} = \qty{0.078}{m}$ to the middle of the phone.

| $\omega$ (rad/s) | $\omega^2$ (rad²/s²) | $a$ (m/s²) | $\sigma_a$ (m/s²) |
| --- | --- | --- | --- |
| 17.6 | 309.8 | 24.96 | 0.66 |
| 16.1 | 259.2 | 22.84 | 0.58 |
| 14.7 | 216.1 | 17.84 | 0.51 |
| 13.4 | 179.6 | 15.97 | 0.45 |
| 12.2 | 148.8 | 12.21 | 0.40 |
| 11.0 | 121.0 | 10.61 | 0.35 |
| 9.9 | 98.0 | 8.33 | 0.31 |
| 8.8 | 77.4 | 6.29 | 0.28 |
| 7.7 | 59.3 | 4.82 | 0.25 |
| 6.6 | 43.6 | 3.69 | 0.22 |

@fig:spinner-a-vs-omega plots the table. The weighted fit gives the slope $r = \qty{0.0848(16)}{m}$ and the intercept $c = \qty{-0.06(20)}{m/s^2}$, which is zero within its uncertainty. The chi-square is 13.2 for 8 degrees of freedom, so the scatter of the points is about what their error bars say. The points lie on a line through the origin, as $a = \omega^2 r$ predicts. The slope is $\qty{7}{mm}$ more than $r_\text{ruler}$: the sensor is not at the middle of the phone. The fit finds the sensor to about $\qty{2}{mm}$, better than you can find it with a ruler from the outside of the phone. The slope also agrees with the $\qty{0.083}{m}$ of the model, within about one uncertainty.

::: figure fig:spinner-a-vs-omega {fig=m1-02-spinner-a-vs-omega width=1}
(a) The acceleration $a$ of the simulated sample record against $\omega^2$, with error bars of one standard uncertainty, and the weighted fit, of slope $r = \qty{0.0848}{m}$. (b) The residuals about the fit. They scatter about zero, with no curve: $a$ grows as $\omega^2$.
:::

*Your record.* Make the plot for your own runs. Do the three runs give the same slope? If the points bend away from the line at the top, the sensor may have reached the end of its range: some phones cannot measure more than about $\qty{30}{m/s^2}$. Leave out those points. If the points scatter much more than in the sample, the phone may move in the basket: pack it more firmly. @exr:spinner-limit uses your slope.

::: safety
Use a spinner with a lid, and keep the lid closed while the basket turns. Put the phone in a soft case and pack it firmly with cloth. Turn slowly: no more than 3 turns per second, far below the 10 turns per second of @ex:salad-spinner-rim. Keep your fingers out of the basket until it has stopped. If the spinner shakes or the phone moves, stop at once.
:::
:::
