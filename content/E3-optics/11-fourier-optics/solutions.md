---
title: Solutions
---

## Check yourself

::: answer chk:fop-ready
1. $\cos\phi = (e^{i\phi} + e^{-i\phi})/2$. The phasor $e^{i\phi}$ has the length 1 for every $\phi$.
2. The integral is $(e^{iqa/2} - e^{-iqa/2})/(iq) = 2\sin(qa/2)/q$. As $q$ goes to 0, $\sin(qa/2) \approx qa/2$, so the integral goes to $a$.
3. $\sin\theta = \lambda/a = 650 \times 10^{-9}/(1.0 \times 10^{-4}) = 6.5 \times 10^{-3}$, so $\theta = 6.5 \times 10^{-3}$ rad, or $0.37^\circ$.
4. In the focal plane, $\qty{200}{mm} \times 0.010 = \qty{2.0}{mm}$ from the axis.
5. $(z^N - 1)/(z - 1)$.
:::

::: answer chk:fop-transform
1. $f_x = \qty{250}{mm^{-1}} = \qty{2.5e5}{m^{-1}}$. Then $\sin\theta = 532 \times 10^{-9} \times 2.5 \times 10^5 = 0.133$, so $\theta = 7.64^\circ$.
2. $f_x = X/(\lambda L) = 0.012/(600 \times 10^{-9} \times 1.5) = \qty{1.33e4}{m^{-1}}$, which is 13.3 lines per millimetre.
3. By @eq:fop-shift the move multiplies the transform by a phasor of length 1. The irradiance $|T|^2$ stays the same.
4. It is the area of the opening, \qty{0.020}{mm^2}. It sets the field at the centre of the pattern.
:::

::: answer chk:fop-lens
1. $k\rho^2/(2f) = (2\pi/650 \times 10^{-9}) \times (5.0 \times 10^{-3})^2/(2 \times 0.200) = 604$ rad. That is $\rho^2/(2f\lambda) = 96$ wavelengths.
2. $X = \lambda f f_x = 633 \times 10^{-9} \times 0.050 \times 2.0 \times 10^4 = \qty{0.63}{mm}$ from the axis.
3. A photo records the irradiance $|E|^2$. The curved phase is a phasor of length 1, so it drops out of $|E|^2$.
4. The first zeros lie at $X = \pm\lambda f/a$, so the band is $2\lambda f/a = 2 \times 650 \times 10^{-9} \times 0.200/(1.0 \times 10^{-4}) = \qty{2.6}{mm}$ wide.
:::

::: answer chk:fop-convolution
1. Here $d/a = 3$, so the orders $\pm 3$, $\pm 6$, $\pm 9$ and so on are missing.
2. There are $N - 1 = 49$ zeros and $N - 2 = 48$ weak tops.
3. $X_w = 532 \times 10^{-9} \times 0.100/(\pi \times 1.0 \times 10^{-3}) = \qty{16.9}{\micro m}$.
4. Each dot is spread into the transform of the beam. A wider beam has a narrower transform, so the dots are sharper. In the language of @eq:fop-n-slits, a wider beam lights more slits, and the dots have the width $1/(Nd)$.
:::

::: answer chk:fop-4f
1. By @eq:fop-4f-image, at $x = -(f_2/f_1)x' = -\qty{2.0}{mm}$, which is \qty{2.0}{mm} below the axis. With the lens of \qty{100}{mm}, $f_2/f_1 = 0.5$, and the image point lies \qty{1.0}{mm} below the axis.
2. A slot upright along the column of dots with $f_x = 0$. It passes the frequencies along $y$ only, so the image keeps the horizontal lines.
3. $f_\mathrm{c} = D/(2\lambda f_1) = 1.0 \times 10^{-3}/(2 \times 650 \times 10^{-9} \times 0.200) = \qty{3.8e3}{m^{-1}}$, or \qty{3.8}{mm^{-1}}. The finest period is $1/f_\mathrm{c} = \qty{0.26}{mm}$.
4. The beam is smooth, so its light lands in a small spot on the axis, inside the pinhole. A ripple is fine detail with a high spatial frequency, so its light lands far from the axis, on the card.
:::

