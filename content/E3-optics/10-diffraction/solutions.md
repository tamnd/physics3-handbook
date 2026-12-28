---
title: Solutions
---

## Check yourself

::: answer chk:dif-ready
1. The sum has the length $\sqrt{1^2 + 1^2} = \sqrt{2} = 1.41$. Its square is 2, so the irradiance is twice that of one phasor.
2. The difference is $\qty{0.10}{mm} \times 0.0065 = \qty{650}{nm}$, one wavelength of red light.
3. $\lambda/a = 650 \times 10^{-9}/(1.0 \times 10^{-4}) = 6.5 \times 10^{-3}$ rad. At \qty{2.0}{m} this adds $\qty{2.0}{m} \times 6.5 \times 10^{-3} = \qty{13}{mm}$ on each side.
4. The radius is $s/\phi$. The chord is $2(s/\phi)\sin(\phi/2)$.
5. 0.998 for $x = 0.1$, $2/\pi = 0.637$ for $x = \pi/2$, and 0 for $x = \pi$.
:::

::: answer chk:dif-huygens-fresnel
1. $K = 1$ at $\chi = 0$, $1/2$ at $90^\circ$ and 0 at $180^\circ$.
2. With $b = \qty{0.10}{mm}$, $N_\mathrm{F} = (1.0 \times 10^{-4})^2/(650 \times 10^{-9} \times 2.0) = 7.7 \times 10^{-3}$. The far field needs $L \gg b^2/\lambda = \qty{15}{mm}$.
3. Across the opening $r$ changes by a small part of itself, so $1/r$ hardly changes. But a change of $r$ by half a wavelength turns $e^{-ikr}$ round to the opposite direction.
4. At $X = f\theta = \qty{0.50}{m} \times 6.5 \times 10^{-3} = \qty{3.3}{mm}$ from the axis.
:::

::: answer chk:dif-slit
1. $a = \lambda L/y = 650 \times 10^{-9} \times 2.0/0.010 = \qty{0.13}{mm}$.
2. When the edges differ by half a wavelength, the chain of phasors turns through only half a turn. Its sum is the diameter of a half circle, $0.637E_0$, not zero. At one wavelength the chain closes, and the strips cancel in pairs.
3. $I = (2/\pi)^2 I_0 = 0.405I_0$. Then $\sin\theta = \lambda/(2a) = 3.25 \times 10^{-3}$, which is \qty{6.5}{mm} from the centre on the wall.
4. The band becomes a third as wide. The irradiance at its centre grows 9 times.
:::

::: answer chk:dif-circle
1. $1.22 \times 550 \times 10^{-9}/0.100 = 6.71 \times 10^{-6}$ rad, which is $1.38''$.
2. The strips of the hole near its edges are short, so the middle of the hole counts for more. The hole acts as a slit somewhat narrower than $D$, and a narrower slit spreads the light more.
3. The angle becomes a third. The power collected grows with the area, 9 times.
4. $0.61 \times \qty{500}{nm}/1.40 = \qty{0.22}{\micro m}$.
:::

## Huygens and Fresnel

::: answer exr:dif-far-distance
(a) \qty{0.12}{m}, and $N_\mathrm{F} = 0.12$. (b) $3.1 \times 10^7$ m. (c) \qty{744}{m}.
:::

::: solution exr:dif-far-distance
(a) Here $b = \qty{0.25}{mm}$, so $b^2/\lambda = (2.5 \times 10^{-4})^2/(532 \times 10^{-9}) = \qty{0.117}{m}$. On a screen at \qty{1.0}{m}, @eq:dif-fresnel-number gives $N_\mathrm{F} = 0.117$. The screen is in the far field, but not by much.

(b) Here $b = \qty{4.1}{m}$, so $b^2/\lambda = 4.1^2/(550 \times 10^{-9}) = 3.1 \times 10^7$ m, about \qty{30000}{km}. The stars are far beyond this. The pattern of a star still forms close by, in the focal plane of the mirror.

(c) Here $b = \qty{12.5}{m}$, so $b^2/\lambda = 12.5^2/0.21 = \qty{744}{m}$. To test the dish with a small transmitter, the engineers must put it well over a kilometre away.
:::

