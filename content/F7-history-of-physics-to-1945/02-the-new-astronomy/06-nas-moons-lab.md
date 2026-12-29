---
title: "Lab: the outer moon in binoculars"
---

In @sec:nas-moons you fitted a period to Galileo's distances of the outer moon. In this lab you make such a record yourself, with binoculars, over five or six weeks, and you work it as Galileo's numbers were worked. You choose the outer moon by his rule, without its name. You fit its elongation period with an uncertainty. Then you set your scatter and your scale beside his. A1 follows Ganymede for a week to weigh Jupiter (@sec:kep-jupiter-lab). The kit is the same, but the questions are those of this chapter.

## Galileo's rule in diameters

Galileo measured in minutes of arc. With binoculars you measure in diameters of Jupiter, as A1 does: the disk is a ruler that comes with the view. Callisto swings out to about 13.2 diameters of Jupiter, and Ganymede to 7.4 (@sec:kep-jupiter-lab). Io and Europa stay closer. So a point at 8 diameters or more from Jupiter can only be Callisto. This is Galileo's rule from @sec:nas-moons, with diameters in place of minutes. It needs no names and no sky chart. Glare makes the disk look larger than it is, so all your readings come out a little small. That moves Ganymede further inside the cut and leaves the largest distances of Callisto above it.

The ruler has a second merit. A distance in diameters is the radius of the orbit divided by the diameter of Jupiter, and both lie at the same distance from the Earth. So the swing in diameters stays the same while the Earth and Jupiter move. A distance in minutes shrinks as Jupiter moves away. Galileo's swing shrank by about 15 percent between January and March 1610 (@sec:nas-moons). Yours does not, in diameters. Around the opposition of February 2027 the diameter of Jupiter itself changes by less than 2 percent, from $\qty{44.5}{″}$ to $\qty{45.2}{″}$ [@horizons2026].

## The lab

::: lab lab:nas-moons (The outer moon in binoculars) {kind=home kit=extras}
*Goal.* Find the elongation period of the outer moon of Jupiter, with its uncertainty, from the farthest point that you see each night. Compare your scatter and your scale with Galileo's.

*Kit.* Binoculars of 7 or 10 times, such as $7 \times 50$ or $10 \times 50$. A camera tripod with a clamp for the binoculars, or a wall or fence to rest them on. A red torch, a notebook, a pencil and a ruler. A second person. For the last steps, a computer with a spreadsheet or Python, and `skychart` or another sky chart that names the moons.

*When.* Jupiter is opposite the Sun in February 2027 and stands high in the evening sky from January to April. Plan to look from 20 January to 4 March 2027, every clear night, always at the same hour. Clouds will take some nights. In other years look up the next opposition of Jupiter and plan the six weeks around it.

*Set-up.* Fix the binoculars on the tripod as in A1 (@sec:kep-jupiter-lab) and focus on Jupiter until the stars are sharp points. Find which side is east: Jupiter drifts across the still field towards the west.

*Each night.*

1. Draw a short line for the line of the moons and a circle on it for Jupiter, 5 to 10 mm across. Mark each point of light on the line at its distance from Jupiter, judged in diameters of the disk. Write down the date and the time.
2. Note the point farthest from Jupiter, its side and its distance $u$ in diameters, with east positive. Points within about one diameter are lost in the glare; leave them out.
3. Do not look up the names yet. Choose the outer moon only by the rule.

*Analysis.*

1. Make a table of the farthest point $u$ against the time $t$ in days. Keep the points with $|u| \ge 8$. By the rule they are all Callisto.
2. Fit @eq:nas-elongation to these points, with $u$ in place of $x$, as in @sec:nas-moons. Try periods from 12 to 22 days. Give the uncertainty of $T$ from the covariance of $A$, $B$ and $T$ (F6, @sec:nlf-covariance). Note the amplitude, its uncertainty and the scatter $s$.
3. Now name the moons with the sky chart, and write down the distance of Callisto on every night when it was more than one diameter from Jupiter. Fit again. How much smaller is the uncertainty of $T$?
4. Take the places of Callisto at your hour from the data set `horizons-sky` [@horizons2026], in diameters, and make the same fit. Compare the period and the amplitude with yours.
5. Divide each chosen farthest point by the distance of Callisto from Horizons at the same hour, without sign, and take the mean ratio. This is your scale factor, measured as Galileo's 1.342 was.
6. Turn your amplitude and your scatter into minutes of arc with the mean diameter of Jupiter over your nights. Compare them with Galileo's 11.97′ and 1.35′ (@sec:nas-moons).

