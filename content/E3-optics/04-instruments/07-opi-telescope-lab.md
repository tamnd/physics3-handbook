---
title: "Lab: a telescope from two lenses"
---

This lab builds the refracting telescope of @sec:opi-telescope from the two lenses of the kit and a ruler. You measure its angular magnification in two ways. First you compare the bricks of a far wall seen with both eyes, one through the telescope and one without it. Then you catch the exit pupil on a card and compare its width with the width of the objective. Both results are compared with $f_\mathrm{o}/f_\mathrm{e}$ from the focal lengths of the lab of @sec:lns-torch-lab. @fig:opi-lab-setup shows the set-up. The tables and the graphs of this section show simulated readings, not a measurement.

::: figure fig:opi-lab-setup {fig=e3-04-lab-setup width=1}
The set-up seen from the side, not to scale. The weaker lens, the objective, stands at the zero of a ruler on a board. The stronger lens, the eyepiece, stands about \qty{128}{mm} behind it, and the eye looks through it at a brick wall at least \qty{20}{m} away. For the second part, a white card behind the eyepiece catches the exit pupil, a small bright disc.
:::

## The two measurements

By @eq:opi-telescope the angular magnification is $-f_\mathrm{o}/f_\mathrm{e}$. With the lenses of the kit, of about \qty{100}{mm} and \qty{25}{mm}, it is about $-4$. A wall at \qty{25}{m} is not at infinity, so the objective makes its image a little beyond its focal plane, $s_\mathrm{i} = 1/(1/f_\mathrm{o} - 1/s_\mathrm{o})$ behind it. The lenses then stand $s_\mathrm{i} + f_\mathrm{e}$ apart for a relaxed eye. The angles still grow by $f_\mathrm{o}/f_\mathrm{e}$ to within 0.5 per cent.

When you look with both eyes, the brain lays the two views on top of each other. One brick course seen through the telescope then covers about four courses seen with the bare eye (@fig:opi-lab-wall). This count is the angular magnification, without any distance to measure.

The second method uses @eq:opi-exit-pupil. The eyepiece makes a real image of the objective, the exit pupil, a little behind itself. Its diameter is $D_\mathrm{ep} = D/|M_\mathrm{A}|$, so a ruler on the objective and on the exit pupil gives $|M_\mathrm{A}| = D/D_\mathrm{ep}$.

::: lab lab:opi-two-lens-telescope (A telescope from two lenses) {kind=home kit=optics}
*Goal.* Build a telescope from the two lenses of the kit. Measure its angular magnification from the bricks of a far wall and from the width of the exit pupil. Compare both with $f_\mathrm{o}/f_\mathrm{e}$.

*Kit.* The two lenses of the kit, of about \qty{100}{mm} and \qty{25}{mm}, with the focal lengths that you found in the lab of @sec:lns-torch-lab. A ruler of \qty{30}{cm} taped to a narrow board, and two clips or lumps of modelling clay. A white card with a millimetre scale printed on it. A window or a garden with a view of a brick wall at least \qty{20}{m} away.

*Steps.*

1. Fix the weaker lens upright at the zero of the ruler with clay. Fix the stronger lens about $f_\mathrm{o} + f_\mathrm{e}$ behind it, with its centre on the same line.
2. Rest the board on a table or a windowsill so that it stays still. Look through the stronger lens at the wall. Slide the stronger lens until the bricks look sharp with a relaxed eye. Read the distance between the lenses.
3. Note how the wall looks: upright or upside down, and the same way round or reversed.
4. Keep both eyes open, one at the eyepiece and the other beside the board. Let the two views of the wall lie on top of each other. Count how many bare courses of bricks fit beside two courses seen through the telescope. Estimate tenths of a course. Do this five times, and look away between the counts.
5. Measure the width $D$ of the clear glass of the objective.
6. Point the telescope at a bright cloud or at the sky far from the Sun. Hold the card behind the eyepiece and move it until the bright disc on it is smallest and sharpest. Read its diameter on the printed scale and its distance from the eyepiece. Do this five times.

::: safety
Never point the telescope at the Sun, and never look through it or through a lens at the Sun. It focuses sunlight into the eye and burns the retina in a moment, with no pain. Do the lab with the Sun behind you or with the sky overcast, and check where the Sun is before step 6. A lens in sunlight can also burn skin and set paper on fire. So keep the lenses in their box when you do not use them, and never leave the telescope on a windowsill. Do not walk while you look through the telescope.
:::
:::

