---
title: Solutions
---

## Check yourself

::: answer chk:mul-ready
1. $\int_0^1 x^4\,\mathrm{d}x = \tfrac15$ and $\int_0^\pi \sin\theta\,\mathrm{d}\theta = 2$.
2. With $u = x^2$, $x\,\mathrm{d}x = \tfrac12\,\mathrm{d}u$, and the integral is $\tfrac12\int_0^1 e^{-u}\,\mathrm{d}u = \tfrac12(1 - e^{-1}) = 0.316$.
3. Measure the distance from the light end in metres, as the pure number $\xi$. The mass per length is $(1 + \xi)$ in $\mathrm{kg/m}$. The mass is $\int_0^{2} (1 + \xi)\,\mathrm{d}\xi = 4$, so $M = \qty{4.0}{kg}$. The moment is $\int_0^2 \xi(1 + \xi)\,\mathrm{d}\xi = 2 + \tfrac83 = \tfrac{14}{3}$, in $\mathrm{kg\,m}$, and the centre of mass is $\tfrac{14}{3}/4 = \tfrac76$ of a metre, \qty{1.17}{m} from the light end.
4. $0.20 \times 0.50^2 + 0.30 \times 0.20^2 = 0.050 + 0.012$, so $I = \qty{0.062}{kg m^2}$.
5. The triangle has $\tfrac12 \times 0.20 \times 0.10$, so $A = \qty{0.0100}{m^2}$. The cone has $\tfrac13\pi \times 0.10^2 \times 0.30$, so $V = \qty{3.14e-3}{m^3}$.
6. $(3, 0, 0) \times (1, 2, 0) = (0, 0, 6)$, so the area is \qty{6}{m^2}.
:::

::: answer chk:mul-double
1. With $a = \qty{0.40}{m}$, $M = \int_0^a\int_0^b \sigma_0 (y/b)\,\mathrm{d}y\,\mathrm{d}x = \sigma_0 ab/2 = \qty{0.24}{kg}$. The moment is $\sigma_0 a b^2/3$, so $y_\mathrm{cm} = 2b/3 = \qty{0.133}{m}$, above the middle, where the plate is heavier.
2. With the limits in metres, $A = \int_0^2\int_0^{x/2} \mathrm{d}y\,\mathrm{d}x = \int_0^1\int_{2y}^2 \mathrm{d}x\,\mathrm{d}y$. In the first, the inner integral is $x/2$, and the outer one gives $A = \qty{1}{m^2}$, half of the rectangle of \qty{2}{m} by \qty{1}{m}.
3. With $x$ from $-b$ to $b$, the area is $4bh/3$, and the moment is $\int_{-b}^b \tfrac12 h^2(1 - x^2/b^2)^2\,\mathrm{d}x = 8bh^2/15$. So $y_\mathrm{cm} = 2h/5$, below $h/2$: the plate is wide at the bottom and narrow at the top.
:::

::: answer chk:mul-polar
1. With the radii in centimetres, the integral of $r\,\mathrm{d}r\,\mathrm{d}\varphi$ is $\pi(5^2 - 4^2) = 9\pi$, so $A = \qty{28.3}{cm^2}$. $2\pi \times 4.5 \times 1.0$ gives the same $9\pi$, exactly: the middle radius is the mean radius of a ring.
2. $M = \int_0^R \sigma_0 (r/R)\,2\pi r\,\mathrm{d}r = 2\pi\sigma_0 R^2/3$ and $I = \int_0^R \sigma_0 (r/R)\,2\pi r^3\,\mathrm{d}r = 2\pi\sigma_0 R^4/5$. So $I = \tfrac35 MR^2$, larger than $\tfrac12$, because more of the mass is near the rim.
3. The quarter disc is symmetric about the line $y = x$, so $x_\mathrm{cm} = y_\mathrm{cm}$. Its area is $\pi R^2/4$ and its moment is $\int_0^{\pi/2}\int_0^R r\cos\varphi\,r\,\mathrm{d}r\,\mathrm{d}\varphi = R^3/3$, so $x_\mathrm{cm} = y_\mathrm{cm} = 4R/(3\pi) = 0.424R$, as for the half disc.
:::

::: answer chk:mul-triple
1. $M = \rho_0 a^2\int_0^a (1 + z/a)\,\mathrm{d}z = \tfrac32\rho_0 a^3$. The moment is $\rho_0 a^2\int_0^a z(1 + z/a)\,\mathrm{d}z = \tfrac56\rho_0 a^4$, so $z_\mathrm{cm} = 5a/9$.
2. $V = \int_0^a\int_0^{a - z}\int_0^{a - y - z} \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. The inner limits hold $y$ and $z$, the middle ones only $z$.
3. A slice at the height $z$ of a cone of height $h$ has the radius $R(1 - z/h)$. The moment $\int_0^h z\,\pi R^2 (1 - z/h)^2\,\mathrm{d}z = \pi R^2 h^2/12$ over the volume $\pi R^2 h/3$ gives $h/4$. For the half ball, a slice at $z$ has the area $\pi(R^2 - z^2)$. The moment is $\int_0^R z\,\pi(R^2 - z^2)\,\mathrm{d}z = \pi R^4/4$, the volume is $2\pi R^3/3$, and the ratio is $3R/8$.
:::

