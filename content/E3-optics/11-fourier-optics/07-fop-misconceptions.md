---
title: Misconceptions
---

Five wrong ideas about lenses and spatial frequencies are common. Each one below comes with the evidence against it.

::: misconception mis:fop-lens-points (A lens only bends rays to points)
The rays of Chapter 3 are true, but they leave out the phase. A thin lens multiplies the field by $e^{ik\rho^2/(2f)}$ (@eq:fop-lens-phase). This phase turns the light in the focal plane into the Fourier transform of the light that enters (@sec:fop-lens). So a lens also sorts the detail of a mask by spatial frequency. The dots of a grating in the focal plane show it at once.
:::

::: misconception mis:fop-dots-images (The dots are images of the holes)
An image of a mesh with lines \qty{0.10}{mm} apart would show lines \qty{0.10}{mm} apart. The dots in the focal plane of a lens of \qty{200}{mm} lie \qty{1.3}{mm} apart in red light, and closer in green light (@sec:fop-lens). They stay still when the mesh moves sideways (@eq:fop-shift). Each dot is one spatial frequency of the whole mesh, and every lit hole sends light into it.
:::

::: misconception mis:fop-centre-stop (Blocking the centre removes the bright parts)
The middle dot holds the zero frequency, which is the average of the field over the mask. A dark spot on it removes the average, not the bright places. The edges of a bright square hold high frequencies, so they stay bright, while its middle goes dark (@sec:fop-4f). The image shows outlines instead of filled shapes.
:::

::: misconception mis:fop-magnification (More magnification shows finer detail)
A microscope builds its image from the orders that its objective catches (@sec:fop-imaging). A grating finer than $\lambda/\mathrm{NA}$ in axial light sends its first orders outside the cone. The image is then plain light, however large. A stronger eyepiece enlarges the same orders. Only a larger numerical aperture, or a shorter wavelength, lets finer detail in.
:::

::: misconception mis:fop-plane-math (The Fourier plane is only a piece of mathematics)
The Fourier plane is a place in space, a focal length behind the first lens. A sheet of paper there shows the dots of a mesh, and a card there changes the image (@sec:fop-4f). A pinhole there cleans the beam of a laser, and the rim of every objective sits in one (@sec:fop-imaging).
:::