## The analysis

*Simulated readings.* The readings in this section are simulated readings, not a measurement. They were computed for the lenses of the lab of @sec:lns-torch-lab, with $f_\mathrm{o} = \qty{101.8}{mm}$, $f_\mathrm{e} = \qty{25.9}{mm}$, an objective \qty{40.0}{mm} wide and a wall at \qty{25}{m}. A random error of 0.2 course was added to each count and of \qty{0.3}{mm} to each width, and the widths were rounded to \qty{0.5}{mm}. Make your own runs and use your own numbers.

The bricks looked sharp with the lenses \qty{128}{mm} apart, as $s_\mathrm{i} + f_\mathrm{e} = 102.2 + 25.9 = \qty{128.1}{mm}$ predicts. The wall was upside down and reversed left to right, turned through half a circle.

| Count | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| bare courses beside two courses | 7.6 | 8.1 | 7.8 | 8.0 | 7.9 |
| exit pupil $D_\mathrm{ep}$ (mm) | 10.5 | 10.0 | 10.0 | 10.5 | 10.0 |

The five counts have the mean 7.88 and the standard deviation 0.19, so the standard error is $0.19/\sqrt{5} \approx 0.09$. Two telescope courses cover $7.88 \pm 0.09$ bare courses, so
$$ |M_\mathrm{A}| = 3.94 \pm 0.04 . $$
The exit pupil had the mean width $10.2 \pm \qty{0.1}{mm}$ and lay about \qty{32}{mm} behind the eyepiece. The thin lens equation puts it \qty{32.5}{mm} behind. With $D = 40.0 \pm \qty{0.5}{mm}$,
$$ |M_\mathrm{A}| = \frac{D}{D_\mathrm{ep}} = \frac{40.0}{10.2} = 3.92 \pm 0.07 . $$
The focal lengths give $f_\mathrm{o}/f_\mathrm{e} = 101.8/25.9 = 3.93$. The focal length of the eyepiece is uncertain by \qty{0.5}{mm}, or 2 per cent, so this value is $3.93 \pm 0.08$. The three values agree within their errors (@fig:opi-lab-record).

::: figure fig:opi-lab-wall {fig=e3-04-lab-wall width=0.8}
Simulated view, not a photo. What the two eyes see when the views lie on top of each other. The bare eye sees small bricks. In the circle of the telescope the bricks are about four times taller and upside down. The scale on the left counts the bare courses beside two courses of the telescope.
:::

::: figure fig:opi-lab-record {fig=e3-04-lab-record width=1}
Simulated readings of the lab, not a measurement. The angular magnification from the five counts of bricks, from the five widths of the exit pupil and from the focal lengths. Each has its mean and its error bar. The grey band is $f_\mathrm{o}/f_\mathrm{e} = 3.93 \pm 0.08$.
:::

The exit pupil, \qty{10}{mm} wide, is wider than the pupil of the eye by day, about \qty{3}{mm}. So in this telescope the pupil of the eye becomes the aperture stop, as for the binoculars of @ex:opi-binoculars. The eye uses only a central part of the objective, about $3 \times 3.9 = \qty{12}{mm}$ wide.

## The uncertainty

The count of the bricks depends on how still the two views lie. The eyes move a little, and the brain does not always fuse the views at once, so take each count with a relaxed gaze. The mortar lines are easier to count than the bricks. A wall of large panels or a fence with even posts works as well. The width of the exit pupil is hard to read, because the edge of the disc is soft. The lens of \qty{25}{mm} has a short focal length for its width, so its aberrations soften that edge further (@sec:lns-aberrations). Read the width at the middle of the soft edge, on both sides of the disc.

::: check chk:opi-telescope-lab
1. Why is the distance between the lenses a little more than $f_\mathrm{o} + f_\mathrm{e}$ for a wall at \qty{25}{m}?
2. Two courses through the telescope cover 7.88 bare courses. Find $|M_\mathrm{A}|$.
3. An objective \qty{40}{mm} wide gives an exit pupil \qty{10}{mm} wide. Find $|M_\mathrm{A}|$.
4. Why does the telescope of the lab show the wall upside down?
:::
