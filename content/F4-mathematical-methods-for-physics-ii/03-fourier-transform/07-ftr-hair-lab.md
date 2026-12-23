---
title: "Lab: the width of a hair"
---

The opening asked what the row of spots behind a hair can tell. One answer is the width of the hair. This lab measures it from the spacing of the dark spots, with a pointer, a tape measure and a sheet of paper. By @eq:ftr-slit and Babinet's principle of @sec:ftr-diffraction, the dark spots lie at
$$ y_n = n\,\frac{\lambda L}{d} , \qquad n = \pm 1, \pm 2, \dots , $$ {#eq:ftr-hair-spots}
if the wall is in the far field and the angles are small. The slope of $y_n$ against $n$ gives $d$, and a second distance $L$ tests the rule itself.

## The lab

::: lab lab:ftr-hair (The width of a hair from its diffraction pattern) {kind=home kit=optics}
*Goal.* Measure the positions of the dark spots behind a hair at two distances from the wall. Find the width of the hair from the slope of a straight line, and test that the spacing grows in proportion to $L$.

*Kit.* A red laser pointer of class 2, below \qty{1}{mW}, with its wavelength on the label. A hair. A card with a hole about \qty{5}{mm} wide and tape. Books or a clamp to hold the pointer and the card still. A sheet of white paper taped to a wall, a sharp pencil and a ruler with millimetres. A tape measure.

*Set-up.* Tape the hair across the hole in the card, pulled straight. Fix the pointer so that its beam crosses the hair at right angles and meets the wall square on, as in panel (a) of @fig:ftr-opening. Put the card \qty{1.500}{m} from the paper, measured from the hair to the wall.

*Steps.*

1. Before you start, write down your prediction: if the dark spots are \qty{13.5}{mm} apart at \qty{1.5}{m}, how far apart are they at \qty{2.5}{m}?
2. Darken the room. Mark the middle of each dark spot on the paper, six on each side of the centre.
3. Take the paper down and measure each mark from the middle of the bright spot, to \qty{1}{mm}, with the signs of the two sides.
4. Move the card to \qty{2.500}{m} from the wall, and repeat steps 2 and 3 on a new sheet.
5. For each distance, fit a straight line $y_n = a + bn$ by least squares, as in F2. Find the standard uncertainty of the slope $b$ from the scatter of the points about the line.
6. Compute $d = \lambda L/b$ for each distance. Take the uncertainty of $\lambda$ from the label, or \qty{10}{nm} if the label gives none, and that of $L$ as \qty{5}{mm}.
7. Compare the ratio of the two slopes with the ratio of the two distances.

::: safety
A pointer of class 2 is safe for a short glance only because the eye blinks. Never look into the beam or at its reflection from a mirror, a glass or a watch. Never point it at a person, an animal or a car. Keep shiny objects out of the path. Children do this lab with an adult, who holds the pointer.
:::
:::

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It used a hair of width \qty{72}{\mu m} and the wavelength \qty{650}{nm}. Each mark scatters by \qty{0.6}{mm}, the centre is misjudged by \qty{0.8}{mm}, and each reading is rounded to \qty{1}{mm}.

| $n$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y_n$ at \qty{1.500}{m} (mm) | $-81$ | $-67$ | $-54$ | $-40$ | $-27$ | $-13$ | 15 | 28 | 42 | 55 | 69 | 82 |
| $y_n$ at \qty{2.500}{m} (mm) | $-136$ | $-112$ | $-89$ | $-67$ | $-45$ | $-23$ | 23 | 46 | 69 | 91 | 114 | 136 |

The fits give the slopes $b = \qty{13.615}{mm}$ with the standard uncertainty \qty{0.027}{mm} at \qty{1.500}{m}, and $b = \qty{22.626}{mm}$ with \qty{0.044}{mm} at \qty{2.500}{m} (@fig:ftr-hair-lab). The points scatter about the lines by \qty{0.36}{mm} and \qty{0.59}{mm}, and the intercepts are \qty{0.75}{mm} and \qty{0.58}{mm}.

::: figure fig:ftr-hair-lab {fig=f4-03-hair-lab width=1}
The simulated readings of the lab. (a) The positions $y_n$ of the dark spots against $n$, at \qty{1.500}{m} (ink, open circles) and at \qty{2.500}{m} (accent, dots), with the fitted lines. (b) The residuals $y_n - a - bn$ in millimetres, with the same marks; the grey band is the rounding of $\pm\qty{0.5}{mm}$.
:::

At \qty{2.500}{m},
$$ d = \frac{\lambda L}{b} = \frac{\qty{650e-9}{m} \times \qty{2.500}{m}}{\qty{22.626e-3}{m}} = \qty{71.82}{\mu m} . $$
The relative standard uncertainties are $0.0019$ from the slope, $0.0020$ from $L$ and $0.0154$ from $\lambda$. Added in quadrature they give $0.0156$, so $d = \qty{71.8}{\mu m}$ with the standard uncertainty \qty{1.1}{\mu m}. At \qty{1.500}{m} the same steps give \qty{71.6}{\mu m}, with \qty{1.1}{\mu m} too.

## What the lab shows

The ratio of the slopes, $22.626/13.615 = 1.6618$, differs by $0.29\,\%$ from the ratio of the distances, $2.500/1.500 = 1.6667$. The wavelength cancels in the ratio, so its uncertainty comes only from the slopes and the distances: $0.48\,\%$ in all. The spacing grows in proportion to $L$ within the uncertainty, as the far field @eq:ftr-fraunhofer says. The wall at \qty{1.5}{m} is some 190 times $d^2/\lambda = \qty{7.9}{mm}$, so both distances are far.

The width of the hair is known to $1.6\,\%$, and almost all of it comes from the wavelength on the label. A pointer of \qty{650}{nm} may be off by \qty{10}{nm}, and nothing in the pattern can tell. A wavelength measured with a grating of known spacing would bring the uncertainty down to that of the fit and of $L$, near $0.3\,\%$. The intercepts show where the eye put the centre, less than a millimetre off, and the fit does not care.

Two effects can bias the result. The first is a wall that is not square to the beam. Suppose it is turned by the angle $\alpha$ about a line along the hair. A ray at the angle $\theta$ then meets the wall at the distance $y = L\sin\theta/\cos(\theta - \alpha)$ from the centre, measured along the wall. For small $\theta$ this is $y \approx L\theta/\cos\alpha$, so the slope grows by $1/\cos\alpha$ and the width comes out too small by $\cos\alpha$, $1\,\%$ at $\alpha = 8^\circ$. The next term puts the spots on one side farther apart than on the other, and the residuals bend into a curve. A tilt of the hair does no such harm. A round hair casts a shadow of the width $d$ at any tilt, and the row of spots only bends into a shallow curve. The second effect is the shape of the hair, which is not a flat strip but a cylinder, and some light passes through it. That light adds a weak pattern of its own, which matters most at large angles. At the small angles of this lab the strip is a good model.

::: check chk:ftr-hair-lab
1. Why does the width of the hair not depend on where the centre of the pattern is put?
2. The pointer has the wavelength \qty{635}{nm}, not \qty{650}{nm}. How does the width of the hair change?
3. How far apart are the dark spots of the same hair at \qty{4.0}{m}?
:::
