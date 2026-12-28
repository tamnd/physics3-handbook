---
title: Exercises
---

## Huygens and Fresnel

::: exercise exr:dif-far-distance {level=1 kind=computation}
Find the distance $b^2/\lambda$ that each opening needs before its far field begins. (a) A slit \qty{0.50}{mm} wide in green light of \qty{532}{nm}. Find also its Fresnel number on a screen \qty{1.0}{m} away. (b) A telescope mirror \qty{8.2}{m} across, at \qty{550}{nm}. (c) A radio dish \qty{25}{m} across, at the wavelength \qty{21}{cm} of the hydrogen line.
:::

::: exercise exr:dif-edge-phase {level=2 kind=derivation}
A long slit of half-width $b$ is lit straight on. A point $P$ lies on the axis at the distance $L$. (a) For $b \ll L$, show that the path from an edge of the slit to $P$ exceeds the path from the middle by about $b^2/(2L)$. (b) Show that this is $N_\mathrm{F}\lambda/2$. (c) The far pattern is a good model when the phase of the edge wavelets, beyond the phase of the middle, is less than $\pi/4$. Find the largest Fresnel number for which this holds. (d) Find the distance that this needs for a slit \qty{0.10}{mm} wide in light of \qty{650}{nm}.
:::

::: exercise exr:dif-slit-eye {level=2 kind=context}
Hold a slit \qty{0.20}{mm} wide close in front of your eye, and look through it at a distant street lamp of sodium light, \qty{589}{nm}. Your eye is focused on the lamp. (a) Explain why the retina shows the far pattern of the slit, though the slit is close to the eye. (b) Find the angle that the central band fills, in minutes of arc, and compare it with the Moon, about $31'$ across. (c) The reduced eye of Chapter 4 has \qty{16.7}{mm} between its lens and the retina. Find the width of the central band on the retina.
:::

## The single slit

::: exercise exr:dif-zeros-width {level=1 kind=computation}
A green laser of \qty{532}{nm} lights a slit, and a wall stands \qty{3.00}{m} away. The two zeros of the third order lie \qty{95.8}{mm} apart. (a) Find the width of the slit. (b) Explain why the third zeros give a better width than the first ones, when the tape measure has the same error for both.
:::

::: exercise exr:dif-side-maxima {level=2 kind=derivation}
(a) Show that the tops of the side bands of @eq:dif-slit lie where $\tan\beta = \beta$. (b) @fig:dif-exr-side-maxima draws both sides of this equation. Start from $\beta = 1.5\pi$, and repeat the step $\beta \to \pi + \arctan\beta$ until it settles. Do the same for the second side band, with $\beta \to 2\pi + \arctan\beta$. (c) Find the irradiance of each top. (d) Compare with $1/[(m + 1/2)\pi]^2$, the value in the middle between the zeros.

::: figure fig:dif-exr-side-maxima {fig=e3-10-exr-side-maxima width=0.75}
The curves $\tan\beta$ and $\beta$ against $\beta/\pi$, from 0 to 3. They cross at the tops of the side bands of a slit, a little before $1.5\pi$ and $2.5\pi$.
:::
:::

::: exercise exr:dif-rectangle-hole {level=1 kind=computation}
A rectangular hole is \qty{0.30}{mm} wide and \qty{0.10}{mm} high. The light of a laser of \qty{633}{nm} passes it and falls on a wall \qty{1.5}{m} away. (a) Find the width and the height of the central spot. (b) Sketch the pattern, and say which way its row of spots is longer.
:::

::: exercise exr:dif-double-slit {level=2 kind=computation}
Two slits, each $a = \qty{0.040}{mm}$ wide, have their centres $d = \qty{0.120}{mm}$ apart. Red light of \qty{650}{nm} falls on them, and a wall stands \qty{2.0}{m} away. The pattern is the fringes of Chapter 7 multiplied by the pattern of one slit:
$$ I = I_0\cos^2\left(\frac{\pi d\sin\theta}{\lambda}\right)\left(\frac{\sin\beta}{\beta}\right)^2 . $$
(a) Find the distance from one fringe to the next. (b) Find the width of the central band of one slit. (c) Show that the fringes of the orders $\pm 3$ are missing. (d) Count the bright fringes inside the central band.

