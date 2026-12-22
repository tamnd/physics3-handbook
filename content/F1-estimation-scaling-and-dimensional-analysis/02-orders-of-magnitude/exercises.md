---
title: Exercises
---

## Powers of ten

::: exercise exr:oom-prefixes {level=1 kind=computation}
Write each quantity with the SI prefix that gives a number between 1 and 1000: (a) $4.7 \times 10^{-6}$ m, (b) $3.2 \times 10^{10}$ W, (c) $5.97 \times 10^{24}$ kg, (d) $1.6 \times 10^{-19}$ C. For (c), write the mass in grams first.
:::

::: exercise exr:oom-order-rule {level=1 kind=computation}
Find the order of magnitude of $2.5 \times 10^{3}$, $3.5 \times 10^{3}$, $9.9 \times 10^{-4}$ and $7.8 \times 10^{-12}$ with the rule of $\sqrt{10}$, and with the rule that takes the exponent only. For which numbers do the two rules differ, and by what factor is each answer of the second rule off?
:::

::: exercise exr:oom-atoms-body {level=2 kind=estimation}
Estimate the number of atoms in a person of 70 kg. Take the body as water, $\mathrm{H_2O}$, with the molar mass 0.018 kg/mol and three atoms in each unit. (a) Find the number and its order of magnitude. (b) The body has some carbon, nitrogen and other atoms that are heavier than those of water. Does that make the true number larger or smaller? (c) How many grains of sand of @ex:oom-sand-atoms have as many atoms?
:::

## Log scales

::: exercise exr:oom-kepler-loglog {level=1 kind=data}
@fig:oom-exr-read-log is a log-log plot of the period of the orbit of each planet against the semi-major axis of its orbit, from `nasa-planets`. (a) Read the axis and the period of Mars and of Neptune from the plot. (b) Find the slope of the line through the two points. (c) Compare the slope with 3/2, the exponent of the third law of Kepler.
:::

::: figure fig:oom-exr-read-log {fig=f1-02-exr-read-log width=0.8}
The period of the orbit of the eight planets against the semi-major axis of the orbit, on log axes, from `nasa-planets`, for @exr:oom-kepler-loglog. The points of Mars and Neptune are open circles.
:::

::: exercise exr:oom-decibel {level=1 kind=computation}
Use @eq:oom-decibel. (a) One machine makes 70 dB. What do ten such machines make together? (b) By what factor is the intensity at 85 dB, the level at which long exposure can harm hearing, larger than at 70 dB? (c) A fireworks show makes 150 dB. Find its intensity in W/m².
:::

::: exercise exr:oom-loglog-slopes {level=2 kind=computation}
@fig:oom-exr-loglog shows three straight lines A, B and C on a log-log plot. (a) Find the slope of each line. (b) Write each line as a power law $y = A x^{p}$, with $A$ read at $x = 1$. (c) Which line could be the volume of a cube against the length of its side, in some units?
:::

::: figure fig:oom-exr-loglog {fig=f1-02-exr-loglog width=0.8}
Three power laws on log axes, for @exr:oom-loglog-slopes: the lines A, B and C, for $x$ from 1 to 100. The grid lines are at each power of ten.
:::

::: exercise exr:oom-slide-rule {level=2 kind=derivation}
A slide rule multiplies with two log scales, C and D, each from 1 to 10. In @fig:oom-exr-slide-rule the 1 of the scale C is set at the 2 of the scale D. (a) What does the scale D show under the 3.5 of the scale C? (b) Show with @eq:oom-power-line, or with the rule $\log_{10}(ab) = \log_{10} a + \log_{10} b$, why the slide rule multiplies. (c) How do you set the rule to divide 8 by 4? (d) How can a scale from 1 to 10 find $20 \times 350$?
:::

::: figure fig:oom-exr-slide-rule {fig=f1-02-exr-slide-rule width=1}
The scales C and D of a slide rule, for @exr:oom-slide-rule. The 1 of the scale C is at the 2 of the scale D, and the cursor is at the 3.5 of the scale C.
:::

## The ladders and the constants

::: exercise exr:oom-light-times {level=1 kind=computation}
Find the time that light takes to come to the Earth from (a) the Moon, at $3.84 \times 10^{8}$ m, (b) the Sun, at $1.496 \times 10^{11}$ m, and (c) Neptune, at about $4.5 \times 10^{12}$ m. (d) Find the time that light takes to cross the disc of the Milky Way, $10^{21}$ m, in years. Place the four times on the ladder of @fig:oom-ladder-time.
:::

::: exercise exr:oom-planck-energy {level=2 kind=computation}
The Large Hadron Collider makes collisions of protons with the energy 13.6 TeV, where $1\ \mathrm{eV} = \qty{1.602e-19}{J}$. (a) Find the energy in joules. (b) By how many orders of magnitude is it below the Planck energy of @ex:oom-planck-length? (c) The energy of a collision grows about as the size of the ring. How large would a ring of the same kind have to be to reach the Planck energy? The ring of the LHC is 27 km around.
:::

::: exercise exr:oom-gravity-electric {level=2 kind=computation}
An electron and a proton attract each other by gravity, $F_\mathrm{g} = G m_\mathrm{e} m_\mathrm{p}/r^{2}$, and by the electric force, $F_\mathrm{e} = e^{2}/(4\pi\varepsilon_0 r^{2})$. (a) Find the ratio $F_\mathrm{g}/F_\mathrm{e}$. Why does it not depend on $r$? (b) How many orders of magnitude separate the two forces? (c) Why is gravity the force that holds planets and stars together, with so weak a force?
:::

## The lab

::: exercise exr:oom-leaf-spots {level=2 kind=data}
Under a tree on a sunny day the ground has many bright spots (@fig:oom-exr-leaf-spots). The gaps in the leaves have all kinds of shapes, but the spots are all ellipses of the same shape. A spot is 6.0 cm across in its short direction and 6.9 cm in its long direction. (a) Why are the spots ellipses and not the shapes of the gaps? (b) Use the angle of the Sun, 0.00930 rad, to find the distance from the gap to the spot along the ray. (c) The ratio of the short axis to the long axis is the sine of the height of the Sun above the horizon. Find the height of the Sun in degrees, and the height of the gap above the ground.
:::

::: figure fig:oom-exr-leaf-spots {fig=f1-02-exr-leaf-spots width=0.8}
The bright spots under a tree, for @exr:oom-leaf-spots. (a) Rays of the Sun go through a gap in the leaves to the ground. (b) A spot seen from above, an ellipse 6.0 cm by 6.9 cm. The drawing is not to scale.
:::

::: exercise exr:oom-sort-program {level=3 kind=computation}
Write a short program that reads a list of quantities with their units, as `2.5 km`, `380 nm` or `5.97e24 kg`, and sorts them by order of magnitude. (a) Convert each quantity to the base unit with its prefix. (b) Find the order of magnitude with the rule of $\sqrt{10}$. (c) Print the quantities in groups, one group for each order of magnitude, from the smallest. Test the program on the lengths of @sec:oom-ladders.
:::
