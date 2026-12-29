---
title: "Lab: water from a bottle"
---

Make three small holes up the side of a plastic bottle, fill it with water, and let each hole run onto a tray. By @ex:flu-jet, a jet from a hole at the depth $h$ and the height $H$ lands at $R = 2\sqrt{hH}$. A phone films the jets, so you can test this result with a ruler and a video.

## What to measure

The depth $h$ runs from the water level down to the centre of the hole. The height $H$ runs from the centre of the hole down to the floor of the tray, where the jet lands. The range $R$ runs along the tray, from the wall of the bottle below the hole to the centre of the splash.

Take a clear bottle of \qty{1.5}{L}, about \qty{9}{cm} across, with straight sides. The holes are \qty{3.5}{mm} across, at 5, 12 and \qty{19}{cm} above its bottom. A strip of tape marks the water level \qty{24}{cm} above the bottom. So $h$ is 19, 12 and \qty{5}{cm} for the bottom, middle and top holes. The bottle stands on a box \qty{10}{cm} high, so $H$ is 15, 22 and \qty{29}{cm}. Then $2\sqrt{hH}$ gives 33.8, 32.5 and \qty{24.1}{cm}, so every jet lands on a tray \qty{40}{cm} long.

Measure $h$ and $H$ before you fill the bottle. Read $R$ on the video, from a ruler in the tray along the path of the jet. Hold the phone level with the tray, and point it straight across the path of the jet. A phone that looks down at a slant sees the splash against the wrong mark. This error is called parallax.

## The level falls

The cap stays off, so the air presses on the surface with $p_0$, and the level falls as water leaves. The bottom hole has an area of \qty{9.6}{mm^2}, and its jet starts at $\sqrt{2gh} = \qty{1.93}{m/s}$. By @sec:flu-continuity, it lets out at most $Q = Av = \qty{18.6}{cm^3/s}$. The bottle has an area of \qty{63.6}{cm^2}, so the level falls by about \qty{2.9}{mm} each second.

In \qty{5}{s} the level falls by \qty{1.5}{cm}, and $h$ falls from 19 to \qty{17.5}{cm}. The range goes as $\sqrt{h}$, so it falls to 0.96 of its first value. This loss of 4 per cent is as large as the effect that the lab tests. So fill the bottle a little above the mark, and read $R$ in the frame where the surface passes the mark. In that frame, $h$ is the depth that you measured. @fig:flu-torricelli shows this in its moving version: as the level falls, the jet lands closer.

## Why the jets fall short

Real water loses a little energy at a hole, and more at a rough hole. So its speed is a little below $\sqrt{2gh}$, and the jet lands a few per cent short. A slanted hole moves $R$ either way. A jet that leaves the hole aimed a little upwards stays in the air longer and lands further out. For the bottom hole, a slant of \qty{1}{°} up adds about 2 per cent to $R$, and \qty{1}{°} down takes away as much. So make each hole at right angles to the wall, on a straight part of the side.

A hole that is too small gives a thin jet that soon breaks into drops. After the jet breaks up, surface tension slows the drops a little [@lienhard1984, p. 17]. A slow jet from the top hole can also cling to the wall. Both faults shorten $R$.

## The lab

::: lab lab:flu-bottle (Water from a bottle) {kind=home kit=phone}
*Goal.* Measure the range of the jet from each of three holes in a bottle, and compare it with $R = 2\sqrt{hH}$ from @ex:flu-jet.

*Kit.* A clear plastic bottle of \qty{1.5}{L} with straight sides, about \qty{9}{cm} across, with its cap off. A nail of about \qty{3.5}{mm} for the holes, used by an adult. Tape, a marker pen, two rulers and a jug of water. A box about \qty{10}{cm} high, a baking tray at least \qty{40}{cm} long, towels, and a phone that films video.

*Set-up.* An adult makes three holes in a line up the side, at 5, 12 and \qty{19}{cm} above the bottom. Cover each hole with a strip of tape, and put a tape mark \qty{24}{cm} above the bottom. Stand the box on the table against one end of the tray. Put the bottle on the box at its edge, with its wall above the end of the tray and the holes facing along it. Lay a ruler in the tray along the path of the jets, with its zero below the wall, as in @fig:flu-lab-setup. Set the phone level with the tray, about \qty{1}{m} to one side. The bottle, the mark and the ruler must all be in the picture.

::: figure fig:flu-lab-setup {fig=s15-13-lab-setup width=0.9}
The set-up of the lab (not to scale). (a) The side view: the bottle stands on a box at the end of the tray. The jet from the middle hole lands on the ruler. (b) The view from above, with the phone beside the tray. Look at the tape mark on the bottle: the depth $h$ starts there.
:::