::: answer chk:mul-cylindrical-spherical
1. $I = \int_0^h\int_0^{2\pi}\int_0^R \rho\,s^2\,s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z = \pi\rho h R^4/2$, and with $M = \pi\rho h R^2$ this is $\tfrac12 MR^2$. Each slice is a disc with the same factor, so the height adds mass but does not move it from the axis.
2. With $R_1 = R/2$, $\beta = \tfrac25 (1 - (1/2)^5)/(1 - (1/2)^3) = \tfrac25 \times \tfrac{31}{28} = 0.443$, about a sixth of the way from $\tfrac25$ to $\tfrac23$. Most of the mass is in the outer half.
3. $t = \sqrt{2d(1 + \beta)/(g\sin\alpha)}$ with $d = \qty{1.0}{m}$ and $\alpha = 5^\circ$ gives \qty{1.873}{s} for the disc and \qty{1.810}{s} for the ball. The ball wins by \qty{0.063}{s}.
:::

::: answer chk:mul-jacobian
1. $J = \ell \times (-\ell) - \ell \times \ell = -2\ell^2$, so the image has the area $2\ell^2$. It is a square turned by $45^\circ$, with the corners $(0, 0)$, $(\ell, \ell)$, $(2\ell, 0)$ and $(\ell, -\ell)$ and the side $\sqrt2\,\ell$.
2. The edges are $(\cos\varphi, \sin\varphi, 0)\,\mathrm{d}s$, $(-s\sin\varphi, s\cos\varphi, 0)\,\mathrm{d}\varphi$ and $(0, 0, 1)\,\mathrm{d}z$. Their dot products vanish, so the box is rectangular, and its volume is the product of the lengths, $\mathrm{d}s \cdot s\,\mathrm{d}\varphi \cdot \mathrm{d}z$.
3. $M = \sigma\pi ab = \qty{0.942}{kg}$. With $x = a\xi$ and $y = b\eta$, $I = \sigma ab\iint (a^2\xi^2 + b^2\eta^2)\,\mathrm{d}\xi\,\mathrm{d}\eta$ over the unit disc, and each of the two integrals is $\pi/4$. So $I = M(a^2 + b^2)/4 = \qty{0.0306}{kg m^2}$.
:::

::: answer chk:mul-earth
1. $M = 4\pi\rho_0\int_0^R (r^2 - r^3/R)\,\mathrm{d}r = \pi\rho_0 R^3/3$ and $I = \tfrac{8\pi}{3}\rho_0\int_0^R (r^4 - r^5/R)\,\mathrm{d}r = 8\pi\rho_0 R^5/90$. So $\beta = \tfrac{4}{15} = 0.267$, below the 0.3307 of the Earth: this planet is more packed towards its centre.
2. The mass integral weighs the density with $r^2$, the moment of inertia with $r^4$, so the second weighs each piece of mass with $r^2$ once more. The share of the core in $I$ is its share in $M$ times the mean $r^2$ of its mass over the mean $r^2$ of the mass of the whole Earth. The core lies inside $0.55R$, and its mass has a mean $r^2$ near $0.17R^2$. The whole Earth has $\tfrac32\beta R^2 = 0.50R^2$, since a thin shell has $I = \tfrac23 mr^2$. The ratio is about a third, and 32 percent becomes 11 percent.
3. With $r_\mathrm{c}/R = 0.4709$, $\Delta\rho = \qty{11754}{kg/m^3}$, $\rho_\mathrm{m} = \qty{4286}{kg/m^3}$ and $\rho_\mathrm{c} = \qty{16040}{kg/m^3}$. That core is denser everywhere than the centre of PREM, \qty{13088.5}{kg/m^3}, so it is less plausible. The smaller the core, the denser it must be to give the same factor.
:::

## Exercises

::: answer exr:mul-predict-check
(a) Ball \qty{2.21}{m/s}, disc \qty{2.13}{m/s}, shell \qty{2.02}{m/s}, ring \qty{1.85}{m/s}. (b) \qty{2.61}{m/s} and \qty{1.53}{s}. (c) $\beta = 0.905$ and \qty{2.11}{s}, fourth, between the shell and the ring.
:::