*Simulated record.* @tbl:nas-lab gives a record for 28 clear nights out of 44, at 15 h UT, which is 22 h in Hanoi. It is simulated, not measured. The places come from JPL Horizons [@horizons2026]. Each reading is the true distance divided by 1.10, a disk that looks 10 percent too large, plus a random error of 0.3 diameters, rounded to 0.1 diameter. Each night was cloudy with a chance of 3 in 10. Make your own readings and use your own numbers.

| Date | $u$ | Callisto | Date | $u$ | Callisto |
| --- | --- | --- | --- | --- | --- |
| 21 Jan | $-3.6$ | $-3.6$ | 7 Feb | $-6.4$ | $-1.4$ |
| 22 Jan | 4.5 | 1.2 | 8 Feb | $-2.3$ | 2.3 |
| 23 Jan | $-6.9$ | 5.4 | 9 Feb | 7.2 | 7.2 |
| 24 Jan | 9.2 | 9.2 | 10 Feb | 10.2 | 10.2 |
| 26 Jan | 12.0 | 12.0 | 11 Feb | 11.9 | 11.9 |
| 27 Jan | 11.2 | 11.2 | 12 Feb | 11.7 | 11.7 |
| 28 Jan | 8.9 | 8.9 | 13 Feb | 10.7 | 10.7 |
| 29 Jan | 5.1 | 5.1 | 15 Feb | $-2.7$ | 2.6 |
| 2 Feb | $-10.5$ | $-10.5$ | 16 Feb | 4.6 | $-1.4$ |
| 3 Feb | $-12.1$ | $-12.1$ | 17 Feb | 6.9 | $-5.1$ |
| 4 Feb | $-11.1$ | $-11.1$ | 20 Feb | $-11.9$ | $-11.9$ |
| 6 Feb | $-6.3$ | $-6.2$ | 21 Feb | $-10.7$ | $-10.7$ |
|  |  |  | 28 Feb | 11.9 | 11.9 |
|  |  |  | 1 Mar | 11.1 | 11.1 |
|  |  |  | 2 Mar | 9.3 | 9.3 |
|  |  |  | 4 Mar | 6.0 | 1.8 |