*Steps.*

1. Write down your prediction of $R$ for each hole, from $R = 2\sqrt{hH}$.
2. Measure $h$ and $H$ for each hole with the second ruler.
3. Fill the bottle to about \qty{2}{cm} above the mark. Start the video, and pull the tape off the bottom hole.
4. Let the jet run until the level is about \qty{1}{cm} below the mark. Close the hole with a finger, and stop the video.
5. Keep the finger on the hole, fill the bottle again, and do steps 3 and 4 three times in all. Then dry the wall and tape the hole again.
6. Do steps 3 to 5 for the middle hole and for the top hole. Tip the water out of the tray after each hole.
7. On each video, find the frame where the water surface passes the mark. Read $R$ in that frame, at the centre of the splash.
8. Find the mean $R$ for each hole, and its ratio to $2\sqrt{hH}$.

::: safety
Work over a sink or a tray, or outside, and put towels on the floor. Keep the water away from mains electricity: no sockets, chargers or cables nearby. An adult makes the holes. If the adult uses a hot nail, they hold it with pliers, the room has fresh air, and nobody breathes the fumes. Keep the phone dry: put it in a clear plastic bag, or stand it away from the splash.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. As a choice of the model, each jet lands at 0.97 of $2\sqrt{hH}$, a few per cent short. The model adds a random scatter of about \qty{0.4}{cm} to each run, and rounds to \qty{1}{mm}. Your own readings will differ.

| Hole | $h$ (cm) | $H$ (cm) | $R$ in three runs (cm) | Mean $R$ (cm) | $2\sqrt{hH}$ (cm) |
| --- | --- | --- | --- | --- | --- |
| bottom | 19 | 15 | 32.9, 33.1, 32.7 | 32.9 | 33.8 |
| middle | 12 | 22 | 31.9, 30.8, 31.1 | 31.3 | 32.5 |
| top | 5 | 29 | 23.2, 23.5, 23.5 | 23.4 | 24.1 |

: The simulated ranges of the three jets, each read in the frame where the surface passes the mark. {#tbl:flu-lab-readings}

The ratios of the mean $R$ to $2\sqrt{hH}$ are 0.97, 0.96 and 0.97. @fig:flu-lab-plot shows each run against the range from theory.

::: figure fig:flu-lab-plot {fig=s15-13-lab-plot width=0.9}
The simulated ranges of @tbl:flu-lab-readings against $2\sqrt{hH}$. The small dots are the runs, and the short bars are the means. Look at the line where the measured range equals the theory: all three means lie a little below it.
:::

## What the lab shows

The energy balance of @sec:flu-bernoulli explains the result. The water at the level and the water in the jet at the hole both have the pressure $p_0$. So the drop $\rho g h$ in each cubic metre becomes $\frac{1}{2}\rho v^2$, and $v = \sqrt{2gh}$.

Now look at the reading errors. An error of \qty{0.5}{cm} in $R$ is 1.5 per cent of the bottom range. An error of \qty{0.3}{cm} in $h$ is 1.6 per cent of \qty{19}{cm}, and $2\sqrt{hH}$ changes by half that share, 0.8 per cent. In the same way, \qty{0.3}{cm} in $H$ gives 1.0 per cent. Together, the ratio of the bottom hole is good to about 3 per cent, and that of the middle hole to about 4 per cent. The top hole is worst: \qty{0.3}{cm} is 6 per cent of its depth of \qty{5}{cm}, so $2\sqrt{hH}$ changes by 3 per cent. With the errors in $R$ and $H$, its ratio is good only to about 6 per cent.

So the jets reach 96 to 97 per cent of the range from theory, give or take 3 to 6 per cent. The shortfall is about as large as the errors, so one hole cannot prove it. All three holes fall short, though, and this points to a real loss at the holes. The result $R = 2\sqrt{hH}$ holds to within a few per cent.

::: check chk:flu-bottle-lab
1. Why do you take the cap off the bottle before you open a hole?
2. A hole is \qty{10}{cm} below the water mark and \qty{25}{cm} above the tray. Find the speed of its jet and the range from theory.
3. The jet of question 2 lands \qty{30.4}{cm} from the wall. Find the ratio of this range to the range from theory.
4. In a run at the middle hole, $H = \qty{22}{cm}$, and the level falls from \qty{1}{cm} above the mark to \qty{1}{cm} below it. Find the range from theory at the start and at the end of the run.
5. Explain why an error of \qty{3}{mm} in $h$ matters more for the top hole than for the bottom hole.
:::
