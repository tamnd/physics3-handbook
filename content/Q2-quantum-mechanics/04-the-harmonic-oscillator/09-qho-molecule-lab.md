---
title: "Lab: the spring of a molecule"
---

Two labs belong to this chapter. In the first one you take the levels of carbon monoxide and find its spring, its anharmonicity and the band of a heavier molecule. You need paper and a ruler, or a spreadsheet. In the second one you build the molecule from two bottles of water, and test the reduced mass with your own hands.

::: lab lab:qho-molecule (The spring of carbon monoxide) {kind=data data=nist-co-levels}
*Goal.* Find $\hbar\omega$ and $\chi$ of carbon monoxide from its lowest levels. Then predict the band of $\mathrm{^{13}CO}$ and the depth of the well.

*Where the numbers come from.* Hot carbon monoxide glows in the infrared, because its molecules step down the ladder. A spectrometer measures the wave numbers of hundreds of lines. They are fitted with a formula for the levels that has six constants. The constants are in the tables of Huber and Herzberg [@huber1979], and the NIST Chemistry WebBook gives them for free. @tbl:qho-levels holds the levels that follow from them. They are counted from the lowest level, not from the bottom of the well, because light shows only differences.

| $n$ | $E_n - E_0$ ($\unit{cm^{-1}}$) | $n$ | $E_n - E_0$ ($\unit{cm^{-1}}$) |
| --- | --- | --- | --- |
| 0 | 0.0 | 6 | 12463.8 |
| 1 | 2143.3 | 7 | 14449.2 |
| 2 | 4260.1 | 8 | 16408.5 |
| 3 | 6350.4 | 9 | 18341.9 |
| 4 | 8414.5 | 10 | 20249.4 |
| 5 | 10452.2 | | |

