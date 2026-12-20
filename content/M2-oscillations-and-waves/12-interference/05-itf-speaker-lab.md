---
title: "Lab: the quiet lines of two speakers"
---

Two speakers play one steady tone, and you walk past them along a straight line. The sound fades and comes back several times. In this lab you mark the quiet places on the line and compare them with the rule of @eq:itf-loud-quiet. Their positions give the wavelength, and the wavelength and the frequency give the speed of sound. The tables and the graphs of this lab show [simulated readings]{.idx}, not a measurement.

::: lab lab:itf-two-speakers (The quiet lines of two speakers) {kind=home kit=phone}
*Goal.* Find the quiet places along a line parallel to two speakers that play the same tone. Compare their positions with @eq:itf-loud-quiet, and find from them the wavelength $\lambda$ and the speed of sound $v$.

*Kit.* Phone A with a [tone generator]{.idx}, for example the free app [phyphox]{.idx}. A pair of small powered speakers on one cable, such as computer speakers with an amplifier of about $\qty{3}{W}$ for each speaker and cones rated for $\qty{3}{W}$ or more. Power them only from a battery, a USB power bank or a plug-in USB adapter of $\qty{5}{V}$. Add an adapter if phone A has no socket for headphones. Phone B with phyphox, to measure the amplitude of the sound. A tape measure of $\qty{5}{m}$ or more, a rope of about $\qty{8}{m}$, six small markers such as clothes pegs, and a table. A thermometer, or the temperature from a weather report. An open, flat space outdoors, at least $\qty{10}{m}$ across and far from walls.

One phone must drive both speakers. Two phones that play the same sound file do not keep a fixed phase, because their clocks differ a little (@exr:itf-phone-clocks), and their pattern moves. One phone and one cable give the two speakers the same signal, so the two sources are coherent (@sec:itf-coherence).

*Set-up.* @fig:itf-lab-setup shows the set-up to scale.

1. Put the table on the grass. Put the two speakers on it side by side, with their fronts in one line and both facing the same way. Move them apart until the centres of the two cones are $d = \qty{0.50}{m}$ apart. Measure $d$ to $\qty{5}{mm}$.
2. Connect the speakers to phone A. Set the tone generator to $f = \qty{2000}{Hz}$, and set the balance of the speakers, if they have one, to the middle. Start with the volume of phone A and of the speakers low, and turn it up slowly. The tone must be clear at $\qty{2}{m}$, but no louder than normal talk. With the [sound level meter]{.idx} of phyphox on phone B, the level at $\qty{1}{m}$ in front of the speakers must stay below 70 dB. A phone gives this level only to a few decibels, so stay well below the limit.
3. Stretch the rope on the ground in front of the table, parallel to the line of the two speakers and $L = \qty{2.00}{m}$ from it. Mark the point $O'$ on the rope straight in front of the middle between the speakers. Lay the tape along the rope with its zero at $O'$. The position on the rope is $y$, positive on the side of speaker $S_1$, as in @eq:itf-hyperbola.
4. Read the temperature $\theta$ of the air. The speed of sound in dry air is $\qty{331}{m/s}$ at $\qty{0}{°C}$ and grows by $\qty{0.60}{m/s}$ for each degree [@cramer1993]. At $\qty{20}{°C}$ this gives $v = \qty{343.0}{m/s}$ and $\lambda = v/f = \qty{0.1715}{m}$.

::: figure fig:itf-lab-setup {fig=m2-12-lab-setup width=1.0}
The set-up from above, to scale. The two speakers $S_1$ and $S_2$ are $d$ apart, and the rope is $L$ in front of them. The dashed curves are the quiet lines of @eq:itf-hyperbola for $\lambda = \qty{0.1715}{m}$. Each one crosses the rope at a quiet place, three on each side of $O'$.
:::

*Method.*

