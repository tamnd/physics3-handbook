---
title: "Lab: a bicycle on its own"
---

Does your own bicycle ride on its own, and at which speeds? @sec:bik-self-stability found the range for the benchmark bicycle from its equations. In this lab you push a bicycle with no rider at five speeds and let go. A phone on the frame records how the lean swings. From the record you find whether the weave grows or dies out at each speed.

::: lab lab:bik-riderless (A bicycle with no rider) {kind=home kit=phone}
*Goal.* Find the distance that a bicycle with no rider rolls before it falls, at five speeds. From the roll rate, find the period of the weave and the rate at which it grows or dies out. Then find the speed at which it changes from one to the other.

*Kit.* An old bicycle with a kickstand that folds up, and its tyres pumped hard. A phone with an app such as phyphox that records the gyroscope, in a firm clamp on the frame. A second phone on a tripod to film from behind. Chalk, a tape measure of at least $\qty{10}{m}$, and a friend.

::: safety
Work in an empty car park or a closed yard with no traffic, on a flat and smooth surface. Mark a run of $\qty{30}{m}$ that ends on grass, or put a mat or a cushion at its end. Wear a helmet and shoes with a firm sole. Do not run faster than you can stop safely, and do not chase the bicycle after you let go. Your friend stands well to the side of the run, and stops the bicycle only when it is slow or has fallen. Use a bicycle that you do not mind scratching, and check the brakes and the handlebars after each fall.
:::

*Method.* @fig:bik-lab-setup shows the set-up. Mark a release line with chalk, a line $\qty{2}{m}$ after it, and then a line every $\qty{5}{m}$ to the end of the run. Clamp the phone on the frame with one axis of the gyroscope along the bicycle. Turn on the recording, and start the film.

1. Hold the bicycle by the saddle only, and push it straight along the run.
2. Let go at the release line. Do not push it to the side.
3. Read from the film the time between the release line and the line $\qty{2}{m}$ after it, and find the speed at the release.
4. Note where the bicycle falls, or whether it reaches the end of the run.
5. Push five times, from a fast walk to a run, about 2 to $\qty{6}{m/s}$.

::: figure fig:bik-lab-setup {fig=b1-05-lab-setup width=0.9}
The riderless lab from above, not to scale. The bicycle is pushed from the left and let go at the release line; a second line $\qty{2}{m}$ after it gives the speed. Chalk lines every $\qty{5}{m}$ give the distance before the fall, and the run of $\qty{30}{m}$ ends on grass. A phone in a clamp on the frame records the roll rate, and a phone on a tripod behind the release line films the run. The friend stands to the side at the end.
:::