::: figure fig:dif-exr-double-slit {fig=e3-10-exr-double-slit width=0.75}
The pattern of two slits \qty{0.040}{mm} wide with centres \qty{0.120}{mm} apart, on a wall \qty{2.0}{m} away in light of \qty{650}{nm}. The dashed curve is the pattern of one slit, and the fringes fill it.
:::
:::

::: exercise exr:dif-oblique {level=3 kind=derivation}
A plane wave meets a slit of width $a$ at the angle $\theta_\mathrm{i}$ to its normal (@fig:dif-exr-oblique). (a) Show that the zeros of the far pattern lie where $a(\sin\theta - \sin\theta_\mathrm{i}) = m\lambda$, with $m = \pm 1, \pm 2, \ldots$ (b) Find the direction of the centre of the pattern. (c) Take $a = \qty{0.10}{mm}$, $\lambda = \qty{650}{nm}$ and $\theta_\mathrm{i} = 30^\circ$. Find the angles of the two first zeros, and the angular width of the central band. Compare it with the width at normal incidence. (d) Explain the difference with the width of the slit as seen from the direction of the beam.

::: figure fig:dif-exr-oblique {fig=e3-10-exr-oblique width=0.75}
A plane wave meets a slit of width $a$ at the angle $\theta_\mathrm{i}$ to its normal. The light leaves at the angle $\theta$. The wave reaches the upper edge of the slit later than the lower edge.
:::
:::

## The circular aperture

::: exercise exr:dif-binary {level=1 kind=computation}
The two stars of a binary lie $0.80''$ apart in the sky. Find the smallest telescope that splits them by the Rayleigh rule at \qty{550}{nm}.
:::

::: exercise exr:dif-moon-laser {level=2 kind=context}
An observatory sends pulses of green light, \qty{532}{nm}, through its telescope \qty{3.5}{m} across to reflectors on the Moon, \qty{384400}{km} away. (a) Find the diameter of the first dark ring of the beam on the Moon, if only diffraction spreads it. (b) The air spreads the beam to about $1''$ across. Find the width of the patch on the Moon, and say which effect matters more. (c) A reflector on the Moon is made of corner cubes \qty{3.8}{cm} across. Find the diameter of the first dark ring of the light that one cube sends back to the Earth. Explain why only a few photons of each pulse come back to the telescope.
:::

::: exercise exr:dif-microscope {level=3 kind=derivation}
A microscope objective takes in light from a point of the object in a cone of half-angle $\alpha$ (@fig:dif-exr-microscope). (a) A lens of diameter $D$ brings light to a focus at the distance $f$, in air. Show that the first dark ring at the focus has the radius $0.61\lambda/\tan\alpha$, with $\tan\alpha = D/(2f)$. (b) The space between the object and the lens is filled with oil of index $n$. Explain why the radius becomes $0.61\lambda/(n\sin\alpha)$, with $\sin\alpha$ in place of $\tan\alpha$ for a good objective. (c) Find the limit at \qty{550}{nm} for $\mathrm{NA} = 0.25$, 0.65 and 1.40. (d) The smallest bacteria are about \qty{0.2}{\micro m} across. Can a light microscope show their shape?

::: figure fig:dif-exr-microscope {fig=e3-10-exr-microscope width=0.75}
A microscope objective over a point of an object, with oil between the cover glass and the lens. The light that the lens takes in fills a cone of half-angle $\alpha$. Run backwards, the same cone converges onto the object plane.
:::
:::

::: exercise exr:dif-pupil-cones {level=2 kind=context}
In bright light the pupil of the eye closes to about \qty{2.0}{mm}. The reduced eye has \qty{16.7}{mm} from its lens to the retina, and the cones at the centre of the fovea lie \qty{2.4}{\micro m} apart. Take \qty{550}{nm}. (a) Find the Rayleigh angle of the eye, in minutes of arc, and the radius of the Airy disc on the retina. (b) The finest pattern that the cones report has a period of two cones. Find the pupil whose Airy disc has this radius. (c) Explain why a pupil much wider than this does not let you see finer detail.
:::