: The lowest levels of the swing of $\mathrm{^{12}C^{16}O}$ as wave numbers. {#tbl:qho-levels}

*Steps of the work.*

1. Subtract each level from the next one. You get ten steps, from $n = 0$ to $n = 9$.
2. Plot each step against $n + 1$. Let the vertical axis run from 1900 to $\qty{2200}{cm^{-1}}$, or you will not see much. Leave room for $n + 1 = 0$ on the left.
3. Lay a ruler through the ten points and draw the best straight line. In a spreadsheet, fit it.
4. Read the value of the line at $n + 1 = 0$. By @eq:qho-shrink this is $\hbar\omega$ as a wave number. There is no step at this place. It is the step that the molecule would have if it stayed at the bottom of its well.
5. Find the slope of the line. By @eq:qho-shrink it is $-2\chi\,\hbar\omega$. Compute $\chi$.
6. Compute $D$ from @eq:qho-depth. A wave number of $\qty{8065.5}{cm^{-1}}$ is $\qty{1}{eV}$.
7. Predict the first step of $\mathrm{^{13}CO}$ as in @ex:qho-isotope, with your own numbers.
8. For each point note the difference between the step and your line. Plot these ten small numbers against $n + 1$ as well.
:::

## What you should see

The points lie on a line that falls by $\qty{26.2}{cm^{-1}}$ from one to the next, @fig:qho-lab-steps. If the molecule were a perfect spring, the line would be level.

::: figure fig:qho-lab-steps {fig=q2-04-lab-steps width=1}
(a) The ten steps of carbon monoxide and the best straight line. The circle at $n + 1 = 0$ is $\hbar\omega$. (b) What is left of the steps when the line is taken away. The scale is 100 times finer.
:::

A fit through all ten points gives $\hbar\omega = \qty{2169.1}{cm^{-1}}$ and the slope $\qty{-26.20}{cm^{-1}}$. So $\chi = 0.00604$. The tables have 2169.81 and 0.00612. The frequency agrees to 3 parts in 10 000, and $\chi$ to 1.4 %. With a ruler you should come within $\qty{3}{cm^{-1}}$ and 3 %.

The depth is $D = 2169.1/(4 \times 0.00604) = \qty{8.98e4}{cm^{-1}} = \qty{11.1}{eV}$, and the measured one is $\qty{11.2}{eV}$. Be a little careful with this success. You have looked at 10 rungs and followed the line to rung 82. That it still points so well at the end is partly luck.

For $\mathrm{^{13}CO}$ your numbers give $2169.05 \times 0.97771 - 26.20 \times 0.95591 = \qty{2095.7}{cm^{-1}}$. The measured step is $\qty{2096.07}{cm^{-1}}$.

*Look at the rest.* The small numbers of step 8 are not spread at random. They lie on a curve: the first one is about $+0.4$, the middle ones are negative, and the last ones are positive again. A random error of the measurement would jump up and down. A smooth curve says that the formula is too simple. The next term, with $(n + \frac12)^3$, is missing. So the line that you drew is a little too flat at the start, and $\hbar\omega$ comes out a little too small. Take only the first five steps, and the fit gives 2169.6, $\chi = 0.00608$ and $\qty{2096.0}{cm^{-1}}$ for $\mathrm{^{13}CO}$. Fewer points are better here, because the error of the formula is larger than the error of the data.

## Two bottles as a molecule

::: lab lab:qho-two-bottles (Two bottles on one spring) {kind=home kit=kitchen}
*Goal.* Show that two bodies on one spring swing faster than one, and that the reduced mass gives the right factor.

*Kit.* Two equal bottles of half a litre and one bottle of 1.5 litres, all full of water and closed. A broomstick, two tables of the same height, thin strong cord, tape. About five thin rubber bands. A phone that films. A ruler.

*Build it.*

1. Lay the stick across the gap between the two tables, and tape both ends down. Mark two places on it, $\qty{40}{cm}$ apart.
2. Hang one small bottle from each mark, with a cord around its neck. The middle of each bottle should be $\qty{50}{cm}$ below the stick.
3. Knot the rubber bands into a chain. Hang from it a bar of chocolate of $\qty{100}{g}$. The chain should get 6 to $\qty{10}{cm}$ longer. If it gets longer than that, take fewer bands.
4. Tape one end of the chain to each bottle at half its height. Make the chain so short that it pulls each bottle about $\qty{6}{cm}$ out of the vertical, @fig:qho-lab-setup. Then it stays tight while they swing.

*Measure.* Film each run, and find the time of ten full swings from the film.

5. *Without the spring.* Push both bottles by $\qty{2}{cm}$ in the same direction along the chain, and let go. The chain keeps its length, and you measure only the swing of the pendulum.
6. *One end fixed.* Hold one bottle still at its place, with your elbow on the table. Pull the other one $\qty{2}{cm}$ away along the chain, and let go.
7. *Both ends free.* Pull both bottles $\qty{2}{cm}$ apart from their places, in opposite directions. Let go of both at once.
8. *Unequal ends.* Hang the large bottle in place of one small one. Set its middle to $\qty{50}{cm}$ again, and keep the same chain. The heavy bottle now moves out only by a third as much. Pull the small bottle by $\qty{3}{cm}$ and the large one by $\qty{1}{cm}$, in opposite directions, and let go.

::: safety
A full bottle that falls can hurt a foot, so tape the stick firmly and do not sit under it. Do not stretch the rubber chain towards your face or the face of others: a band can snap.
:::
:::

::: figure fig:qho-lab-setup {fig=q2-04-lab-setup width=1}
The molecule of bottles. The chain of rubber bands pulls each bottle a little out of the vertical (dashed). (a) One bottle is held, and the other one swings. (b) Both swing against each other.
:::

*The analysis.* Two springs act on each bottle: its weight, which makes it a pendulum with the angular frequency $\omega_\mathrm{p}$, and the chain with the stiffness $k$. With one end fixed, $\omega^2 = \omega_\mathrm{p}^2 + k/m$. With both ends free, only the distance counts, and the mass is the reduced one: $\omega^2 = \omega_\mathrm{p}^2 + k/\mu$. For equal bottles this is the second mode of @eq:cpl-mode-2. So compute $\omega^2$ for each run and subtract the $\omega_\mathrm{p}^2$ of step 5. The rest is the share of the chain.

*Simulated readings.* The times in @tbl:qho-bottles come from a computation with $k = \qty{12}{N/m}$, rounded to $\qty{0.1}{s}$. They are not measured. Use your own.

| Run | Ten swings (s) | $\omega^2$ ($\unit{s^{-2}}$) | without $\omega_\mathrm{p}^2$ | compared with the fixed end |
| --- | --- | --- | --- | --- |
| no spring | 14.2 | 19.6 | 0 | |
| one end fixed | 9.5 | 43.7 | 24.2 | 1 |
| both free, equal | 7.6 | 68.3 | 48.8 | 2.0 |
| both free, 0.5 and $\qty{1.5}{kg}$ | 8.7 | 52.2 | 32.6 | 1.35 |

: Simulated readings of the bottles. {#tbl:qho-bottles}

The theory says $m/\mu = 2$ for equal bottles. For 0.5 and $\qty{1.5}{kg}$ the reduced mass is $\qty{0.375}{kg}$, and the factor is $\frac43$. An error of $\qty{0.1}{s}$ in ten swings changes the factors by about 0.1. So you can tell 2 from $\frac43$, and both from 1. Rubber also has some friction, and the swings die out. That hardly changes their time.

*If it fails.* The factor is too small: the chain goes slack at one end of the swing, so make it shorter or swing less. The bottles sway with a changing width: you let go of them at different moments, and the pendulum swing is mixed in. Then count the changes of their distance, not the swings of one bottle. The bottles nod: the tape is not at half their height.

::: check chk:qho-lab
1. Why must the points of the first lab be plotted against $n + 1$, and what would come out wrong with $n$?
2. Why is the pendulum subtracted as $\omega_\mathrm{p}^2$ and not as $\omega_\mathrm{p}$?
3. Your bottles stand for the two atoms of a molecule. Which two bottles would you take for carbon monoxide, and which for hydrogen chloride?
:::
