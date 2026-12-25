---
title: The Airy disc
---

Almost every star is so far away that it is a point for any telescope. Yet a good telescope at high power shows it as a small disc with a faint ring or two around it. The disc is not the star. It is set by the round opening of the telescope, through $J_1$, and its size limits the finest detail that any lens or mirror can show.

## Light through a round opening

Let a plane wave of light, with the wavelength $\lambda$ and $k = 2\pi/\lambda$, fall straight onto a round opening of radius $R$ and diameter $D = 2R$. Far behind the opening, or in the focal plane of a lens, the light that goes off at the angle $\theta$ is the sum of wavelets from every point of the opening. Take a point at the distance $\rho$ from the centre and at the angle $\varphi$ in the plane of the opening, measured from the direction in which $\theta$ tilts. Its path differs from that of the wavelet from the centre by $\rho\sin\theta\cos\varphi$ (@fig:bsl-aperture). So the amplitude is
$$ A(\theta) \propto \int_0^R\!\!\int_0^{2\pi} e^{-iq\rho\cos\varphi}\,\mathrm{d}\varphi\;\rho\,\mathrm{d}\rho , \qquad q = k\sin\theta . $$ {#eq:bsl-aperture}

::: figure fig:bsl-aperture {fig=f4-10-aperture width=1}
Light through a round opening. (a) The opening seen face on: a point at the distance $\rho$ from the centre and the angle $\varphi$ from the direction of tilt. (b) Seen from the side: a plane wave comes in from the left, and the light that leaves at the angle $\theta$ from that point travels a path that differs from that of the light from the centre by $\rho\sin\theta\cos\varphi$ (accent).
:::

The angle integral is a Bessel function. Expand the exponential in powers. The odd powers of $\cos\varphi$ average to zero round the circle. The even ones average to $\overline{\cos^{2j}\varphi} = (2j)!/\bigl(4^j(j!)^2\bigr)$. Term by term,
$$ \frac{1}{2\pi}\int_0^{2\pi}e^{ix\cos\varphi}\,\mathrm{d}\varphi = \sum_{j=0}^{\infty}\frac{(-1)^jx^{2j}}{(2j)!}\,\frac{(2j)!}{4^j(j!)^2} = \sum_{j=0}^{\infty}\frac{(-1)^j}{(j!)^2}\left(\frac{x}{2}\right)^{2j} = J_0(x) , $$
which is @eq:bsl-series with $n = 0$. The radial integral then follows from the rule $(xJ_1)' = xJ_0$ of @eq:bsl-derivatives: $\int_0^RJ_0(q\rho)\,\rho\,\mathrm{d}\rho = RJ_1(qR)/q$. Divide by the value at $\theta = 0$, where $J_1(x) \approx x/2$, and square the amplitude to get the brightness:
$$ I(\theta) = I_0\left(\frac{2J_1(v)}{v}\right)^2 , \qquad v = kR\sin\theta = \frac{\pi D\sin\theta}{\lambda} . $$ {#eq:bsl-airy}
This is the Airy pattern, worked out by George Airy for the image of a star [@airy1835].

## The disc and its rings

The centre is bright, and the first dark ring falls at the first zero of $J_1$, $v = j_{1,1} = 3.8317$. So the angle from the centre to the first dark ring is
$$ \sin\theta_1 = \frac{3.8317}{\pi}\,\frac{\lambda}{D} = 1.22\,\frac{\lambda}{D} . $$ {#eq:bsl-rayleigh}
A slit of width $D$ has its first dark band at $\lambda/D$. The round opening gives a wider disc, by the factor $1.22$, because a circle is wide in the middle and narrow near its edges. A slit is equally wide everywhere. The narrow parts let less light through, so the opening acts as if it were a little smaller.

Outside the disc the brightness rises again to rings (@fig:bsl-airy). The first bright ring is at $v = 5.1356$, where the slope of $J_1(v)/v$ is zero. It has only \qty{1.75}{\%} of the brightness at the centre. The next dark ring is at the second zero of $J_1$, $v = 7.0156$, and later rings come closer to a spacing of $\pi$ in $v$, as the zeros of @sec:bsl-functions do. Most of the light stays in the disc: the share inside the first dark ring is $1 - J_0(3.8317)^2 = 0.838$, as @exr:bsl-encircled shows.

::: figure fig:bsl-airy {fig=f4-10-airy width=1 interactive=bsl-airy}
The Airy pattern of @eq:bsl-airy. (a) The brightness against $v = \pi D\sin\theta/\lambda$ (accent), and the same curve times $50$ (thin) to show the rings. The dark rings sit at $v = 3.83$ and $7.02$, and the first bright ring at $v = 5.14$ has \qty{1.75}{\%} of the centre. (b) Two points at the angle $\theta_1$ apart, the Rayleigh limit: the two patterns (dashed) and their sum (accent), which dips to \qty{73.5}{\%} between the peaks. In the moving figure, set the diameter of the opening, the wavelength and the angle between the two points, and read the angle $\theta_1$ and the dip between the peaks.
:::

## Two stars and an eye

Two stars at a small angle apart make two Airy patterns side by side. Lord Rayleigh took them to be seen apart when the centre of one falls on the first dark ring of the other [@rayleigh1879]. Then their sum dips to \qty{73.5}{\%} between the peaks, and the eye sees two. The smallest angle that a round opening can resolve, the **Airy resolution limit**, is therefore $\theta_1$ of @eq:bsl-rayleigh.

In daylight the pupil of the eye is about \qty{3}{mm} across. For green light of \qty{550}{nm}, $\theta_1 = 1.22\times\qty{550e-9}{m}/\qty{3e-3}{m} = \qty{2.24e-4}{rad}$, or \qty{0.77}{′}. Normal sharp sight tells apart two points about \qty{1}{′} apart, so the eye works close to the limit that its pupil sets. A telescope with a mirror \qty{20}{cm} across has $\theta_1 = \qty{0.69}{″}$. On the ground the air blurs a star to about \qty{1}{″} on a good night, because warm and cool pockets bend the light. A larger mirror on the ground gathers more light, but it shows little finer detail unless the blur of the air is taken out. The Hubble Space Telescope, \qty{2.4}{m} across and above the air, reaches $\theta_1 = \qty{0.052}{″}$ at \qty{500}{nm}.

::: example ex:bsl-phone-camera (Do the pixels of a phone camera beat the lens?)
A main phone camera has a lens of focal length $f = \qty{6.0}{mm}$ and the f-number $N = f/D = 1.8$. Its sensor has pixels \qty{1.2}{\mu m} wide. How large is the Airy disc on the sensor in green light, \qty{550}{nm}? Would smaller pixels show finer detail?

*Estimate.* The disc on the sensor has a radius of about $f\lambda/D = N\lambda \approx \qty{1}{\mu m}$, close to one pixel.

*Solution.* The opening is $D = \qty{6.0}{mm}/1.8 = \qty{3.3}{mm}$. A ray at the angle $\theta$ lands at the distance $f\theta$ from the centre of the image. By @eq:bsl-rayleigh the radius of the first dark ring on the sensor is
$$ r_1 = f\theta_1 = 1.22\,N\lambda = 1.22\times 1.8\times\qty{0.55}{\mu m} = \qty{1.21}{\mu m} . $$
The disc is \qty{2.4}{\mu m} across, the width of two pixels. Two points are resolved when their images are $r_1$ apart, one pixel. Pixels half as wide would put two pixels across that gap and help a little. Much smaller ones would sample the same blur more finely and show no finer detail. In red light at \qty{650}{nm} the disc is \qty{18}{\%} larger.

*Check.* Only the ratio $N = f/D$ enters, not $f$ and $D$ apart. A lens twice as long with twice the opening makes the same disc on the sensor, as the f-number promises to a photographer.
:::

The same limit holds for a microscope. There the rule is written with the cone of light that the lens takes in from the sample, and the finest detail comes out near \qty{0.2}{\mu m} in blue light. Finer detail needs shorter waves, or other tricks. Waves that are not light obey the same rule. A loudspeaker that moves as a flat piston sends its sound into a cone, with its first silent ring at $\sin\theta_1 = 1.22\,\lambda/D$. So does an ultrasound probe.

::: check chk:bsl-airy
1. At what angle is the first dark ring for red light, \qty{650}{nm}, through a round hole \qty{0.10}{mm} across? How large is the dark ring on a wall \qty{3.0}{m} away?
2. Why does the factor $1.22$ come from the first zero of $J_1$ and not of $J_0$?
3. A telescope is twice as wide as another. By what factor is its smallest resolved angle smaller? By what factor does it gather more light?
:::
