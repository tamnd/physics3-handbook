---
title: Diffraction as a transform
---

The chapter began with a hair in a laser beam and a row of spots on the wall. Why should that row be a Fourier transform? The answer needs only the sum of waves of the opening and the integral @eq:ftr-transform. The place across the beam takes the role of the time. E3, Chapter 10 treats diffraction as optics. Here we read the same patterns as transforms, so that the rules of @sec:ftr-rules give them in a line or two.

## The far field is a transform

Let a plane wave of the wavelength $\lambda$ fall on a screen across its path. The screen lets through the amplitude $a(x)$ at the height $x$. A slit has $a = 1$ in the opening and $0$ elsewhere. Each strip $\mathrm{d}x$ of the opening sends a wave towards a far point in the direction $\theta$ (@fig:ftr-fraunhofer). The path from the height $x$ is shorter than the path from $x = 0$ by $x\sin\theta$. For a wave $e^{ikr}$, with $k = 2\pi/\lambda$, that brings the factor $e^{-ikx\sin\theta}$. Adding the strips gives
$$ E(\theta) \propto \int_{-\infty}^{\infty} a(x)\,e^{-ikx\sin\theta}\,\mathrm{d}x = \tilde{a}(k\sin\theta) , \qquad I(\theta) \propto |\tilde{a}(k\sin\theta)|^2 . $$ {#eq:ftr-fraunhofer}
The light far away is the transform of the screen, read at the wave number $q = k\sin\theta$. A fine detail of the screen, of a high wave number, sends light to a large angle. On a wall at the distance $L$, the place $y = L\tan\theta$ is close to $L\sin\theta$ for small angles, so the wall shows $|\tilde{a}|^2$ at $q = 2\pi y/(\lambda L)$.

::: figure fig:ftr-fraunhofer {fig=f4-03-fraunhofer width=0.8}
The waves from two strips of a screen, at the heights $0$ and $x$, towards a far point in the direction $\theta$. The path from $x$ is shorter by $x\sin\theta$ (the short side of the shaded triangle), so its phase differs by $kx\sin\theta$.
:::

The sum treats the waves from the strips as parallel, so it holds when the wall is far away. A screen of width $d$ needs $L \gg d^2/\lambda$. For the hair of the opening, $d^2/\lambda$ is about \qty{1}{cm}, and a wall at \qty{2.5}{m} is far enough. A lens brings the far field to its focal plane at any distance, and E3, Chapter 11 builds Fourier optics on that.

## One slit and one hair

A slit of width $d$ has the aperture of a rectangle, so by @eq:ftr-rect
$$ \tilde{a}(q) = d\operatorname{sinc}\frac{qd}{2} , \qquad I(\theta) = I_0\operatorname{sinc}^2\frac{\pi d\sin\theta}{\lambda} . $$ {#eq:ftr-slit}
The dark places fall where $\sin\theta = n\lambda/d$ for $n = \pm 1, \pm 2, \dots$, and on the wall they lie $\lambda L/d$ apart. This is the pattern of @fig:ftr-opening. The narrower the slit, the wider the pattern, as the scaling rule @eq:ftr-scaling says.

A hair is the opposite of a slit. It stops the light in a strip of width $d$ and lets the rest of the beam pass. If the beam has the profile $b(x)$, the hair leaves $a = b - b\,r$, where $r$ is the rectangle of the slit. The beam hardly changes across the hair, so $b\,r$ is close to $b(0)\,r$, and by linearity
$$ \tilde{a}_{\text{hair}}(q) \approx \tilde{b}(q) - b(0)\,d\operatorname{sinc}\frac{qd}{2} . $$ {#eq:ftr-babinet}
The beam is wide, a millimetre or more, so $\tilde{b}$ is narrow and gives only the bright spot in the middle of the wall. Away from it the hair and the slit have the same $|\tilde{a}|^2$: the same dark places, $\lambda L/d$ apart (@fig:ftr-babinet). This is Babinet's principle, and it is why a hair can stand in for a slit.

::: figure fig:ftr-babinet {fig=f4-03-babinet width=1}
A slit and a hair of the same width $d = \qty{80}{\mu m}$ in a Gaussian beam of the radius $w = \qty{0.5}{mm}$, for $\lambda = \qty{650}{nm}$ and $L = \qty{2.5}{m}$. (a) The amplitude let through by the slit (accent) and by the hair (ink) across the beam, near the centre. (b) The light on the wall, on a logarithmic scale, against $y$. The hair (dashed) adds the narrow spot of the beam in the middle. Away from it the two patterns lie on top of each other, with the same dark places (dots).
:::

::: example ex:ftr-hair-width (The width of a hair from its spots)
A red pointer of the wavelength $\lambda = \qty{650}{nm}$ shines past a hair onto a wall at $L = \qty{2.50}{m}$. The fourth dark spots on the two sides of the centre are \qty{164}{mm} apart. Find the width of the hair, and check that the wall is in the far field.

*Estimate.* The spots are about \qty{20}{mm} apart, as in the opening, so the hair should be close to \qty{80}{\mu m}.

*Solution.* Between the fourth dark spot on one side and the fourth on the other there are eight steps, so the spots are $\qty{164}{mm}/8 = \qty{20.5}{mm}$ apart. By @eq:ftr-slit and Babinet's principle that step is $\lambda L/d$, so
$$ d = \frac{\lambda L}{\qty{20.5}{mm}} = \frac{\qty{650e-9}{m} \times \qty{2.50}{m}}{\qty{0.0205}{m}} = \qty{79.3}{\mu m} . $$
The far field needs $L \gg d^2/\lambda = \qty{9.67}{mm}$, and \qty{2.50}{m} is some 260 times more.

*Check.* The fourth spot lies at the angle $\theta = \qty{0.082}{m}/\qty{2.50}{m} = 0.0328$, where $\tan\theta$ and $\sin\theta$ differ by $0.05\,\%$. Using $y = L\sin\theta$ costs nothing at this precision.
:::

## Two slits

Two slits of width $d$ with their centres a distance $s$ apart give the aperture $r(x - s/2) + r(x + s/2)$. The shift rule @eq:ftr-shift turns each copy into $\tilde{r}$ times a phase, and the two phases add to a cosine:
$$ \tilde{a}(q) = d\operatorname{sinc}\frac{qd}{2}\,\bigl(e^{-iqs/2} + e^{iqs/2}\bigr) = 2d\operatorname{sinc}\frac{qd}{2}\cos\frac{qs}{2} . $$
So the pattern is the pattern of one slit times the fringes of two points:
$$ I(\theta) = I_0\operatorname{sinc}^2\frac{\pi d\sin\theta}{\lambda}\,\cos^2\frac{\pi s\sin\theta}{\lambda} . $$ {#eq:ftr-two-slits}
The fringes lie $\lambda L/s$ apart on the wall, and the envelope of one slit has its zeros $\lambda L/d$ apart. When $s/d$ is a whole number, the fringe of the order $s/d$ falls on the first zero of the envelope and is missing (@fig:ftr-two-slits). @exr:ftr-two-pulses met the same product in the time: two pulses, one after the other, give a spectrum with fringes under the envelope of one pulse.

::: figure fig:ftr-two-slits {fig=f4-03-two-slits width=1}
Two slits of width $d = \qty{0.10}{mm}$, with their centres $s = \qty{0.50}{mm}$ apart, for $\lambda = \qty{650}{nm}$ and $L = \qty{2.5}{m}$. (a) The aperture $a(x)$. (b) The light on the wall (accent) under the envelope of one slit (dashed), against $y$. The fringes are \qty{3.25}{mm} apart, and the fifth fringe on each side falls on the first zero of the envelope at \qty{16.25}{mm} (dots).
:::

The two slits are a convolution: one slit convolved with two points $s$ apart. In @sec:ftr-rules convolution became a product, and here the product is the envelope times the fringes. A grating of many slits works in the same way (@exr:ftr-grating).

## The spread of a beam

The width rule @eq:ftr-width-rule holds in space for $a(x)$ and $\tilde{a}(q)$: $\Delta x\,\Delta q \ge 1/2$. With $q = k\sin\theta$, a beam that is narrow across must spread in angle. A laser beam has a Gaussian profile, the shape with the least spread. If its intensity falls as $e^{-2x^2/w^2}$, the amplitude is a Gaussian with $\sigma = w/\sqrt{2}$, and @eq:ftr-gaussian gives the intensity in the far field as $e^{-w^2q^2/2}$. This falls to $e^{-2}$ of its peak at $q = 2/w$, so the beam spreads at the angle
$$ \theta \approx \frac{\lambda}{\pi w} . $$ {#eq:ftr-beam-spread}
A pointer with $w = \qty{0.5}{mm}$ at \qty{650}{nm} spreads at $\qty{4.1e-4}{rad}$, so the radius of its spot grows by about \qty{1}{mm} on a wall at \qty{2.5}{m}. That spot is the bright middle of the hair pattern in @fig:ftr-babinet. A wider beam spreads less, and @exr:ftr-beam-moon sends one to the Moon.

::: check chk:ftr-diffraction
1. The dark spots of a slit lie \qty{12}{mm} apart on a wall. Where do they lie if the slit is made half as wide?
2. Why does a hair give the same dark spots as a slit of the same width, but not the same middle?
3. Two slits have $s = 3d$. Which fringes are missing?
4. A beam is made twice as wide. What happens to the angle at which it spreads?
:::
