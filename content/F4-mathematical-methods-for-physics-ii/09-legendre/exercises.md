---
title: Exercises
---

## The opening

::: exercise exr:lgd-predict-check {level=1 kind=computation}
Go back to @fig:lgd-predict and to your prediction. (a) Use @eq:lgd-ball-sigma to find the field right outside the metal ball at P and at Q, as multiples of $E_0$. (b) Water flowing past a ball at the far speed $U$ has the velocity $\nabla\phi$ with $\phi = U\bigl(r + a^3/(2r^2)\bigr)\cos\theta$. Show that $\nabla^2\phi = 0$ and that the velocity has no radial part at $r = a$. (c) Find the speed at P and at Q. (d) Why do the two answers swap?
:::

::: exercise exr:lgd-earth-ratio {level=1 kind=computation}
A dipole at the centre of the Earth gives the field $B = B_0\sqrt{1 + 3\cos^2\theta}$ on the surface, with $\theta$ measured from its axis. (a) Show that the field at its poles is twice the field on its equator. (b) With $B_0 = \qty{29.733}{\mu T}$, the degree-1 part of the model of 2025, find the weakest and the strongest field of the dipole. (c) The whole model ranges from \qty{22.094}{\mu T} to \qty{66.644}{\mu T}. Find its ratio, and by how many percent each end differs from the dipole. (d) Which end does the dipole miss more?
:::

## Laplace in spherical coordinates

::: exercise exr:lgd-cartesian {level=1 kind=computation}
(a) Write $r^3P_3(\cos\theta)$ in terms of $x$, $y$ and $z$. (b) Show that its Laplacian is zero. (c) Show that $\cos\theta/r^2 = -\partial(1/r)/\partial z$, and explain with it why the dipole potential solves the Laplace equation away from the centre.
:::

::: exercise exr:lgd-shell {level=2 kind=computation}
A thin shell of radius $a = \qty{10}{cm}$ holds the potential $V_0\cos^2\theta$ on its surface, with $V_0 = \qty{10}{V}$, and there is no charge off it (@fig:lgd-exr-shell). (a) Write $\cos^2\theta$ as a sum of $P_0$ and $P_2$. (b) Find the potential inside and outside. (c) Find the charge density on the shell from the jump of $E_r$, and its values at a pole and on the equator. (d) Find the total charge on the shell, and check it against the potential far away.
:::

::: figure fig:lgd-exr-shell {fig=f4-09-exr-shell width=0.8}
The shell of @exr:lgd-shell, with $V_0\cos^2\theta$ on it, in a plane through the axis. Inside, the equipotentials are those of $\tfrac{1}{3}V_0 + \tfrac{2}{3}V_0(r/a)^2P_2$; outside, they come off the shell and curve back to the axis, and only far away, beyond the frame, does the monopole $\tfrac{1}{3}V_0\,a/r$ make them round. The values are in volts.
:::

::: exercise exr:lgd-non-integer {level=3 kind=derivation}
This exercise shows why only whole numbers $\ell$ are allowed in @eq:lgd-eigen. (a) Put $u = (1 - x)/2$, which runs from $0$ at the north pole to $1$ at the south pole, and show that the angle equation of @eq:lgd-separated with $\lambda = \nu(\nu + 1)$ becomes $u(1 - u)\Theta'' + (1 - 2u)\Theta' + \nu(\nu + 1)\Theta = 0$. (b) Try $\Theta = \sum a_k u^k$ with $a_0 = 1$, and show that $a_{k+1}/a_k = (k - \nu)(k + \nu + 1)/(k + 1)^2$. (c) Show that the series stops, and gives a polynomial, only when $\nu$ is a whole number. Check that $\nu = 2$ gives $P_2$. (d) For $\nu = 2.2$, find $a_1$ to $a_4$. Show that for large $k$ the ratio is close to $1 - 1/k$, so that $a_k$ falls only as $1/k$. What does the series do at $u = 1$?
:::

## The Legendre polynomials

::: exercise exr:lgd-rodrigues {level=1 kind=computation}
(a) Find $P_3$ from @eq:lgd-rodrigues. (b) Find $P_4$ from @eq:lgd-recurrence with $\ell = 3$, and check that $P_4(1) = 1$. (c) Check $\int_{-1}^{1}P_2^2\,\mathrm{d}x = 2/5$ by direct integration.
:::

::: exercise exr:lgd-generating-check {level=2 kind=derivation}
Use the generating function of @eq:lgd-generating. (a) Put $x = -1$ and show that $P_\ell(-1) = (-1)^\ell$. (b) Put $x = 0$, expand $(1 + t^2)^{-1/2}$, and find $P_2(0)$, $P_4(0)$ and $P_6(0)$. Why are the odd $P_\ell(0)$ zero? (c) Differentiate with respect to $x$, put $x = 1$, and show that $P_\ell'(1) = \ell(\ell + 1)/2$.
:::

