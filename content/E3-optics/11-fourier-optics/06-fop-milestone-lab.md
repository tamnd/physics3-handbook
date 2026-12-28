---
title: "Lab: patterns against transforms"
---

This chapter claims that a pattern is the square of a transform, $|T|^2$. Chapter 10 tested where the dark gaps of a slit lie (@sec:dif-hair-lab). Does the shape of the pattern follow $|T|^2$ as well, between the gaps? This lab measures the heights of the bands of a slit from a phone photo. It then checks the dots of a grating, and the dots of a mesh in the focal plane of a pair of reading glasses. The tables of this section show simulated readings, not a measurement, and @fig:fop-lab-setup shows the set-up.

::: figure fig:fop-lab-setup {fig=e3-11-lab-setup width=1}
The set-up, not to scale. (a) Seen from above: a laser pointer, a slit of two razor blades, and a sheet of paper on a wall a distance $L$ away. A ruler is taped below the pattern. A phone on a stack of books photographs the paper from beside the beam. (b) The mesh: the gauze of a tea strainer against one lens of a pair of reading glasses. A sheet of paper stands in the focal plane of the lens, a distance $f$ behind it.
:::

## The model

For a slit of width $a$, @eq:fop-slit and @eq:fop-wall give the irradiance on the wall:
$$ \frac{I}{I_0} = \left(\frac{\sin(\pi aX/\lambda L)}{\pi aX/\lambda L}\right)^2 . $$
Its side bands have their tops at the heights 0.047, 0.016 and 0.008 of the centre. They lie close to $X = 1.43$, 2.46 and 3.47 times $\lambda L/a$ from the centre.

A phone does not store the irradiance. It stores a pixel value $p$ from 0 to 255, coded so that dark tones get more of the values. In the common code of phones, the irradiance is close to $(p/255)^{2.2}$, in units of a white pixel. So a pixel of 128 has 0.22 of the irradiance of a white one, not one half. Subtract the dark value of the room, measured in the same way, before you divide by the centre.

The grating sends its dots to the angles $\sin\theta = m\lambda/d$. On the wall the two dots of order $m$ lie $2X = 2L\tan\theta$ apart. For the mesh, the reading glasses act as the lens of @sec:fop-lens. Glasses of $+2.0$ dioptres have $f = \qty{0.50}{m}$. A gauze with openings \qty{0.25}{mm} apart then gives dots $\lambda f/d = \qty{1.30}{mm}$ apart in the focal plane.

::: lab lab:fop-patterns (Patterns against transforms) {kind=home kit=optics}
*Goal.* Photograph the pattern of a slit, and compare the heights of its bands with $|T|^2$. Measure the dots of a grating, and find its period. Find the period of a gauze from its dots in the focal plane of a lens.

*Kit.* A red laser pointer of class 2, below 1 mW, with the wavelength \qty{650}{nm} on its label. Two razor blades and a sheet of printer paper, for a slit as in @sec:dif-hair-lab. A card with a hole about \qty{10}{mm} across, and tape. A grating slide with 100 lines per millimetre. A pair of reading glasses of $+2.0$ dioptres. A tea strainer with a fine gauze. A phone that can lock its exposure, and a free image program, such as ImageJ. A tape measure, a ruler with millimetres, sheets of A4 paper and some books as stands.

*Steps.*

1. Make the slit of razor blades on the card, with one sheet of paper as the spacer. Set it \qty{2.00}{m} from a sheet of paper on the wall, with the beam at right angles to it.
2. Tape the ruler on the wall a little below the pattern. Darken the room.
3. Put the phone on books beside the beam, and aim it square at the paper. Turn off its flash and its high dynamic range mode. Lower the exposure until no pixel of the centre is white.
4. Take the photo. Take a second photo with the laser off, for the dark value.
5. In the image program, draw a line along the middle of the pattern and read the pixel values along it. Use the ruler in the photo to turn pixels into millimetres.
6. Convert each value with $(p/255)^{2.2}$, subtract the dark value, and divide by the centre. Compare the tops of the bands with the model.
7. Put the grating in the beam, \qty{1.00}{m} from the wall. Tape two A4 sheets side by side, each with its long side level, which gives \qty{594}{mm}. Mark the dots, and measure $2X$ for each order.
8. Hold the reading glasses in the beam, with the gauze flat against one lens. Find the distance where a sheet of paper shows the smallest dots. Measure that distance, and the width of ten gaps between the dots.
9. Point the glasses at a window across the room, and move the paper until it shows a sharp image of the window. That distance is $f$. Count the openings of the gauze over \qty{10}{mm} with a magnifier.