::: answer chk:fop-imaging
1. By @eq:fop-abbe-oblique, $d_\mathrm{min} = 550\,\mathrm{nm}/(2 \times 1.25) = \qty{220}{nm}$.
2. Its first orders leave at $n\sin\theta = \lambda/d$, which is larger than $\mathrm{NA}$. They miss the objective, and order 0 by itself is a plane wave, which lights the image evenly.
3. $f_\mathrm{c} = 1/(\lambda N) = 1/(550 \times 10^{-9}\,\mathrm{m} \times 4) = \qty{4.5e5}{m^{-1}}$, or \qty{455}{mm^{-1}}.
4. The lens multiplies the contrast by $M = 0.6$, so the bars come out with the contrast $0.5 \times 0.6 = 0.3$.
:::

## The far field as a transform

::: answer exr:fop-frequencies
(a) 11.8 lines per millimetre, $0.44^\circ$. (b) 625 lines per millimetre, $24.0^\circ$. (c) 1350 lines per millimetre, $61.4^\circ$. (d) The sine would be 2.03.
:::

::: solution exr:fop-frequencies
(a) The dots lie $\qty{25.4}{mm}/300 = \qty{0.0847}{mm}$ apart, so $f_x = \qty{11.8}{mm^{-1}} = \qty{1.18e4}{m^{-1}}$. By @eq:fop-angle, $\sin\theta = 650 \times 10^{-9} \times 1.18 \times 10^4 = 7.7 \times 10^{-3}$, so $\theta = 0.44^\circ$.

(b) $f_x = 1/(1.6 \times 10^{-6}\,\mathrm{m}) = \qty{6.25e5}{m^{-1}}$, which is 625 lines per millimetre. Then $\sin\theta = 0.406$, and $\theta = 24.0^\circ$.

(c) $f_x = 1/(0.74 \times 10^{-6}\,\mathrm{m}) = \qty{1.35e6}{m^{-1}}$, which is 1350 lines per millimetre. Then $\sin\theta = 0.878$, and $\theta = 61.4^\circ$.

(d) $f_x = 3125$ lines per millimetre, so @eq:fop-angle asks for $\sin\theta = 2.03$. No angle has a sine above 1, so the first order cannot leave as a wave. The detail is too fine for red light, and only the light of the order 0 leaves the disc.
:::

::: answer exr:fop-cosine-contrast
(c) $\mu = 2/3$.
:::

::: solution exr:fop-cosine-contrast
(a) With $\cos u = (e^{iu} + e^{-iu})/2$, the transmission is $t = \frac{1}{2} + \frac{\mu}{4}e^{i2\pi x'/d} + \frac{\mu}{4}e^{-i2\pi x'/d}$.

(b) Each exponential sends one plane wave to one dot, with its coefficient as the amplitude. The middle dot has the irradiance $(1/2)^2 = 1/4$, and each side dot $(\mu/4)^2 = \mu^2/16$, in the same units. Their ratio is $\mu^2/4$.

(c) $\mu^2/4 = 1/9$ gives $\mu = 2/3$. The grating swings from $1/6$ to $5/6$ of full transmission.
:::

::: answer exr:fop-phase-grating
(b) 0.010.
:::

::: solution exr:fop-phase-grating
(a) With $u = \phi_0\cos(2\pi x'/d)$, the transmission is $t \approx 1 + i\phi_0\cos(2\pi x'/d) = 1 + \frac{i\phi_0}{2}e^{i2\pi x'/d} + \frac{i\phi_0}{2}e^{-i2\pi x'/d}$.

(b) The middle wave has the amplitude 1, and each side wave the amplitude $\phi_0/2 = 0.10$. So each side dot has $0.10^2 = 0.010$ of the irradiance of the middle dot.

(c) The transform depends on the whole of $t$, its phase as well as its length. The changing phase splits the wave into plane waves at three angles, so the far field shows three dots. Right behind the sheet, $|t|^2 = 1$ everywhere. A screen there, or an eye that looks at the sheet in an even beam, sees the same brightness everywhere. Only the far field shows that the sheet has ridges.
:::

::: answer exr:fop-triangle
(c) Four arms for the square, and ten for the pentagon.
:::

::: solution exr:fop-triangle
(a) Each side of the triangle sends light out along one line through the centre, as (b) explains. The light goes out on both sides of the centre, since the mask is real and its pattern looks the same after a half turn. The three sides point in three different directions. So they give three lines through the centre, which are six arms.

