---
title: Exercises
---

## The grating equation

::: exercise exr:grt-wall {level=1 kind=computation}
A green laser of \qty{532}{nm} shines square onto a grating. A wall stands \qty{1.50}{m} behind the grating, square to the beam. @fig:grt-exr-wall shows the spots on the wall. (a) From the first spots, find the period of the grating and its number of lines per millimetre. (b) Check the result with the second spots. (c) Where on the wall would the third spots land, and is there a fourth order?

::: figure fig:grt-exr-wall {fig=e3-12-exr-wall width=0.9}
Seen from above: a green laser, a grating and a wall \qty{1.50}{m} behind it. The spots on the wall lie at 0, $\pm\qty{414}{mm}$ and $\pm\qty{943}{mm}$ from the straight beam.
:::
:::

::: exercise exr:grt-oblique {level=2 kind=computation}
Green light of \qty{532}{nm} falls on a grating of 1200 lines per millimetre at $\theta_\mathrm{i} = 40^\circ$. (a) Find the directions of all the orders that leave a transmission grating. (b) At which angle of incidence does the order $-1$ leave along the normal? (c) The grating is now a mirror. At which angle of incidence does the order $-1$ go straight back along the incoming beam?
:::

::: exercise exr:grt-missing {level=2 kind=derivation}
A grating has six slits, each a third of a period wide, $a = d/3$, and the light falls square on. (a) Which orders are missing? (b) Find the irradiance of the orders 1 and 2 as fractions of the order 0. (c) How many zeros and weak tops lie between the orders 0 and 1? (d) The period is \qty{1.50}{\micro m}. How many orders leave the grating in light of \qty{532}{nm}?
:::

::: exercise exr:grt-peak-shape {level=3 kind=derivation}
Near a principal maximum, put $\phi = 2\pi m + \psi$ in the array factor of @eq:grt-pattern, with $\psi$ small. (a) Show that the factor becomes $[\sin(N\psi/2)/(N\psi/2)]^2$, the pattern of one wide slit. (b) The function $(\sin u/u)^2$ falls to one half at $u = 1.392$. Find the full width of the order at half its height, in $\psi$ and in $\sin\theta$. (c) Compare it with the half width $\lambda/(Nd)$ from the top to the first zero.
:::

## Dispersion and resolving power

::: exercise exr:grt-dispersion-camera {level=1 kind=computation}
A grating of 1200 lines per millimetre is lit square on and used in the first order near \qty{500}{nm}. A camera lens of \qty{50}{mm} forms the spectrum on a sensor with pixels \qty{5.0}{\micro m} wide. (a) Find the angular dispersion. (b) Find how many micrometres along the sensor each nanometre covers. (c) Find how many nanometres one pixel covers.
:::

::: exercise exr:grt-deuterium {level=2 kind=computation}
The red line of hydrogen, H-alpha, lies at \qty{656.279}{nm} in air. The same line of deuterium lies \qty{0.179}{nm} shorter, because its nucleus is twice as heavy. (a) Find the resolving power needed to split the two lines. (b) Which orders of a grating of 1200 lines per millimetre exist at this wavelength, with the light square on? How wide a part of the grating must be lit? (c) Answer (b) again for a grating of 300 lines per millimetre in its third order.
:::

::: exercise exr:grt-echelle {level=2 kind=computation}
An echelle is a coarse blazed grating used in a high order. One has 79 lines per millimetre and the blaze angle $63.4^\circ$, and it is used in the Littrow arrangement (@fig:grt-exr-echelle). (a) Find the order whose blaze wavelength lies nearest to \qty{589}{nm}, and that blaze wavelength. (b) Find the free spectral range there. (c) The light fills \qty{50}{mm} of the grating. Find the resolving power and the smallest step it resolves. (d) Explain why an echelle needs a second grating or a prism that spreads the light at right angles.

::: figure fig:grt-exr-echelle {fig=e3-12-exr-echelle width=0.8}
An echelle in the Littrow arrangement, a sketch not to scale. The steep facets, tilted by $63.4^\circ$, face the incoming beam, and the light of the blaze wavelength goes straight back. The grooves are \qty{12.7}{\micro m} apart.
:::
:::

::: exercise exr:grt-etalon-grating {level=3 kind=context}
The etalon of @ex:fpi-etalon-5mm, with a gap of \qty{5.00}{mm}, has the free spectral range \qty{0.0347}{nm} near \qty{589}{nm}. A grating must first tell which peak of the etalon a line belongs to. (a) Explain why the grating must resolve steps smaller than the free spectral range of the etalon. (b) Find the resolving power it needs, and compare it with the order of the etalon. (c) How wide a part of a grating of 1200 lines per millimetre must be lit in the first order?
:::

::: exercise exr:grt-blaze-range {level=3 kind=derivation}
In the Littrow arrangement at the blaze angle, the path of the light there and back grows across each period by $2d\sin\theta_\mathrm{B} = \lambda_\mathrm{B}$. In a simple picture, the grating multiplies the field by the phase $e^{i2\pi\alpha x/d}$ across each period, with $\alpha = \lambda_\mathrm{B}/\lambda$. (a) Show that the share of the light in the order $m$ is $\eta_m = [\sin(\pi(m - \alpha))/(\pi(m - \alpha))]^2$. (b) Show that at $\lambda = \lambda_\mathrm{B}$ all the light goes into the order 1. (c) Find the two wavelengths at which $\eta_1 = 1/2$.
:::

## Tracks as gratings

::: exercise exr:grt-cd-spots {level=1 kind=computation}
A red pointer of \qty{650}{nm} shines through a hole in a sheet of A4 card, \qty{297}{mm} long, square onto a CD \qty{75}{mm} away. (a) How far apart are the first spots on the card, and the second spots? (b) Do all four spots fit on the card? (c) The card is moved to \qty{150}{mm} from the disc. Which spots still fit?
:::

::: exercise exr:grt-bluray {level=2 kind=context}
A Blu-ray disc has tracks \qty{0.32}{\micro m} apart. (a) Show that a violet pointer of \qty{405}{nm}, square on, sends no first order off the disc. (b) At which angles of incidence does the order $-1$ exist for this light? (c) Find the longest wavelength that a Blu-ray disc can send into any first order. (d) A Blu-ray disc under a lamp shows colours only when you look from near the direction of the lamp, at a slant. Explain why.
:::

::: exercise exr:grt-disc-colour {level=2 kind=context}
A lamp stands straight above a CD on a desk, and you look at the disc at the angle $\theta$ from its normal (@fig:grt-exr-disc). (a) Which wavelengths reach your eye at $\theta = 25^\circ$, $40^\circ$ and $60^\circ$? (b) Which colour do you see in each direction? (c) Which colour does a DVD show at $40^\circ$?

::: figure fig:grt-exr-disc {fig=e3-12-exr-disc width=0.8}
A lamp straight above a CD on a desk, and an eye that looks at the disc at the angle $\theta$ from its normal. The tracks run into the page.
:::
:::

::: exercise exr:grt-green-pitch {level=3 kind=context}
Repeat the measurement of @ex:grt-dvd-pitch with a green pointer of \qty{532}{nm}, good to \qty{1}{nm}, and the result $d = \qty{741}{nm}$. Read $L$ and $X$ to \qty{1}{mm}. (a) Find the spots and the uncertainty of $d$ with the card at \qty{75}{mm}. (b) The spots must stay at least \qty{3}{mm} inside the ends of the A4 card, \qty{297}{mm} long, with the hole in the middle. Find the largest distance $L$ that keeps them on it. (c) Find the uncertainty of $d$ at that distance. Which source of error is now the largest?
:::