::: answer exr:dif-edge-phase
(c) $N_\mathrm{F} < 0.25$. (d) More than \qty{15}{mm}.
:::

::: solution exr:dif-edge-phase
(a) The path from an edge is $\sqrt{L^2 + b^2} = L\sqrt{1 + b^2/L^2}$. For $b \ll L$, $\sqrt{1 + u} \approx 1 + u/2$, so the path is about $L + b^2/(2L)$. The path from the middle is $L$.

(b) $b^2/(2L) = (b^2/\lambda L)(\lambda/2) = N_\mathrm{F}\lambda/2$.

(c) The extra phase is $k$ times the extra path, $(2\pi/\lambda)(N_\mathrm{F}\lambda/2) = \pi N_\mathrm{F}$. It is less than $\pi/4$ when $N_\mathrm{F} < 0.25$.

(d) $N_\mathrm{F} < 0.25$ needs $L > 4b^2/\lambda$. With $b = \qty{0.050}{mm}$ this is $4 \times (5.0 \times 10^{-5})^2/(650 \times 10^{-9}) = \qty{0.015}{m}$. Since $4b^2 = a^2$, this is the rule $L > a^2/\lambda$ of M2.
:::

::: answer exr:dif-slit-eye
(b) $20'$, about two thirds of the Moon. (c) \qty{0.098}{mm}.
:::

::: solution exr:dif-slit-eye
(a) The eye is focused on a distant lamp. So it brings all the light that arrives in one direction to one point of the retina. The light that leaves the slit in the direction $\theta$ therefore meets at one point. That is the far pattern, sorted by direction, as a lens shows it in its focal plane.

(b) The central band fills the angle $2\lambda/a = 2 \times 589 \times 10^{-9}/(2.0 \times 10^{-4}) = 5.89 \times 10^{-3}$ rad, which is $20'$. The Moon is $31'$ across, so the band is about two thirds of the Moon.

(c) On the retina the band is $\qty{16.7}{mm} \times 5.89 \times 10^{-3} = \qty{0.098}{mm}$ wide.
:::

## The single slit

::: answer exr:dif-zeros-width
(a) \qty{0.100}{mm}.
:::

::: solution exr:dif-zeros-width
(a) Each third zero lies $\qty{95.8}{mm}/2 = \qty{47.9}{mm}$ from the centre, at the angle $0.0479/3.00 = 0.01597$ rad. The angle is small, so $\sin\theta = \theta$. @eq:dif-slit-zeros with $m = 3$ gives $a = 3\lambda/\sin\theta = 3 \times 532 \times 10^{-9}/0.01597 = \qty{1.00e-4}{m}$, which is \qty{0.100}{mm}.

(b) The third zeros lie three times further apart than the first ones. The same error of the tape is then a third as large a part of the distance. So the width has a third of the relative error.
:::

::: answer exr:dif-side-maxima
(b) $\beta = 1.4303\pi$ and $2.4590\pi$. (c) 0.0472 and 0.0165. (d) 0.0450 and 0.0162.
:::

::: solution exr:dif-side-maxima
(a) The irradiance has a top where $\sin\beta/\beta$ has a zero slope. Its slope is $(\beta\cos\beta - \sin\beta)/\beta^2$. This is zero where $\beta\cos\beta = \sin\beta$, so where $\tan\beta = \beta$.

(b) Start from $\beta = 4.712$. Then $\pi + \arctan 4.712 = 4.503$, then $4.494$, then $4.4934$, where it stays. This is $1.4303\pi$. For the second band, start from $7.854$. The steps give $7.727$ and then $7.7253$, which is $2.4590\pi$. Each step adds $\pi$ or $2\pi$ to the arctangent, since $\tan$ repeats after $\pi$.

(c) $(\sin 4.4934/4.4934)^2 = 0.0472$ and $(\sin 7.7253/7.7253)^2 = 0.0165$.

(d) $1/(1.5\pi)^2 = 0.0450$ and $1/(2.5\pi)^2 = 0.0162$. The true tops lie a little closer to the centre, where $1/\beta^2$ is larger, so they are a little higher.
:::

::: answer exr:dif-rectangle-hole
(a) \qty{6.3}{mm} wide and \qty{19.0}{mm} high. (b) The spots form a longer row up and down.
:::