(b) A slit is a long strip with two straight edges, and it spreads its light at right angles to them. Across a straight edge the transmission jumps from 1 to 0, which needs high spatial frequencies in the direction across the edge. So each side of the triangle sends light out at right angles to itself.

(c) The square has two pairs of parallel sides, so its sides point in two directions. Two lines through the centre give four arms. The pentagon has five sides, no two of them parallel. Five lines through the centre give ten arms.
:::

## What a lens computes

::: answer exr:fop-lens-path
(a) \qty{0.78}{mm}. (b) About 1470. (c) \qty{1.56}{mm}, about 2940.
:::

::: solution exr:fop-lens-path
(a) At the rim $\rho = \qty{12.5}{mm}$. By @eq:fop-lens-phase the path through the glass is shorter there by $\rho^2/(2f) = (12.5 \times 10^{-3})^2/(2 \times 0.100) = 7.8 \times 10^{-4}$ m, which is \qty{0.78}{mm}.

(b) $7.8 \times 10^{-4}/(532 \times 10^{-9}) = 1470$ wavelengths.

(c) Half the focal length doubles both answers, to \qty{1.56}{mm} and 2940 wavelengths. A stronger lens has to bend the wave more, so it removes more glass at the rim.
:::

::: answer exr:fop-lens-aperture
(a) About $\qty{0.200}{m} \times \lambda f_x$. (b) \qty{96}{mm^{-1}}. (c) No. Only the middle dot reaches the focal plane.
:::

::: solution exr:fop-lens-aperture
(a) The first order leaves at the angle with $\sin\theta = \lambda f_x$, by @eq:fop-angle. Over the \qty{0.200}{m} to the lens it moves away from the axis by $\qty{0.200}{m} \times \tan\theta$. For a small angle this is $\qty{0.200}{m} \times \lambda f_x$.

(b) The order passes the lens if it stays within its radius, \qty{12.5}{mm}. So $0.200 \times 650 \times 10^{-9} \times f_x < 12.5 \times 10^{-3}$, which gives $f_x < \qty{9.6e4}{m^{-1}}$, or 96 lines per millimetre.

(c) The grating has 100 lines per millimetre, a little more than the limit. Its first orders pass outside the lens, and so do all the higher ones. Only the order 0 gets through, so the focal plane shows the middle dot and nothing else. The light that carried the stripes never reaches the focal plane.
:::

::: answer exr:fop-curved-phase
(b) From the centre of the lens.
:::

::: solution exr:fop-curved-phase
(a) The distance from the centre of the lens to the point $X$ of the screen is $r = \sqrt{f^2 + X^2}$. For $X \ll f$, $r \approx f + X^2/(2f)$. So $e^{-ikr} \approx e^{-ikf}e^{-ikX^2/(2f)}$.

(b) The factor $e^{-ikX^2/(2f)}$ is the same as in @eq:fop-lens-transform. So the light in the focal plane has the curved phase of a wave that spreads from the centre of the lens.

(c) A lens of focal length $f$ multiplies the field by $e^{ikX^2/(2f)}$, by @eq:fop-lens-phase with $\rho = X$. The product with $e^{-ikX^2/(2f)}$ is 1. So the curved phase is gone, and the field is $C\,T(X/\lambda f)$, the exact transform.
:::

::: hint exr:fop-curved-phase
Use the same small-angle step for $\sqrt{f^2 + X^2}$ as for the path to the focus in @sec:fop-lens.
:::

## Arrays and gratings

::: answer exr:fop-missing-order
(a) \qty{1.00}{mm}. (b) \qty{7.98}{mm}. (c) The fourth order, with seven bright fringes in the band.
:::

::: solution exr:fop-missing-order
(a) In the focal plane $f_x = X/(\lambda f)$, so the fringes lie $\lambda f/d = 532 \times 10^{-9} \times 0.300/(0.16 \times 10^{-3}) = 1.00 \times 10^{-3}$ m apart.

(b) The envelope has its first zeros at $X = \pm\lambda f/a$, so its central band is $2\lambda f/a = 2 \times 532 \times 10^{-9} \times 0.300/(0.04 \times 10^{-3}) = \qty{7.98}{mm}$ wide.

(c) Here $d/a = 4$, so the fourth order falls on the first zero of the envelope, at \qty{3.99}{mm}, and is missing. The central band holds the fringes from $m = -3$ to $m = 3$, seven in all.
:::