::: solution exr:mul-predict-check
(a) $v_\mathrm{cm} = \sqrt{2gd\sin\alpha/(1 + \beta)}$, with $2gd\sin\alpha = \qty{6.81}{m^2/s^2}$ for $d = \qty{2.00}{m}$ and $\alpha = 10^\circ$. The factors 0.4, 0.5, $\tfrac23$ and 1 give \qty{2.206}{m/s}, \qty{2.131}{m/s}, \qty{2.022}{m/s} and \qty{1.846}{m/s}. (b) With $\beta = 0$, $v_\mathrm{cm} = \qty{2.610}{m/s}$ and $t = 2d/v_\mathrm{cm} = \qty{1.53}{s}$. The block puts no energy into turning. (c) The ratio of the radii is 0.9, and $\beta = \tfrac12(1 + 0.9^2) = 0.905$, close to a ring. Then $v_\mathrm{cm} = \qty{1.891}{m/s}$ and $t = \qty{2.11}{s}$.
:::

::: answer exr:mul-phone-plate
(c) \qty{4.23e-4}{kg m^2} about the axis at a right angle to the phone, \qty{8.09e-5}{kg m^2} about its long axis and \qty{3.42e-4}{kg m^2} about its short axis. It is easiest to turn about the long axis.
:::

::: solution exr:mul-phone-plate
(a) With the origin at the centre, $I = \sigma\int_{-a/2}^{a/2}\int_{-b/2}^{b/2} (x^2 + y^2)\,\mathrm{d}y\,\mathrm{d}x = \sigma(a^3 b + a b^3)/12$, and $M = \sigma ab$ gives $M(a^2 + b^2)/12$. (b) About the $x$ axis in the plate, the distance of a point is $\lvert y \rvert$, so $I_x = \iint y^2\sigma\,\mathrm{d}A = Mb^2/12$; about the $y$ axis it is $I_y = Ma^2/12$. The sum is $I$ of (a), for any flat plate. (c) $I = 0.19 \times (0.147^2 + 0.0715^2)/12\ \mathrm{kg\,m^2} = \qty{4.23e-4}{kg m^2}$. About the long axis the distances are at most $b/2$, so $Mb^2/12 = \qty{8.09e-5}{kg m^2}$; about the short axis $Ma^2/12 = \qty{3.42e-4}{kg m^2}$. About the long axis, the moment is a quarter or less of the other two.
:::

::: answer exr:mul-swap-order
(a) $\tfrac16$. (b) $(\tfrac12, \tfrac25)$. (c) $(e - 1)/2 = 0.859$.
:::

::: solution exr:mul-swap-order
(a) At fixed $u$, $v$ runs from $u^2$ to $u$: $\int_0^1 (u - u^2)\,\mathrm{d}u = \tfrac12 - \tfrac13 = \tfrac16$. At fixed $v$, $u$ runs from $v$ to $\sqrt{v}$: $\int_0^1 (\sqrt{v} - v)\,\mathrm{d}v = \tfrac23 - \tfrac12 = \tfrac16$. (b) $\int_0^1 u(u - u^2)\,\mathrm{d}u = \tfrac1{12}$ and $\int_0^1 \tfrac12(u^2 - u^4)\,\mathrm{d}u = \tfrac1{15}$. Divided by $\tfrac16$, the centroid is $(\tfrac12, \tfrac25)$. (c) The region is the triangle $0 \le u \le v \le 1$. In the other order $u$ runs from 0 to $v$, and $\int_0^1 v\,e^{v^2}\,\mathrm{d}v = \tfrac12(e - 1) = 0.859$. The length $v$ of the strip makes it easy.
:::

::: answer exr:mul-sector
(b) $\tfrac23 R$ as $\alpha \to 0$, and 0 at $\alpha = \pi$. (c) \qty{9.74}{cm} from the tip.
:::

::: solution exr:mul-sector
(a) By symmetry $y_\mathrm{cm} = 0$. The area is $\int_{-\alpha}^{\alpha}\int_0^R r\,\mathrm{d}r\,\mathrm{d}\varphi = \alpha R^2$, and the moment is $\int_{-\alpha}^{\alpha}\int_0^R r\cos\varphi\,r\,\mathrm{d}r\,\mathrm{d}\varphi = \tfrac23 R^3\sin\alpha$. The ratio is $2R\sin\alpha/(3\alpha)$. (b) At $\alpha = \pi/2$ it is $4R/(3\pi)$, the half disc. As $\alpha \to 0$, $\sin\alpha/\alpha \to 1$ and $x_\mathrm{cm} \to \tfrac23 R$, the centroid of a thin triangle. At $\alpha = \pi$ the sector is the whole disc, with its centre of mass at the centre. (c) An eighth has $\alpha = \pi/8$, and $x_\mathrm{cm} = 2 \times \qty{15}{cm} \times \sin(\pi/8)/(3\pi/8) = \qty{9.74}{cm}$.
:::

