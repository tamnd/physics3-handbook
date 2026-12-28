---
title: Exercises
---

## The far field as a transform

::: exercise exr:fop-frequencies {level=1 kind=computation}
Find the spatial frequency of each pattern of lines, in lines per millimetre, and the angle of its first dots in red light of \qty{650}{nm}. (a) A page printed with 300 dots per inch, where one inch is \qty{25.4}{mm}. (b) The tracks of a CD, \qty{1.6}{\micro m} apart. (c) The tracks of a DVD, \qty{0.74}{\micro m} apart. (d) A Blu-ray disc has tracks \qty{0.32}{\micro m} apart. Explain why it sends no first dots at all in this light.
:::

::: exercise exr:fop-cosine-contrast {level=2 kind=derivation}
A grating has the transmission $t = \frac{1}{2}[1 + \mu\cos(2\pi x'/d)]$, where the number $\mu$ lies between 0 and 1. (a) Write $t$ as a sum of three exponentials. (b) Show that each side dot has $\mu^2/4$ of the irradiance of the middle dot. (c) A photo of the far field shows side dots with $1/9$ of the irradiance of the middle one. Find $\mu$.
:::

::: exercise exr:fop-phase-grating {level=2 kind=derivation}
A clear plastic sheet has fine ridges. It absorbs no light. It shifts the phase of the light by an amount that varies as a cosine across it, so that $t = e^{i\phi_0\cos(2\pi x'/d)}$ with $\phi_0 = 0.20$ rad (@fig:fop-exr-phase-grating). (a) For a small $\phi_0$, use $e^{iu} \approx 1 + iu$ to write $t$ as a sum of three exponentials. (b) Find the irradiance of each side dot as a fraction of the middle dot. (c) Explain why the sheet makes dots although it absorbs nothing, and why you cannot see its ridges in a wide, even beam.

::: figure fig:fop-exr-phase-grating {fig=e3-11-exr-phase-grating width=0.75}
(a) The phase shift of a clear sheet with ridges, a cosine of amplitude $\phi_0$ and period $d$, against $x'$. (b) Its dots in the far field, with the side dots drawn on a scale ten times taller than the middle dot.
:::
:::

::: exercise exr:fop-triangle {level=2 kind=context}
Panel (c) of @fig:fop-apertures shows the pattern of a triangle. (a) Explain why the pattern has six arms, though the triangle has three sides. (b) Each arm runs at right angles to one side. Explain this with the pattern of a slit. (c) Predict the number of arms in the pattern of a square, and in that of a regular pentagon.
:::

## What a lens computes

::: exercise exr:fop-lens-path {level=1 kind=computation}
A lens of focal length \qty{100}{mm} and diameter \qty{25}{mm} is used in green light of \qty{532}{nm}. (a) By how much is the optical path through the glass shorter at the rim than on the axis? (b) How many wavelengths is that? (c) Answer the same questions for a lens of the same diameter with a focal length of \qty{50}{mm}.
:::

::: exercise exr:fop-lens-aperture {level=2 kind=computation}
A narrow red beam of \qty{650}{nm} crosses a grating that stands \qty{200}{mm} in front of a lens. The lens has a focal length of \qty{200}{mm} and a diameter of \qty{25}{mm}, and the beam runs along its axis (@fig:fop-exr-lens-aperture). (a) The grating has the spatial frequency $f_x$. Find the distance from the axis at which its first order reaches the lens. (b) Find the highest spatial frequency whose first dots still reach the focal plane. (c) Does a grating of 100 lines per millimetre show its first dots? What does the focal plane show instead?

::: figure fig:fop-exr-lens-aperture {fig=e3-11-exr-lens-aperture width=0.75}
A narrow beam crosses a grating, which sends the orders $-1$, 0 and 1 towards a lens a distance $f$ away. An order that leaves at too large an angle passes outside the lens.
:::
:::

::: exercise exr:fop-curved-phase {level=3 kind=derivation}
The field in the focal plane of a lens carries the phase $e^{-ikX^2/(2f)}$ of @eq:fop-lens-transform. (a) A point source sits at the centre of the lens. Show that, near the axis, its spherical wave $e^{-ikr}$ has the phase $e^{-ikf}e^{-ikX^2/(2f)}$ on a flat screen a distance $f$ away. (b) From which point does the light in the focal plane seem to spread? (c) Explain why a second lens of focal length $f$, placed in the focal plane, would remove this phase.
:::

## Arrays and gratings

::: exercise exr:fop-missing-order {level=1 kind=computation}
Two slits \qty{0.04}{mm} wide, with their centres \qty{0.16}{mm} apart, stand against a lens of focal length \qty{300}{mm}. They are lit by green light of \qty{532}{nm}, and @fig:fop-exr-two-slits shows the pattern in the focal plane. (a) Find the distance between neighbouring fringes. (b) Find the width of the central band of the envelope. (c) Which order is the first to be missing, and how many bright fringes lie inside the central band?

::: figure fig:fop-exr-two-slits {fig=e3-11-exr-two-slits width=0.75}
The pattern of two slits \qty{0.04}{mm} wide with their centres \qty{0.16}{mm} apart, against the distance $X$ from the axis. It lies in the focal plane of a lens of \qty{300}{mm}, in green light of \qty{532}{nm}. The envelope of one slit is dashed.
:::
:::

::: exercise exr:fop-dot-width {level=2 kind=derivation}
(a) Show from @eq:fop-n-slits that $|H| = N$ at $f_x = m/d$. (b) Show that the first zeros beside the order $m$ lie at $f_x = m/d \pm 1/(Nd)$. (c) A grating of 100 lines per millimetre is lit by a beam \qty{1.0}{mm} wide, which covers $N = 100$ lines. The light is \qty{650}{nm}, and a lens of \qty{200}{mm} follows the grating. Find the distance between the zeros on the two sides of each dot in its focal plane. Compare it with the distance between the dots.
:::

::: exercise exr:fop-curtain {level=2 kind=context}
At night, look at a far street lamp through a fine net curtain held close to your eye. You see the lamp in the middle of a small grid of spots (@fig:fop-exr-curtain). The threads are \qty{0.25}{mm} apart in both directions, and the lamp gives the yellow light of sodium, \qty{589}{nm}. (a) Your eye is focused on the far lamp. Explain why the retina shows the far pattern of the curtain, and why the spots lie on a square grid. (b) Find the angle between neighbouring spots, in minutes of arc, and compare it with the Moon, about $31'$ across. (c) You turn the curtain by $30^\circ$ in its own plane. What happens to the grid of spots?

::: figure fig:fop-exr-curtain {fig=e3-11-exr-curtain width=0.75}
A far street lamp seen through a net curtain close to the eye, drawn as the eye sees it. The lamp sits in the middle of a square grid of fainter spots.
:::
:::

::: exercise exr:fop-beam-spot {level=1 kind=computation}
A laser beam of \qty{1064}{nm} with the radius $w = \qty{1.0}{mm}$ passes a lens of focal length \qty{100}{mm}. (a) Find the radius of the spot in the focal plane. (b) How wide must the beam be to make a spot of radius \qty{10}{\micro m} with the same lens?
:::

::: exercise exr:fop-random-holes {level=3 kind=derivation}
A card has $N$ equal round holes at random places $x_n$ along a line. (a) Write the card as one hole convolved with $N$ spikes, and show that $|H|^2 = N + \sum_{n \ne m} e^{i2\pi f_x(x_n - x_m)}$. (b) Explain why, away from the centre of the pattern, the second sum is close to zero on average. (c) Show that the pattern is then $N$ times the Airy pattern of one hole. (d) A glass plate dusted with many equal round grains is held in front of a lamp. Use Babinet's principle (@sec:dif-babinet) to explain why the lamp shows coloured rings around it.
:::
