---
title: Summary
---

- A drum head is a membrane with the tension $S$ per length and the mass $\sigma$ per area. Its waves obey $u_{tt} = c^2\nabla^2u$ with $c = \sqrt{S/\sigma}$.
- A head pressed at its centre dips as a logarithm, $u = (F/2\pi S)\ln(r/a)$. A press of \qty{10}{N} that dips a head of radius \qty{15}{cm} by \qty{2.3}{mm} at \qty{8}{mm} gives $S = \qty{2.0e3}{N/m}$ and, with \qty{0.26}{kg/m^2}, $c = \qty{88}{m/s}$.
- In polar coordinates the Helmholtz equation separates. The angle part is $\cos n\varphi$ or $\sin n\varphi$ with $n$ whole, since the head closes on itself. The radial part solves Bessel's equation, $x^2y'' + xy' + (x^2 - n^2)y = 0$, a Sturm-Liouville problem with the weight $r$.
- The solution that is finite at the centre is $J_n(x) = \sum(-1)^j(x/2)^{2j+n}/\bigl(j!\,(j + n)!\bigr)$. With the gamma function in place of the factorial it holds for any order. $J_0(1) = 0.765198$ from five terms.
- The hanging chain of Chapter 8 is $J_0$: its series $S(z)$ is $J_0(2\sqrt{z})$.
- The second solution $Y_n$ is infinite at the centre. A head with no hole uses only $J_n$; a ring needs both.
- Far from the centre $J_n(x) \approx \sqrt{2/(\pi x)}\cos(x - n\pi/2 - \pi/4)$. The height falls as $1/\sqrt{x}$, as a ripple spreads its energy round a growing ring. The form is within \qty{2}{\%} at $x = 1$ for $J_0$.
- The zeros $j_{n,k}$ grow apart toward a gap of $\pi$; far out they sit near $(k + n/2 - 1/4)\pi$. The first zeros of $J_0$ are $2.4048$, $5.5201$ and $8.6537$.
- The modes of a head of radius $a$ are $J_n(j_{n,k}r/a)\cos n\varphi$, with $f_{n,k} = j_{n,k}c/(2\pi a)$. Their ratios $1$, $1.593$, $2.136$, $2.295$ are not whole numbers, so an ideal head has no clear pitch.
- Mode $(n, k)$ has $n$ nodal diameters and $k - 1$ nodal circles. Mode $(0, 2)$ is still on the circle at $0.436\,a$.
- A sharp strike at $\mathbf{r}_0$ gives each mode an energy $\psi(\mathbf{r}_0)^2/\int\psi^2\,\mathrm{d}A$. A strike at the centre feeds only $n = 0$; a strike on a nodal line leaves that mode silent.
- In timpani the air moves with the head and lowers the low modes most, which brings $(1, 1)$, $(2, 1)$ and $(3, 1)$ close to $2 : 3 : 4$.
- A long cylinder that starts at one temperature and has its surface held fixed relaxes as $\sum 2J_0(j_{0,k}r/a)e^{-Dj_{0,k}^2t/a^2}/\bigl(j_{0,k}J_1(j_{0,k})\bigr)$. A can \qty{7.4}{cm} across, filled at \qty{70}{°C} and held at \qty{121}{°C}, has its centre at \qty{115}{°C} after \qty{69}{min}; its ends cut this to \qty{63}{min}.
- Inside a sphere the radial part is a spherical Bessel function, $j_\ell(x) = \sqrt{\pi/2x}\,J_{\ell + 1/2}(x)$, with $j_0 = \sin x/x$. Far out $j_\ell$ falls as $1/x$, and the gaps between its zeros come near $\pi$.
- The air in a ball with a hard wall rings at $f_{\ell,k} = z_{\ell,k}c/(2\pi a)$, where $j_\ell'(z_{\ell,k}) = 0$. The lowest roots are $2.0816$ for $\ell = 1$, $3.3421$ for $\ell = 2$ and $4.4934$ for $\ell = 0$. So the sloshing mode is the lowest, and the breathing mode lies more than an octave above it.
- A basketball of inner radius \qty{11.6}{cm} gives \qty{980}{Hz}, \qty{1573}{Hz} and \qty{2115}{Hz}, within \qty{2}{\%} of the measured \qty{963}{Hz}, \qty{1565}{Hz} and \qty{2111}{Hz}.
- Light through a round opening of diameter $D$ makes the Airy pattern $I = I_0\bigl(2J_1(v)/v\bigr)^2$, with $v = \pi D\sin\theta/\lambda$. The integral round each ring of the opening gives $J_0$, and the integral over the radius then gives $J_1$.
- The first dark ring is at $\sin\theta_1 = 1.22\,\lambda/D$, from the zero $3.8317$ of $J_1$. The first bright ring has \qty{1.75}{\%} of the brightness at the centre, and \qty{83.8}{\%} of the light falls inside the first dark ring.
- By Rayleigh's rule two points are seen apart at the angle $\theta_1$; their sum then dips to \qty{73.5}{\%} between the peaks. The pupil of the eye, \qty{3}{mm} across, gives \qty{0.77}{′}, and a mirror of \qty{20}{cm} gives \qty{0.69}{″}. On the ground the air blurs a star to about \qty{1}{″}, and more magnification adds no detail.
- In the lab a phone records the ring of a frame drum. A strike at the centre feeds only the modes with $n = 0$, a strike halfway out feeds all of them, and a fingertip on the centre damps those with $n = 0$. So the peaks sort into the two families.
- The air moves with a real head, in a layer about $1/q$ thick on each side, with $q = j_{n,k}/a$. It adds about $2\rho_\mathrm{air}a/j_{n,k}$ to the mass per area and lowers the long-wave modes most. The ideal ratios of $(1, 1)$ to $(4, 1)$ are $1 : 1.340 : 1.665 : 1.980$. A frame drum \qty{40}{cm} across with a skin of \qty{0.50}{kg/m^2} should give about $1 : 1.38 : 1.74 : 2.09$, a few per cent higher. A kettle drum, loaded by its bowl, measures $1 : 1.50 : 1.98 : 2.44$, close to a harmonic series.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a$ | the radius of a drum head, a can or a ball | @sec:bsl-cylinder |
| $r$ | the distance from the centre | @sec:bsl-cylinder |
| $\varphi$ | the polar angle about the centre | @sec:bsl-cylinder |
| $S$ | the tension of a membrane, a force per length | @sec:bsl-cylinder |
| $\sigma$ | the mass per area of a membrane | @sec:bsl-cylinder |
| $u$ | the displacement of a membrane from its plane | @sec:bsl-cylinder |
| $c$ | the speed of waves on a membrane, or of sound | @sec:bsl-cylinder |
| $\omega$ | the angular frequency of a mode | @sec:bsl-cylinder |
| $k$ | the wavenumber $\omega/c$ of a mode, or the number of a zero | @sec:bsl-cylinder |
| $\lambda$ | the eigenvalue $k^2$ of the radial equation, or a wavelength | @sec:bsl-cylinder |
| $D$ | the diffusivity, or the diameter of a round opening | @sec:bsl-cylinder |
| $R(r)$ | the radial part of a mode | @sec:bsl-cylinder |
| $\Phi(\varphi)$ | the angle part of a mode | @sec:bsl-cylinder |
| $n$ | the order of a Bessel function, the number of nodal diameters | @sec:bsl-cylinder |
| $J_n$ | the Bessel function of order $n$ | @sec:bsl-functions |
| $\Gamma(s)$ | the gamma function | @sec:bsl-functions |
| $Y_n$ | the Bessel function of the second kind | @sec:bsl-functions |
| $j_{n,k}$ | the $k$th positive zero of $J_n$ | @sec:bsl-functions |
| $f_{n,k}$ | the frequency $j_{n,k}c/2\pi a$ of the drum mode $(n, k)$ | @sec:bsl-drum |
| $\theta$ | the temperature below that of the surface, or an angle | @sec:bsl-chain-cylinder |
| $\theta_0$ | the starting temperature gap, the same everywhere | @sec:bsl-chain-cylinder |
| $p$ | the pressure of sound in air | @sec:bsl-spherical |
| $\ell$ | the degree of a spherical harmonic, the order of $j_\ell$ | @sec:bsl-spherical |
| $j_\ell$ | the spherical Bessel function of order $\ell$ | @sec:bsl-spherical |
| $z_{\ell,k}$ | the $k$th zero of $j_\ell'$ | @sec:bsl-spherical |
| $R$ | the radius of a round opening | @sec:bsl-airy |
| $I(\theta)$ | the brightness of the Airy pattern at the angle $\theta$ | @sec:bsl-airy |
| $v$ | the scaled angle $kR\sin\theta$ of the Airy pattern | @sec:bsl-airy |
| $\theta_1$ | the angle of the first dark ring, the Airy resolution limit | @sec:bsl-airy |
| $\sigma_\mathrm{air}$ | the mass per area that the moving air adds to a head | @sec:bsl-drum-lab |