::: answer exr:mul-high-jump
(b) \qty{0.21}{m} below the top of the arc. (c) \qty{0.15}{m} below it.
:::

::: solution exr:mul-high-jump
(a) A piece of the wire has the mass $\lambda R\,\mathrm{d}\varphi$ at $x = R\cos\varphi$. The mass is $2\alpha\lambda R$, the moment $\lambda R^2 \int_{-\alpha}^{\alpha}\cos\varphi\,\mathrm{d}\varphi = 2\lambda R^2\sin\alpha$, and the ratio is $R\sin\alpha/\alpha$. (b) A half circle has $\alpha = \pi/2$ and $R = \ell/\pi = \qty{0.573}{m}$. The centre of mass is $2R/\pi = \qty{0.365}{m}$ from the centre, so \qty{0.208}{m} below the top of the arc, which is at the bar. (c) An arc of $120^\circ$ has $\alpha = \pi/3$ and $R = \ell/(2\pi/3) = \qty{0.859}{m}$. The centre of mass is $R\sin(\pi/3)/(\pi/3) = \qty{0.711}{m}$ from the centre, \qty{0.149}{m} below the top. The more the body bends, the farther below the bar its centre of mass passes. The legs need to lift the centre of mass only that high, so the arch gains some \qty{10}{cm} to \qty{20}{cm} of bar height. A real body is not a uniform rod, so these values are rough.
:::

::: answer exr:mul-parallel-axis
(b) $\tfrac32 MR^2$. (c) \qty{6.75}{kg m^2} about the hinges, \qty{1.69}{kg m^2} about the middle.
:::

::: solution exr:mul-parallel-axis
(a) Put the origin at the centre of mass and the new axis at $(d_x, d_y)$, with $d^2 = d_x^2 + d_y^2$. Then $I = \iint ((x - d_x)^2 + (y - d_y)^2)\sigma\,\mathrm{d}A = I_\mathrm{cm} - 2d_x\iint x\sigma\,\mathrm{d}A - 2d_y\iint y\sigma\,\mathrm{d}A + Md^2$. The two middle integrals are $M$ times the coordinates of the centre of mass, which are zero. The same steps with $x^2$ alone in place of $x^2 + y^2$ prove the rule for an axis in the plane of the plate, which the door of (c) needs. (b) $\tfrac12 MR^2 + MR^2 = \tfrac32 MR^2$. (c) The door is a plate turning about an axis in its plane, along one edge. About the vertical axis through its middle $I_\mathrm{cm} = M\ell^2/12 = \qty{1.69}{kg m^2}$, and with $d = \ell/2$ the hinges give $M\ell^2/12 + M\ell^2/4 = M\ell^2/3 = \qty{6.75}{kg m^2}$, four times as much.
:::

::: answer exr:mul-hatch
(a) \qty{5.55}{kN}. (b) \qty{2.011}{m}, \qty{11}{mm} below the centre. (c) \qty{2.88}{kN}.
:::

::: solution exr:mul-hatch
(a) $F = \iint \rho g z\,\mathrm{d}A = \rho g \iint z\,\mathrm{d}A = \rho g H\pi a^2$, because $\iint z\,\mathrm{d}A$ is the area times the depth of its centroid. With $\pi a^2 = \qty{0.2827}{m^2}$, $F = \qty{5547}{N}$. (b) Write $z = H + y$ with $y$ down from the centre. The moment is $\rho g\iint z^2\,\mathrm{d}A = \rho g(H^2\pi a^2 + \iint y^2\,\mathrm{d}A)$, and $\iint y^2\,\mathrm{d}A = \pi a^4/4$, half the polar integral of a disc. Divided by $F$, the depth is $H + a^2/(4H) = \qty{2.011}{m}$. (c) The force acts $a + a^2/(4H) = \qty{0.311}{m}$ below the hinge, and the lock is $2a = \qty{0.60}{m}$ below it. The moments balance for a lock force of $\qty{5547}{N} \times 0.311/0.60 = \qty{2.88}{kN}$, 4 percent more than half the force.
:::

::: answer exr:mul-atmosphere
(a) \qty{5.14e18}{kg}. (b) \qty{5.27e18}{kg}, 2.5 percent more. (c) 0.26 percent.
:::

::: solution exr:mul-atmosphere
(a) $M = \int_0^\infty 4\pi R^2\rho_0 e^{-z/H}\,\mathrm{d}z = 4\pi R^2\rho_0 H = \qty{5.14e18}{kg}$. (b) The weight of the air is the pressure times the area, $Mg = 4\pi R^2 \const{atm}$, so $M = \qty{5.27e18}{kg}$. The two agree to 2.5 percent. They would agree if $\rho_0 g H$ were the pressure at the ground, which needs $H = \qty{8.6}{km}$; the real air is not at one temperature. (c) $\int_0^\infty (R + z)^2 e^{-z/H}\,\mathrm{d}z = R^2 H(1 + 2H/R + 2H^2/R^2)$, and $2H/R = 0.0026$.
:::

