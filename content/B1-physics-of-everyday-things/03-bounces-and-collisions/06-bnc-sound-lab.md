---
title: "Lab: a squash ball, cold and warm"
---

The lab of this chapter tests the claim of @sec:bnc-where-energy-goes that a squash ball loses less energy when it is warm. A phone listens to the bounces of one ball at three temperatures, and the times between the clicks give $e$, as in the bounce lab of M1 (@lab:bounce-restitution). The new part is the temperature, and a way to find $e$ of the first bounce from the first interval alone.

::: lab lab:bnc-squash-sound (A squash ball, cold and warm, by ear) {kind=home kit=phone}
*Goal.* Measure the coefficient of restitution $e$ of a squash ball at three temperatures, and find how much a warm ball gains.

*Kit.* A phone with the app [phyphox]{.idx} [@staacks2018]. A squash ball; a ball with two yellow dots shows the largest change. A plastic bag that closes, a bowl of warm water and a kitchen thermometer. A fridge. A tape measure and a hard, flat floor of stone, tiles or concrete. A quiet room.

::: safety
Use water from the hot tap, no hotter than $\qty{50}{°C}$, and test it with the thermometer before you put your hand in. Keep the ball in the closed bag, so that it stays dry; a wet ball slides and bounces differently. Clear the floor around the drop point.
:::

*Method.* @fig:bnc-lab-setup shows the set-up, which is the set-up of M1. Put the phone on the floor about $\qty{50}{cm}$ from the drop point, and open the phyphox experiment "Inelastic collision". Mark a height of $h_0 = \qty{1.00}{m}$ on the wall, measured to the bottom of the ball.

1. *Cold.* Leave the ball in the fridge for at least $\qty{30}{min}$, and read the temperature of the fridge with the thermometer.
2. *Room.* Leave the ball in the room for $\qty{30}{min}$ and read the temperature of the air.
3. *Warm.* Put the ball in the bag, and hold the bag under the water of the bowl for $\qty{10}{min}$. Keep the water at about $\qty{45}{°C}$ and read its temperature.

At each temperature take the ball out, start the recording, and drop the ball from the mark within $\qty{10}{s}$, before its surface changes temperature. Stop the recording when the ball lies still, and export the click times. Bring the ball back to the same temperature between drops, and make three drops at each temperature.

::: figure fig:bnc-lab-setup {fig=b1-03-lab-setup width=0.9}
The squash ball lab. The ball rests in the fridge, in the room or in a closed bag in warm water, and is then dropped from $h_0 = \qty{1.00}{m}$ onto a hard floor. A phone on the floor records the click of each bounce. The first interval $\tau_1$ is the flight after the first bounce.
:::

*Analysis.* The first click is the first impact, at the speed $v_0 = \sqrt{2gh_0}$. The ball leaves it at $e_0 v_0$ and flies for $\tau_1 = 2e_0 v_0/g$. So the first interval and the drop height give $e$ of the first bounce:
$$ e_0 = \frac{g\tau_1}{2\sqrt{2gh_0}} = \tau_1\sqrt{\frac{g}{8h_0}} . $$ {#eq:bnc-e-first-interval}
The interval $\tau_1$ is the difference of two click times, each with an error $\sigma$, so its error is $\sqrt2\,\sigma$. The drop height enters as $h_0^{-1/2}$. The two errors are independent, and
<!-- phb:allow U003 sigma_e0 is the uncertainty of the pure number e_0; sigma is a time and sigma_h0 a length, each divided by a quantity of its own kind -->
$$ \frac{\sigma_{e_0}}{e_0} = \sqrt{\left(\frac{\sqrt2\,\sigma}{\tau_1}\right)^2 + \left(\frac{\sigma_{h_0}}{2h_0}\right)^2} . $$
The later bounces give $e_n = \tau_{n+1}/\tau_n$ at the speed $v_n = g\tau_n/2$ by @eq:e-from-intervals, with the uncertainty of @eq:e-uncertainty. A cold squash ball gives only three or four clicks, because each flight is about $e^2 \approx 0.1$ times as high as the one before. Set the threshold of phyphox low enough to catch the quiet last clicks, but above the noise of the room.

*Sample record.* The record below is simulated, not measured. It comes from a model of a ball whose $e$ at the first impact is $0.30$, $0.38$ and $0.54$ at the three temperatures and grows a little at lower speeds, with a random error of $\qty{1}{ms}$ in each click time. Use it to test your analysis before you take your own data. The click times, in seconds after the first click, are:

| Ball | Click times (s) |
| --- | --- |
| cold, $\qty{5}{°C}$ | 0, 0.272, 0.363, 0.392 |
| room, $\qty{22}{°C}$ | 0, 0.344, 0.484, 0.543 |
| warm, $\qty{45}{°C}$ | 0, 0.487, 0.763, 0.918, 1.009, 1.061, 1.090 |

For the cold ball $\tau_1 = \qty{0.272}{s}$, and with $g = \const{g}$ and $h_0 = \qty{1.00}{m}$ @eq:bnc-e-first-interval gives $e_0 = 0.301$. With $\sigma = \qty{1}{ms}$ and $\sigma_{h_0} = \qty{5}{mm}$ the relative error is $\sqrt{0.0052^2 + 0.0025^2} = 0.0058$, so $e_0 = 0.301 \pm 0.002$. In the same way the room ball gives $e_0 = 0.381 \pm 0.002$ and the warm ball $0.539 \pm 0.002$. @fig:bnc-lab-record shows $e_n$ against the speed of impact for the three balls, and $e_0$ against the temperature.

::: figure fig:bnc-lab-record {fig=b1-03-lab-record width=1}
A simulated record of the squash ball lab. (a) The coefficient of restitution $e_n$ against the speed of impact $v_n$ for the cold, room and warm ball, with error bars from @eq:e-uncertainty; the points at $\qty{4.43}{m/s}$ are $e_0$ from @eq:bnc-e-first-interval. (b) $e_0$ against the temperature of the ball. The record comes from a model, not from a measurement.
:::

*Model.* Turn each $e_0$ into the ratio $\gamma/\omega_\mathrm{d} = -2\ln e_0/\pi$ of the spring and damper model (@eq:bnc-damper-e). For the sample record this gives $0.764$ cold, $0.614$ at room temperature and $0.393$ warm: warming the ball from $5$ to $\qty{45}{°C}$ halves the share of the damper. Compare your warm and room values with the rules of @sec:bnc-measuring-e. The rules drop the ball from $\qty{254}{cm}$, so the speed of impact is $\qty{7.06}{m/s}$, not $\qty{4.43}{m/s}$. If your values of $e_n$ grow at lower speeds, the rules test will give a smaller $e$ than your drop from $\qty{1}{m}$; drop the ball from $\qty{2.54}{m}$ from a stair to check. The drag of the air on a squash ball changes $e_0$ by about one percent; find how much with @eq:bnc-fall-drag.

*Questions.* Does $e$ grow steadily with the temperature, or mainly between room temperature and $\qty{45}{°C}$? How fast does a warm ball lose its gain in the air of the room? Drop it again after one, two and five minutes and find out.
:::

The lab shows what a player knows from the court: the warm ball is faster. It also gives a number for the change. In the sample record the energy kept at a bounce, $e_0^2$, grows from $0.09$ for the cold ball to $0.29$ for the warm one, three times as much.
