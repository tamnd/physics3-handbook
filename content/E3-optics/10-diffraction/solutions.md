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

::: answer chk:dif-babinet
1. Only in the middle, inside the patch of the direct beam. Outside it the two patterns are the same.
2. The gaps lie $\lambda L/a$ apart, so $a = 650 \times 10^{-9} \times 2.0/(6.5 \times 10^{-3}) = \qty{0.20}{mm}$.
3. The direct beam hides the centre, so its place is hard to mark. The distance between two gaps does not need the centre. It is also twice as long, so the same error of a mark counts half as much.
:::

::: answer chk:dif-fresnel
1. $\rho_1 = \sqrt{500 \times 10^{-9} \times 0.50} = \qty{0.50}{mm}$.
2. It is dark. The phasors of the two zones make a full circle, so their sum is zero.
3. Further from it. By @eq:dif-zone-plate $f = \rho_1^2/\lambda$, and green light has a shorter wavelength.
4. A quarter of the open beam.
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

(b) One second of arc is $4.85 \times 10^{-6}$ rad, so the patch is $4.85 \times 10^{-6} \times \qty{3.844e8}{m} = \qty{1.9}{km}$ wide. This is 13 times the spread by diffraction. The air sets the size of the patch, not the telescope.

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

## Hairs and holes

::: answer exr:dif-wire
\qty{0.160}{mm}, as on the spool.
:::

::: solution exr:dif-wire
The fourth gaps lie at $\pm y_4$, so their distance is $2y_4 = 8\lambda L/a$ by @eq:dif-hair-zeros. Solve for the thickness: $a = 8 \times 650 \times 10^{-9} \times 3.00/0.0975 = 1.60 \times 10^{-4}$ m, which is \qty{0.160}{mm}. It agrees with the spool.
:::

::: answer exr:dif-corona
(a) \qty{22.7}{\micro m}. (b) $1.39^\circ$.
:::

::: solution exr:dif-corona
(a) The first dark ring of a round hole lies at $\sin\theta_1 = 1.22\lambda/d$, by @eq:dif-airy-zero. So $d = 1.22 \times 650 \times 10^{-9}/\sin 2.0^\circ = 1.22 \times 650 \times 10^{-9}/0.0349 = \qty{22.7}{\micro m}$.

(b) $\sin\theta_1 = 1.22 \times 450 \times 10^{-9}/(22.7 \times 10^{-6}) = 0.0242$, so $\theta_1 = 1.39^\circ$.

(c) The angle of the dark ring grows with the wavelength. Blue light goes dark first, at $1.39^\circ$, and green light at about $1.7^\circ$. Between there and $2.0^\circ$ red light is still bright, so the edge of the disc is red.

(d) Each size of droplet puts its rings at its own angles. Many sizes put the dark rings of one size on the bright rings of another, and the sum is a smooth glow.
:::

## Fresnel diffraction

::: answer exr:dif-zone-count
3.64, 1.82 and 0.91 zones. $1.17I_A$, $0.32I_A$ and $3.92I_A$.
:::

::: solution exr:dif-zone-count
The hole has the radius $b = \qty{1.0}{mm}$, so $N_\mathrm{F} = (1.0 \times 10^{-3})^2/(550 \times 10^{-9}L)$. This is 3.64 at \qty{0.50}{m}, 1.82 at \qty{1.0}{m} and 0.91 at \qty{2.0}{m}. By @eq:dif-axis, $I_P = 4I_A\sin^2(\pi N_\mathrm{F}/2)$. This gives $4\sin^2(5.71)I_A = 1.17I_A$, $4\sin^2(2.86)I_A = 0.32I_A$ and $4\sin^2(1.43)I_A = 3.92I_A$. At \qty{2.0}{m} the hole holds nearly one zone, and the axis is nearly four times as bright as the open beam.
:::

::: answer exr:dif-pinhole-camera
(a) $2b$. (b) $1.22\lambda L/b$. (c) A hole \qty{0.52}{mm} across, with a radius 0.78 times that of the first zone.
:::

::: solution exr:dif-pinhole-camera
(a) The rays from a far point are parallel. They pass through the whole hole and make a patch as wide as the hole, $2b$.

(b) By @eq:dif-airy-zero the first dark ring lies at the angle $1.22\lambda/(2b)$. On the film, at the distance $L = \qty{0.20}{m}$, the disc has the diameter $2L \times 1.22\lambda/(2b) = 1.22\lambda L/b$.

(c) The two are equal when $2b = 1.22\lambda L/b$, so $b^2 = 0.61\lambda L = 0.61 \times 550 \times 10^{-9} \times 0.20 = 6.7 \times 10^{-8}$ m². Then $b = \qty{0.26}{mm}$, and the hole is \qty{0.52}{mm} across. The first zone has the radius $\sqrt{\lambda L} = \qty{0.33}{mm}$, so $b$ is 0.78 times that radius. The best pinhole holds a little more than half of the first zone.

(d) A larger hole makes the patch of the rays wider. A smaller hole makes the Airy disc wider. The blur is least near the hole of (c), where the two widths match.
:::

::: answer exr:dif-zone-areas
(c) The area divided by the mean distance is $\pi\lambda$ for every zone.
:::