::: answer exr:mul-hemisphere
(b) $R/2$ for the shell, $3R/8$ for the solid half ball. (c) 39.8 percent, 25.0 percent and 4.1 percent.
:::

::: solution exr:mul-hemisphere
(a) In @eq:mul-spherical-element at $r = R$, the area element is $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. With $z = R\cos\theta$, $\mathrm{d}z = -R\sin\theta\,\mathrm{d}\theta$, so the element is $R\,\lvert\mathrm{d}z\rvert\,\mathrm{d}\varphi$, and a full band has $2\pi R\,\Delta z$. Near the pole a band is shorter but wider. (b) The mass of a thin shell is spread evenly in $z$ from 0 to $R$, so its mean height is $R/2$. The solid half ball has more of its mass near the flat face, where the slices are larger, so its centre of mass is lower, at $3R/8$. (c) A band between the latitudes $\phi_1$ and $\phi_2$ has the fraction $(\sin\phi_2 - \sin\phi_1)/2$ of the sphere. Between the tropics this is $\sin 23.44^\circ = 0.398$. North of $30^\circ$ it is $(1 - \tfrac12)/2 = 0.25$, and north of the Arctic circle $(1 - \sin 66.56^\circ)/2 = 0.041$.
:::

::: answer exr:mul-gauss-3d
(a) $\pi^{3/2}a^3 = 5.568\,a^3$. (b) $\sqrt{\pi}\,a^3/4 = 0.443\,a^3$. (c) 0.428.
:::

::: solution exr:mul-gauss-3d
(a) The exponential of a sum is the product of the exponentials, so the integral is $Q^3 = (\sqrt{\pi}\,a)^3$. (b) In shells, the integrand depends only on $r$, and @eq:mul-shell-element gives $\int_0^\infty 4\pi r^2 e^{-r^2/a^2}\,\mathrm{d}r$. Set it equal to $\pi^{3/2}a^3$, and the radial integral is $\sqrt{\pi}\,a^3/4$. (c) The integral from 0 to $a$ is $0.1895\,a^3$, by the midpoint rule with a hundred steps, and $0.1895/0.4431 = 0.428$. The integrand is largest inside $r < a$, but the shells farther out are larger.
:::

::: answer exr:mul-wheel
(a) $M = \qty{1.29}{kg}$, $I = \qty{0.0849}{kg m^2}$ and $\beta = 0.568$. (b) \qty{1.47}{kg}, 1.8 percent. (c) 1.94 times as much.
:::

::: solution exr:mul-wheel
(a) The rim gives $0.45 \times 0.30^2 = 0.0405$ and the tyre $0.35 \times 0.33^2 = 0.0381$, in $\mathrm{kg\,m^2}$. A spoke is a rod from $r_1$ to $r_2$, with $\int r^2\,\mathrm{d}m = m(r_2^3 - r_1^3)/(3(r_2 - r_1))$, and the 32 spokes give 0.0062. The hub, a solid cylinder, gives $\tfrac12 \times 0.30 \times 0.025^2 = 0.0001$. The sum is $I = \qty{0.0849}{kg m^2}$ for $M = \qty{1.292}{kg}$, and $\beta = I/(MR^2) = 0.568$ with $R = \qty{0.34}{m}$: more than a disc, less than a ring. (b) $I/R^2 = \qty{0.734}{kg}$ per wheel, \qty{1.47}{kg} for two, 1.8 percent of \qty{80}{kg}. (c) A gram at the tyre adds its mass and its $I/R^2$, a factor of $1 + (0.33/0.34)^2 = 1.94$. A gram of the frame adds only its mass.
:::

::: answer exr:mul-rolling-friction
(b) Ring $31.0^\circ$, shell $36.9^\circ$, disc $42.0^\circ$, ball $46.4^\circ$.
:::

::: solution exr:mul-rolling-friction
(a) $\beta Mg\sin\alpha/(1 + \beta) \le \mu Mg\cos\alpha$ gives $\tan\alpha \le \mu(1 + \beta)/\beta$. (b) With $\mu = 0.30$, $\tan\alpha = 0.60$, $0.75$, $0.90$ and $1.05$ for $\beta = 1$, $\tfrac23$, $\tfrac12$ and $\tfrac25$. (c) The friction is the only force that turns the body. The ring must turn the most mass at the largest radius, so it needs the largest share of the force down the slope, half of it, and it slips first.
:::