*Analysis.* The gyroscope axis along the bicycle gives the roll rate $\dot\phi$, the rate of change of the lean. In a weave $\dot\phi$ swings from side to side with the period $T_\mathrm{w}$. Take two peaks of the same sign, at the times $t_1$ and $t_2$, of the sizes $A_1$ and $A_2$. Then $T_\mathrm{w} = t_2 - t_1$. The size changes as $e^{\sigma t}$, so
$$ \sigma = \frac{\ln(A_2/A_1)}{T_\mathrm{w}} , \qquad \omega = \frac{2\pi}{T_\mathrm{w}} . $$ {#eq:bik-weave-rate}
A positive $\sigma$ means that the weave grows, and a negative $\sigma$ that it dies out. Compare $\sigma \pm i\omega$ with the weave in @fig:bik-eigenvalues. The bicycle slows as it rolls, so take for each push the speed at the middle of the two peaks.

*Sample record.* The record below is simulated, not measured. It comes from the linear model of the benchmark bicycle, @eq:bik-benchmark, with a sideways nudge at the release of $\qty{0.10}{rad/s}$ in the roll rate. The bicycle slows at $\qty{0.10}{m/s^2}$. Both are model values. The benchmark bicycle carries a rigid rider, so a bicycle with no rider has other speeds, but the method is the same. A fall is a lean of $30°$.

| Speed at release (m/s) | Distance before the fall (m) | First peak: $t_1$ (s), $A_1$ (°/s) | Next peak of that sign: $t_2$ (s), $A_2$ (°/s) |
| --- | --- | --- | --- |
| 2.0 | 2.9 | | |
| 3.0 | 5.4 | | |
| 4.0 | 16.9 | 1.01, 7.64 | 3.24, 34.24 |
| 5.0 | none in $\qty{30}{m}$ | 0.68, 3.51 | 2.16, 1.36 |
| 6.0 | none in $\qty{30}{m}$ | 0.52, 2.53 | 1.62, 0.52 |

At $\qty{2}{m/s}$ and $\qty{3}{m/s}$ the bicycle falls within a few metres, before one swing is over. At $\qty{4}{m/s}$ it swings a few times, more each time, and falls after $\qty{16.9}{m}$. At 5 and $\qty{6}{m/s}$ the swings die out, and the bicycle rolls to the end of the run (@fig:bik-lab-roll).

::: figure fig:bik-lab-roll {fig=b1-05-lab-roll width=0.9}
A simulated record of the roll rate $\dot\phi$ against the time after the release. It shows the releases at 4, 5 and $\qty{6}{m/s}$ of the sample record. At $\qty{4}{m/s}$ the swing grows; at 5 and $\qty{6}{m/s}$ it dies out, faster at $\qty{6}{m/s}$. The dots mark the peaks of the table. The record is simulated, not measured.
:::

Weave at $\qty{4}{m/s}$. $T_\mathrm{w} = \qty{3.24}{s} - \qty{1.01}{s} = \qty{2.23}{s}$, and $A_2/A_1 = 34.24/7.64 = 4.482$. By @eq:bik-weave-rate,
$$ \sigma = \frac{\ln 4.482}{\qty{2.23}{s}} = \frac{1.500}{\qty{2.23}{s}} = \qty{0.673}{s^{-1}} , \qquad \omega = \frac{2\pi}{\qty{2.23}{s}} = \qty{2.82}{s^{-1}} . $$
The middle of the two peaks is at $\qty{2.13}{s}$, when the speed is $\qty{4.0}{m/s} - \qty{0.10}{m/s^2} \times \qty{2.13}{s} = \qty{3.79}{m/s}$.

Weave at 5 and $\qty{6}{m/s}$. In the same way, $T_\mathrm{w} = \qty{1.48}{s}$ and $A_2/A_1 = 0.3875$ give $\sigma = -0.948/\qty{1.48}{s} = \qty{-0.641}{s^{-1}}$ and $\omega = \qty{4.25}{s^{-1}}$, at $\qty{4.86}{m/s}$. And $T_\mathrm{w} = \qty{1.10}{s}$ and $A_2/A_1 = 0.2055$ give $\sigma = -1.582/\qty{1.10}{s} = \qty{-1.438}{s^{-1}}$ and $\omega = \qty{5.71}{s^{-1}}$, at $\qty{5.89}{m/s}$.

*Model.* @eq:bik-eigen gives the weave of the benchmark bicycle as $0.716 \pm 2.874i$ at $\qty{3.79}{m/s}$, $-0.646 \pm 4.258i$ at $\qty{4.86}{m/s}$ and $-1.453 \pm 5.727i$ at $\qty{5.89}{m/s}$, in $\unit{s^{-1}}$. The record agrees with these within 6 percent. It cannot agree exactly, because the speed changes during a swing, and the first peak still holds a part of the other motions. A real record has noise in the gyroscope and bumps in the ground. It may also show that the real bicycle differs from the model, because its tyres are not thin and its parts are not rigid. The sign of $\sigma$ changes between $\qty{3.79}{m/s}$ and $\qty{4.86}{m/s}$, near the weave speed $v_\mathrm{w} = \qty{4.29}{m/s}$ of @sec:bik-self-stability.

*Questions.* At which of your five speeds does the bicycle reach the end of the run? Between which two speeds does $\sigma$ change sign? Load the frame with a bag of $\qty{10}{kg}$ on the back rack and repeat one push: do the period and $\sigma$ change?
:::

The lab gives the numbers that the exercises use. In the sample record the weave grows with $\sigma = \qty{0.673}{s^{-1}}$ at $\qty{3.79}{m/s}$, and it dies out with $\sigma = \qty{-0.641}{s^{-1}}$ at $\qty{4.86}{m/s}$ and $\qty{-1.438}{s^{-1}}$ at $\qty{5.89}{m/s}$. A bicycle with no rider is self-stable only in a range of speeds. Two peaks of the roll rate are enough to find on which side of the weave speed a push lies.
