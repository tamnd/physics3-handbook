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
