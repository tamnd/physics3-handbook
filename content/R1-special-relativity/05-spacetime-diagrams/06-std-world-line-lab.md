---
title: "Lab: your world line"
---

Every body has a world line, and so do you. In this lab a phone logs your place on a walk once each second. You draw the log as a world line, first in the units of daily life and then in the units of relativity, with the time in light seconds. The second drawing shows how close to upright every world line of daily life is, and why the order of events seemed absolute for so long.

::: lab lab:std-walk (Your world line) {kind=home kit=phone}
*Kit.* A phone with the free app phyphox and its experiment "Location (GPS)". A straight path of 200 to \qty{400}{m} in a park or a yard, with a clear view of the sky. A computer with Python or a spreadsheet.

*Steps.*

1. Mark the start of the path, and pick a mark near its far end, such as a tree or a bench.
2. Open "Location (GPS)" in phyphox at the start, and wait until the accuracy it shows is about \qty{5}{m} or stops improving. The accuracy improves in the first minute.
3. Start the recording. Stand still for \qty{30}{s}. Walk at a steady pace to the far mark, stand there for \qty{60}{s}, and walk back faster. Stand still at the start for \qty{30}{s}, and stop the recording.
4. Export the data as a CSV file. Each row holds the time in seconds, the latitude and the longitude in degrees, the height, the speed and the accuracy.
5. Turn each fix into metres from the start. With the radius of the Earth $R = \qty{6.371e6}{m}$, a fix is $R\,\Delta\varphi$ north of the start and $R\cos\varphi\,\Delta\lambda$ east of it, with the latitude $\varphi$ and the longitude $\lambda$ in radians. Take $x$ as the distance along the line from the start to the far mark.
6. Draw $x$ across and $t$ up, with one dot for each fix. This is your world line, in metres and seconds. Fit a straight line to each leg of the walk, and find your speed on it as $\Delta x/\Delta t$.
7. Find the angle $\theta$ by which your world line leans on a spacetime diagram, with both axes in metres, from @eq:std-tilt. Compare your speed on each leg with the speed column of the log.

::: safety
Walk on a path in a park or a yard, never on a road or a cycle lane. Look where you go, not at the phone; the phone records in a pocket.
:::
:::

## The world line in two units

@fig:std-walk shows a simulated log. Its world line looks like the world lines of @sec:std-world-lines: upright while the walker stands, leaning while the walker moves, and leaning the other way on the way back. Each leg climbs $\Delta t$ while it moves $\Delta x$ across, and its speed is $\Delta x/\Delta t$. The fixes scatter by a few metres about the lines, the error of the position from the satellites.

::: figure fig:std-walk {fig=r1-05-walk width=1}
Simulated readings, not a measurement. (a) The log of a walk as a world line, with $x$ across in metres and $t$ up in seconds, one dot for each fifth fix. The walker stands for \qty{30}{s}, walks \qty{280}{m} out at \qty{1.40}{m/s}, stands for \qty{60}{s}, and walks back at \qty{1.60}{m/s}. The lines fit the two legs. (b) The angle by which the world line leans on a spacetime diagram with both axes in metres, from the speed of each fix, in nanoradians. It is 4.7 nrad on the way out and $-5.3$ nrad on the way back.
:::

Now redraw the log with $ct$ up instead of $t$. One second becomes \qty{3.0e8}{m}.

::: example ex:std-walk-lean (The lean of a walk)
*Problem.* On the way out the walker of @fig:std-walk covers \qty{280}{m} in \qty{200}{s}. (a) By what angle does the world line of that leg lean on a spacetime diagram in metres? (b) The diagram is drawn \qty{20}{cm} tall for the leg. How far does the world line move sideways? (c) Find the time between the two ends of the leg by @eq:std-interval-time, and its difference from \qty{200}{s}.

*Solution.* (a) The speed is $280/200 = \qty{1.40}{m/s}$, so by @eq:std-tilt

$$
\theta = \beta = \frac{1.40}{2.998 \times 10^8} = 4.67 \times 10^{-9} \text{ rad} .
$$

(b) The leg climbs $ct = 2.998 \times 10^8 \times 200 = \qty{6.00e10}{m}$, 0.4 of the distance from the Earth to the Sun. It moves \qty{280}{m} across. On a sheet \qty{20}{cm} tall the sideways shift is $0.20 \times 280/(6.00 \times 10^{10}) = \qty{9.3e-10}{m}$, about ten widths of an atom.

(c) For a small $\beta$, $\sqrt{1 - \beta^2} = 1 - \beta^2/2$ to a good approximation. So

$$
\frac{s}{c} = \Delta t\,\sqrt{1 - \beta^2} = \Delta t - \Delta t\,\frac{\beta^2}{2} , \qquad \Delta t\,\frac{\beta^2}{2} = 200 \times \frac{(4.67 \times 10^{-9})^2}{2} = \qty{2.2e-15}{s} .
$$

A clock carried on the leg reads \qty{2.2}{fs} less than \qty{200}{s}.

*Check.* The leg is a timelike pair with a wide margin: $c\,\Delta t = \qty{6.00e10}{m}$ against $\Delta x = \qty{280}{m}$. No phone can show the difference of (c). Its clock counts milliseconds.
:::

The lean of every walk, drive and flight is a few nanoradians to a microradian. So on a spacetime diagram in metres every world line of daily life is upright, and every pair of events on it is timelike by a huge margin.

The diagram also shows why the order of events seemed absolute. The far mark of the path is \qty{280}{m} from the start. Light covers that in \qty{0.93}{\micro s}. Of the events at the far mark, only those within \qty{0.93}{\micro s} of an event at the start lie in its elsewhere. Only for those can the order depend on the frame. The phone stamps each fix to a millisecond, a thousand times coarser. On the scale of a park, every pair of events that a phone can put in order is timelike, and all frames agree on its order.

::: check chk:std-walk-lab
1. A cyclist rides at \qty{8}{m/s}. By what angle does the world line lean on a diagram in metres?
2. Why does the world line of the log stay upright while the walker stands at the far mark?
3. Two friends stand \qty{3}{km} apart and clap at the same moment by their phones, to a millisecond. Is the pair of claps timelike, lightlike or spacelike, or can the phones not tell?
:::