::: answer exr:fop-dot-width
(c) \qty{0.26}{mm}, which is 50 times less than the \qty{13}{mm} between the dots.
:::

::: solution exr:fop-dot-width
(a) At $f_x = m/d$ each term $e^{i2\pi n d f_x} = e^{i2\pi nm}$ equals 1, so the sum of the $N$ terms is $N$.

(b) The numerator $\sin(N\pi d f_x)$ is zero where $N\pi d f_x = N\pi m \pm \pi$, which is at $f_x = m/d \pm 1/(Nd)$. The denominator $\sin(\pi d f_x)$ is not zero there, so $|H| = 0$.

(c) The two zeros lie $2/(Nd) = 2/(100 \times 1.0 \times 10^{-5}\,\mathrm{m}) = \qty{2.0e3}{m^{-1}}$ apart in $f_x$. By @eq:fop-scale this is $650 \times 10^{-9} \times 0.200 \times 2.0 \times 10^3 = 2.6 \times 10^{-4}$ m in the focal plane, or \qty{0.26}{mm}. The dots lie \qty{13.0}{mm} apart, 50 times further. Here $Nd$ is the width of the beam. So each dot is as wide as the central band of a slit as wide as the beam.
:::

::: hint exr:fop-dot-width
In (b), find where the numerator of @eq:fop-n-slits is zero but the denominator is not.
:::

::: answer exr:fop-curtain
(b) $8.1'$, about a quarter of the Moon. (c) The grid turns by $30^\circ$ too.
:::

::: solution exr:fop-curtain
(a) The lamp is far, so its light reaches the curtain as a plane wave. The eye, focused on the far lamp, is a lens with the retina in its focal plane. The curtain sits close against this lens, so the retina shows the transform of the curtain (@sec:fop-lens). The threads make a mesh with the same period in both directions. So the spots lie on a square grid, as for the mesh of @fig:fop-mesh.

(b) The first spots lie at $\sin\theta = \lambda/d = 589 \times 10^{-9}/(0.25 \times 10^{-3}) = 2.36 \times 10^{-3}$, so $\theta = 2.36 \times 10^{-3}$ rad, or $8.1'$. This is about a quarter of the width of the Moon.

(c) The spatial frequencies of the curtain turn with it, and so does its transform. The grid of spots turns by $30^\circ$ about the lamp.
:::

::: answer exr:fop-beam-spot
(a) \qty{34}{\micro m}. (b) A radius of \qty{3.4}{mm}.
:::

::: solution exr:fop-beam-spot
(a) By @eq:fop-beam-spot, $X_w = 1064 \times 10^{-9} \times 0.100/(\pi \times 1.0 \times 10^{-3}) = 3.4 \times 10^{-5}$ m, which is \qty{34}{\micro m}.

(b) Solve for $w$: $w = \lambda f/(\pi X_w) = 1064 \times 10^{-9} \times 0.100/(\pi \times 1.0 \times 10^{-5}) = 3.4 \times 10^{-3}$ m. The beam must be 3.4 times wider, with a radius of \qty{3.4}{mm}.
:::

::: answer exr:fop-random-holes
(c) $|T|^2 \approx N|T_1|^2$, where $|T_1|^2$ is the Airy pattern of one hole.
:::

::: solution exr:fop-random-holes
(a) The card is one hole $t_1$ convolved with spikes at the places $x_n$. So $T = T_1H$, with $H = \sum_n e^{i2\pi f_x x_n}$. Then $|H|^2 = HH^* = \sum_n\sum_m e^{i2\pi f_x(x_n - x_m)}$. The $N$ terms with $n = m$ are each 1, so $|H|^2 = N + \sum_{n \ne m} e^{i2\pi f_x(x_n - x_m)}$.

(b) Away from the centre, $f_x$ is much larger than one over the spread of the places. The phases $2\pi f_x(x_n - x_m)$ of the many pairs then fall anywhere in a full turn. Their phasors point every way, so their sum is close to zero on average. At the centre, $f_x = 0$, every term is 1, and $|H|^2 = N^2$.

(c) Away from the centre, $|T|^2 = |T_1|^2|H|^2 \approx N|T_1|^2$. For a round hole $|T_1|^2$ is the Airy pattern of @eq:fop-circle. So the card shows the pattern of one hole, $N$ times brighter, with no fringes.

