---
title: Exercises
---

## The eye

::: exercise exr:opi-reduced-eye {level=1 kind=computation}
Use the reduced eye of @sec:opi-eye, one surface with $R = \qty{5.56}{mm}$ and $n = 4/3$ behind it. (a) A tree \qty{6.0}{m} tall stands \qty{60}{m} away. Find the height of its image on the retina. (b) A swimmer opens her eyes under water, with $n = 1.333$ in front of the surface. Find the power of the surface now. Explain why everything looks blurred.
:::

::: exercise exr:opi-near-point-age {level=1 kind=context}
The amplitude of accommodation is about $10\ \mathrm{D}$ at the age of 20, $4\ \mathrm{D}$ at 45 and $1\ \mathrm{D}$ at 60. (a) Find the near point at each age, for an eye with its far point at infinity. (b) The person of 60 wants to read at \qty{0.40}{m}. Find the least power of reading glasses that lets the eye do this with all its accommodation. (c) An optician gives a little more power than this. Suggest why.
:::

::: exercise exr:opi-myope-near {level=2 kind=computation}
A short-sighted eye has its far point at \qty{0.50}{m} and its near point at \qty{0.10}{m}. (a) Find its amplitude of accommodation. (b) The eye wears contact lenses of $-2.0\ \mathrm{D}$. Find the new near point. (c) Many short-sighted people take off their glasses to read small print. Explain why this helps.
:::

::: exercise exr:opi-bifocal {level=2 kind=context}
A person of 60 has a short-sighted eye with its far point at \qty{0.67}{m} and an amplitude of accommodation of $1.0\ \mathrm{D}$. Bifocal glasses have an upper part for far objects and a lower part for reading (@fig:opi-exr-bifocal). Treat them as contact lenses. (a) Find the near point of the eye without glasses. (b) Find the power of the upper part. (c) The lower part must make a virtual image of a page at \qty{0.25}{m} at the distance \qty{0.50}{m}. Find its power, and show that the eye can focus on that image.

::: figure fig:opi-exr-bifocal {fig=e3-04-exr-bifocal width=0.7}
A bifocal lens in front of an eye, not to scale. The eye looks at far objects through the upper part. It looks down at a page \qty{0.25}{m} away through the lower part, which has a different power.
:::
:::

## The magnifier

::: exercise exr:opi-loupe {level=1 kind=computation}
A loupe for watchmakers is marked $10\times$, which means $d_\mathrm{np}/f = 10$. (a) Find its focal length. (b) Find $M_\mathrm{A}$ with the image at the near point, and the distance of the object from the loupe. (c) A hair is \qty{0.08}{mm} wide. Find the angle that it covers at the near point without the loupe, and through the loupe with the image at infinity. The eye resolves about \qty{0.3}{mrad}. Comment.
:::

::: exercise exr:opi-magnifier-eye {level=2 kind=derivation}
A magnifier of focal length $f$ is held at the distance $\ell$ in front of the eye. (a) The object sits at the focal point of the lens. Show that the angle at the eye is $h/f$ for every $\ell$. (b) Now the object is inside $F$, and the virtual image lies at the near point, the distance $d_\mathrm{np}$ from the eye. Show that $M_\mathrm{A} = 1 + (d_\mathrm{np} - \ell)/f$. (c) Where should the eye be to get the most from the magnifier?
:::

::: exercise exr:opi-two-readers {level=1 kind=context}
A child has a near point of \qty{10}{cm}, and a person of 60 has a near point of \qty{1.0}{m}. Both use the magnifier of @ex:opi-magnifier, with $f = \qty{100}{mm}$ and the image at infinity. (a) For each, divide the angle through the lens by the largest angle that the eye gets without it. (b) Who gains more from the magnifier? Explain why the angular magnification printed on a magnifier uses the standard near point of \qty{25}{cm}.
:::

## The microscope

::: exercise exr:opi-low-power {level=1 kind=computation}
A microscope has an objective with $f_\mathrm{o} = \qty{16}{mm}$, an eyepiece with $f_\mathrm{e} = \qty{25}{mm}$ and the tube length $L = \qty{160}{mm}$. (a) Find $m_\mathrm{o}$ and $M_\mathrm{A}$. (b) Find the distance of the object from the objective, and the distance between the lenses. (c) A red blood cell is \qty{7.5}{\micro m} across. Find the angle that it covers at the eye through the microscope.
:::

