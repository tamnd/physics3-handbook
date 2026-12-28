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

## The 4f system

::: exercise exr:fop-4f-magnification {level=1 kind=computation}
A 4f system has $f_1 = \qty{50}{mm}$ and $f_2 = \qty{150}{mm}$, in red light of \qty{650}{nm}. A mesh with lines \qty{0.10}{mm} apart stands in the front focal plane of the first lens. (a) How far apart are the dots in the Fourier plane? (b) How far apart are the lines of the image, and which way up is the image? (c) Swap the two lenses, and answer (a) and (b) again.
:::

::: exercise exr:fop-slot-rotate {level=2 kind=derivation}
The mesh of @fig:fop-opening stands in a 4f system with two lenses of \qty{200}{mm}. A slot along a diagonal of the Fourier plane lets through only the dots with $m = n$ (@fig:fop-exr-slot). (a) Which spatial frequencies $(f_x, f_y)$ get through? (b) Show that the field of the image depends only on $x + y$. Explain why the image is a set of lines at right angles to the slot. (c) Find the distance between the lines.

::: figure fig:fop-exr-slot {fig=e3-11-exr-slot width=0.75}
The Fourier plane of the mesh, with a slot along a diagonal. Only the dots inside the slot get through.
:::
:::

::: exercise exr:fop-pinhole-size {level=2 kind=computation}
A green laser of \qty{532}{nm} has a beam of radius $w = \qty{1.0}{mm}$. A lens of focal length \qty{25}{mm} focuses it onto a pinhole. (a) Find the radius of the spot. (b) Find the diameter of the pinhole that passes 99 percent of the beam. (c) A pinhole twice as wide passes a little more light. What does it let through that the smaller one stops?
:::

::: exercise exr:fop-dark-ground {level=3 kind=derivation}
A grating has the transmission $t = \frac{1}{2} + \frac{1}{2}\cos(2\pi x'/d)$. It stands in a 4f system with two equal lenses, and a small stop blocks the middle dot (@fig:fop-exr-dark-ground). (a) Write the field of the image without the stop, and with it. (b) Show that with the stop the image has bright lines with the period $d/2$. (c) Is the image bright or dark where the grating is clear, and where it is opaque?

::: figure fig:fop-exr-dark-ground {fig=e3-11-exr-dark-ground width=0.75}
(a) A grating whose transmission varies as a cosine. (b) Its three dots in the Fourier plane, with a small stop on the middle one.
:::
:::

::: exercise exr:fop-phase-contrast {level=3 kind=derivation}
A living cell in water is almost clear. It delays the light by a small phase $\phi(x')$, counted from the water around it, so that $t = e^{i\phi}$ with $|\phi| \ll 1$. (a) Use $e^{iu} \approx 1 + iu$, and show that the image in a 4f system has an irradiance close to the same value everywhere. (b) The water fills most of the view, so the middle dot carries the term 1. A thin plate in the Fourier plane delays only the middle dot by a quarter of a wave, which multiplies it by $i$. Show that the irradiance of the image becomes about $1 + 2\phi$. (c) A cell delays the light by 0.10 rad more than the water. Find its contrast against the water: the difference of the two irradiances, divided by that of the water.
:::

## Imaging as filtering

::: exercise exr:fop-oil-objective {level=1 kind=computation}
An oil objective has $\mathrm{NA} = 1.40$, and the light is blue, at \qty{450}{nm}. (a) Find the finest period that it shows in light along the axis. (b) Find it for oblique light. (c) Which of two gratings, with periods of 200 and \qty{150}{nm}, shows in oblique light?
:::

::: exercise exr:fop-empty-magnification {level=2 kind=context}
A school microscope has an objective with $\mathrm{NA} = 0.25$, and its condenser fills the cone of the objective. The light is green, at \qty{550}{nm}. (a) Find the finest period that the image can show. (b) The eye sees bars \qty{0.15}{mm} apart at \qty{25}{cm} with ease. Find the magnification that makes the finest period that wide. (c) A student swaps the eyepiece of $10\times$ for one of $25\times$, with an objective of $10\times$. The magnification grows from 100 to 250. What does the student gain, and what not?
:::

::: exercise exr:fop-mtf-values {level=1 kind=computation}
Use @eq:fop-mtf, or read @fig:fop-exr-mtf. A lens with no faults is used in green light of \qty{550}{nm}. (a) Find the contrast that it passes for bars of \qty{200}{mm^{-1}}, at f/2.8, f/5.6 and f/11. (b) A photographer wants the contrast at \qty{200}{mm^{-1}} to stay above 0.5. Find the largest f-number that allows it.

::: figure fig:fop-exr-mtf {fig=e3-11-exr-mtf width=0.75}
The transfer function of a round pupil with no faults, against $f_x/f_\mathrm{c}$.
:::
:::

::: exercise exr:fop-coherent-cutoff {level=2 kind=derivation}
A lens of diameter $D$ and focal length $f$ images an object lit by a laser along the axis. (a) Treat the rim of the lens as the iris of a 4f system. Use @eq:fop-lowpass to show that the image keeps the spatial frequencies up to $D/(2\lambda f)$. (b) Compare with @eq:fop-mtf-cutoff for the light of a lamp. Explain the factor 2 with the pairs of waves of @sec:fop-imaging. (c) Find both cut-offs for a lens at f/1.8, in light of \qty{550}{nm}.
:::

## The lab

::: exercise exr:fop-lab-gamma {level=1 kind=computation}
A phone stores the centre of a pattern as the pixel value 255, and the top of a band as 64. The dark value is close to 0. (a) Find the irradiance of the band as a fraction of the centre, with $(p/255)^{2.2}$. (b) What fraction would you report without the conversion? (c) Which band of the pattern of a slit could it be?
:::

::: exercise exr:fop-lab-mesh {level=2 kind=context}
In the lab, the gauze has openings \qty{0.25}{mm} apart, and the reading glasses have $f = \qty{0.50}{m}$. The beam of \qty{650}{nm} has the radius \qty{0.5}{mm}. For this test the gauze stands \qty{0.625}{m} in front of the glasses. (a) Two strips of paper in the focal plane leave a slot \qty{0.6}{mm} wide along the middle row of dots. Check that the slot passes that row and no other. (b) Beyond the focal plane the light spreads again. Find where the glasses form an image of the gauze, and how much larger it is. Find the distance between the lines of the patch there, without the slot. (c) Predict what the slot does to the patch.
:::
