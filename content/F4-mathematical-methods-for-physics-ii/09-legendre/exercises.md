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

## Spherical harmonics

::: exercise exr:lgd-nodal {level=1 kind=computation}
@fig:lgd-exr-nodal shows the five real harmonics $S_4^m(\cos\theta)\cos m\varphi$ of degree 4 in a mixed order. (a) Give $m$ for each sphere. (b) Show that a harmonic of degree $\ell$ has $\ell + 1$ patches for $m = 0$ and $2m(\ell - m + 1)$ for $m \ge 1$. (c) Which orders of degree 4 cut the sphere into the most patches?
:::

::: figure fig:lgd-exr-nodal {fig=f4-09-exr-nodal width=1}
The five real spherical harmonics of degree 4, labelled (a) to (e) in a mixed order, for @exr:lgd-nodal. Positive patches are accent and negative ones grey, all seen from \qty{20}{°} above the equator.
:::

::: exercise exr:lgd-mean-square {level=2 kind=derivation}
(a) Use @eq:lgd-assoc-norm to show that $S_\ell^m(\cos\theta)\cos m\varphi$ has the mean square $1/(2\ell + 1)$ over the sphere, for $m = 0$ and for every $m \ge 1$. (b) What is the mean of $\lvert Y_\ell^m\rvert^2$ over the sphere, with $Y_\ell^m$ from @eq:lgd-ylm? (c) A coefficient of degree 3 in a Schmidt table is $\qty{1000}{nT}$. What is the root mean square over the sphere of its pattern?
:::

::: exercise exr:lgd-lowes-dipole {level=3 kind=derivation}
(a) A dipole along $z$ has $V = a^3 g\cos\theta/r^2$. Find $B_r$ and $B_\theta$ on the sphere $r = a$, and the mean of $B^2$ over it. Compare with $R_1$ of @eq:lgd-lowes. (b) Show that a dipole in any direction gives the mean $2\lvert\mathbf{g}\rvert^2$. (c) Find $R_1$ for 2025 from $B_0 = \qty{29733}{nT}$ of @ex:lgd-earth-dipole.
:::

## The field and the shape of the Earth

::: exercise exr:lgd-dipole-height {level=1 kind=computation}
Take the dipole of @ex:lgd-earth-dipole, with $B_0 = \qty{29733}{nT}$. (a) What field does it give on its equator and at its poles at the ground? (b) What does it give there at the height of the space station, \qty{420}{km}? (c) By @eq:lgd-igrf the field of degree $n$ falls as $(a/r)^{n+2}$. By what factor does the field of degree 13 fall between the ground and \qty{420}{km}? Why does a satellite see a smoother field than a ship?
:::

::: exercise exr:lgd-pole {level=2 kind=computation}
In 1900 IGRF-14 gives $g_1^0 = \qty{-31543}{nT}$, $g_1^1 = \qty{-2298}{nT}$ and $h_1^1 = \qty{5922}{nT}$. (a) Find the north geomagnetic pole of 1900. (b) How far, in kilometres on the ground, had it moved by 2025 (@ex:lgd-earth-dipole)? (c) Over the same years the dip pole moved \qty{2524}{km}, ten times farther (@fig:lgd-exr-pole). Use the dipole field near its pole to explain why.
:::

::: figure fig:lgd-exr-pole {fig=f4-09-exr-pole width=0.6}
The north geomagnetic pole (accent) and the north dip pole (dark) from the 26 models of IGRF-14, one dot every five years from 1900 to 2025. The map is centred on the North Pole (cross) and reaches out to \qty{68}{°} N. The geomagnetic pole moves \qty{254}{km}; the dip pole crosses from Canada to the Siberian side of the pole.
:::

::: exercise exr:lgd-core-power {level=2 kind=computation}
(a) From $R_1 = \qty{1.768e9}{nT^2}$ and $R_2 = \qty{8.53e7}{nT^2}$ at the ground, find $R_1$ and $R_2$ at the top of the core, $r = c = \qty{3485}{km}$. How many times stronger is the dipole there? (b) If @eq:lgd-igrf held all the way down, at what radius would $R_1 = R_2$? (c) Why does that radius say nothing about the core?
:::

::: exercise exr:lgd-sun-height {level=2 kind=computation}
The orbit of @ex:lgd-sun-sync keeps the Sun at \qty{800}{km}. (a) Find the inclination that keeps the Sun at \qty{400}{km} and at \qty{1000}{km}. (b) Show that the factor $\tfrac{3}{2}nJ_2(R/a)^2$ falls as $a^{-7/2}$. Find the highest circular orbit that can keep the Sun (@fig:lgd-exr-orbit). (c) Why must every such orbit have $i > 90°$?
:::

::: figure fig:lgd-exr-orbit {fig=f4-09-exr-orbit width=0.7}
The inclination of a circular orbit that turns once a year with the Sun, against its height, from @eq:lgd-precession. The dot is the orbit of @ex:lgd-sun-sync. The curve ends where it meets \qty{180}{°} (thin line).
:::

## The lab

::: exercise exr:lgd-lab-flips {level=1 kind=computation}
A phone in another town reads, in microtesla, $(-1.2, 35.0, -18.4)$ in position A, $(1.8, -41.0, -18.4)$ in B and $(1.8, 35.0, 30.4)$ in C of @sec:lgd-compass-lab. (a) Find $X$, $Y$, $Z$ and the offset of the chip. (b) Find $H$, $F$, $D$ and $I$. (c) Check the readings of C along $x$ and $y$ against the other two positions.
:::

::: exercise exr:lgd-lab-tilt {level=3 kind=derivation}
In the lab the board is tilted: its north edge is raised by a small angle $\alpha$. (a) Show that the flips of @eq:lgd-lab-flips then give $X' = X\cos\alpha - Z\sin\alpha$ and $Z' = X\sin\alpha + Z\cos\alpha$, with $Y$ unchanged. (b) For the model of @eq:lgd-lab-model and $\alpha = \qty{1}{°}$, find the changes in $H$, $Z$, $F$ and $I$. (c) The sample of the lab has $H$ low by \qty{0.58}{\mu T}, $Z$ high by \qty{0.73}{\mu T} and $F$ low by \qty{0.09}{\mu T}. Can a tilt by itself explain it?
:::