::: solution exr:dif-rectangle-hole
(a) @eq:dif-rectangle gives a central spot with the width $2\lambda L/a_x$ across and $2\lambda L/a_y$ up. Across, $2 \times 633 \times 10^{-9} \times 1.5/(3.0 \times 10^{-4}) = \qty{6.3}{mm}$. Up, $2 \times 633 \times 10^{-9} \times 1.5/(1.0 \times 10^{-4}) = \qty{19.0}{mm}$.

(b) The low side of the hole spreads the light up and down, three times as much as the wide side spreads it across. So the pattern is a grid of spots three times taller than it is wide. Its brightest spots form a row up and down through the centre. Its shape is turned a right angle from the shape of the hole.
:::

::: answer exr:dif-double-slit
(a) \qty{10.8}{mm}. (b) \qty{65}{mm}. (d) Five.
:::

::: solution exr:dif-double-slit
(a) @eq:ifr-spacing gives $\lambda L/d = 650 \times 10^{-9} \times 2.0/(1.20 \times 10^{-4}) = \qty{10.8}{mm}$.

(b) @eq:dif-band-width gives $2\lambda L/a = 2 \times 650 \times 10^{-9} \times 2.0/(4.0 \times 10^{-5}) = \qty{65}{mm}$.

(c) The bright fringe of the order $m$ lies where $d\sin\theta = m\lambda$. The first zero of one slit lies where $a\sin\theta = \lambda$, which is $d\sin\theta = 3\lambda$ since $d = 3a$. So the fringes of the orders $\pm 3$ fall on the zeros of the slit pattern, and the factor $(\sin\beta/\beta)^2$ wipes them out.

(d) Inside the central band $\lvert d\sin\theta\rvert < 3\lambda$, so the orders $-2$ to $2$ are bright. That is five fringes, as @fig:dif-exr-double-slit shows.
:::

::: answer exr:dif-oblique
(b) $\theta = \theta_\mathrm{i}$. (c) $30.43^\circ$ and $29.57^\circ$, a width of $0.860^\circ$ against $0.745^\circ$.
:::

::: solution exr:dif-oblique
(a) The slanted wave does not reach all points of the slit at once. At the point $x'$ it arrives with the phase $-kx'\sin\theta_\mathrm{i}$, measured from the middle. The path to a far point in the direction $\theta$ is shorter by $x'\sin\theta$, which adds the phase $kx'\sin\theta$. So the wavelet from $x'$ has the phase $kx'(\sin\theta - \sin\theta_\mathrm{i})$. The integral of @sec:dif-slit is the same, with $\sin\theta - \sin\theta_\mathrm{i}$ in place of $\sin\theta$. So $\beta = \pi a(\sin\theta - \sin\theta_\mathrm{i})/\lambda$, and the zeros lie at $\beta = m\pi$, which is $a(\sin\theta - \sin\theta_\mathrm{i}) = m\lambda$.

(b) The centre has $\beta = 0$, so $\theta = \theta_\mathrm{i}$. The light goes straight on.

(c) Here $\lambda/a = 0.0065$, so $\sin\theta = 0.5 \pm 0.0065$. The first zeros lie at $\arcsin 0.5065 = 30.43^\circ$ and $\arcsin 0.4935 = 29.57^\circ$. The band is $0.860^\circ$ wide. At normal incidence it is $2\arcsin 0.0065 = 0.745^\circ$ wide.

(d) The ratio is $0.860/0.745 = 1.15$, which is $1/\cos 30^\circ$. Seen from the direction of the beam, the slit looks only $a\cos\theta_\mathrm{i} = \qty{0.087}{mm}$ wide. A narrower slit gives a wider band.
:::

::: hint exr:dif-oblique
The plane wave reaches the two edges of the slit at different times. Write its phase at the point $x'$ before you add the phase of the path to the screen.
:::

## The circular aperture

::: answer exr:dif-binary
\qty{17}{cm}.
:::

::: solution exr:dif-binary
The angle is $0.80'' = 0.80/206\,265 = 3.88 \times 10^{-6}$ rad. @eq:dif-rayleigh gives $D = 1.22\lambda/\theta_\mathrm{R} = 1.22 \times 550 \times 10^{-9}/(3.88 \times 10^{-6}) = \qty{0.17}{m}$. In practice the air often blurs stars to about $1''$, so a larger telescope splits this pair only on a steady night.
:::

