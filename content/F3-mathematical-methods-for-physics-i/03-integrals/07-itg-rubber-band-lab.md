---
title: "Lab: the work of a rubber band"
---

The opening of the chapter asked how much work it takes to stretch a rubber band, whose force follows no simple law. You can answer it with a kitchen scale, a bottle of water and a ruler. You load the band in steps and read its stretch at each step, on the way up and again on the way down. Then you sum the strips under the two curves with the trapezoid rule of @sec:itg-numerical. The two works differ. The band gives back less than it takes, and the difference is the area of the loop between the curves. @fig:itg-lab-setup shows the set-up.

::: figure fig:itg-lab-setup {fig=f3-03-lab-setup width=1}
(a) The band hangs from a hook, with a plastic bottle on a paper-clip hook at its lower end. A strip of tape on the bottom of the band is the mark, and a ruler taped upright beside it reads the mark against its zero, the position with no load. A towel lies on the floor below. (b) The kitchen scale, set to zero with the empty bottle on it, while water is poured in to the next step of \qty{200}{g}.
:::

::: lab lab:itg-rubber-band (The work of a rubber band) {kind=home kit=kitchen}
*Goal.* Measure the force on a rubber band against its stretch, as the load goes up from 0 to \qty{1.60}{kg} and back down. Compute the work done on the band on the way up and the work it gives back on the way down, each with its uncertainty. Find the energy lost in one cycle.

*Kit.* A broad rubber band, of the kind that holds a bundle of vegetables. A kitchen scale that reads to \qty{1}{g}. A plastic bottle of \qty{2}{L} with a cap, and a jug of water. A large paper clip bent into an S hook, a hook or a strong peg to hang the band from, a ruler of \qty{1}{m}, tape and a towel.

*Steps.*

1. Hang the band from the hook, and hang the empty bottle from its lower end on the S hook, under the ring of its neck. Put a strip of tape round the bottom of the band as a mark. Tape the ruler upright beside it, with its zero at the mark. Take this as the load zero: the empty bottle and the clip, about \qty{40}{g}, stay on the band in all the readings.
2. Take the bottle off, put it on the scale and set the scale to zero. Pour in \qty{200}{g} of water, cap the bottle and hang it on the band again.
3. Wait \qty{30}{s}, because rubber goes on stretching for a while after a change of load. Then read the mark on the ruler, to the millimetre, with your eye level with the mark.
4. Repeat steps 2 and 3 in steps of \qty{200}{g}, to \qty{1600}{g}.
5. At the full load, take the reading once and use it for both curves. Then pour out water in steps of \qty{200}{g}, checking each step on the scale, down to the empty bottle. Read the mark after \qty{30}{s} each time.
6. The force at each step is $F = mg$, with $m$ the mass of the water and $g = \const{g}$. Compute the work on the way up and on the way down by the trapezoid rule.

Read each step at the same time after the change of load. The band creeps, and a reading taken late shows a larger stretch than one taken early.

::: safety
A stretched band stores energy, and if it breaks or slips off the hook it snaps back hard. Wear glasses, keep your face out of the line of the band, and do not lean over it to read the mark. Do not load the band beyond the steps of the lab, and throw away a band that shows cracks. Put the towel under the bottle, keep the cap on, and keep feet out from under it.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement: a made-up set to show the analysis. Make your own runs and use your own numbers.

| $m$ (kg) | $F$ (N) | $x$ up (cm) | $x$ down (cm) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1.0 |
| 0.20 | 1.962 | 2.4 | 5.0 |
| 0.40 | 3.924 | 6.1 | 9.4 |
| 0.60 | 5.886 | 10.2 | 13.6 |
| 0.80 | 7.848 | 14.0 | 17.0 |
| 1.00 | 9.810 | 17.3 | 19.8 |
| 1.20 | 11.772 | 20.0 | 22.0 |
| 1.40 | 13.734 | 22.2 | 23.4 |
| 1.60 | 15.696 | 24.0 | 24.0 |