::: exercise exr:opi-immersion {level=2 kind=context}
A small object lies under a cover glass with $n = 1.52$ (@fig:opi-exr-immersion). (a) A ray from the object meets the top of the glass at $50^\circ$ from the normal. Show that it cannot leave into the air. (b) Find the largest half-angle in the glass of the rays that can reach a dry objective, with air above the glass. (c) A drop of oil with $n = 1.515$ now fills the gap between the glass and the objective. Find the angle of the ray of (a) in the oil. Find the numerical aperture of an objective that takes in a cone of half-angle $60^\circ$ in the oil.

::: figure fig:opi-exr-immersion {fig=e3-04-exr-immersion width=1}
Rays from a small object under a cover glass. (a) A dry objective. A ray that meets the top of the glass at $50^\circ$ is reflected back, and only a narrow cone leaves into the air. (b) Oil of nearly the index of the glass fills the gap. The same ray goes on almost straight into the objective.
:::
:::

::: exercise exr:opi-bead-microscope {level=2 kind=context}
The glass bead of @exr:lns-bead is \qty{1.0}{mm} across with $n = 1.52$. Both of its principal planes pass through its centre (@sec:lns-matrices), so its focal length is the distance $nD/\big(4(n - 1)\big)$ from the centre to the focus. (a) Find $f$, and the angular magnification of the bead with the image at infinity. (b) How far from the surface of the bead must the object be? (c) Compare the bead with the microscope of @ex:opi-microscope. Give one advantage of each.
:::

## The telescope

::: exercise exr:opi-reversed {level=1 kind=context}
A telescope has $f_\mathrm{o} = \qty{900}{mm}$ and $f_\mathrm{e} = \qty{10}{mm}$ (@fig:opi-predict). (a) Find its angular magnification. (b) You turn it round and look in through the objective. Which lens now does the work of the objective? Find the new angular magnification. (c) Is the image upright? Does a far house show more detail than it does to the eye?
:::

::: exercise exr:opi-telescope-matrix {level=3 kind=derivation}
(a) Multiply the three matrices of a telescope in normal adjustment, and find @eq:opi-telescope-matrix. (b) A ray leaves the centre of the objective at the angle $\alpha$. Find the distance $x$ behind the eyepiece at which it crosses the axis. Show that every such ray crosses there, at the exit pupil of @sec:opi-telescope. (c) A parallel beam of width $D$ enters the objective. Use the entry $M_{11}$ to find the width of the beam that leaves the eyepiece.
:::

::: exercise exr:opi-binocular-choice {level=1 kind=context}
Compare binoculars marked $10 \times 50$ and $8 \times 42$. (a) Find the two exit pupils. (b) At night the pupil of a person of 60 opens to only about \qty{5}{mm}. Does either pair waste light for this person? (c) Both have eyepieces with an apparent field of $50^\circ$. Find the true field of each. Which pair is easier to hold on a bird in flight?
:::

::: exercise exr:opi-erector {level=2 kind=computation}
A refracting telescope with $f_\mathrm{o} = \qty{500}{mm}$ and $f_\mathrm{e} = \qty{25}{mm}$ shows the world upside down. A third lens, with $f = \qty{50}{mm}$, stands \qty{100}{mm} behind the first image and makes a second image \qty{100}{mm} behind itself (@fig:opi-exr-erector). The eyepiece looks at the second image. (a) Find the lateral magnification of the third lens, and show that the final image is upright. (b) Find the new angular magnification and the distance from the objective to the eyepiece. (c) Binoculars turn the image with two prisms instead (@sec:rfr-tir). Give one advantage of the prisms.

::: figure fig:opi-exr-erector {fig=e3-04-exr-erector width=1}
A telescope for use on land, not to scale. The objective makes the image $I_1$, upside down. A third lens, \qty{100}{mm} behind $I_1$, makes the upright image $I_2$, \qty{100}{mm} behind itself. The eyepiece looks at $I_2$.
:::
:::

::: exercise exr:opi-galileo-tube {level=2 kind=context}
(a) Galileo's telescope of @sec:opi-telescope has $f_\mathrm{o} = \qty{1000}{mm}$ and $f_\mathrm{e} = -\qty{50}{mm}$. Find $M_\mathrm{A}$ and the length of the tube. (b) Find the length of a refracting telescope with two converging lenses and the same objective and $|M_\mathrm{A}|$. (c) Find the image of the objective made by the eyepiece of (a). Explain why the eye cannot put its pupil there, and what this means for the field of view.
:::