::: safety
The laser is a red pointer of class 2, below 1 mW. Never look into the beam or along it, and never at its reflection from the glasses, the grating or the phone. Keep the beam below the height of the eyes, and turn the laser off when you move anything. Razor blades cut. Hold them by their backs, and tape their edges when the lab is over. Never focus the Sun with the glasses.
:::
:::

## The analysis

*Simulated readings.* The values of @tbl:fop-lab-slit and @tbl:fop-lab-grating are simulated, not a measurement. They come from the exact patterns of a slit \qty{102}{\micro m} wide and a grating of 100 lines per millimetre, at \qty{650}{nm}. Errors of the size that a careful home run gives were added. Make your own run and use your own numbers.

| Band | Centre | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| $X$ (mm) | 0 | 18 | 31 | 44 |
| Pixel value $p$ | 246 | 60 | 40 | 28 |
| Raw ratio to the centre | 1 | 0.24 | 0.16 | 0.11 |
| $I/I_0$, from $(p/255)^{2.2}$ | 1 | 0.044 | 0.018 | 0.008 |
| $I/I_0$, model | 1 | 0.047 | 0.016 | 0.008 |

: Simulated tops of the bands of a slit on a wall \qty{2.00}{m} away, read from one photo. The dark value of the room is $p = 8$. {#tbl:fop-lab-slit}

The raw pixel values say that the first band has a quarter of the light of the centre. After the conversion it has 0.044, close to the model (@fig:fop-lab-profile). The tops lie at 18, 31 and \qty{44}{mm}. With $\lambda L/a = \qty{12.7}{mm}$, the model puts them at 18.2, 31.3 and \qty{44.2}{mm}. The gaps of the photo give a straight line with the slope \qty{25.5}{mm}, as in @sec:dif-hair-lab, and so $a = \qty{102}{\micro m}$.

::: figure fig:fop-lab-profile {fig=e3-11-lab-profile width=1}
The profile of a slit from the simulated photo of @tbl:fop-lab-slit, not a measurement. (a) The pixel values along the pattern, as the phone stores them. (b) The same values converted to irradiance, in units of the centre, against the model $|T|^2$ for a slit \qty{102}{\micro m} wide (line). The vertical axis of (b) stops at 0.06, so that the side bands show.
:::

| Order $m$ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| $2X$ (mm) | 130 | 263 | 397 |
| $d$ (\unit{\micro m}) | 10.02 | 9.97 | 10.02 |

: Simulated distances between the two dots of order $m$ of a grating \qty{1.00}{m} from the wall, and the period from $d = m\lambda/\sin\theta$ with $\tan\theta = X/L$. {#tbl:fop-lab-grating}

The three orders of @tbl:fop-lab-grating agree on $d = \qty{10.00}{\micro m}$ within 0.3 percent. That is 100 lines per millimetre. The mesh gave the smallest dots \qty{0.50}{m} behind the glasses, where the window also came sharp. Ten gaps between the dots spanned \qty{13.2}{mm}. So the dots lie \qty{1.32}{mm} apart, and the gauze has the period
$$ d = \frac{\lambda f}{\qty{1.32}{mm}} = \frac{650 \times 10^{-9}\,\mathrm{m} \times 0.50\,\mathrm{m}}{1.32 \times 10^{-3}\,\mathrm{m}} = \qty{0.246}{mm} . $$
The count gave 40 openings in \qty{10}{mm}, or \qty{0.25}{mm}. On a wall \qty{2.0}{m} away without the glasses, the dots would lie \qty{5.2}{mm} apart. The lens brings the far pattern to \qty{0.50}{m}, as @sec:fop-lens says.

*Uncertainty.* The largest doubt is the code of the phone. The power 2.2 is close to the common code, but a phone may also bend its tones to please the eye. Test it: take two photos with exposure times that differ by a factor of 2. After the conversion, every value should double. The tops of the bands are read to about one pixel value, which is 5 percent for the third band. The wavelength on the label may be off by \qty{5}{nm}, or 0.8 percent, and this enters $a$, $d$ and the gauze alike. The focal length of the glasses, found from the window, is good to about \qty{1}{cm}, or 2 percent.

*Going further.* Photograph the pattern of a hair, as in @sec:dif-hair-lab. Outside its bright centre, its bands should follow the same curve as a slit of the same width (@sec:dif-babinet). Then stand the gauze \qty{0.625}{m} in front of the glasses, so that they form its image on a wall \qty{2.0}{m} beyond the focal plane. Let only the middle row of dots through a slot of two strips of paper, and watch the image (@exr:fop-lab-mesh).
