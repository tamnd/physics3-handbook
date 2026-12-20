---
title: Summary
---

- The membrane. A stretched membrane with the mass per area $\sigma$ and the tension per length $S$ obeys $\sigma\,\partial^2 z/\partial t^2 = S\nabla^2 z$ (@eq:wsp-membrane). Its waves move at $v = \sqrt{S/\sigma}$ (@eq:wsp-membrane-speed). The Laplacian $\nabla^2$ takes the place of the second derivative of the string.
- The rectangle. Separation of variables gives the modes $z_{mn} = A\sin(m\pi x/L_x)\sin(n\pi y/L_y)\cos\omega_{mn}t$ (@eq:wsp-rect-modes), with $f_{mn} = (v/2)\sqrt{(m/L_x)^2 + (n/L_y)^2}$ (@eq:wsp-rect-frequencies). The nodal lines are straight lines parallel to the sides. A membrane $\qty{0.40}{m}$ by $\qty{0.30}{m}$ at $\qty{2000}{N/m}$ has its lowest mode at $\qty{157}{Hz}$, and its next modes are not whole multiples of it.
- The square. The modes $(m, n)$ and $(n, m)$ of a square have the same frequency. Any mixture of the two is also a mode, with nodal lines of its own: the sum and the difference of (2, 1) and (1, 2) have the two diagonals as nodal lines (@sec:wsp-square). So the way the square is struck decides its pattern, and a Chladni plate shows diagonals and curves.
- The drum. On a circle of radius $R$ the modes are $J_m(j_{mn}r/R)\cos(m\theta)\cos\omega_{mn}t$, with $f_{mn} = j_{mn}v/(2\pi R)$ (@eq:wsp-drum-frequencies) and $j_{mn}$ the zeros of the Bessel functions from a table. The mode $(m, n)$ has $m$ nodal diameters and $n$ nodal circles, the rim counted. A head of diameter $\qty{0.30}{m}$ at $\qty{2000}{N/m}$ with $\sigma = \qty{0.35}{kg/m^2}$ has its lowest mode at $\qty{193}{Hz}$.
- No harmonics. The second mode of a drum is at $j_{11}/j_{01} = 1.593$ times the lowest one, not at 2 times. The modes of a drum are not whole multiples of the lowest one, so a plain drum has no clear pitch. The loaded head of the tabla and the air of the timpani move the modes close to a harmonic series.
- Plane waves. In space the wave equation is $\partial^2\psi/\partial t^2 = v^2\nabla^2\psi$ (@eq:wsp-wave-3d). A plane wave $A\cos(\omega t - \mathbf{k}\cdot\mathbf{r})$ (@eq:wsp-plane-wave) has flat wavefronts at right angles to the wave vector $\mathbf{k}$, and $\omega = v|\mathbf{k}|$.
- Spherical waves. A wave from a small source that is the same in all directions is $\psi = f(r - vt)/r$ (@eq:wsp-spherical-wave), away from the source. Its shape moves out unchanged, and its amplitude falls as $1/r$. Far from the source a small piece of it looks like a plane wave.
- The inverse square law. The same power crosses each sphere round a small source, so $I = P/(4\pi r^2)$ (@eq:wsp-inverse-square). A speaker of $\qty{1.00}{W}$ gives $\qty{0.0796}{W/m^2}$ at $\qty{1.00}{m}$ and 100 times less at $\qty{10.0}{m}$. The intensity falls as $1/r^2$ and the amplitude as $1/r$. The law fails near a large source, near walls and the ground, and far away at high frequencies, where the air absorbs the sound.
- The Doppler effect. With the speeds measured relative to the air, and each speed positive toward the other one, the observer measures $f' = f(v + v_\mathrm{obs})/(v - v_\mathrm{src})$ (@eq:wsp-doppler). A moving source changes the wavelength in the air; a moving observer meets the crests more often. So the two shifts differ at the same speed. A horn of $\qty{400}{Hz}$ on a car at $\qty{30}{m/s}$ sounds at $\qty{438.3}{Hz}$ as the car comes and at $\qty{367.8}{Hz}$ as it goes.
- A passing car. Only the part of the velocity along the line of sight counts (@eq:wsp-doppler-angle). The pitch stays nearly constant while the car comes and while it goes, and it falls during the pass. The shift depends on the angle, not on the distance.
- The Mach cone. A source faster than its waves trails a cone of half-angle $\theta_\mathrm{M}$ with $\sin\theta_\mathrm{M} = v/v_\mathrm{src}$ (@eq:wsp-mach-angle). At Mach 2 the half-angle is $\qty{30.0}{°}$. A listener hears the sonic boom when the cone passes, for as long as the jet flies faster than sound.
- The lab. A phone that moves on a circle round you is heard by a phone outside the circle at $f'_\mathrm{max} = fv/(v - u)$ and $f'_\mathrm{min} = fv/(v + u)$, so $u = v(f'_\mathrm{max} - f'_\mathrm{min})/(f'_\mathrm{max} + f'_\mathrm{min})$ (@eq:wsp-lab-speed). In the simulated readings this speed agrees with $2\pi r/T$ within 3 percent in each run, and it is five times more precise.

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $\sigma$ | the mass per area of a membrane | kg/m² | @sec:wsp-membrane-forces |
| $S$ | the tension per length of a membrane | N/m | @sec:wsp-membrane-forces |
| $\nabla^2$ | the Laplacian, the sum of the second derivatives in all directions | 1/m² | @sec:wsp-membrane-forces |
| $L_x$, $L_y$ | the sides of a rectangular membrane | m | @sec:wsp-rect |
| $(m, n)$ | the numbers of a mode | | @sec:wsp-rect |
| $R$ | the radius of a circular membrane | m | @sec:wsp-circle |
| $j_{mn}$ | zero number $n$ of the Bessel function $J_m$ | | @sec:wsp-circle |
| $\mathbf{k}$ | the wave vector, $k\hat{\mathbf{n}}$ | rad/m | @sec:wsp-plane-waves |
| $r$ | the distance from a point source | m | @sec:wsp-spherical-waves |
| $I$ | the intensity, power per area | W/m² | @sec:wsp-energy-spheres |
| $\alpha$ | the absorption coefficient of sound in air | 1/m | @sec:wsp-inverse-square-limits |
| $v_\mathrm{src}$, $v_\mathrm{obs}$ | the speeds of the source and of the observer relative to the air, positive toward the other one | m/s | @sec:wsp-both-moving |
| $f'$ | the frequency that the observer measures | Hz | @sec:wsp-both-moving |
| $\theta_\mathrm{M}$ | the half-angle of the Mach cone | ° | @sec:wsp-shock-cone |
| $f'_\mathrm{max}$, $f'_\mathrm{min}$ | the largest and the smallest frequency heard from the phone on a cord | Hz | @lab:wsp-doppler-swing |
| $u_\mathrm{D}$, $u_\mathrm{circ}$ | the speed of the phone from the shift and from $2\pi r/T$ | m/s | @lab:wsp-doppler-swing |