::: answer exr:dif-moon-laser
(a) \qty{143}{m}. (b) \qty{1.9}{km}; the air matters more. (c) \qty{13}{km}.
:::

::: solution exr:dif-moon-laser
(a) The first dark ring lies at $1.22\lambda/D = 1.22 \times 532 \times 10^{-9}/3.5 = 1.85 \times 10^{-7}$ rad from the axis. At $\qty{3.844e8}{m}$ its radius is \qty{71}{m}, so its diameter is \qty{143}{m}.

(b) $1'' = 4.85 \times 10^{-6}$ rad, so the patch is $4.85 \times 10^{-6} \times \qty{3.844e8}{m} = \qty{1.9}{km}$ wide. This is 13 times the spread by diffraction. The air sets the size of the patch, not the telescope.

(c) The cube is the opening now. Its first dark ring has the diameter $2 \times 1.22 \times 532 \times 10^{-9} \times \qty{3.844e8}{m}/0.038 = \qty{13}{km}$. On the way out, the patch is \qty{1.9}{km} wide. Only the part that meets the reflector, a metre or so across, is sent back. On the way back, the telescope \qty{3.5}{m} across catches only a part of about $(3.5/13\,000)^2 = 7 \times 10^{-8}$ of the returning light. With the losses in the air and in the detector, only a few photons of each pulse, or fewer, come back.
:::

::: answer exr:dif-microscope
(c) 1.34, 0.52 and \qty{0.24}{\micro m}. (d) No. It shows as a blurred spot.
:::

::: solution exr:dif-microscope
(a) By @eq:dif-airy-zero, the first dark ring lies at the angle $1.22\lambda/D$ seen from the lens. At the distance $f$ this is the radius $1.22\lambda f/D = 0.61\lambda/[D/(2f)] = 0.61\lambda/\tan\alpha$.

(b) In the oil the wavelength is $\lambda/n$, so every length of the pattern shrinks by the factor $n$. A good objective obeys the sine condition of Abbe. A ray that leaves the focus at the angle $\alpha$ then crosses the lens at the height $f\sin\alpha$, not $f\tan\alpha$. So $D/(2f) = \sin\alpha$, and the radius is $0.61\lambda/(n\sin\alpha) = 0.61\lambda/\mathrm{NA}$.

(c) $0.61 \times 0.55/0.25 = \qty{1.34}{\micro m}$, $0.61 \times 0.55/0.65 = \qty{0.52}{\micro m}$ and $0.61 \times 0.55/1.40 = \qty{0.24}{\micro m}$.

(d) Even the best objective cannot separate points closer than \qty{0.24}{\micro m}. A bacterium \qty{0.2}{\micro m} across shows as a spot about the size of the Airy disc. The microscope shows that it is there, but not its shape. An electron microscope, with a far shorter wavelength, shows the shape.
:::

::: hint exr:dif-microscope
For (a), find the angle of the dark ring from @eq:dif-airy-zero and turn it into a distance in the focal plane. For (b), ask what happens to the wavelength in the oil.
:::

::: answer exr:dif-pupil-cones
(a) $1.15'$ and \qty{5.6}{\micro m}. (b) \qty{2.3}{mm}.
:::

::: solution exr:dif-pupil-cones
(a) $\theta_\mathrm{R} = 1.22 \times 550 \times 10^{-9}/(2.0 \times 10^{-3}) = 3.36 \times 10^{-4}$ rad, which is $1.15'$. On the retina the radius of the Airy disc is $\qty{16.7}{mm} \times 3.36 \times 10^{-4} = \qty{5.6}{\micro m}$.

(b) Two cones make the period $\qty{4.8}{\micro m}$. The radius $1.22\lambda f/D$ equals this when $D = 1.22 \times 550 \times 10^{-9} \times 0.0167/(4.8 \times 10^{-6}) = \qty{2.3}{mm}$.

(c) With a wider pupil the Airy disc becomes smaller than the period of two cones. The cones then cannot report the finer detail that the optics deliver. A wide pupil also lets in rays near the edge of the lens and cornea, which blur the image. So the eye sees best with a pupil of a few millimetres.
:::