::: answer exr:mul-two-cylinders
$16R^3/3$, two thirds of the cube and $4/\pi = 1.27$ times the ball.
:::

::: hint exr:mul-two-cylinders
Put the axes along $x$ and $y$. Cut the common part into slices at a right angle to $z$. Each slice is a square.
:::

::: solution exr:mul-two-cylinders
The cylinder along $x$ is $y^2 + z^2 \le R^2$, and the one along $y$ is $x^2 + z^2 \le R^2$. At the height $z$, both give $\lvert x \rvert, \lvert y \rvert \le \sqrt{R^2 - z^2}$, a square of side $2\sqrt{R^2 - z^2}$. So $V = \int_{-R}^{R} 4(R^2 - z^2)\,\mathrm{d}z = 16R^3/3$. The cube of side $2R$ has $8R^3$, so the common part fills two thirds of it. The ball inside has $4\pi R^3/3$, and the ratio is $4/\pi$, the ratio of a square to the circle inside it, slice by slice.
:::

::: answer exr:mul-hyperbola-map
(a) $1 \le u \le 4$, $1 \le v \le 4$. (b) $2v/\ell^2$ and $\lvert J \rvert = \ell^2/(2v)$. (c) $\tfrac32\ln 4\,\ell^2 = 2.079\,\ell^2$.
:::

::: solution exr:mul-hyperbola-map
(a) The hyperbolas are $u = 1$ and $u = 4$, the lines $v = 1$ and $v = 4$. (b) $\partial u/\partial x = y/\ell^2$, $\partial u/\partial y = x/\ell^2$, $\partial v/\partial x = -y/x^2$ and $\partial v/\partial y = 1/x$, so the determinant is $y/(\ell^2 x) + y/(\ell^2 x) = 2v/\ell^2$. The Jacobian of the map back is its inverse, because the two maps undo each other, and $\lvert J \rvert = \ell^2/(2v)$. There is no need to solve for $x$ and $y$. (c) $A = \int_1^4\int_1^4 \ell^2/(2v)\,\mathrm{d}u\,\mathrm{d}v = 3 \times \tfrac12\ln 4\,\ell^2 = 2.079\,\ell^2$.
:::

::: answer exr:mul-ellipsoid
(b) \qty{1.08321e21}{m^3} and \qty{6371000.8}{m}, \qty{8}{m} below the mean radius.
:::

::: solution exr:mul-ellipsoid
(a) The stretch has $\lvert J \rvert = abc$ in three dimensions, so the volume is $abc$ times that of the unit ball, $4\pi abc/3$. (b) $c = \qty{6356752.3}{m}$, \qty{21385}{m} shorter than $a$. The volume is $4\pi a^2 c/3 = \qty{1.08321e21}{m^3}$. The ball of the same volume has the radius $(a^2 c)^{1/3} = \qty{6371000.8}{m}$, and the mean radius $(2a + c)/3$ is the value $\const[full]{R_E_mean}$. They differ by \qty{8}{m} in \qty{6371}{km}. Both are $a(1 - f/3)$ to first order in the flattening, and the difference is $af^2/9$.
:::

::: answer exr:mul-earth-spin
(a) $L = \qty{5.85e33}{kg m^2/s}$ and $K = \qty{2.13e29}{J}$. (b) \qty{2.58e29}{J}. (c) The orbit has \qty{2.65e33}{J}, about 12400 times as much. (d) \qty{4.9e21}{J}.
:::

::: solution exr:mul-earth-spin
(a) $M = \qty{5.9722e24}{kg}$ and $I = \beta MR^2 = \qty{8.016e37}{kg m^2}$. Then $L = I\omega = \qty{5.85e33}{kg m^2/s}$ and $K = \tfrac12 I\omega^2 = \qty{2.13e29}{J}$. (b) With $\beta = 0.4$ the energy is 21 percent larger, \qty{2.58e29}{J}. (c) The orbital speed is \qty{29.78}{km/s}, and the kinetic energy of the orbit is \qty{2.65e33}{J}. (d) $K \propto \omega^2 \propto 1/T^2$, so $\Delta K/K = -2\Delta T/T$, and the loss is $2 \times \qty{2.13e29}{J} \times \qty{1e-3}{s}/\qty{86164}{s} = \qty{4.9e21}{J}$.
:::

::: answer exr:mul-shell-potential
$\Phi = -GM/r$ outside and $-GM/R$ inside. The field in a uniform ball is $g\,r/R$ towards the centre. The tunnel takes $2\pi\sqrt{R/g} = \qty{84}{min}$ there and back.
:::

::: hint exr:mul-shell-potential
A ring at the angle $\theta$ has the mass $\tfrac12 M\sin\theta\,\mathrm{d}\theta$, and by the rule of cosines $\ell^2 = r^2 + R^2 - 2rR\cos\theta$. Take $\ell$ as the variable of the integral.
:::