1. On phone B, open the experiment that shows the amplitude of the sound, for example "Audio amplitude" in phyphox. Hold phone B at arm's length, at the height of the speakers, with its microphone toward them. Keep your body behind phone B, because your body also reflects sound.
2. Stand at $O'$. The reading is high, because the two paths are the same length there. Walk slowly along the rope toward the side of $S_1$, and keep phone B above the rope. Where the reading falls to a minimum, move back and forth by a few centimetres, find the lowest reading, and put a marker there. Go on to $y = \qty{3.6}{m}$.
3. Do the same on the other side of $O'$, to $y = \qty{-3.6}{m}$.
4. Measure the position of each marker to $\qty{1}{cm}$. Write down the reading of phone B at each quiet place and at $O'$.

*Analysis.* The rope is the line $x = L$ in the axes of @eq:itf-hyperbola, with $S_1$ at $(0, d/2)$ and $S_2$ at $(0, -d/2)$. A point $y$ on the rope has the path difference
$$ \Delta = \sqrt{L^2 + \left(y + \frac{d}{2}\right)^2} - \sqrt{L^2 + \left(y - \frac{d}{2}\right)^2} . $$ {#eq:itf-lab-delta}
This is exact: it does not need the far-away rule. On the side of $S_1$, the quiet places have $\Delta = (n + \frac{1}{2})\lambda$ by @eq:itf-loud-quiet. The value of $\Delta$ is always less than $d$, so $n + \frac{1}{2} < d/\lambda = 2.92$, and there are three quiet places on each side: $n = 0$, 1 and 2. A graph of $\Delta$ against $n + \frac{1}{2}$ is thus a straight line through the origin, and its slope is $\lambda$.

1. For each $n$, find the mean of the distances $|y|$ of the two quiet places from $O'$. The mean removes a small error in the place of $O'$.
2. Find $\Delta$ for each mean from @eq:itf-lab-delta.
3. Plot $\Delta$ against $n + \frac{1}{2}$. The best straight line through the origin has the slope $\lambda = \sum \Delta_n (n + \frac{1}{2}) / \sum (n + \frac{1}{2})^2$, with the sums over the three values of $n$.
4. Find $v = f\lambda$, and compare it with the speed from the temperature.
5. Find the uncertainty of $\lambda$. The largest part comes from $d$, as the discussion below shows. Repeat steps 2 and 3 with $d$ larger by $\qty{5}{mm}$, and take the change of $\lambda$ as its uncertainty.

*Simulated readings.* The table gives simulated readings, not a measurement. They come from a model with $d = \qty{0.50}{m}$, $L = \qty{2.00}{m}$, $f = \qty{2000}{Hz}$ and $v = \qty{343.0}{m/s}$. The speakers and phone B are $\qty{0.75}{m}$ above the grass. The model adds an echo from the ground, with 0.3 of the amplitude of the direct sound, and a random error of $\qty{2}{cm}$ to each position. The depth is the reading at the quiet place divided by the reading at $O'$. Make your own runs and use your own numbers.

| $n$ | $\lvert y \rvert$ on the side of $S_2$ (m) | $\lvert y \rvert$ on the side of $S_1$ (m) | depth |
| --- | --- | --- | --- |
| 0 | 0.33 | 0.37 | 0.06 |
| 1 | 1.16 | 1.15 | 0.11 |
| 2 | 3.34 | 3.32 | 0.08 |

The analysis gives this table. The last column is the place that @eq:itf-hyperbola predicts for $\lambda = \qty{0.1715}{m}$.

| $n$ | mean $\lvert y \rvert$ (m) | $\Delta$ (m) | $\Delta/(n + \frac{1}{2})$ (m) | predicted $\lvert y \rvert$ (m) |
| --- | --- | --- | --- | --- |
| 0 | 0.350 | 0.0856 | 0.1712 | 0.351 |
| 1 | 1.155 | 0.2490 | 0.1660 | 1.207 |
| 2 | 3.330 | 0.4284 | 0.1714 | 3.340 |

@fig:itf-lab-amplitude shows the amplitude along the rope in the model, and @fig:itf-lab-fit shows the graph of step 3. The sums are $\sum \Delta_n (n + \frac{1}{2}) = \qty{1.4873}{m}$ and $\sum (n + \frac{1}{2})^2 = 8.75$, so

$$ \lambda = \frac{\qty{1.4873}{m}}{8.75} = \qty{0.1700}{m}, \qquad v = f\lambda = (\qty{2000}{Hz})(\qty{0.1700}{m}) = \qty{340}{m/s} . $$

With $d = \qty{0.505}{m}$ the same steps give $\lambda = \qty{0.1717}{m}$, so $d$ gives an uncertainty of $\qty{0.0017}{m}$. The errors of the positions and of $L$ add less than $\qty{0.0006}{m}$. So $\lambda = \qty{0.1700(18)}{m}$ and $v = \qty{340(4)}{m/s}$. The speed from the temperature, $\qty{343.0}{m/s}$, lies inside this range.

::: figure fig:itf-lab-amplitude {fig=m2-12-lab-amplitude width=1.0}
The amplitude along the rope as a fraction of the amplitude at $O'$, in the model of the simulated readings, not a measurement. The solid curve has the echo from the ground, and the dashed curve has none. The dots are the six quiet places of the table. Compare the depths of the minima on the two curves.
:::

::: figure fig:itf-lab-fit {fig=m2-12-lab-fit width=0.6}
The path difference at each quiet place against $n + \frac{1}{2}$, from the simulated readings, not a measurement. The solid line is the best line through the origin, with the slope $\lambda = \qty{0.1700}{m}$. The dashed line has the slope $\qty{0.1715}{m}$ from the temperature.
:::

The three points lie close to one line through the origin, as @eq:itf-loud-quiet predicts. The point for $n = 1$ lies below the line: its quiet place is $\qty{5}{cm}$ nearer $O'$ than the prediction. The echo from the ground causes this. The image of each speaker in the ground is a third and a fourth source, and their waves move the minima by a few centimetres. The far-away rule @eq:itf-far-angles, with $y = L\tan\theta$, gives 0.348, 1.200 and 3.333 m. These differ from the exact places by $\qty{7}{mm}$ or less, so the far-away rule would do here.

The depths tell you about the echoes. With no echo, the model gives depths of 0.02, 0.05 and 0.03. They are not zero, because the two paths to a quiet place have different lengths, so the two waves arrive with slightly different amplitudes (@exr:itf-unequal). The simulated depths are two or three times larger, because the echo fills in the minima. Indoors, the echoes from the walls are much stronger, and the quiet places become shallow and hard to find.

The uncertainty of $d$ matters most for the third quiet place. There $\Delta = \qty{0.428}{m}$ is close to its largest value $d$, so a change of $d$ changes $\Delta$ by nearly the same amount. The position of that place matters little: a change of $\qty{1}{cm}$ in $y$ changes $\Delta$ by only $\qty{0.3}{mm}$. The cone of a small speaker is a few centimetres wide, and its centre is the best guess for the place of the source.

*Your record.* Make the two tables and the graph. If the reading at $O'$ is a minimum and not a maximum, the wires of one speaker are the wrong way round, and the two speakers are in opposite phase (@exr:itf-reversed-bass). @exr:itf-lab-reversed shows how to analyse that case. If the quiet places move while you watch, phone A or the cable is faulty, or the wind is strong. If a quiet place is shallow or there are extra minima, a wall, a car or a fence is near: move further into the open.

::: safety
Keep the level below 70 dB at $\qty{1}{m}$, no louder than normal talk, and stop if your ears ring. Never put your ear near a cone, and never turn the volume to full while anyone is near the speakers. A tone of $\qty{2000}{Hz}$ is tiring to hear, so make the runs short and switch it off between them. Use only a battery, a power bank or a plug-in adapter of $\qty{5}{V}$, and no amplifier that takes power from the mains. Lay the cable so that nobody trips on it. Work away from roads and cars, and keep the speakers and the power out of the rain.
:::
:::
