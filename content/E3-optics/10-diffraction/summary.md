---
title: Summary
---

- Light that passes an edge or a small opening spreads into the shadow. A hair \qty{70}{\micro m} thick in a red laser beam throws a row of spots across a wall, with dark gaps \qty{18.6}{mm} apart at \qty{2.0}{m}.
- By the Huygens-Fresnel principle, each patch of an opening sends a wavelet, and the field beyond is their sum with phases: $E_P = (i/\lambda)\int E_A K(\chi)e^{-ikr}/r\,\mathrm{d}A$. The obliquity factor $K = (1 + \cos\chi)/2$ is 0 straight back, so no wave runs backwards.
- Near the axis the $1/r$ hardly changes across the opening, but the phase $kr$ must be kept with care. A change of $r$ by half a wavelength turns a wavelet round.
- The Fresnel number is $N_\mathrm{F} = b^2/(\lambda L)$, with $b$ the half-width or the radius. It counts the half wavelengths by which the path from an edge exceeds the path from the middle. For $N_\mathrm{F} \ll 1$ the pattern is the far pattern of Fraunhofer diffraction, which keeps its shape as it grows. For $N_\mathrm{F} \gg 1$ it is the sharp shadow of the rays.
- A hair is in its far field beyond about \qty{2}{mm}, and a slit \qty{1}{mm} wide beyond much more than \qty{0.4}{m}. A lens shows the far pattern in its focal plane, at $X = f\theta$.
- The far pattern of a slit of width $a$ is $I = I_0(\sin\beta/\beta)^2$, with $\beta = \pi a\sin\theta/\lambda$. It is the Fourier transform of a box, and the law of M2 for a gap.
- The phasors of the strips of a slit make an arc of fixed length $E_0$ that turns through $2\beta$. Its chord is $E_0\sin\beta/\beta$. The chain closes into a circle at the zeros, $a\sin\theta = m\lambda$ with $m \ne 0$.
- The side bands reach 4.7 and 1.6 percent of the centre, at $\tan\beta = \beta$. The central band holds 90 percent of the light.
- On a wall at the distance $L$ the central band is $W = 2\lambda L/a$ wide. A slit of \qty{0.10}{mm} in light of \qty{650}{nm} gives \qty{26.0}{mm} at \qty{2.0}{m}. Halve the slit, and the band doubles while its centre falls to a quarter.
- A rectangular hole gives the product of two slit patterns, a grid of spots. Its narrow side gives the wide spread.
- A round hole of diameter $D$ gives the Airy pattern $I = I_0[2J_1(u)/u]^2$, with $u = \pi D\sin\theta/\lambda$. Its first dark ring lies at $\sin\theta_1 = 1.22\lambda/D$. The rings reach 1.75 and 0.42 percent, and the central disc holds 84 percent of the light.
- By the Rayleigh criterion, two points are barely seen apart when the centre of one pattern falls on the other's first dark ring. Their separation is then $\theta_\mathrm{R} = 1.22\lambda/D$. The sum then dips to 0.735 between them. The Hubble Space Telescope reaches $0.058''$, and a pupil of \qty{5}{mm} splits two headlights out to \qty{10}{km}.
- Run backwards, a microscope objective focuses a cone of half-angle $\alpha$ onto the object plane. The radius of the spot gives the limit $d_\mathrm{min} = 0.61\lambda/\mathrm{NA}$, with $\mathrm{NA} = n\sin\alpha$.
- Two screens that fit together into one whole screen are complementary. By Babinet's principle their fields add up to the field with no screen, $E_1 + E_2 = E_\mathrm{free}$.
- Outside the direct beam a hair therefore gives the pattern of a slit of the same width. Its gaps lie at $y_m = m\lambda L/a$, the same distance $\lambda L/a$ apart. The direct beam hides the centre, and a beam stop keeps it off the wall.
- Close to an opening, where $N_\mathrm{F}$ is about 1 or more, the pattern is Fresnel diffraction. Fresnel cut a round hole into zones at the radii $\rho_n = \sqrt{n\lambda L}$. The zones have equal areas $\pi\lambda L$, and two neighbouring zones send light in opposite phase. A hole of radius $b$ holds $N_\mathrm{F}$ zones.
- On the axis of a round hole $I_P = 4I_A\sin^2(\pi N_\mathrm{F}/2)$. An odd number of open zones gives four times the open beam, and an even number gives darkness. A pinhole \qty{1.0}{mm} across in red light is brightest in the middle at \qty{0.385}{m} and dark at \qty{0.192}{m}.
- A zone plate stops every second zone, so the rest add up. It focuses light at $f = \rho_1^2/\lambda$, with about $4N^2$ times the open beam for $N$ open zones. Red light comes to a focus closer than blue, and further foci lie at $f/3$ and $f/5$.
- Behind a round disc the centre of the shadow is as bright as the open beam. This is Poisson's spot, and its first dark ring lies at $0.38\lambda L/b$.
- At a straight edge the sum needs the Fresnel integrals $C(w)$ and $S(w)$, and the phasors make the Cornu spiral. The edge of the shadow gets $I_A/4$. Into the shadow the light fades smoothly, and on the lit side it shows fringes, the first at $1.37I_A$. The lengths of the pattern scale as $\sqrt{\lambda L}$.
- In the lab the gaps of order $m$ on the two sides lie $D_m = (2\lambda L/a)m$ apart. The slope $s$ of a line through ten points gives $a = 2\lambda L/s$. The simulated readings give a hair of $73.8 \pm \qty{0.7}{\micro m}$ and a slit of \qty{99.3}{\micro m}.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the wavelength of the light | @sec:dif-huygens-fresnel |
| $k$ | the wavenumber, $2\pi/\lambda$ | @sec:dif-huygens-fresnel |
| $E_A$ | the field of the light in the opening | @sec:dif-huygens-fresnel |
| $E_P$ | the field at the point $P$ beyond the opening | @sec:dif-huygens-fresnel |
| $r$ | the distance from a point of the opening to $P$ | @sec:dif-huygens-fresnel |
| $\chi$ | the angle between the normal of the opening and the line to $P$ | @sec:dif-huygens-fresnel |
| $K$ | the obliquity factor, $(1 + \cos\chi)/2$ | @sec:dif-huygens-fresnel |
| $L$ | the distance from the opening to the screen | @sec:dif-huygens-fresnel |
| $b$ | the half-width of a slit, or the radius of a round hole or disc | @sec:dif-huygens-fresnel |
| $N_\mathrm{F}$ | the Fresnel number, $b^2/(\lambda L)$ | @sec:dif-huygens-fresnel |
| $x'$ | the place across the slit, from its middle | @sec:dif-huygens-fresnel |
| $X$ | the distance from the axis on the screen, or from the edge of the shadow | @sec:dif-huygens-fresnel |
| $f$ | the focal length of a lens, or of a zone plate | @sec:dif-huygens-fresnel |
| $a$ | the width of a slit | @sec:dif-slit |
| $\theta$ | the angle of a far point from the axis | @sec:dif-slit |
| $\beta$ | the half phase across a slit, $\pi a\sin\theta/\lambda$ | @sec:dif-slit |
| $I_0$ | the irradiance straight ahead | @sec:dif-slit |
| $E_0$ | the field straight ahead, the length of the chain of phasors | @sec:dif-slit |
| $m$ | the order of a zero | @sec:dif-slit |
| $y$ | the height of a point on the wall, from the centre | @sec:dif-slit |
| $W$ | the width of the central band | @sec:dif-slit |
| $a_x$ | the width of a rectangular hole | @sec:dif-slit |
| $a_y$ | the height of a rectangular hole | @sec:dif-slit |
| $\theta_x$ | the angle of a far point to the side | @sec:dif-slit |
| $\theta_y$ | the angle of a far point upwards | @sec:dif-slit |
| $\beta_x$ | $\pi a_x\sin\theta_x/\lambda$ | @sec:dif-slit |
| $\beta_y$ | $\pi a_y\sin\theta_y/\lambda$ | @sec:dif-slit |
| $D$ | the diameter of a round hole | @sec:dif-circle |
| $u$ | $\pi D\sin\theta/\lambda$ | @sec:dif-circle |
| $J_1$ | the Bessel function of the first order | @sec:dif-circle |
| $\theta_1$ | the angle of the first dark ring | @sec:dif-circle |
| $\theta_\mathrm{R}$ | the Rayleigh angle, $1.22\lambda/D$ | @sec:dif-circle |
| $\alpha$ | the half-angle of the cone that an objective takes in | @sec:dif-circle |
| $n$ | the index between the object and the objective; in Section 5, the number of a Fresnel zone | @sec:dif-circle |
| $\mathrm{NA}$ | the numerical aperture, $n\sin\alpha$ | @sec:dif-circle |
| $d_\mathrm{min}$ | the smallest distance that a microscope resolves | @sec:dif-circle |
| $E_1$ | the field behind a screen, such as a slit | @sec:dif-babinet |
| $E_2$ | the field behind the complementary screen | @sec:dif-babinet |
| $E_\mathrm{free}$ | the field of the light with no screen | @sec:dif-babinet |
| $y_m$ | the height of the zero of order $m$ on a wall | @sec:dif-babinet |
| $\rho$ | the radius of a ring of a round hole | @sec:dif-fresnel |
| $\rho_n$ | the radius of the $n$-th cut between Fresnel zones | @sec:dif-fresnel |
| $\rho_1$ | the radius of the first Fresnel zone | @sec:dif-fresnel |
| $R$ | the distance from the rim of a round hole to a point on its axis | @sec:dif-fresnel |
| $I_A$ | the irradiance of the open beam | @sec:dif-fresnel |
| $I_P$ | the irradiance at a point $P$ on the axis | @sec:dif-fresnel |
| $N$ | the number of open zones of a zone plate | @sec:dif-fresnel |
| $C$ | the Fresnel integral of the cosine | @sec:dif-fresnel |
| $S$ | the Fresnel integral of the sine | @sec:dif-fresnel |
| $w$ | the distance across the strips at an edge, in the unit $\sqrt{\lambda L/2}$ | @sec:dif-fresnel |
| $w_0$ | the value of $w$ at the edge of the screen | @sec:dif-fresnel |
| $D_m$ | the distance between the gaps of order $m$ on the two sides | @sec:dif-hair-lab |
| $s$ | the slope of $D_m$ against $m$ | @sec:dif-hair-lab |
