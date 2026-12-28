---
title: The single slit
---

M2 found the spread of sound behind a door. It treated the doorway as a row of many sources, added them as a geometric series, and let their number grow (M2, Chapter 12, @eq:itf-gap-intensity). Light through a slit obeys the same law. In the far field the sum of @sec:dif-huygens-fresnel turns into one short integral, and a chain of phasors shows the shape of its answer. This section finds the pattern of a slit both ways. Then it answers the question of @fig:dif-predict.

## The sum over the slit

Take a long slit of width $a$, lit straight on by light of wavelength $\lambda$, and look far away, where $N_\mathrm{F} \ll 1$. A point of the screen lies in the direction $\theta$ from the middle of the slit. A wavelet from the point $x'$ of the slit has the shorter path $r = r_0 - x'\sin\theta$, where $r_0$ is the path from the middle. All other factors of @eq:dif-huygens-fresnel are the same for every wavelet. So the field at the screen is a constant $C$ times one integral:
$$ E(\theta) = C\int_{-a/2}^{a/2} e^{ikx'\sin\theta}\,\mathrm{d}x' . $$
The integral of an exponential is the exponential divided by the factor in front of $x'$:
$$ \int_{-a/2}^{a/2} e^{ikx'\sin\theta}\,\mathrm{d}x' = \frac{e^{ika\sin\theta/2} - e^{-ika\sin\theta/2}}{ik\sin\theta} = \frac{2\sin(ka\sin\theta/2)}{k\sin\theta} . $$
Write $\beta$ for the angle $ka\sin\theta/2$. Then the integral is $a\sin\beta/\beta$. Straight ahead $\beta = 0$, and the integral is $a$, so the field there is $E(0) = Ca$. The irradiance goes as the square of the field, and
$$ I = I_0\left(\frac{\sin\beta}{\beta}\right)^2 , \qquad \beta = \frac{\pi a\sin\theta}{\lambda} . $$ {#eq:dif-slit}
Here $I_0$ is the irradiance straight ahead. The pattern of @eq:dif-slit is the **single-slit pattern**. It is the law of M2 with $\Phi = 2\beta$, now found in one step.

The integral is more than a trick. It adds the field of the opening with the phase $e^{ikx'\sin\theta}$, which grows in step with $x'$. This sum is the Fourier transform of the field in the opening (math3:N8). So the far pattern of any opening is the Fourier transform of its field, and for a slit the field is a box. Chapter 11 builds a whole branch of optics on this fact.

## The phasor arc

Why does the pattern fall to zero at some angles? Cut the slit into many narrow strips of equal width. Each strip sends a wavelet of the same strength, which is a short phasor. In the direction $\theta$ each strip is a little further from the screen than its neighbour, by the same amount. So each phasor is turned from the one before it by the same small angle. Put them tip to tail, and they bend into an arc of a circle (@fig:dif-slit-phasors).

::: figure fig:dif-slit-phasors {fig=e3-10-slit-phasors width=1 interactive=dif-slit}
The phasors of the strips of a slit, tip to tail, with the sum drawn from the start of the chain to its end. The length of the chain is $E_0$, the field straight ahead. (a) At $\beta = \pi/2$ the chain is half a circle, and the sum has the length $0.637E_0$. (b) At $\beta = \pi$ it closes into a full circle, and the sum is zero. (c) At $\beta = 3\pi/2$ it curls round one and a half times, and the sum has the length $0.212E_0$. In the moving figure, set the width of the slit and the angle, and watch the chain curl as the pattern spreads.
:::

Straight ahead, all the phasors point the same way. Their chain is straight, with the length $E_0$. At another angle the chain keeps its length $E_0$ but bends. The strips at the two edges differ in path by $a\sin\theta$. So from its first phasor to its last, the chain turns through the angle $ka\sin\theta = 2\beta$. An arc of the length $s$ that turns through the angle $\phi$ has the radius $s/\phi$. The straight chord between its ends has the length $2(s/\phi)\sin(\phi/2)$. Put in $s = E_0$ and $\phi = 2\beta$:
$$ E = \frac{2E_0}{2\beta}\sin\beta = E_0\,\frac{\sin\beta}{\beta} . $$
This is the field of @eq:dif-slit again, now from a drawing.

The drawing shows where the zeros come from. When the chain turns through one full turn, $2\beta = 2\pi$, it closes into a circle and the sum is zero. Another way to see it is to pair the strips. At this angle the edges differ in path by one wavelength. Each strip in the upper half of the slit then has a partner, $a/2$ lower, whose path differs by half a wavelength. The two cancel, and so does every pair. Two, three or more full turns close the chain again. So the zeros lie where
$$ a\sin\theta = m\lambda , \qquad m = \pm 1, \pm 2, \ldots $$ {#eq:dif-slit-zeros}
The case $m = 0$ is not a zero, since there the chain is straight.

## Zeros and side bands

@fig:dif-sinc draws @eq:dif-slit against $\beta/\pi$. The central band reaches from $\beta = -\pi$ to $\beta = \pi$. The side bands lie between the zeros, and each is half as wide as the central band. They are weak. At the top of the first side band the chain has curled round about one and a half times. Its sum is only the diameter of a small circle. The first side band has 4.7 percent of the irradiance at the centre, and the second has 1.6 percent.

::: figure fig:dif-sinc {fig=e3-10-sinc width=1}
The single-slit pattern, @eq:dif-slit, against $\beta/\pi$, on (a) a linear scale and (b) a scale ten times taller that shows the side bands. The zeros lie at the whole numbers. The first two side bands reach 0.047 and 0.016 of the centre, at $\beta = 1.430\pi$ and $2.459\pi$, a little inside the middles between the zeros.
:::

The tops of the side bands lie a little closer to the centre than the middles between the zeros. There the falling factor $1/\beta^2$ pulls the peak inwards. They lie where the slope of $\sin\beta/\beta$ is zero, at $\tan\beta = \beta$ (@exr:dif-side-maxima). Most of the light stays in the central band. A sum of @eq:dif-slit over all angles shows that 90 percent of the light that passes the slit falls between the first two zeros. Chapter 7 drew the fringes of two slits as if each slit had no width. Real slits have a width, and the fringes of two slits are multiplied by the pattern of one, as @exr:dif-double-slit works out.

## A narrow slit, a wide band

Now return to the wall. A slit much wider than the wavelength spreads light by small angles, so $\sin\theta \approx \theta$. A point at the height $y$ on a wall at the distance $L$ lies at $\theta = y/L$. The first zeros, $m = \pm 1$, lie at $y = \pm\lambda L/a$. The width of the central band between them is
$$ W = \frac{2\lambda L}{a} . $$ {#eq:dif-band-width}
The band gets wider as the slit gets narrower.

::: example ex:dif-slit-band (The central band of a slit)
A red laser pointer of \qty{650}{nm} lights a slit \qty{0.10}{mm} wide. Find the width of the central band on a wall \qty{2.0}{m} away.

*Estimate.* Chapter 1 gave a spread of about $\lambda/a$ on each side, here $6.5 \times 10^{-3}$ rad. At \qty{2.0}{m} this is about \qty{13}{mm} each way, so the band should be about \qty{26}{mm} wide.

*Solution.* First check that the wall lies in the far field. With $b = \qty{0.050}{mm}$, @eq:dif-fresnel-number gives $N_\mathrm{F} = (5.0 \times 10^{-5})^2/(650 \times 10^{-9} \times 2.0) = 1.9 \times 10^{-3}$, far less than 1. Then @eq:dif-band-width gives
$$ W = \frac{2 \times 650 \times 10^{-9}\,\mathrm{m} \times 2.0\,\mathrm{m}}{1.0 \times 10^{-4}\,\mathrm{m}} = \qty{26.0}{mm} . $$

*Check.* The angle $6.5 \times 10^{-3}$ rad is small, so the step $\sin\theta \approx \theta$ errs by less than one part in $10^5$. M2 found \qty{25}{mm} for the same slit in light of \qty{633}{nm}, which fits. The band is 260 times wider than the slit.
:::

This answers the question of @fig:dif-predict. When the blades close from 0.10 to \qty{0.05}{mm}, the central band grows from 26 to \qty{52}{mm} (@fig:dif-slit-widths). It also gets much dimmer. The field straight ahead is $Ca$, so the irradiance at the centre goes as $a^2$. Half the width lets through half the light, and spreads it over twice the width. So the centre falls to a quarter.

::: figure fig:dif-slit-widths {fig=e3-10-slit-widths width=1}
The pattern on a wall \qty{2.0}{m} behind a slit, in red light of \qty{650}{nm}, for slits 0.20, 0.10 and \qty{0.05}{mm} wide. The central bands are 13, 26 and \qty{52}{mm} wide. All three curves use the irradiance at the centre of the widest slit as their unit. The centre falls to a quarter each time the slit is halved.
:::

## A rectangle

A rectangular hole of width $a_x$ and height $a_y$ is a slit in two directions at once. The phase of a wavelet now depends on both of its coordinates, $x'$ across and $y'$ up. Take $\theta_x$ and $\theta_y$ as the angles of the far point to the side and upwards. Then the phase factor is $e^{ikx'\sin\theta_x}e^{iky'\sin\theta_y}$, and the integral over the rectangle splits into a product of two slit integrals. So
$$ I = I_0\left(\frac{\sin\beta_x}{\beta_x}\right)^2\left(\frac{\sin\beta_y}{\beta_y}\right)^2 , \qquad \beta_x = \frac{\pi a_x\sin\theta_x}{\lambda} , \quad \beta_y = \frac{\pi a_y\sin\theta_y}{\lambda} . $$ {#eq:dif-rectangle}
The pattern is a grid of spots, with the brightest along the two axes (@fig:dif-rectangle). The narrow side of the hole gives the wide spread. A hole that is wide and low makes a pattern that is narrow and tall.

::: figure fig:dif-rectangle {fig=e3-10-rectangle width=1}
(a) A rectangular hole \qty{0.20}{mm} wide and \qty{0.10}{mm} high. (b) Its far pattern on a wall \qty{2.0}{m} away in red light of \qty{650}{nm}, computed from @eq:dif-rectangle and shaded on a logarithmic scale. The central spot is \qty{13}{mm} wide and \qty{26}{mm} high, turned a right angle from the shape of the hole.
:::

::: check chk:dif-slit
1. On a wall \qty{2.0}{m} away, the first zeros of a slit lie \qty{10}{mm} on each side of the centre in light of \qty{650}{nm}. Find the width of the slit.
2. Why is the first zero where the edges differ in path by one wavelength, and not by half a wavelength?
3. Find the irradiance of @eq:dif-slit at $\beta = \pi/2$, and the angle where it falls there for the slit of @ex:dif-slit-band.
4. A slit is made three times wider. By what factors do the width of the central band and the irradiance at its centre change?
:::
