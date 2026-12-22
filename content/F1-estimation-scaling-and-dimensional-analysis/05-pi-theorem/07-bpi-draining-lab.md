---
title: "Lab: draining bottles"
---

Water runs out of a bottle through a small hole in its cap. The level falls from the height $h_1$ to the height $h_2$ above the hole in the time $t_\text{d}$. This time depends on the diameter $d$ of the hole, the inner diameter $D$ of the bottle, the two heights and $g$. The density of the water is the only quantity with $\mathsf{M}$, so it drops out. The list $t_\text{d}$, $d$, $D$, $h_1$, $h_2$, $g$ has $n = 6$ and the rank 2, so it has four groups:
$$ t_\text{d}\sqrt{\frac{g}{h_1}} = f\left( \frac{d}{D}, \frac{h_2}{h_1}, \frac{d}{h_1} \right) . $$ {#eq:bpi-drain-groups}
The viscosity and the surface tension of the water are not on the list. So the law holds when the jet is fast and the hole is not so small that the water drips.

## The exponent from Torricelli

The groups leave a function of three groups free, so they cannot give the exponent of $d$. One more piece of physics gives it. The water leaves the hole at the speed of a free fall from the height of the level, $\sqrt{2gh}$, the law of Torricelli. This speed does not depend on $d$. So the volume that leaves the bottle each second is proportional to the area of the hole, and the time is proportional to the area of the bottle over the area of the hole. With the factor $c$ for the jet,
$$ t_\text{d} = \frac{1}{c}\left( \frac{D}{d} \right)^{2} \sqrt{\frac{2}{g}}\left( \sqrt{h_1} - \sqrt{h_2} \right) . $$ {#eq:bpi-drain}
It has the form of @eq:bpi-drain-groups, with $d/h_1$ gone and $(D/d)^{2}$ for the function of $d/D$. The law holds when the hole is small next to the bottle, $d \ll D$, so that the level falls slowly. The jet becomes narrower than the hole right after it leaves, so the flow has a smaller area than the hole, and $c$ is less than 1. On log-log axes the time against $d$ is a line of slope $-2$.

::: example ex:bpi-half-hole (A hole half the size)
A bottle drains from one mark to the other in 21.1 s through a hole of 6.0 mm. Predict the time through a hole of 3.0 mm in the same bottle.

*The law.* By @eq:bpi-drain, $t_\text{d}$ goes as $d^{-2}$ when everything else stays the same.

*The time.* $21.1\ \mathrm{s} \times (6.0/3.0)^{2} = 84.4$ s.

*Check.* The hole has 4 times less area, so each second 4 times less water leaves at the same level. The time is 4 times longer.
:::

::: lab lab:bpi-draining-bottles (Draining bottles) {kind=home kit=phone}
*Goal.* Measure the drain time of one bottle through holes of four diameters, find the exponent of $d$ from a log-log fit, and compare it with $-2$.

*Kit.* A plastic bottle of 1.5 L with straight sides. Four caps that fit it. A hand drill with bits of 3, 4, 5 and 6 mm. A marker, a ruler and a strip of paper. A bowl or a sink. Water. A phone with a stopwatch.

*Steps.*

1. An adult drills one hole in the centre of each cap, with a different bit for each cap. Take the diameter of the bit as $d$.
2. An adult cuts off the bottom of the bottle. Put a strip of paper round the straight part, mark its length, and divide by $\pi$ to find $D$.
3. Put a cap on the bottle and hold it upside down, cap at the bottom (@fig:bpi-lab-setup). Mark the heights $h_1 = 200$ mm and $h_2 = 100$ mm above the hole on the straight part.
4. Close the hole with a finger and fill the bottle above the upper mark. Hold it over the bowl, and take the finger away.
5. Start the stopwatch when the level passes the upper mark, and stop it at the lower mark. Do this three times, and take the mean.
6. Do steps 3 to 5 with each cap. Plot $\log t_\text{d}$ against $\log d$, fit a line, and find its slope.

::: safety
The cut edge of the bottle and the edges of the holes are sharp. An adult does the cutting and the drilling, with the cap held in a clamp or on a block of wood, not in the hand. Cover the cut edge with tape. Wipe up spilled water, so that nobody slips.
:::
:::

::: figure fig:bpi-lab-setup {fig=f1-05-lab-setup width=0.8}
The bottle of @lab:bpi-draining-bottles, upside down with its bottom cut off. The hole of diameter $d$ is in the cap. The stopwatch runs while the level falls from the mark at $h_1$ to the mark at $h_2$.
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. Use your own readings. The bottle has $D = 88$ mm.

| $d$ (mm) | $t_\text{d}$, three runs (s) | Mean $t_\text{d}$ (s) |
| --- | --- | --- |
| 3.0 | 80.9, 79.6, 81.8 | 80.8 |
| 4.0 | 47.9, 48.6, 47.3 | 47.9 |
| 5.0 | 29.4, 28.9, 29.8 | 29.4 |
| 6.0 | 21.3, 20.8, 21.1 | 21.1 |

The fit of a line by least squares to the four points of $\log t_\text{d}$ against $\log d$ gives the slope $-1.96 \pm 0.05$ (@fig:bpi-lab-loglog). The uncertainty comes from the scatter of the points about the line. The slope differs from $-2$ by 0.8 standard uncertainties, so the data agree with @eq:bpi-drain.

::: figure fig:bpi-lab-loglog {fig=f1-05-lab-loglog width=0.8 interactive=bpi-drain}
The mean drain times of @lab:bpi-draining-bottles against the diameter of the hole, on log-log axes, with the line of the fit. The readings are simulated. The dashed line has the slope $-2$ of @eq:bpi-drain.
:::

*The factor of the jet.* For each hole, divide the time of @eq:bpi-drain with $c = 1$ by the measured time. The four values give the mean $c = 0.61$. The jet has about 0.61 of the area of the hole.

*What the lab shows.* The groups gave the form of the law but left a function free. One fact of physics, the speed of Torricelli, fixed the function of $d/D$, and four holes confirm the exponent to within 3 %.
