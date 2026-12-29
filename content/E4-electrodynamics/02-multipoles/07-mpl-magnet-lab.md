---
title: "Lab: one magnet and two"
---

The opening asked how the field of two discs, pointing opposite ways, falls with distance. This lab measures it. A phone has a magnetometer that reads the three components of the field, and the field of one disc magnet at a few centimetres is ten times the field of the Earth. One disc lying flat is a dipole, and in the plane of its centre its field falls as $1/r^3$ (@eq:mpl-dipole-field). Two discs side by side, one with its north pole up and one with its south pole up, have no dipole moment, and their field falls as $1/r^4$, the field of a quadrupole. The lab measures both slopes, the moment of one disc, and the distance between the two dipoles of the pair (@fig:mpl-lab).

::: lab lab:mpl-magnet-quadrupole (One magnet and two) {kind=home kit=maker}
*Goal.* Measure the vertical field in the plane of the magnets, from 3 to \qty{15}{cm}, of one disc magnet and of two discs pointing opposite ways. Find the slope of each on a log-log plot, the moment $m$ of one disc, and the product $ms$ of the pair.

*Kit.* A phone with a magnetometer and an app that shows its raw readings in microtesla, such as phyphox [@staacks2018]. Two neodymium disc magnets \qty{10}{mm} across and \qty{3}{mm} thick. A plastic clothes peg or clamp, a ruler of \qty{30}{cm}, masking tape, a sheet of paper. A wooden or plastic table with no steel in it or under it for half a metre around. Optional: a linear Hall sensor on an Arduino, for the extension.

*Steps.*

1. Clear the table of keys, tools and other magnets. Start the app and lay the phone flat. Hold one disc \qty{3}{cm} from an edge of the phone and slide it slowly along that edge. The vertical component $B_z$ peaks across from the sensor. Do the same along a second edge, and mark the place of the sensor on the screen with a strip of tape. In most phones it sits near the top.
2. Tape the phone to the table so that it cannot move. The magnets will lie on the line through the sensor, parallel to the top edge and out past the side of the phone. Tape the ruler to the table just outside the top edge, parallel to that line, with its zero level with the mark. Tape the paper beside the ruler and draw marks on the line at $r = 3$, 4, 5, 6, 7, 8, 10, 12 and \qty{15}{cm}.
3. Take both magnets more than a metre away, and record the reading $B_{z0}$ for ten seconds. This is the field of the Earth and the offset of the sensor, and it is subtracted from every reading.
4. Lay one disc flat on the line, north pole up, with its centre on the mark at \qty{15}{cm}. Record $B_z$ for five seconds and note the mean. Move it to each mark in turn, out to in. Then take it away and record $B_{z0}$ again. If it has moved by more than \qty{0.5}{\micro T}, repeat the row.
5. Let the two discs snap together side by side, one north pole up and one south pole up. They touch, and their centres are \qty{1}{cm} apart. Hold them in the peg so that they cannot flip, and lay them on the line with the line through both centres. Take $r$ from the midpoint of the pair to the sensor, and repeat step 4.
6. Subtract $B_{z0}$ from each reading. Plot $|B_z|$ against $r$ on log-log axes for the disc and for the pair, and fit a straight line to each.
7. Extension: put a linear Hall sensor on the line, its chip at the height of the centres of the discs. Repeat step 4 for one disc at 1.5, 2, 2.5 and \qty{3}{cm}. Take the mean of 100 readings at each. Close in, the readings rise above the dipole line.

::: safety
Two neodymium discs snap together from a few centimetres with a force of a newton or more (@ex:mpl-snap), and they pinch skin. Slide them apart, never pull them apart edge to edge, and keep them apart when not in use. Keep them away from small children: two swallowed magnets can pull together through the walls of the gut, which needs surgery. Keep them at least \qty{15}{cm} from a pacemaker or other implant, and away from bank cards and mechanical watches. Do not put a magnet on the phone: it can magnetize parts of the phone and upset its compass until it is calibrated again.
:::
:::

::: figure fig:mpl-lab {fig=e4-02-lab width=1}
(a) The set-up seen from above. The phone is taped flat, with a mark at its sensor near the top edge. The ruler lies just outside that edge with its zero level with the mark, and the pair of discs lies on the line through the sensor, beside the ruler, with its midpoint at the distance $r$. One disc has its north pole up (accent), the other its south pole up (ink). (b) The simulated readings $|B_z|$ against $r$ on log-log axes for one disc (ink dots) and the pair (accent dots), with the fitted lines of slopes $-3.00$ and $-4.03$. The grey line is the field of the Earth, \qty{45.8}{\micro T}, for scale.
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They were computed from the exact field of two uniformly magnetized discs with $\mu_0M = \qty{1.30}{T}$, at a sensor \qty{2.5}{mm} above the centres of the discs. The simulation adds a random error of \qty{0.3}{mm} in the place of each disc and \qty{0.3}{\micro T} in each reading, and with $B_{z0}$ subtracted. Make your own and use your own numbers.