::: solution exr:mul-shell-potential
The band at $\theta$ holds the fraction $\tfrac12\sin\theta\,\mathrm{d}\theta$ of the shell, all at the distance $\ell$ from the point. Differentiating $\ell^2 = r^2 + R^2 - 2rR\cos\theta$ gives $\ell\,\mathrm{d}\ell = rR\sin\theta\,\mathrm{d}\theta$, so $\mathrm{d}m/\ell = M\,\mathrm{d}\ell/(2rR)$, and $\Phi = -\frac{GM}{2rR}\int \mathrm{d}\ell$. Outside, $\ell$ runs from $r - R$ to $r + R$, the integral is $2R$, and $\Phi = -GM/r$, the potential of a point mass. Inside, it runs from $R - r$ to $R + r$, the integral is $2r$, and $\Phi = -GM/R$ for every point: no field. A uniform ball is a stack of shells. At the radius $r$ the outer shells pull nothing, and the inner ones act as the mass $M r^3/R^3$ at the centre, so the field is $GMr/R^3 = g\,r/R$, with $g = GM/R^2$ at the surface. It grows as the force of a spring, and the stone moves in simple harmonic motion with $\omega^2 = g/R$. The time there and back is $2\pi\sqrt{R/g}$, with $R = \const{R_E_mean}$ and $g = \const{g}$, \qty{84.4}{min}, the period of a satellite that skims the ground. The real Earth is denser inside, so its time would be shorter.
:::

::: answer exr:mul-lab-cm
(a) $(12.39, 10.74)$ cm. (b) $(12.55, 10.73)$ cm with \qty{0.08}{cm}. (c) $x_\mathrm{cm} = \qty{12.72}{cm}$, \qty{1.1}{mm} to the right; the hanging sees it only at about one and a half standard uncertainties, and the count cannot see it.
:::

::: solution exr:mul-lab-cm
(a) Line 1 runs from $(1.0, 5.0)$ in the direction $(23.0, 11.60)$, line 2 from $(23.0, 5.0)$ in the direction $(-23.0, 12.45)$. The crossing is at $(12.39, 10.74)$ cm, which rounds to the table. (b) The three $x$ are 12.40, 12.65 and 12.60, with the mean 12.55 and the standard deviation 0.13. The three $y$ are 10.75, 10.60 and 10.85, with the mean 10.73 and the standard deviation 0.13. Divided by $\sqrt3$, the uncertainties are 0.08, in centimetres. (c) The mass is $\sigma_0(A + 0.05\iint x\,\mathrm{d}A/\ell)$ and the moment $\sigma_0(\iint x\,\mathrm{d}A + 0.05\iint x^2\,\mathrm{d}A/\ell)$. For the card, $\iint x\,\mathrm{d}A = 4178.8$ and $\iint x^2\,\mathrm{d}A = 82944 - 100.53 \times (100 + 16) = 71282$, in powers of centimetres, the second from the rectangle and the half disc. So $x_\mathrm{cm} = \frac{4178.8 + 148.5}{331.47 + 8.71}\ \mathrm{cm} = \qty{12.72}{cm}$, in place of \qty{12.61}{cm}. The shift, \qty{1.1}{mm}, is 1.4 times the uncertainty of the hanging. More holes would make the uncertainty smaller and could see it. The count assumes a uniform card and cannot see it at all; weighing strips cut from a second card could. (d) Turn the card by a small angle off the true position. The centre of mass rises by an amount proportional to its distance from the pin, so the moment that brings the card back is small when the hole is near the centre of mass. The friction of the pin then holds the card farther from the vertical.
:::

::: answer exr:mul-prem-shells
(a) \qty{5.9732e24}{kg}, \qty{8.0202e37}{kg m^2} and 0.3308. (b) About \qty{4480}{km}, 0.70 of the radius, against 0.79 for a uniform Earth. (c) 0.75 percent low without the boundary rows, 0.01 percent high with them.
:::

::: solution exr:mul-prem-shells
(a) The trapezoid rule on $4\pi r^2\rho$ and $\tfrac{8\pi}{3}r^4\rho$ over the 657 rows gives $M = \qty{5.97318e24}{kg}$, $I = \qty{8.02023e37}{kg m^2}$ and $\beta = 0.33080$, as in @ex:mul-earth-mass. (b) The running sum of the mass passes half of $M$ between \qty{4470}{km} and \qty{4480}{km}. A uniform ball holds half its mass inside $0.5^{1/3}R = \qty{5057}{km}$. Half the mass lies in the inner 35 percent of the volume. (c) With the rows every \qty{100}{km} and the row at the surface, and no boundary rows, $M = \qty{5.928e24}{kg}$, 0.75 percent low, and $\beta = 0.3297$. A step that crosses a jump draws a straight line across it, and at the core boundary the jump is \qty{4337}{kg/m^3}. With the boundary rows added, each piece lies inside one shell, where the density is smooth, and $M = \qty{5.9736e24}{kg}$, 0.008 percent above the sum with the step of \qty{10}{km}. Where the integrand jumps, put a point on each side.
:::

