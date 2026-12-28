---
title: What a lens computes
---

The far field of a mask needs room. By @eq:dif-fresnel-number, a mask of half-width $b$ reaches its far field only well beyond the distance $b^2/\lambda$. For a slide \qty{10}{mm} across in red light this is \qty{38}{m}. Yet a lens shows the far pattern in its focal plane, a few centimetres away. Chapter 10 found this with rays. Parallel rays that leave the mask at the angle $\theta$ meet in the focal plane at $X = f\theta$ (@sec:dif-huygens-fresnel). This section finds the same result with waves, and shows what the lens does to the phase of the light.

## The phase of a thin lens

A lens is a piece of glass, thicker in the middle than at the edge. Light that crosses it at the distance $\rho$ from the axis passes through the thickness $\Delta(\rho)$ of glass. Light is slower in glass of index $n$, so the glass adds the optical path $(n - 1)\Delta$ compared with air. A curved face of radius $R$ departs from a flat plane by $\rho^2/(2R)$ at the distance $\rho$ from the axis, when $\rho \ll R$. Take a lens with the radii $R_1$ and $R_2$, in the signs of Chapter 3. Its thickness is then $\Delta(\rho) = \Delta_0 - (\rho^2/2)(1/R_1 - 1/R_2)$, where $\Delta_0$ is the thickness on the axis. By the lensmaker's equation (@eq:lns-lensmaker), $(n - 1)(1/R_1 - 1/R_2) = 1/f$. So the lens adds the optical path
$$ (n - 1)\Delta(\rho) = (n - 1)\Delta_0 - \frac{\rho^2}{2f} . $$
An extra path $\ell$ multiplies a wave by $e^{-ik\ell}$, in the sign of Chapter 10. The first term is the same for every $\rho$, so it adds only a constant phase. Leave it out, and the lens multiplies the field by
$$ t_\mathrm{L}(\rho) = e^{ik\rho^2/(2f)} . $$ {#eq:fop-lens-phase}

Why this phase? A wave that converges on the focus, a distance $f$ behind the lens, must reach the focus in step from every point of the lens. The path from the lens at $\rho$ to the focus is $\sqrt{f^2 + \rho^2} \approx f + \rho^2/(2f)$. It is longer at the edge, by $\rho^2/(2f)$. The lens makes the path through the glass shorter at the edge by the same amount (@fig:fop-lens-phase). So every wavelet reaches the focus with the same phase, and that is what focusing means.

::: figure fig:fop-lens-phase {fig=e3-11-lens-phase width=1}
(a) A thin lens, thicker on the axis than at the edge. A plane wave comes in from the left, and a wave that converges on the focus leaves it. (b) For a lens with $f = \qty{200}{mm}$, two optical paths against the distance $\rho$ from the axis, each counted from its value on the axis. The path through the glass falls by $\rho^2/(2f)$, and the path from the lens to the focus grows by $\rho^2/(2f)$. Their sum is the same for every $\rho$. At $\rho = \qty{10}{mm}$ each has changed by \qty{0.25}{mm}.
:::

## The transform in the focal plane

Now put a mask of transmission $t(x')$ close against the lens, and light it with a plane wave. Work in one dimension, since $y'$ adds the same factors. Right behind the lens the field is $t(x')e^{ikx'^2/(2f)}$. The screen stands in the focal plane, at the distance $f$. For small angles, the path from $x'$ to the point $X$ of the screen is the one of @sec:dif-huygens-fresnel, with $f$ in place of $L$:
$$ r \approx f + \frac{(X - x')^2}{2f} = f + \frac{X^2}{2f} - \frac{Xx'}{f} + \frac{x'^2}{2f} . $$
Each wavelet brings the factor $e^{-ikr}$. The last term of $r$ gives $e^{-ikx'^2/(2f)}$, which cancels the phase of the lens. The terms $f$ and $X^2/(2f)$ do not depend on $x'$, so they come out of the integral. What is left is
$$ E(X) = C\,e^{-ikX^2/(2f)}\int t(x')\,e^{ikXx'/f}\,\mathrm{d}x' . $$
The exponent $kXx'/f$ equals $2\pi x'X/(\lambda f)$. So the integral is the transform of @eq:fop-transform, and
$$ E(X) = C\,e^{-ikX^2/(2f)}\,T\!\left(\frac{X}{\lambda f}\right) , \qquad f_x = \frac{X}{\lambda f} . $$ {#eq:fop-lens-transform}
The irradiance in the focal plane is proportional to $|T(X/\lambda f)|^2$. It is the far pattern of the mask, with the focal length in place of the distance $L$. This is the **Fourier transform by a lens**.

The factor $e^{-ikX^2/(2f)}$ is a phase that curves across the focal plane. It leaves the irradiance as it is. It disappears when the mask stands a distance $f$ in front of the lens, in its front focal plane [@goodman2017]. The focal plane then holds the exact transform, in phase as well as in size. A mask at any other distance in front of the lens gives the same irradiance, $|T(X/\lambda f)|^2$, with another curved phase. This holds as long as the lens is wide enough to catch the light.

The waves also give a picture of the result (@fig:fop-lens-focus). Each spatial frequency of the mask is a plane wave, which leaves at the angle with $\sin\theta = \lambda f_x$. A lens bends all the rays of one plane wave to one point of its focal plane, at $X = f\tan\theta$, close to $f\theta$ (@sec:lns-images). So each point of the focal plane collects one spatial frequency of the mask, at $X = \lambda f f_x$.

::: figure fig:fop-lens-focus {fig=e3-11-lens-focus width=1}
A grating close in front of a thin lens of focal length $f$, lit by a plane wave from the left. The grating sends out three plane waves, at the orders $-1$, 0 and 1. The lens bends the rays of each wave to one point of its focal plane. The dot of the order 1 lies at $X = \lambda f/d$ from the axis.
:::

## The scale of the transform

@eq:fop-lens-transform puts the spatial frequency $f_x$ at the distance
$$ X = \lambda f f_x $$ {#eq:fop-scale}
from the axis. A lens of longer focal length spreads the pattern wider, in step with $f$. A longer wavelength does the same. The product $\lambda f$ sets the scale of the transform.

::: example ex:fop-lens-scale (The scale of a lens of 200 mm)
The grating of @ex:fop-grating-angle, with 100 lines per millimetre, stands close in front of a lens of focal length \qty{200}{mm}. Find where the first dots lie in the focal plane, in red light of \qty{650}{nm} and in green light of \qty{532}{nm}.

*Estimate.* On a wall \qty{2.0}{m} away the first dots lay \qty{130}{mm} out. The focal length is ten times shorter, so the dots should be about ten times closer, near \qty{13}{mm}.

*Solution.* By @eq:fop-scale, in red light
$$ X = 650 \times 10^{-9}\,\mathrm{m} \times 0.200\,\mathrm{m} \times 1.0 \times 10^5\,\mathrm{m^{-1}} = \qty{13.0}{mm} . $$
In green light the same steps give $X = \qty{10.6}{mm}$.

*Check.* The angle of the red dots is 0.065 rad, as on the wall, and $f\theta = 200\,\mathrm{mm} \times 0.065 = 13.0\,\mathrm{mm}$. The green dots lie closer to the axis by the ratio of the wavelengths, 0.82.
:::

This answers the question of @fig:fop-predict. When the slide moves \qty{2}{mm} sideways, the dots stay where they are. By @eq:fop-shift the move changes only the phase of the transform, and the focal plane shows its irradiance. The dots are not images of the slits. Each dot is one spatial frequency of the whole grating, and every lit part of the grating sends light into it. When the slide moves closer to the lens, the dots stay as well, since only the curved phase changes. The focal length and the wavelength do move the dots (@fig:fop-scale).

::: figure fig:fop-scale {fig=e3-11-scale width=1}
The dots of a grating of bars with 100 lines per millimetre, in the focal plane of three lenses, computed for red light of \qty{650}{nm}. (a) A lens of \qty{100}{mm}, with the first dots \qty{6.5}{mm} from the middle. (b) A lens of \qty{200}{mm}, with the first dots at \qty{13.0}{mm}. (c) A lens of \qty{400}{mm}, with the first dots at \qty{26.0}{mm}. In each row the third dots lie three times as far out as the first.
:::

::: check chk:fop-lens
1. A lens of focal length \qty{200}{mm} is used in light of \qty{650}{nm}. Find the phase that it adds at $\rho = \qty{5.0}{mm}$, beyond its phase on the axis, in radians and in wavelengths.
2. A mask stands against a lens of focal length \qty{50}{mm}, in light of \qty{633}{nm}. Where in the focal plane does the spatial frequency \qty{20}{mm^{-1}} arrive?
3. Why does the curved phase $e^{-ikX^2/(2f)}$ not show in a photo of the focal plane?
4. A slit \qty{0.10}{mm} wide stands against a lens of \qty{200}{mm}, in light of \qty{650}{nm}. Find the width of the central band in the focal plane.
:::
