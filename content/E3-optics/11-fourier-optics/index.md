---
title: Fourier optics
---

A red laser beam of \qty{650}{nm}, widened to about \qty{10}{mm}, passes a slide that carries a fine mesh of crossed lines \qty{0.10}{mm} apart. A lens of focal length \qty{200}{mm} stands behind the slide. In the focal plane of the lens you do not see the mesh. You see a square grid of bright dots, \qty{1.3}{mm} apart, with the brightest in the middle (@fig:fop-opening). A second lens further on makes a sharp image of the mesh on a screen. Now hold a card with a narrow slot in the focal plane, so that only the middle row of dots gets through. The horizontal lines vanish from the image, and the vertical lines stay.

::: figure fig:fop-opening {fig=e3-11-opening width=1}
A mesh of crossed lines \qty{0.10}{mm} apart in red laser light of \qty{650}{nm}, computed. (a) A part of the mesh, with open squares \qty{0.07}{mm} wide. (b) The light in the focal plane of a lens of \qty{200}{mm}, shaded on a logarithmic scale. It is a grid of dots \qty{1.3}{mm} apart. The dashed lines mark a slot that passes only the middle row. (c) The image of the mesh when only that row gets through. The vertical lines stay, and the horizontal lines are gone.
:::

Chapter 10 found the far pattern of a slit with one short integral, and noted that the integral is a Fourier transform (@sec:dif-slit). It also showed the far pattern in the focal plane of a lens (@sec:dif-huygens-fresnel). What does a lens compute, and how can a card in its focal plane change an image before the image forms? This chapter answers with one idea. The light in the focal plane of a lens is the Fourier transform of the light that enters the lens.

The chapter first writes the far field of any mask as a transform. The transform sorts the detail of the mask into spatial frequencies, and each frequency leaves at its own angle (@sec:fop-transform). Then the chapter follows the light through a thin lens, and finds the transform in its focal plane, on the scale $\lambda f$ (@sec:fop-lens). Next the convolution theorem gives the patterns of two slits, a grating, a beam of finite width and a mesh (@sec:fop-convolution). After that a second lens goes behind the first. In this 4f system the focal plane between the lenses is the Fourier plane. A card there can block some spatial frequencies and pass others (@sec:fop-4f). This is spatial filtering. It leads to Abbe's theory of the microscope, which builds its image from the light that its objective takes in. It also leads to the transfer function, which tells how well a camera passes each spatial frequency (@sec:fop-imaging). A lab compares the measured patterns of a slit, a grating and a mesh with their transforms (@sec:fop-milestone-lab).

## Goals

After this chapter you can:

- write the far field of a mask as the Fourier transform of its transmission, with the spatial frequencies $f_x = X/(\lambda L)$;
- show that a lens forms the transform in its focal plane, on the scale $\lambda f$;
- use the convolution theorem for two slits, a grating, a beam of finite width and a mesh;
- describe the 4f system and spatial filtering, and the pinhole that cleans a laser beam;
- explain Abbe's theory of the microscope and the transfer function of a camera;
- compare the measured patterns of a slit, a grating and a mesh with their transforms.

## Are you ready?

This chapter uses the phasors of Chapter 7, the slit of Chapter 10 and the focal plane of Chapter 3. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:fop-ready
1. Write $\cos\phi$ as the sum of two complex exponentials, and find the length of the phasor $e^{i\phi}$. (Chapter 7, @fig:ifr-phasors)
2. Find $\int_{-a/2}^{a/2} e^{iqx'}\,\mathrm{d}x'$, and its value as $q$ goes to 0. (Chapter 10, @sec:dif-slit)
3. Light of \qty{650}{nm} passes a slit \qty{0.10}{mm} wide. Find the angle of the first zero of its far pattern. (Chapter 10, @eq:dif-slit-zeros)
4. Parallel rays reach a thin lens of focal length \qty{200}{mm} at the angle 0.010 rad to its axis. Where do they meet? (Chapter 3, @sec:lns-images)
5. Find the sum $1 + z + z^2 + \ldots + z^{N - 1}$ for a number $z \ne 1$. (Chapter 9, @eq:fpi-sum)
:::

## Predict

::: figure fig:fop-predict {fig=e3-11-predict width=0.8}
Red laser light passes a slide with a grating of 100 lines per millimetre, and then a lens of focal length \qty{200}{mm}. In the focal plane of the lens a row of bright dots appears. The first dot on each side lies \qty{13.0}{mm} from the middle one.
:::

Before you read on, write down your answer to this question about @fig:fop-predict. You move the slide \qty{2}{mm} sideways, across the beam, so that the beam still passes through the grating. Do the dots move \qty{2}{mm} with the slide, do they move the other way, or do they stay where they are? Think also about what happens when you move the slide closer to the lens. @sec:fop-lens gives the answer.