*The work in.* The stretches have uneven steps, but the forces have even ones, $h = \qty{1.962}{N}$. So sum the strips across the force axis. The area between the curve and the force axis is $\int x\,\mathrm{d}F$, a length times a force, in joules like the work. The rectangle $F_8 x_8$ splits into this area and the work: $W = F_8 x_8 - \int_0^{F_8} x\,\mathrm{d}F$, a case of integration by parts, @eq:itg-parts. By @eq:itg-trapezoid,
$$ \int_0^{F_8} x\,\mathrm{d}F \approx h\Bigl( \tfrac12 x_0 + x_1 + \dots + x_7 + \tfrac12 x_8 \Bigr) = (\qty{1.962}{N})(\qty{1.042}{m}) = \qty{2.0444}{J} , $$
since the bracket is $0 + 92.2 + 12.0 = \qty{104.2}{cm}$. With $F_8 x_8 = (\qty{15.696}{N})(\qty{0.240}{m}) = \qty{3.76704}{J}$, the work done on the band is $W_\text{in} = \qty{1.7226}{J}$. This is the same sum as the strips along the stretch axis, @fig:itg-opening b, in another order.

*The work out.* On the way down the band starts at $x_8$ and ends at $x_0 = \qty{1.0}{cm}$, where the force is zero. The bracket is $0.5 + 110.2 + 12.0 = \qty{122.7}{cm}$, so the band gives back $W_\text{out} = \qty{3.76704}{J} - (\qty{1.962}{N})(\qty{1.227}{m}) = \qty{1.3597}{J}$.

*The loss.* The difference of the two works is the area of the loop, $h$ times the difference of the two brackets: $(\qty{1.962}{N})(\qty{0.185}{m}) = \qty{0.3630}{J}$. The band loses 21.1 percent of the work done on it in one cycle (@fig:itg-lab-results). The energy does not vanish: it warms the rubber, and @exr:itg-lab-heat finds by how much.

*The uncertainty.* Each stretch is read to about \qty{1}{mm}, and each reading enters the work with its own weight. In $W_\text{in}$ the readings $x_1$ to $x_7$ have the weight $-h$, $x_0$ has $-h/2$, and $x_8$ has $F_8 - h/2 = \qty{14.715}{N}$. With independent errors of \qty{1}{mm} the uncertainty is
$$ \sigma_W = (\qty{0.001}{m})\sqrt{14.715^2 + 7 \times 1.962^2 + 0.981^2}\ \mathrm{N} = \qty{0.016}{J} , $$
and $W_\text{in} = \qty{1.723(16)}{J}$, $W_\text{out} = \qty{1.360(16)}{J}$. The top reading dominates: it carries the whole rectangle $F_8 x_8$. The loss uses the top reading once for both curves, so it drops out. The 14 other readings with the weight $\pm h$ and the two of the weight $\pm h/2$ give $\sigma = (\qty{1.962}{N})(\qty{0.001}{m})\sqrt{14 + 0.5} = \qty{0.0075}{J}$. The loss of \qty{0.3630}{J} is 48 times its uncertainty: it is real. The mass of the water, known to \qty{1}{g} in \qty{200}{g}, adds much less.

*The rule.* Is the trapezoid rule good enough here? Simpson's rule on the same readings has the weights 1, 4, 2, ..., 4, 1 over 3. It gives a bracket of \qty{104.2}{cm} on the way up, the same as the trapezoid rule, and \qty{123.0}{cm} on the way down, so $W_\text{out} = \qty{1.3538}{J}$. The two rules differ by \qty{0.006}{J}, less than the uncertainty from the readings. To do better, take better readings, not a better rule.

::: figure fig:itg-lab-results {fig=f3-03-lab-results width=1}
Simulated readings of @lab:itg-rubber-band. (a) The force against the stretch on the way up (filled dots) and on the way down (open circles), joined by straight lines; the loop between the curves is shaded. (b) The eight strips of the loop between neighbouring loads, each of the height $h$ across the force axis: their areas as bars against the force at the middle of the strip. They add to \qty{0.363}{J}, and the widest part of the loop lies between 3.9 and \qty{7.8}{N}.
:::

*What the lab shows.* A spring that obeys Hooke's law would need $\tfrac12 F_8 x_8 = \qty{1.8835}{J}$ for the same final force and stretch, 9.3 percent more than the band takes. The band is softer in the middle of the stretch and stiffer near the end. So most of its curve lies below the straight line from the origin to the top reading. You needed no formula for the work: the trapezoid rule gives it from the readings, with an uncertainty. The band differs from an ideal spring in a second way. It returns less work than it takes, and the area of the loop is the difference. @exr:itg-lab-uncertainty asks how to make the measurement better.