(d) By Babinet's principle, round grains give the same pattern as round holes of the same size, away from the direct light. So the plate shows the Airy rings of one grain. Their size goes as $\lambda/D$, so the red rings lie further out than the blue ones, and the rings look coloured.
:::

::: hint exr:fop-random-holes
Write $|H|^2$ as $H$ times its complex conjugate, and sort the terms of the double sum into those with $n = m$ and the rest.
:::

## The 4f system

::: answer exr:fop-4f-magnification
(a) \qty{0.325}{mm}. (b) \qty{0.30}{mm}, upside down. (c) \qty{0.975}{mm}, and lines \qty{0.033}{mm} apart, upside down.
:::

::: solution exr:fop-4f-magnification
(a) By @eq:fop-scale the dots lie $\lambda f_1/d = 650 \times 10^{-9} \times 0.050/(1.0 \times 10^{-4}) = 3.25 \times 10^{-4}$ m apart, which is \qty{0.325}{mm}.

(b) By @eq:fop-4f-image the image is $f_2/f_1 = 3$ times as large, so its lines lie \qty{0.30}{mm} apart. The minus sign of @eq:fop-4f-image turns the image upside down.

(c) Now the first lens has \qty{150}{mm}, and the dots lie three times further apart, \qty{0.975}{mm}. The image is $50/150 = 1/3$ as large, with lines \qty{0.033}{mm} apart. It is still upside down.
:::

::: answer exr:fop-slot-rotate
(a) $f_x = f_y = m/d$. (c) $d/\sqrt{2} = \qty{0.071}{mm}$.
:::

::: solution exr:fop-slot-rotate
(a) The dot $(m, n)$ lies at $f_x = m/d$, $f_y = n/d$. The slot passes the dots with $n = m$, so $f_x = f_y = m/d$.

(b) By @eq:fop-filter, each passed dot adds a term with $e^{i2\pi(f_x x + f_y y)f_1/f_2}$. With $f_x = f_y = m/d$ and equal lenses, this is $e^{i2\pi m(x + y)/d}$. Every term depends on $x$ and $y$ only through $x + y$. So the image is the same along each line on which $x + y$ is constant. These lines run at right angles to the diagonal of the slot.

(c) Across the lines, along the diagonal, let $u = (x + y)/\sqrt{2}$ be the distance. The term $m = 1$ is $e^{i2\pi\sqrt{2}\,u/d}$, which repeats when $u$ grows by $d/\sqrt{2}$. So the lines lie $\qty{0.10}{mm}/\sqrt{2} = \qty{0.071}{mm}$ apart.
:::

::: hint exr:fop-slot-rotate
In (c), write $x + y$ as $\sqrt{2}$ times the distance along the diagonal.
:::

::: answer exr:fop-pinhole-size
(a) \qty{4.2}{\micro m}. (b) About \qty{13}{\micro m}. (c) Ripples with periods between about 1 and \qty{2}{mm}.
:::

::: solution exr:fop-pinhole-size
(a) By @eq:fop-beam-spot, $X_w = 532 \times 10^{-9} \times 0.025/(\pi \times 1.0 \times 10^{-3}) = 4.2 \times 10^{-6}$ m.

(b) The pinhole of radius $r$ passes $1 - e^{-2r^2/X_w^2}$ of the beam, as in @ex:fop-pinhole. For 0.99, $e^{-2r^2/X_w^2} = 0.01$, so $2r^2/X_w^2 = \ln 100 = 4.6$. Then $r = 1.52\,X_w = \qty{6.4}{\micro m}$, and the diameter is about \qty{13}{\micro m}.

(c) The pinhole passes the frequencies up to $r/(\lambda f) = 6.4 \times 10^{-6}/(532 \times 10^{-9} \times 0.025) = \qty{480}{m^{-1}}$, which is a period of \qty{2.1}{mm}. A pinhole twice as wide passes up to twice that frequency. It lets through the ripples with periods between about 1.0 and \qty{2.1}{mm}, which the smaller one stops.
:::

::: answer exr:fop-dark-ground
(b) $I \propto \frac{1}{8}[1 + \cos(4\pi x/d)]$. (c) Bright in both places.
:::