| $r$ (\unit{cm}) | one disc (\unit{\micro T}) | pair (\unit{\micro T}) |
| --- | --- | --- |
| 3 | 923.2 | 992.6 |
| 4 | 387.5 | 300.8 |
| 5 | 192.0 | 119.1 |
| 6 | 111.1 | 57.5 |
| 7 | 71.4 | 31.8 |
| 8 | 48.3 | 17.8 |
| 10 | 24.3 | 7.4 |
| 12 | 13.8 | 3.5 |
| 15 | 7.0 | 1.2 |

At \qty{3}{cm} the pair reads more than the single disc, and at \qty{15}{cm} it reads a sixth of it. The pair has no dipole moment, but close in it is no weaker than one magnet.

*The fit.* Each point has an uncertainty from the \qty{0.3}{\micro T} of the reading and from the \qty{0.3}{mm} of the place. The second gives $3 \times 0.03/r$ of the reading for one disc and $4 \times 0.03/r$ for the pair, with $r$ in centimetres. The weighted least-squares lines of $\ln|B_z|$ against $\ln r$ from 5 to \qty{15}{cm} [@taylor1997] have the slopes
$$ \text{one disc:}\quad -2.998(24) ; \qquad \text{pair:}\quad -4.027(51) . $$
With the points at 3 and \qty{4}{cm} the slopes are $-3.012(17)$ and $-4.06(3)$. The single disc is still a dipole at \qty{3}{cm}, but the pair is not yet a pure quadrupole there.

*The moments.* With the slope fixed at $-3$, @eq:mpl-dipole-field in the plane of the disc gives $|B_z| = \mu_0m/4\pi r^3$, and the fit from 5 to \qty{15}{cm} gives $m = \qty{0.2431(15)}{A.m^2}$. For a disc of volume \qty{2.36e-7}{m^3} that is $\mu_0M = \qty{1.30}{T}$, a normal value for this grade of magnet. The pair is two dipoles $\pm m$ at the distance $s$. In the plane, along the line through both, the two fields $\mu_0m/4\pi(r \mp s/2)^3$ have opposite signs, and their difference is
$$ |B_z| = \frac{3\mu_0ms}{4\pi r^4}\left(1 + \frac{5}{6}\,\frac{s^2}{r^2} + \cdots\right) . $$ {#eq:mpl-lab-pair}
The fit of the first term with the slope fixed at $-4$ gives $ms = \qty{2.49(3)e-3}{A.m^3}$, and with the moment of one disc $s = \qty{1.02(1)}{cm}$. That fit leaves out the next term of @eq:mpl-lab-pair, which is 3.3 % at \qty{5}{cm}. With it the fit gives $ms = \qty{2.44(3)e-3}{A.m^3}$ and $s = \qty{1.00(1)}{cm}$. The discs touch, so their centres are \qty{1.0}{cm} apart.

*What the lab shows.* One disc is a dipole from 3 to \qty{15}{cm}, and the pair is a quadrupole. As @sec:mpl-expansion says, the leading moment sets the power, and the slope goes from $-3$ to $-4$ when the dipole moment is cancelled. With the measured $m$ and $s = \qty{1.0}{cm}$, the leading term of @eq:mpl-lab-pair gives 116.7, 7.29 and \qty{1.44}{\micro T} at 5, 10 and \qty{15}{cm}, against the readings 119.1, 7.4 and 1.2. At \qty{3}{cm} it gives \qty{900}{\micro T}, and the pair reads 992.6, 10 % more. The next term of @eq:mpl-lab-pair, $\tfrac{5}{6}(s/r)^2$, is 9.3 % at \qty{3}{cm}: the higher moments of the pair show close in and fade fast. At \qty{6.3}{cm} the pair makes \qty{45.8}{\micro T}, the field of the Earth at Hanoi. One disc does that at \qty{8.1}{cm}. A pair has a short reach. That is why a flexible fridge magnet is magnetized in narrow stripes of opposite sign: it holds hard to the door and barely pulls at a pin a centimetre away. In the extension, the exact field of one disc at the height of its centre is 1.113 times the dipole field at \qty{1.5}{cm}. It is 1.062 times at \qty{2}{cm} and 1.027 times at \qty{3}{cm}. There the size of the disc, \qty{1}{cm}, is no longer small against the distance (@sec:mpl-magnetic). At \qty{1.5}{cm} the excess is \qty{0.8}{mT}, two steps of the Arduino for a sensor of \qty{14}{mV/mT}, so the mean of many readings is needed to see it.