::: answer exr:mul-go-disc
(a) 0.5080, 0.50038 and 0.500037. (b) The error falls as $0.33/\sqrt{N}$. (c) For $n = 10$, $0.4975$.
:::

::: solution exr:mul-go-disc
The function `Grid` of `examples/F3/discbeta` does (a):

```go file=examples/F3/discbeta/discbeta.go region=grid
h := 2 / float64(n)
var sum float64
for i := 0; i < n; i++ {
    x := -1 + (float64(i)+0.5)*h
    for j := 0; j < n; j++ {
        y := -1 + (float64(j)+0.5)*h
        if r2 := x*x + y*y; r2 < 1 {
            sum += r2
            count++
        }
    }
}
return sum / float64(count), count
```

(a) With $n = 10$, 80 squares are in the disc, $\pi$ comes out as 3.20, and the factor is 0.5080. With $n = 100$ the factor is 0.5003755, and with $n = 1000$ it is 0.5000368, from 785456 squares. The error falls by about 20 and then 10 times for each factor of 10 in $n$, unevenly, because the squares at the edge go in or out in jumps. (b) The function `MonteCarlo` throws $N$ points. The root mean square error of 20 runs is $3.4 \times 10^{-2}$ for $N = 100$, $3.8 \times 10^{-3}$ for $10^4$, $3.4 \times 10^{-4}$ for $10^6$ and $9.7 \times 10^{-5}$ for $10^7$. It follows $0.326/\sqrt{N}$: the values of $r^2$ in the disc are spread evenly from 0 to 1, with the standard deviation $1/\sqrt{12} = 0.289$, and the fraction $\pi/4$ of the points falls in the disc. With $10^6$ points the grid is ten times closer (@fig:mul-exr-grid-mc). Random points win only in many dimensions, where a grid needs too many points. (c) In the function `Rings`, the mass $\sum r_i\,\Delta r$ is exactly $\tfrac12$, because the midpoint rule is exact for a straight line. The moment $\sum r_i^3\,\Delta r$ misses $\tfrac14$ by the error of the midpoint rule, $(\Delta r)^2 \int_0^1 6r\,\mathrm{d}r/24 = (\Delta r)^2/8$. So the factor is $\tfrac12 - 1/(4n^2)$, 0.4975 for $n = 10$. The rings use the symmetry of the disc.
:::

::: answer exr:mul-card-pendulum
(a) $I_\mathrm{cm}/M = \qty{77.5}{cm^2}$. (b) \qty{0.865}{s}. (c) \qty{0.836}{s}. (d) $d = \qty{8.81}{cm}$, with $T = \qty{0.842}{s}$.
:::

::: solution exr:mul-card-pendulum
(a) Work per area, in powers of centimetres. The rectangle has $(24^2 + 18^2)/12 = 75$ about its centre, and its centre is $(0.61, 1.70)$ from the centre of mass of the card, which adds $0.37 + 2.89$; times 432, that is 33807. The half disc has $R^2/2 = 32$ about the middle of its flat edge, $32 - 3.395^2 = 20.47$ about its own centre, and $20.47 + 2.61^2 + 7.30^2 = 80.62$ about the centre of mass of the card; times 100.53, that is 8105. The card has $33807 - 8105 = 25702$ over 331.47, so $I_\mathrm{cm}/M = \qty{77.5}{cm^2}$. (b) Hole C is at $d = \qty{6.33}{cm}$ from the centre of mass, and $I/M = (77.5 + 6.33^2)\ \mathrm{cm^2} = \qty{117.6}{cm^2}$. So $T = 2\pi\sqrt{\qty{117.6}{cm^2}/(\const{g} \times \qty{6.33}{cm})} = \qty{0.865}{s}$. (c) The rectangle has $d = \qty{8.0}{cm}$ and $I/M = \qty{139}{cm^2}$, so $T = \qty{0.836}{s}$. (d) $I/(Md) = I_\mathrm{cm}/(Md) + d$ is smallest at $d = \sqrt{I_\mathrm{cm}/M} = \qty{8.81}{cm}$, where it is $2 \times \qty{8.81}{cm}$, and $T = \qty{0.842}{s}$. Hole C, \qty{2.5}{cm} closer, swings only 3 percent slower: near the minimum the period hardly depends on $d$.
:::