::: solution exr:fop-dark-ground
(a) Write $t = \frac{1}{2} + \frac{1}{4}e^{i2\pi x'/d} + \frac{1}{4}e^{-i2\pi x'/d}$. The middle dot carries the term $\frac{1}{2}$, and the side dots the other two. With equal lenses and no stop, @eq:fop-4f-image gives the field $t(-x) = \frac{1}{2} + \frac{1}{2}\cos(2\pi x/d)$. With the stop, the term $\frac{1}{2}$ is gone, and the field is $\frac{1}{2}\cos(2\pi x/d)$.

(b) The irradiance is the square, $\frac{1}{4}\cos^2(2\pi x/d) = \frac{1}{8}[1 + \cos(4\pi x/d)]$. The cosine of $4\pi x/d$ repeats when $x$ grows by $d/2$. So the image has twice as many bright lines as the grating.

(c) Where the grating is clear, $t = 1$ and the field is $\frac{1}{2}$. Where it is opaque, $t = 0$ and the field is $-\frac{1}{2}$. Both give the irradiance $\frac{1}{4}$, so both are bright. The image is dark where $t = \frac{1}{2}$, halfway between.
:::

::: hint exr:fop-dark-ground
Write the cosine as two exponentials. Each term of $t$ then belongs to one dot, and the stop removes the term $\frac{1}{2}$.
:::

::: answer exr:fop-phase-contrast
(c) About 0.2.
:::

::: solution exr:fop-phase-contrast
(a) With $t \approx 1 + i\phi$, the image of a 4f system has the field $1 + i\phi$, upside down. Its irradiance is $|1 + i\phi|^2 = 1 + \phi^2$. Since $|\phi| \ll 1$, this is close to 1 everywhere, and the cell cannot be seen.

(b) The plate multiplies the middle dot, and so the term 1, by $i$. The field becomes $i + i\phi = i(1 + \phi)$. Its irradiance is $(1 + \phi)^2 \approx 1 + 2\phi$. The irradiance now follows the phase.

(c) The water has $\phi = 0$ and the irradiance 1. The cell has $(1 + 0.10)^2 = 1.21$. Its contrast is 0.21, about 0.2, which the eye sees at once. This is the phase contrast microscope of Zernike.
:::

::: hint exr:fop-phase-contrast
In (b), multiply only the term 1 by $i$, and leave the term $i\phi$ as it is.
:::

## Imaging as filtering

::: answer exr:fop-oil-objective
(a) \qty{321}{nm}. (b) \qty{161}{nm}. (c) The grating of \qty{200}{nm}.
:::

::: solution exr:fop-oil-objective
(a) By @eq:fop-abbe-axial, $d_\mathrm{min} = 450\,\mathrm{nm}/1.40 = \qty{321}{nm}$.

(b) By @eq:fop-abbe-oblique, $d_\mathrm{min} = 450\,\mathrm{nm}/2.80 = \qty{161}{nm}$.

(c) The period of \qty{200}{nm} is above \qty{161}{nm}, so its order 1 enters the cone, and its bars show. The period of \qty{150}{nm} is below it, so its image is plain light.
:::

::: answer exr:fop-empty-magnification
(a) \qty{1.1}{\micro m}. (b) About 140. (c) Easier viewing, but no finer detail.
:::

::: solution exr:fop-empty-magnification
(a) A full condenser gives the limit of oblique light, $d_\mathrm{min} = \lambda/(2\,\mathrm{NA}) = 550\,\mathrm{nm}/0.50 = \qty{1.1}{\micro m}$.

(b) The magnification is $\qty{0.15}{mm}/\qty{1.1}{\micro m} = 136$, about 140.

(c) At 100 times the finest period appears \qty{0.11}{mm} wide, a little small for easy viewing. At 250 times it appears \qty{0.28}{mm} wide, easier to see. But the objective passes the same orders as before, so no finer period appears (@sec:fop-imaging). Far above a few hundred times, the extra size shows nothing new.
:::

::: answer exr:fop-mtf-values
(a) 0.61, 0.27 and 0. (b) f/3.7.
:::

::: solution exr:fop-mtf-values
(a) By @eq:fop-mtf-cutoff the cut-offs are $1/(\lambda N) = 649$, 325 and \qty{165}{mm^{-1}}. The bars of \qty{200}{mm^{-1}} lie at $f_x/f_\mathrm{c} = 0.31$ and 0.62, and above the cut-off at f/11. @eq:fop-mtf gives $M = 0.61$ and 0.27, and $M = 0$ at f/11.

