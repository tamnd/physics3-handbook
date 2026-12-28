---
title: "Lab: the width of a hair"
---

A hair is too thin for a ruler, and a school micrometer reads only to \qty{0.01}{mm}. The pattern of a hair in a laser beam does far better. By @sec:dif-babinet its gaps lie $\lambda L/a$ apart, so a tape measure on the wall gives the width $a$. This lab measures a hair and a slit of two razor blades in this way, with ten gaps on each side. The tables of this section show simulated readings, not a measurement, and @fig:dif-lab-setup shows the set-up.

::: figure fig:dif-lab-setup {fig=e3-10-lab-setup width=1}
The set-up seen from above, not to scale. The beam of a laser pointer meets a hair taped across a hole in a card. On a sheet of paper on a wall, a distance $L$ from the hair, the pattern runs at right angles to the hair. The gaps of order $m$ on the left and on the right lie the distance $D_m$ apart. A beam stop on a glass plate keeps the direct beam off the paper.
:::

## The model

The gaps of a hair lie at the heights $y_m = m\lambda L/a$ of @eq:dif-hair-zeros, on both sides of the centre. The direct beam hides the centre, so measure across it. The gaps of order $m$ on the left and on the right lie the distance $D_m = 2y_m$ apart:
$$ D_m = \frac{2\lambda L}{a}\,m . $$
So $D_m$ grows in proportion to $m$, with the slope $s = 2\lambda L/a$. A straight line through the ten points gives the slope, and the width is
$$ a = \frac{2\lambda L}{s} . $$ {#eq:dif-lab-width}
A line through many points is better than one gap. It averages the errors of the marks, and a wrong centre or a shifted tape does not change its slope.

A slit of two razor blades gives the same pattern, by @sec:dif-slit, with its zeros at the same places. So the same steps measure the slit. A sheet of printer paper sets the gap between the blades. A ream of 500 sheets of common office paper is about \qty{50}{mm} thick, so one sheet is about \qty{0.10}{mm}.

How far out can you go? At \qty{2.00}{m} a hair \qty{74}{\micro m} thick puts its tenth gap \qty{176}{mm} from the centre, at the angle $\theta = 0.088$. There $\sin\theta$ and $\tan\theta$ differ by 0.4 percent. The bands are faint so far out, so the room must be dark.

::: lab lab:dif-hair-width (The width of a hair) {kind=home kit=optics}
*Goal.* Shine a laser on a hair. Measure the distances between the gaps of the same order on the two sides of its pattern, for the orders 1 to 10. Plot them against the order, and find the width of the hair from the slope with @eq:dif-lab-width. Do the same for a slit of two razor blades.

*Kit.* A red laser pointer of class 2, with a power below 1 mW and the wavelength \qty{650}{nm} on its label. A hair, about \qty{10}{cm} long. Two new razor blades with one edge each, and a sheet of printer paper. A card about \qty{10}{cm} square with a hole about \qty{10}{mm} across in its middle, and some tape. A tape measure of \qty{3}{m}, a ruler, a pencil, four sheets of white paper and some books as stands. A small piece of black tape on a glass plate, such as a picture frame, as a beam stop. A dark room with a bare wall.

*Steps.*

1. Tape the hair across the hole in the card, pulled straight. Stand the card upright on a table.
2. Put the laser on books about \qty{10}{cm} behind the card, so that its beam meets the hair. Tape the laser down.
3. Tape two sheets of white paper together, side by side, and tape them to the wall. The pattern is wider than one sheet. Measure the distance $L = \qty{2.00}{m}$ from the hair to the paper with the tape, and move the table until it fits.
4. Darken the room. Turn the card until the row of spots on the paper lies level. Stand the beam stop in front of the wall, so that the tape covers the direct beam.
5. Mark the middle of each dark gap with the pencil, ten on each side. Count the gaps outwards from the centre on both sides.
6. Take the paper down. With the tape measure, find $D_m$, the distance between the two marks of order $m$, for $m = 1$ to 10.
7. Lay the two razor blades on the card on either side of the hole, with their edges facing. Put a strip of the printer paper between the edges, push the blades against it, and tape them down. Pull the paper out. Repeat steps 3 to 6 with new paper.

::: safety
The laser is a red pointer of class 2, below 1 mW. Never look into the beam, and look at the paper only when the direct beam falls on the beam stop. Keep the beam below the height of the eyes, and turn the laser off when you move anything. Razor blades cut. Hold them by their backs, tape their edges when the lab is over, and keep them from children.
:::
:::

## The analysis

*Simulated readings.* The distances of @tbl:dif-lab-gaps are simulated, not a measurement. They come from the exact angles $\sin\theta = m\lambda/a$, with $y_m = L\tan\theta$, for a hair \qty{74}{\micro m} thick and a slit \qty{100}{\micro m} wide. Errors of about \qty{1}{mm} were added, and the distances rounded to whole millimetres. Make your own run and use your own numbers.

| $m$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $D_m$, hair (mm) | 35 | 72 | 105 | 142 | 176 | 211 | 248 | 282 | 317 | 353 |
| $D_m$, slit (mm) | 25 | 51 | 79 | 102 | 130 | 154 | 183 | 208 | 236 | 260 |

: Simulated distances between the gaps of order $m$ on the two sides of the pattern. The wall is at $L = \qty{2.00}{m}$, and the light has \qty{650}{nm}. {#tbl:dif-lab-gaps}

The points of the hair lie on a straight line through the origin, as the model says (@fig:dif-lab-gaps (b)). A line fitted to the ten points has the slope $s = \qty{35.24}{mm}$, with an error of \qty{0.09}{mm}. It meets $m = 0$ at \qty{0.3}{mm}, close to zero. Then @eq:dif-lab-width gives
$$ a = \frac{2 \times 650 \times 10^{-9}\,\mathrm{m} \times 2.00\,\mathrm{m}}{35.24 \times 10^{-3}\,\mathrm{m}} = \qty{73.8}{\micro m} . $$
The slit gives the slope \qty{26.19}{mm}, with an error of \qty{0.14}{mm}, and the width \qty{99.3}{\micro m}. That is the thickness of one sheet of paper.

::: figure fig:dif-lab-gaps {fig=e3-10-lab-gaps width=1}
The width of a hair, from the simulated readings of @tbl:dif-lab-gaps, not a measurement. (a) The pattern of a hair \qty{74}{\micro m} thick on a wall \qty{2.00}{m} away, computed, with the gaps numbered and the direct beam stopped. (b) The distance $D_m$ between the gaps of order $m$ against $m$, for the hair (dots) and the slit (squares), with the fitted lines.
:::

*Uncertainty.* The fit gives the slope to 0.3 percent. The label of the pointer gives \qty{650}{nm}, but the true wavelength may differ by about \qty{5}{nm}, which is 0.8 percent. An error of \qty{1}{cm} in $L$ adds 0.5 percent. Together these give $a = 73.8 \pm \qty{0.7}{\micro m}$. The line also uses $\tan\theta \approx \sin\theta$, which makes the outer points a little too far apart. This makes the slope 0.4 percent too large, and the width 0.4 percent too small. A hair is not exactly round, and its width changes along its length. Measure at two more places along the hair, and on a second hair from the same head, to see how much.

*Against a survey.* Loussouarn and co-workers measured the hair of 823 young adults from many countries [@loussouarn2016]. The typical width ranged from $69 \pm \qty{8}{\micro m}$ in a French group to $89 \pm \qty{7}{\micro m}$ in a Chinese group. The simulated hair of \qty{73.8}{\micro m} lies in this range. A micrometer that reads to \qty{0.01}{mm} would give 0.07 or \qty{0.08}{mm}, ten times less sharp than the laser.

*Going further.* Measure the hair of each person in your home, and compare them with the survey. Measure a thin wire or a fishing line, and compare with the width on its label. Use two sheets of paper as the spacer of the slit, and check that the slope halves (@exr:dif-lab-slit).