::: solution exr:dif-zone-areas
(a) The distance from the ring of radius $\rho_n$ to $P$ is $\sqrt{L^2 + \rho_n^2}$. Set it equal to $L + n\lambda/2$ and square: $L^2 + \rho_n^2 = L^2 + n\lambda L + n^2\lambda^2/4$. So $\rho_n^2 = n\lambda L + n^2\lambda^2/4$.

(b) The area of the $n$-th zone is $\pi(\rho_n^2 - \rho_{n-1}^2)$. The first terms give $\pi\lambda L$. The second terms give $\pi\lambda^2[n^2 - (n - 1)^2]/4 = \pi\lambda^2(2n - 1)/4$.

(c) Take $\pi\lambda$ out of the area: it is $\pi\lambda[L + (2n - 1)\lambda/4]$. The bracket is the mean distance of the zone from $P$, so the ratio is $\pi\lambda$.

(d) Each zone adds a phasor of a size set by its area divided by its distance, times $K$. The outer zones are a little larger, and a little further away, by the same factor. So without $K$ all the zones would add phasors of the same length, and the spiral would be a circle. The obliquity factor $K$ falls slowly as the zones lie further out. It is the only factor that makes the spiral wind inwards.
:::

::: hint exr:dif-zone-areas
For (a), square $L + n\lambda/2$. For (c), write the area as $\pi\lambda$ times a bracket, and compare the bracket with the distance from the middle of the zone to $P$.
:::

::: answer exr:dif-poisson-ball
(a) 7.8 zones. (b) \qty{0.12}{mm}. (c) \qty{0.16}{mm}. Yes.
:::

::: solution exr:dif-poisson-ball
(a) The ball has the radius $b = \qty{2.5}{mm}$, so $N_\mathrm{F} = (2.5 \times 10^{-3})^2/(532 \times 10^{-9} \times 1.5) = 7.8$.

(b) The first dark ring lies at $0.38\lambda L/b = 0.38 \times 532 \times 10^{-9} \times 1.5/(2.5 \times 10^{-3}) = 1.2 \times 10^{-4}$ m, which is \qty{0.12}{mm}.

(c) The zone at the rim has the width $\lambda L/(2b) = 532 \times 10^{-9} \times 1.5/(5.0 \times 10^{-3}) = 1.6 \times 10^{-4}$ m, which is \qty{0.16}{mm}. A ball from a bearing is round to about a micrometre, a hundred times better than this.
:::

::: answer exr:dif-edge-distance
(a) \qty{0.49}{mm}. (b) \qty{8.3}{m}.
:::

::: solution exr:dif-edge-distance
(a) The first fringe lies at $w_0 = -1.22$, so at $X = 1.22\sqrt{\lambda L/2}$. At \qty{0.50}{m}, $\sqrt{650 \times 10^{-9} \times 0.25} = \qty{0.403}{mm}$, and $X = \qty{0.49}{mm}$.

(b) Solve $X = 1.22\sqrt{\lambda L/2}$ for $L$: $L = 2(X/1.22)^2/\lambda = 2 \times (1.64 \times 10^{-3})^2/(650 \times 10^{-9}) = \qty{8.3}{m}$. Four times the distance gives twice the width, so a large width needs a long room.
:::

## The lab

::: answer exr:dif-lab-slit
(a) \qty{13.0}{mm}. (b) \qty{7.7}{m}.
:::

::: solution exr:dif-lab-slit
(a) The slope is $s = 2\lambda L/a = 2 \times 650 \times 10^{-9} \times 2.00/(0.20 \times 10^{-3}) = 1.30 \times 10^{-2}$ m, which is \qty{13.0}{mm}. It is half the slope of the slit of one sheet.

(b) The tenth gaps lie $D_{10} = 20\lambda L/a$ apart. Solve for $L$: $L = 0.50 \times 0.20 \times 10^{-3}/(20 \times 650 \times 10^{-9}) = \qty{7.7}{m}$.
:::

::: answer exr:dif-lab-tan
(b) Order 6.5 for the fibre and order 16 for the hair.
:::

::: solution exr:dif-lab-tan
(a) Write $s = \sin\theta = m\lambda/a$. Then $\tan\theta = s/\sqrt{1 - s^2}$. For small $s$, $1/\sqrt{1 - s^2} \approx 1 + s^2/2$, so $y_m = L\tan\theta \approx L s(1 + s^2/2)$. The distance between the two sides is $D_m = 2y_m \approx (2\lambda L/a)\,m\,[1 + (m\lambda/a)^2/2]$.

(b) The correction reaches 1 percent where $(m\lambda/a)^2/2 = 0.01$, so $m\lambda/a = 0.141$ and $m = 0.141a/\lambda$. For the fibre $m = 0.141 \times 30 \times 10^{-6}/(650 \times 10^{-9}) = 6.5$. For the hair $m = 16$.

(c) The outer points lie a little above the straight line of the model. A line fitted to all ten points then has a slope that is too large, and @eq:dif-lab-width gives a width that is too small. For the hair of the lab the error is about 0.4 percent. For the thin fibre it is about 2.6 percent, so fit only the inner orders, or use $\tan\theta$ in the model.
:::

::: hint exr:dif-lab-tan
Write $\tan\theta = \sin\theta/\cos\theta$, with $\cos\theta = \sqrt{1 - \sin^2\theta}$, and expand for small $\sin\theta$ as in @sec:dif-huygens-fresnel.
:::