(b) @eq:fop-mtf gives $M = 0.5$ at $f_x/f_\mathrm{c} = 0.404$. So the cut-off must be at least $\qty{200}{mm^{-1}}/0.404 = \qty{495}{mm^{-1}}$. Then $N = 1/(\lambda f_\mathrm{c}) = 1/(550 \times 10^{-9}\,\mathrm{m} \times 4.95 \times 10^5\,\mathrm{m^{-1}}) = 3.7$. So f/3.7 is the largest f-number that keeps the contrast above 0.5. On a lens with the usual stops, that means f/3.5 or wider.
:::

::: answer exr:fop-coherent-cutoff
(c) \qty{505}{mm^{-1}} with the laser, and \qty{1010}{mm^{-1}} with a lamp.
:::

::: solution exr:fop-coherent-cutoff
(a) The laser light along the axis puts order 0 at the centre of the pupil. A frequency $f_x$ leaves at $\sin\theta = \lambda f_x$, and crosses the plane of the rim at about $\lambda f f_x$ from the centre. It gets through if $\lambda f f_x \le D/2$, which is @eq:fop-lowpass: $f_x \le D/(2\lambda f)$.

(b) In laser light, each frequency must pass together with order 0, which sits at the centre. In the light of a lamp, the two waves of a pair can cross the pupil anywhere, as long as both lie inside it. They can sit on opposite edges, a full diameter apart. So the separation can reach $D$ instead of $D/2$, and the cut-off doubles.

(c) With the laser, $f_\mathrm{c} = 1/(2\lambda N) = 1/(2 \times 550 \times 10^{-9}\,\mathrm{m} \times 1.8) = \qty{505}{mm^{-1}}$. With a lamp, @eq:fop-mtf-cutoff gives twice that, \qty{1010}{mm^{-1}}.
:::

## The lab

::: answer exr:fop-lab-gamma
(a) 0.048. (b) 0.25. (c) The first band, with 0.047.
:::

::: solution exr:fop-lab-gamma
(a) The irradiance of the band is $(64/255)^{2.2} = 0.251^{2.2} = 0.048$ of the centre.

(b) Without the conversion, $64/255 = 0.25$, five times too large.

(c) The bands of a slit have the tops 0.047, 0.016 and 0.008 (@sec:fop-milestone-lab). A value of 0.048 fits the first band.
:::

::: answer exr:fop-lab-mesh
(b) \qty{2.50}{m} behind the glasses, which is \qty{2.0}{m} beyond the focal plane. The image is 4 times as large, with lines \qty{1.0}{mm} apart. (c) Only the vertical lines stay, \qty{1.0}{mm} apart.
:::

::: solution exr:fop-lab-mesh
(a) The dots lie $\lambda f/d = 650 \times 10^{-9} \times 0.50/(0.25 \times 10^{-3}) = 1.3 \times 10^{-3}$ m apart. Each dot has the radius $\lambda f/(\pi w) = \qty{0.21}{mm}$, by @eq:fop-beam-spot. A slot \qty{0.6}{mm} wide reaches \qty{0.3}{mm} on each side of the middle row. It holds most of the light of that row, and the next rows, \qty{1.3}{mm} away, fall on the paper. The dots stay put when the gauze moves away from the glasses. The distance changes only the phase in the focal plane (@sec:fop-lens).

(b) By @eq:lns-thin-lens, $1/s_\mathrm{i} = 1/(\qty{0.50}{m}) - 1/(\qty{0.625}{m}) = \qty{0.40}{m^{-1}}$. So the image lies \qty{2.50}{m} behind the glasses, which is \qty{2.0}{m} beyond the focal plane. It is $2.50/0.625 = 4$ times as large as the gauze, and upside down. So its lines lie $4 \times \qty{0.25}{mm} = \qty{1.0}{mm}$ apart. The beam lights about \qty{1}{mm} of the gauze, so the patch shows about four lines across. With the gauze against the glasses, no image forms on the wall. The wall then shows a separate patch for each dot.

(c) The slot passes only the row with $f_y = 0$, as in the opening (@sec:fop-4f). So the patch keeps only the lines that vary along $x$, the vertical ones, still \qty{1.0}{mm} apart. The horizontal lines vanish. Turn the slot upright, and the other lines vanish instead.
:::