::: exercise exr:lgd-abs {level=2 kind=computation}
A sphere holds the potential $V_0\,|\cos\theta|$: $V_0$ at both poles and $0$ on the equator (@fig:lgd-exr-abs). (a) Why do only even $\ell$ appear? (b) Use @eq:lgd-coefficients to find $c_0$, $c_2$ and $c_4$ for $f = |x|$. (c) Use @eq:lgd-parseval to find the fraction of the mean square of $f$ that the sums up to $\ell = 0$, $2$ and $4$ miss. (d) Compare with the step of @ex:lgd-step. Why do these weights fall faster?
:::

::: figure fig:lgd-exr-abs {fig=f4-09-exr-abs width=1}
The pattern $|x|$ of @exr:lgd-abs (dashed) and its sums up to $\ell = 0$, $2$ and $4$, the last in accent, against $x = \cos\theta$. The sum up to $\ell = 4$ is close everywhere except at the kink at the equator.
:::

## Multipoles

::: exercise exr:lgd-axis-charges {level=1 kind=computation}
A charge $q$ sits at $z = d$ and a charge $-q$ at $z = -d$. (a) Find $Q_0$ to $Q_3$ of @eq:lgd-axial-moments. Which moments vanish, and why? (b) On the axis at $r = 3d$, find the potential in units of $kq/d$, exactly, from the dipole only, and with the octupole added. (c) What do all three give on the equator?
:::

::: exercise exr:lgd-magnet-phone {level=2 kind=computation}
A phone has a magnetometer chip that reads the field along three axes. A small bar magnet with the dipole moment $m = \qty{0.1}{A.m^2}$ lies on the axis of one of them, with its moment along that axis. On the axis a dipole gives $B = \mu_0 m/(2\pi r^3)$, where $r$ is measured from the magnet to the chip, not to the middle of the phone. (a) Find $B$ at \qty{10}{cm}, \qty{15}{cm}, \qty{20}{cm} and \qty{30}{cm}. (b) The chip also reads the field of the Earth, about \qty{46}{\mu T} in Hanoi, and a fixed offset from the phone's own parts. How do you remove both? (c) What slope do the readings show on a log-log plot, and how do you find $m$ from it? (d) Model the magnet as two poles \qty{2}{cm} apart. On the axis the field is then the dipole value times $(1 - \ell_\mathrm{m}^2/(4r^2))^{-2}$, with $\ell_\mathrm{m} = \qty{2}{cm}$. Inside what distance does the field exceed the dipole value by more than \qty{5}{\%} (@fig:lgd-exr-magnet)?
:::

::: figure fig:lgd-exr-magnet {fig=f4-09-exr-magnet width=1}
The magnet of @exr:lgd-magnet-phone on the axis of the chip, on log scales. The dipole field (accent) falls with the slope $-3$ through the four distances of (a), shown as dots. The model of two poles \qty{2}{cm} apart (dashed) rises above it at short range. The field of the Earth in Hanoi, \qty{46}{\mu T} (thin line), is larger than the magnet's beyond about \qty{7.6}{cm}.
:::

## Spheres in fields

::: exercise exr:lgd-sphere-charge {level=2 kind=computation}
The ball of @ex:lgd-ball, of radius \qty{5}{cm} in a field of \qty{100}{V/m}, now carries a charge $Q$. (a) Add the potential of $Q$ to @eq:lgd-ball and find $\sigma(\theta)$. (b) Find the smallest $Q$ for which $\sigma$ is nowhere negative. (c) Air breaks down at about \qty{3}{MV/m}. How strong must the outer field be before the uncharged ball sparks, and why does it spark at P first?
:::

::: exercise exr:lgd-image-force {level=3 kind=computation}
The grounded ball of @ex:lgd-image pulls on the charge $q$. (a) Find the force with the image charge, and compare with the guess that puts the image $-qa/d$ at the centre. (b) Show that both go as $1/d^3$ far away. (c) Now let the ball be insulated and neutral. Find the force, and how it falls far away (@fig:lgd-exr-force).
:::

::: figure fig:lgd-exr-force {fig=f4-09-exr-force width=1}
The pull of a ball of radius \qty{5}{cm} on a charge of \qty{1}{nC} at the distance $d$ from its centre, on log scales, as in @exr:lgd-image-force. A grounded ball (accent) and an insulated neutral ball (dashed). Far away they fall as $1/d^3$ and $1/d^5$ (thin lines). Near the ball both grow without bound.
:::