: A simulated record of 2027 at 15 h UT, not a measurement. $u$: the farthest point from Jupiter, in diameters of Jupiter, east positive. Callisto: the distance of Callisto on the same night, named with a sky chart. {#tbl:nas-lab}

::: safety
Observe at night only. Never point the binoculars at the Sun or near it, not even at sunset: the Sun through binoculars blinds in a moment. Set up before dark on safe, level ground that you know, away from roads and from the edge of water. Go out with another person, use a red torch and watch your step. Do not climb onto a roof or a wall for a better view, and do not leave the tripod where people may trip over it.
:::
:::

## Working the record

Sixteen nights of @tbl:nas-lab have a farthest point at 8 diameters or more, from 24 January to 2 March. On each of them the farthest point is also the distance of Callisto in the last column, so the rule chose right every time. On the other nights the farthest point is Ganymede, Europa, Io, or Callisto inside the cut.

The fit to the 16 points gives
$$
T = \qty{16.594}{d} \pm \qty{0.046}{d}, \qquad \sqrt{A^2 + B^2} = 12.03 \pm 0.08 \text{ diameters},
$$
with a scatter $s = 0.26$ diameters. @fig:nas-lab-record shows the points and the curve. With the names, Callisto counts on all 28 nights, and the fit gives $T = \qty{16.626}{d} \pm \qty{0.024}{d}$. The names let in the points near Jupiter, where Callisto moves fastest across the line of sight. They halve the uncertainty of the period. Galileo had no names to use.

::: figure fig:nas-lab-record {fig=f7-02-lab-record width=1 alt="A graph of the distance east of Jupiter in diameters of Jupiter, from minus 15 to plus 15, against the date, with ticks from 20 January to 1 March. Two dotted horizontal lines lie at plus and minus 8, the lower one labelled 8 diameters. Twenty-eight marks stand for the farthest point on each clear night. Sixteen of them, filled in the accent colour, lie beyond the dotted lines, at 8.9 to 12.1 diameters, alternately east and west. Twelve hollow marks lie between the dotted lines. A solid accent sine curve with a period of about 16.6 days passes through the filled marks. A dashed curve of slightly larger swing, labelled Callisto, runs in step with it."}
The simulated record of @tbl:nas-lab, not a measurement. Marks: the farthest point from Jupiter on each clear night. Filled: the 16 points at 8 diameters or more, taken as the outer moon. Accent curve: the sine of @eq:nas-elongation fitted to them, with $T = \qty{16.594}{d}$. Dashed curve: Callisto from JPL Horizons at 15 h UT [@horizons2026].
:::

The same fit to Callisto from Horizons, at 15 h UT on each of the 44 nights, gives $T = \qty{16.598}{d}$ and an amplitude of 13.18 diameters [@horizons2026]. The simulated period is within a tenth of its uncertainty of it. The amplitude is not: $12.03/13.18 = 0.912$. For the 16 chosen nights, the farthest points divided by the distances of Callisto from Horizons give a mean ratio of 0.913. That is the scale factor of the record, measured as Galileo's 1.342 was, and close to the $1/1.10 = 0.909$ that the model put in. Like his, it changes the amplitude and the scatter but not the period (@sec:nas-moons).

The mean diameter of Jupiter over the 44 nights is $\qty{44.95}{″}$ [@horizons2026]. The amplitude is then $12.03 \times 44.95/60 = 9.01'$, against 9.88′ from Horizons. The scatter is $0.26 \times 44.95/60 = 0.20'$.

## You and Galileo

@tbl:nas-lab-galileo sets the simulated record beside Galileo's numbers. Two things differ. The scales err in opposite directions: Galileo's minutes were too small, so his distances came out too large, while glare makes the diameter too large and your distances too small. Neither error touches the period. The second difference is the scatter. What sets the uncertainty of the period is the scatter as a fraction of the swing, $s$ divided by the amplitude: 0.113 for Galileo and 0.022 for the simulated record. That makes the simulated period more than three times as precise, from fewer points.

| | Galileo, 1610 | Simulated record, 2027 |
| --- | --- | --- |
| points of the outer moon | 27 | 16 |
| elongation period | $\qty{16.613}{d} \pm \qty{0.159}{d}$ | $\qty{16.594}{d} \pm \qty{0.046}{d}$ |
| Horizons, the same weeks | $\qty{16.677}{d}$ | $\qty{16.598}{d}$ |
| scale factor | 1.342 | 0.913 |
| scatter | 1.35′ | 0.20′ |
| scatter over amplitude | 0.113 | 0.022 |

: The outer moon in Galileo's numbers (@sec:nas-moons) and in the simulated record of @tbl:nas-lab [@galilei1892; @horizons2026]. The scale factor is the mean ratio of the chosen distances to those of Callisto from Horizons. {#tbl:nas-lab-galileo}

The scatter of the simulated record comes from the model, 0.3 diameters for one reading. It is not a fact about binoculars. A sketch by eye in poor seeing may scatter twice as much. Galileo's telescope made things look more than twenty times nearer, but his scatter, in true minutes, was about $1.35/1.342 = 1.0'$, five times that of the model. If your own scatter is near 1′, binoculars of ten times did as well as his telescope.

The two periods from Horizons differ: 16.677 days in 1610 and 16.598 days in 2027, while the period of the orbit is 16.690 days [@jplsatelem2026]. The elongation period depends on how fast the line from the Earth to Jupiter turns (@sec:nas-moons). Galileo's uncertainty of 0.159 days hid that effect. An uncertainty of 0.046 days does not, as @exr:nas-lab-line shows.
