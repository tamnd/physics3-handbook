---
title: "Lab: a potential on paper"
---

The potential of a line charge and of a coaxial cable is the real part of a multiple of $\ln z$ (@sec:anf-potentials, @sec:anf-edges). This lab makes such a potential on a sheet of paper. A layer of pencil graphite conducts. When a steady current flows in a thin uniform layer, the current density is in proportion to the field and no charge piles up in the layer, so the potential in it solves the Laplace equation of the plane, as in the salt-water tray of E1. With a disc of foil at the centre of a shaded circle and a ring of foil round its edge, the potential between them should be $A + B\ln r$, a straight line against $\ln r$ (@fig:anf-lab).

::: lab lab:anf-graphite-potential (A potential on paper) {kind=home kit=maker}
*Goal.* Read the potential of a shaded sheet between a central disc and an outer ring at twenty points, plot it against $\ln r$, and compare the slope with the one that the readings at the two electrodes predict.

*Kit.* A soft pencil (6B to 8B), a sheet of smooth white paper, kitchen aluminium foil, a compass, a ruler, scissors, a 9 V battery with a clip, two leads with crocodile clips, and a multimeter on its range of 20 V DC.

*Steps.*

1. Draw a circle of radius \qty{5.5}{cm} with the compass and shade it evenly with the pencil, in several layers and in several directions, until the surface is grey and shiny all over.
2. Cut a disc of foil of radius \qty{0.50}{cm} and a ring of foil with the inner radius \qty{5.0}{cm} and the outer radius \qty{6.0}{cm}. Lay the disc at the centre and the ring round the edge, and press them flat with a book, leaving the parts where you will clip and probe uncovered. The ring overlaps the shading by \qty{0.5}{cm}.
3. With the compass point at the centre, mark small dots at $r = 1.0$, $1.5$, $2.0$, $3.0$ and \qty{4.0}{cm} on four rays at right angles: to the right, up, to the left and down.
4. Clip the $+$ lead of the battery to the disc and the $-$ lead to the ring. Clip the COM lead of the meter to the ring.
5. Touch the probe to the graphite next to the edge of the disc and next to the inner edge of the ring, and write down the readings $V_a$ and $V_b$.
6. Touch the probe to each of the twenty dots, upright and with a light pressure, and write down the readings.
7. Plot the readings against $\ln(r/\qty{1}{cm})$, fit a straight line, and compare its slope with $-(V_a - V_b)/\ln(b/a)$.

::: safety
Use only a 9 V battery, never a mains adapter. Do not let the clips of the battery touch each other or the same piece of foil: that shorts the battery, and it gets hot. Unclip the battery when you are not reading.
:::
:::

::: figure fig:anf-lab {fig=f4-01-lab width=1}
(a) The sheet seen from above: the shaded circle, the foil disc at the centre ($+$) and the foil ring round the edge ($-$), and the twenty points of step 3 on four rays. (b) The simulated readings against $\ln(r/\qty{1}{cm})$ (dots), the least-squares line (accent), and the line through the readings $V_a = \qty{7.84}{V}$ at $r = a$ and $V_b = \qty{0.62}{V}$ at $r = b$ (dashed). The two lines nearly coincide.
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. They were computed from $V = V_b + (V_a - V_b)\ln(b/r)/\ln(b/a)$ with $a = \qty{0.50}{cm}$, $b = \qty{5.0}{cm}$, $V_a = \qty{7.84}{V}$ and $V_b = \qty{0.62}{V}$, a shading slightly darker on the right that adds up to \qty{0.08}{V} on the right and takes it off on the left, a random error of \qty{0.3}{mm} in the place of the probe and \qty{0.01}{V} in the reading, rounded to \qty{0.01}{V}. The readings next to the foil are below \qty{9}{V} and above \qty{0}{V}: the battery, the clips and the contact between foil and graphite take part of the voltage. Make your own sheet and use your own numbers.

| $r$ (\unit{cm}) | right (\unit{V}) | up (\unit{V}) | left (\unit{V}) | down (\unit{V}) |
| --- | --- | --- | --- | --- |
| 1.0 | 5.74 | 5.77 | 5.62 | 5.49 |
| 1.5 | 4.48 | 4.32 | 4.27 | 4.41 |
| 2.0 | 3.62 | 3.57 | 3.42 | 3.48 |
| 3.0 | 2.28 | 2.19 | 2.16 | 2.22 |
| 4.0 | 1.39 | 1.38 | 1.28 | 1.31 |

*The fit.* The least-squares line through the twenty points [@taylor1997] is $V = A + B\ln(r/\qty{1}{cm})$ with $A = \qty{5.652(33)}{V}$ and $B = \qty{-3.114(37)}{V}$, and the points scatter about it by \qty{0.082}{V}. The two readings at the electrodes predict the slope $-(V_a - V_b)/\ln(b/a) = -\qty{7.22}{V}/\ln 10 = \qty{-3.1356}{V}$. The fitted slope differs from it by \qty{0.021}{V}, 0.56 times its uncertainty: the readings agree with a potential that is linear in $\ln r$. The line gives \qty{7.811}{V} at $r = a$ and \qty{0.640}{V} at $r = b$, close to the readings there.

*What the lab shows.* The equipotentials of the sheet are circles, and the potential falls by the same step for each factor by which $r$ grows: \qty{2.159}{V} for each doubling, from the fitted slope. That is the real part of $B\ln z$, the potential of a line charge and of the coaxial cable, made on paper. Two things in the readings go beyond the model. The points at \qty{1.0}{cm} scatter most, since there the potential changes fastest, by \qty{3.1}{V/cm}, so an error of \qty{0.3}{mm} in the place of the probe gives \qty{0.09}{V}; at \qty{4.0}{cm} it gives \qty{0.02}{V}. And at every radius the right reads above the left, by \qty{0.11}{V} to \qty{0.21}{V}: in these readings the darker shading on the right was built in. On a real sheet, a difference that keeps its sign from one radius to the next is the mark of uneven shading; shade the light side again and read once more. The ring of the sheet is also the ring of @fig:anf-coax: under $\ln z$ it becomes a rectangle, so its resistance is that of a strip of the length $\ln(b/a)$ and the width $2\pi$ (@exr:anf-graphite-current).
