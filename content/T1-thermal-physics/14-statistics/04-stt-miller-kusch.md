---
title: The speeds measured
---

Maxwell never saw a molecule, and nobody in his time could measure the speed of one. For sixty years his curve was believed because of what followed from it. To test it directly, you must sort atoms by their speed and count them. The first tests came in 1920 and were rough [@stern1920]. In 1955 R. C. Miller and P. Kusch did it at Columbia University in New York, and their points left little room for doubt.

## Sort the atoms by speed

Heat a small piece of metal in a closed oven until it gives off a thin vapour. The atoms of the vapour fly about in the oven at its temperature. Cut a narrow slit in the wall, and put everything in a vacuum. A few atoms leave through the slit and fly on in straight lines, since they have nothing to hit. A second slit keeps only those that go one way. This is a *beam* of atoms (@fig:stt-selector).

Now a drum stands in the way of the beam. It is a solid cylinder, and its axis lies along the beam. Grooves are cut into its surface from end to end. No groove is straight. Each one winds a little around the drum. When the drum stands still, no atom gets through, because an atom flies straight and soon meets the wall of the groove. When the drum turns, the wall moves out of the way of the atom. For one speed it does so at the right rate.

::: figure fig:stt-selector {fig=t1-14-selector width=1 interactive=stt-helix}
A drum that sorts atoms by their speed, not to scale. (a) Atoms leave the oven, pass a slit and meet the grooves of the turning drum. Those that get through are counted by the detector. (b) One groove, laid out flat, as seen by someone who turns with the drum. An atom with the right speed $v_0$ goes down the middle. A slower and a faster atom hit a wall.
:::

::: derivation der:stt-selector (The speed that gets through)
The drum has the length $L$ and turns at the angular speed $\omega$. Between its two ends a groove winds around the axis by the angle $\varphi$.

