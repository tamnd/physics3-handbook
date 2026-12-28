---
title: Huygens and Fresnel
---

M2 built each new wavefront from the wavelets of the old one, by Huygens' principle (M2, Chapter 12, @sec:itf-huygens). It added the wavelets of a gap with their phases, and found how sound spreads behind a door. Two points were left open there: why no wave runs back from a wavefront, and how strong a wavelet is in each direction. Huygens did not meet them, since his rule of 1690 drew only the surface that touches all the wavelets [@huygens1690]. In 1818 Augustin Fresnel gave each wavelet a phase, so that wavelets could cancel as well as add [@fresnel1826]. This section writes his sum with all its factors, and finds when the sum becomes simple.

## Wavelets with phases

Let light of one wavelength $\lambda$ fall straight onto an opaque screen with an opening in it. Call the field of the light at a point of the opening $E_A$. Cut the opening into small patches of area $\mathrm{d}A$. Each patch acts as the source of a spherical wave of the same frequency, called a wavelet. At a point $P$ the distance $r$ away, the wavelet has fallen off as $1/r$. Its phase lags by $kr$, with $k = 2\pi/\lambda$. The field at $P$ is the sum of all the wavelets (@fig:dif-wavelets):
$$ E_P = \frac{i}{\lambda}\int_A E_A\,K(\chi)\,\frac{e^{-ikr}}{r}\,\mathrm{d}A , \qquad K(\chi) = \frac{1 + \cos\chi}{2} . $$ {#eq:dif-huygens-fresnel}
The factor $e^{-ikr}$ is the phase of a wave that has travelled the distance $r$, in the form $e^{i(\omega t - kr)}$ of this book. The angle $\chi$ lies between the normal of the opening and the line from the patch to $P$.

::: figure fig:dif-wavelets {fig=e3-10-wavelets width=1}
(a) A plane wave falls on an opening in an opaque screen. Each patch of the opening sends out a wavelet. Three of them reach the point $P$ along paths of the lengths $r_1$, $r_2$ and $r_3$, which differ by parts of a wavelength. The angle $\chi$ lies between the normal and the line to $P$. (b) The obliquity factor $K(\chi)$ against $\chi$. It is 1 straight ahead and 0 straight back.
:::

Every point of a wavefront acts as the source of a wavelet, and the field beyond is the sum of the wavelets with their phases. This rule is the **Huygens-Fresnel principle**. Two parts of @eq:dif-huygens-fresnel need a word. The factor $K(\chi)$ is called the obliquity factor. It is 1 straight ahead, $1/2$ at right angles and 0 straight back, so the wavelets send no wave backwards. The factor $i/\lambda$ sets the size and the phase of the sum. It follows from one test. With no screen at all, the wavelets of a plane wave must add up to the same plane wave further on. Fresnel had to guess both factors. In 1882 Gustav Kirchhoff derived them from the wave equation [@kirchhoff1883].

The sum needs the field $E_A$ in the opening, and Fresnel made a simple choice. He took the field in the opening to be the field of the light with no screen. On the back of the screen he took the field to be zero. The true field differs from this within about a wavelength of the edge. For an opening many wavelengths wide, that strip is a small part of the whole, and the choice works well.

Near the axis the angle $\chi$ is small, so $K$ is close to 1. Across the opening, the distance $r$ in the denominator changes by a small part of itself. So it can be taken as the distance $L$ to the screen. The phase $kr$ is another matter. A change of $r$ by half a wavelength turns a wavelet round to point the other way. So the phase must be kept with care, even where $r$ hardly changes. This one fact makes all the patterns of this chapter.

## Near and far

Chapter 1 showed that the shadow of a slit changes its shape as the screen moves away. So when can the phase be written in a simple form? Take a long slit of width $a = 2b$, lit straight on, so that $E_A$ is the same at every point. Measure $x'$ across the slit from its middle, and $X$ on a screen at the distance $L$. The distance from the point $x'$ to the point $X$ is
$$ r = \sqrt{L^2 + (X - x')^2} \approx L + \frac{(X - x')^2}{2L} , $$
where the second form uses $\sqrt{1 + u} \approx 1 + u/2$ for small $u$ (math3:N1). Multiply out the square:
$$ r \approx L + \frac{X^2}{2L} - \frac{Xx'}{L} + \frac{x'^2}{2L} . $$
The first two terms are the same for every point of the slit. They give every wavelet the same phase, so they drop out of the irradiance. The third term changes in step with $x'$. With $\theta = X/L$ it is $-x'\theta$, the change of path for a far point in the direction $\theta$, as in Chapter 7. The last term grows as the square of $x'$. At an edge of the slit it adds the path $b^2/(2L)$, and the phase $kb^2/(2L) = \pi b^2/(\lambda L)$.

This phase at the edge is $\pi$ times the number
$$ N_\mathrm{F} = \frac{b^2}{\lambda L} , $$ {#eq:dif-fresnel-number}
called the **Fresnel number**. Here $b$ is the half-width of a slit or the radius of a round hole. The path from an edge is longer than the path from the middle by $N_\mathrm{F}\lambda/2$. So $N_\mathrm{F}$ counts the half wavelengths in this difference.

When $N_\mathrm{F} \ll 1$, the last phase stays much less than $\pi$ even at the edges, and it can be dropped. Then the phase of each wavelet depends on $x'$ only through $x'\theta$. The sum depends only on the direction $\theta$, so the pattern keeps its shape as $L$ grows, and its width grows in proportion to $L$. This is **Fraunhofer diffraction**, or diffraction in the far field. When $N_\mathrm{F}$ is about 1 or more, the last term turns the wavelets near the edges by a large part of a turn. Then the pattern changes its shape with the distance, and it is called Fresnel diffraction, or diffraction in the near field. For $N_\mathrm{F} \gg 1$ the sum gives back the sharp shadow of the ray model, with thin fringes at its edges. @fig:dif-fresnel-number shows all three for one slit.

::: figure fig:dif-fresnel-number {fig=e3-10-fresnel-number width=1 interactive=dif-near-far}
The irradiance behind a slit \qty{1.0}{mm} wide in red light of \qty{650}{nm}, computed from @eq:dif-huygens-fresnel, against the distance $X$ from the axis. Each panel has its own scale, and a grey band marks the width of the slit. (a) At \qty{0.10}{m}, $N_\mathrm{F} = 3.85$: a flat top as wide as the slit, with ripples. (b) At \qty{1.0}{m}, $N_\mathrm{F} = 0.385$: one hump, about as wide as the slit. (c) At \qty{10}{m}, $N_\mathrm{F} = 0.0385$: the far pattern, a central band \qty{13}{mm} wide with weak bands beside it. In the moving figure, move the screen from \qty{1}{mm} to \qty{10}{m}, and watch the shadow turn into the far pattern.
:::

Chapter 1 used the ratio $a^2/(\lambda L)$, with the full width $a$ of the slit. Since $a = 2b$, that ratio is $4N_\mathrm{F}$. For the three slits of @fig:lit-rays-or-waves the Fresnel numbers are 4.8, 0.048 and 0.00048. The far field begins where $L \gg b^2/\lambda$. M2 put its start at about $a^2/\lambda$, which is $4b^2/\lambda$, and so asked for a little more. For a hair \qty{70}{\micro m} thick, $b^2/\lambda$ is \qty{1.9}{mm} in red light. A wall \qty{2.0}{m} away is a thousand times further, so the spots of @fig:dif-opening are a far pattern.

A large opening needs a long way to reach its far field. A slit \qty{1.0}{mm} wide needs much more than \qty{0.38}{m}. A telescope mirror \qty{2.4}{m} across needs much more than \qty{2600}{km}. A lens brings the far field near. Put a lens of focal length $f$ behind the opening. It brings all the light that leaves in the direction $\theta$ to one point of its focal plane, at $X = f\theta$. In the focal plane the phase that the lens adds cancels the last term of the expansion. So the focal plane of a telescope, a camera or an eye shows the far pattern of the opening in front of it. Chapter 11 builds on this fact.

::: example ex:dif-fresnel-lab (Three set-ups)
Find the Fresnel number of each set-up, and say whether it gives a far pattern. (a) A hair \qty{70}{\micro m} thick in a red beam of \qty{650}{nm}, with a wall \qty{2.0}{m} away. (b) A pinhole \qty{1.0}{mm} across in the same beam, with a screen \qty{1.0}{m} away. (c) A window \qty{1.0}{m} wide in sunlight, taken as \qty{550}{nm}, with a wall \qty{5.0}{m} away.

*Estimate.* Compare $b$ with $\sqrt{\lambda L}$, which is about \qty{1}{mm} for (a) and (b) and about \qty{2}{mm} for (c). The hair is much smaller, the pinhole is about the same and the window is far larger.

*Solution.* (a) Here $b = \qty{35}{\micro m}$, and @eq:dif-fresnel-number gives
$$ N_\mathrm{F} = \frac{(35 \times 10^{-6}\,\mathrm{m})^2}{650 \times 10^{-9}\,\mathrm{m} \times 2.0\,\mathrm{m}} = 9.4 \times 10^{-4} . $$
(b) Here $b = \qty{0.50}{mm}$, so $N_\mathrm{F} = (0.50 \times 10^{-3})^2/(650 \times 10^{-9} \times 1.0) = 0.38$. (c) Here $b = \qty{0.50}{m}$, so $N_\mathrm{F} = 0.25/(550 \times 10^{-9} \times 5.0) = 9.1 \times 10^4$.

*Check.* The hair gives a far pattern. The pinhole sits between near and far, so its pattern still changes as the screen moves. The window gives a sharp shadow, with fringes about a millimetre wide at its edges. The three answers follow the estimate.
:::

::: check chk:dif-huygens-fresnel
1. Find the obliquity factor $K$ at $\chi = 0$, $90^\circ$ and $180^\circ$.
2. A slit \qty{0.20}{mm} wide is lit by light of \qty{650}{nm}. Find its Fresnel number at \qty{2.0}{m}, and the distance $b^2/\lambda$ that the far field needs.
3. Near the axis, why may the $1/r$ of @eq:dif-huygens-fresnel be taken as $1/L$, while $e^{-ikr}$ may not be?
4. A lens of focal length \qty{0.50}{m} stands behind a slit. Where in its focal plane does the light that leaves at $\theta = 6.5 \times 10^{-3}$ rad arrive?
:::