An atom of speed $v$ flies along the drum in the time $L/v$. In this time the drum turns by $\omega L/v$. The atom stays in the middle of its groove if the drum has turned by the angle that the groove winds, $\omega L/v_0 = \varphi$. So
$$ v_0 = \frac{\omega L}{\varphi} . $$ {#eq:stt-selector}
A groove has some width. It lets an atom pass if the drum has turned by any angle from $\varphi - \delta$ to $\varphi + \delta$, with a small $\delta$. The speeds that pass are then
$$ \frac{\omega L}{\varphi + \delta} < v < \frac{\omega L}{\varphi - \delta} , $$
which is a band of the width $2(\delta/\varphi)\,v_0$. The band grows in proportion to $v_0$.
:::

Turn the drum faster, and it passes faster atoms. Set it to one rate after another and count at each, and you have the spread of the speeds. No clock is needed that could time a single atom.

::: example ex:stt-rotor (How fast must the drum turn?)
A drum of our own design has $L = \qty{0.200}{m}$ and $\varphi = 5.0°$. How fast must it turn to pass atoms of \qty{400}{m/s}?

*Solve.* In radians $\varphi = 0.0873$. From @eq:stt-selector,
$$ \omega = \frac{v_0\varphi}{L} = \frac{400 \times 0.0873}{0.200} = \qty{175}{rad/s} . $$
That is 27.8 turns in a second, or 1670 in a minute. A small motor can do it.

*Check.* The atom needs $0.200/400 = \qty{0.50}{ms}$ for the drum. In this time the drum makes $27.8 \times 0.00050 = 0.0139$ of a turn, and this is $5.0°$.
:::

## What the detector should see

It is tempting to lay the counts over the curve of @eq:stt-maxwell-boltzmann. They would not fit. The beam is not a fair sample of the gas, and the drum does not treat all speeds alike.

::: derivation der:stt-beam (The intensity behind the drum)
*The slit.* In each second the slit is reached by the atoms that are close enough to it. A fast atom covers more ground in a second, so it can come from farther away. The number of atoms with the speed $v$ that leave the oven in a second is therefore proportional to $v f(v)$.

*The groove.* By @der:stt-selector the band of speeds that pass has a width proportional to $v$. This gives another factor of $v$.

With the $v^2$ that is already in $f(v)$, the intensity at the setting $v$ is
$$ I \propto v \cdot v \cdot f(v) \propto v^4 e^{-v^2/v_\mathrm{p}^2} . $$
Its slope is zero where $4/v = 2v/v_\mathrm{p}^2$, so the peak lies at $v_\mathrm{m} = \sqrt2\,v_\mathrm{p}$. Write $I_\mathrm{m}$ for the intensity at the peak. Then
$$ \frac{I}{I_\mathrm{m}} = \left(\frac{v}{v_\mathrm{m}}\right)^4 e^{2(1 - v^2/v_\mathrm{m}^2)} , \qquad v_\mathrm{m} = \sqrt{\frac{4k_\mathrm{B}T}{m}} . $$ {#eq:stt-beam}
:::

::: lean der:stt-beam
Lean checks this derivation for the distribution of @eq:stt-maxwell-boltzmann. With the two factors $v$ as assumptions, it shows that the intensity has its largest value at $v_\mathrm{m}$ and finds the curve $I/I_\mathrm{m}$. Lean also checks @der:stt-selector, with the exact width of the band of speeds.
:::

::: figure fig:stt-beam-law {fig=t1-14-beam-law width=0.9}
From the gas to the detector. The solid curve is the distribution of the speeds in the oven. The dashed curve is the beam behind the slit, with one more factor of $v$. The dash-dotted curve is what a turning drum passes, with two. All three are drawn with the same height. The speed is in units of $v_\mathrm{p}$, and the peaks lie at 1, 1.22 and 1.41.
:::

@fig:stt-beam-law shows the difference. The detector sees the peak 41 % above the most likely speed in the oven. Someone who forgot the two factors would think that the oven is twice as hot as it is.

::: example ex:stt-potassium-beam (Potassium at 450 K)
An oven at \qty{450}{K} holds potassium, $M = \qty{39.10}{g/mol}$. At which rate does the drum of @ex:stt-rotor pass the most atoms?

*Solve.* The most likely speed in the oven is $v_\mathrm{p} = \sqrt{2 \times 8.314 \times 450/0.03910} = \qty{437}{m/s}$. The peak behind the drum is at $v_\mathrm{m} = \sqrt2 \times 437 = \qty{619}{m/s}$. The drum passes \qty{400}{m/s} at 1667 turns in a minute, so it needs $1667 \times 619/400 = 2580$ turns in a minute.

*Check.* @eq:stt-beam gives $v_\mathrm{m} = \sqrt{4 \times 8.314 \times 450/0.03910} = \qty{619}{m/s}$, the same.
:::

## The test

::: experiment xp:stt-miller-kusch (The speeds of potassium and thallium atoms)
Miller and Kusch sent atoms of potassium and of thallium from an oven through a turning drum with a helical groove [@miller1955]. They measured the intensity at each rate of turning. In a plot against $v/v_\mathrm{m}$ the points of both metals fall on the curve of @eq:stt-beam [@grandinetti2025, p. 26].
:::

::: figure fig:stt-miller-kusch {fig=t1-14-miller-kusch width=1}
The measurements of Miller and Kusch. (a) Potassium, three runs. (b) Thallium, two runs. The solid curve is @eq:stt-beam with its peak set to 20. The dashed curve has $v^3$ in place of $v^4$, and the dotted curve has $v^2$. Both have their peaks at the same place. The points are read from the plots in a lecture [@grandinetti2025, p. 26], not from the article.
:::

@fig:stt-miller-kusch shows 134 points from five runs. The table takes a few from the best one, run 57, with potassium.

| $v/v_\mathrm{m}$ | measured | law with $v^4$ | with $v^3$ | with $v^2$ |
| --- | --- | --- | --- | --- |
| 0.334 | 1.4 | 1.5 | 2.8 | 5.4 |
| 0.477 | 4.8 | 4.9 | 6.9 | 9.9 |
| 0.654 | 11.5 | 11.5 | 13.2 | 15.2 |
| 0.798 | 16.6 | 16.8 | 17.5 | 18.3 |
| 1.002 | 19.9 | 20.0 | 20.0 | 20.0 |
| 1.302 | 14.1 | 14.3 | 15.6 | 16.9 |
| 1.565 | 6.7 | 6.6 | 8.7 | 11.5 |

All 29 points of this run lie within 0.2 of the law, or 1 % of the peak. The laws with $v^3$ and $v^2$ miss by far more. So the points confirm the curve, and also our count of the factors of $v$.

An atom of thallium is 5.2 times as heavy as an atom of potassium, and it is a different metal. Yet its points lie on the same curve. Only the ratio $T/m$ sets the scale of the speeds, as @eq:stt-maxwell-boltzmann says.

Not every run is so good. In run 31 the points on the left of the peak lie below the curve, and those on the right lie above it. The largest gap is 1.7. It looks as if all the speeds of this run were a few per cent too large. Dividing them by 1.04 takes the typical gap from 1.0 down to 0.4. Runs 60, 99 and 97 show a trace of the same pattern. The authors point out a small excess of fast atoms themselves [@miller1955]. A plot does not tell where such an error comes from. The scale of the speeds rests on the temperature of the oven and on the angle $\varphi$, so both are places to look.

::: check chk:stt-miller-kusch
1. The drum of @ex:stt-rotor makes 3000 turns in a minute. Which speed does it pass?
2. Why does no atom pass while the drum stands still?
3. The oven warms from 450 to \qty{500}{K}. By what factor does the best rate of turning change?
4. Give the two reasons why the detector does not see $f(v)$.
5. Thallium has $M = \qty{204.4}{g/mol}$. At which speed is the peak behind the drum for an oven at \qty{900}{K}?
:::
