---
title: Solutions
---

## Check yourself

::: answer chk:bsl-ready
1. $f_{rr} = 2\cos 2\varphi$, $f_r/r = 2\cos 2\varphi$ and $f_{\varphi\varphi}/r^2 = -4\cos 2\varphi$, which sum to zero. In Cartesian coordinates $f = x^2 - y^2$, and $2 - 2 = 0$.
2. $f_1 = \qty{285}{m/s}/(2 \times \qty{0.65}{m}) = \qty{219}{Hz}$, then \qty{438}{Hz} and \qty{658}{Hz}.
3. $1 - 1.4458 + 0.5226 - 0.0840 = -0.0072$, close to zero; more terms bring it closer.
4. $p = x$, $q = 4/x$ and $w = x$, with $\lambda$ in its place. Two modes are orthogonal with the weight $x$.
5. $t = \ln 10/\lambda = \qty{1150}{s}$, about \qty{19}{min}.
:::

::: answer chk:bsl-cylinder
1. $\Phi$ must be zero at $\varphi = 0$ and at $\varphi = \pi/2$, so $\Phi = \sin 2m\varphi$ with $m = 1, 2, \dots$.
2. The dip is proportional to the force, so it doubles to \qty{4.6}{mm}.
3. With $n = 0$ and $k = 0$ the equation is $(rR')' = 0$. $R = 1$ gives $0$, and $R = \ln r$ gives $rR' = 1$, a constant. The sum $\ln r - \ln a = \ln(r/a)$ is zero at the rim. It is infinite at the centre, so a finite force must spread over a finger of some size.
:::

::: answer chk:bsl-functions
1. $J_1 = x/2 - x^3/16 + x^5/384 - \dots$. The derivative of $J_0 = 1 - x^2/4 + x^4/64 - x^6/2304$ is $-x/2 + x^3/16 - x^5/384$, which is $-J_1$.
2. $J_0(20) \approx \sqrt{2/(20\pi)}\,\cos(20 - \pi/4) = 0.1667$, \qty{0.2}{\%} below $0.1670$. $j_{1,3} \approx 3.25\pi = 10.210$, against $10.1735$.
3. $Y_n$ is infinite at the centre, and the centre is part of the head. A head with a hole in the middle does not contain $r = 0$, so it may use $Y_n$ as well.
:::

::: answer chk:bsl-drum
1. $f$ goes as $\sqrt{S}$, so $S$ must rise by $(262/224)^2 = 1.37$, or \qty{37}{\%}.
2. Two diameters and two circles, at $r = (5.1356/11.6198)\,a = 0.442\,a$ and $(8.4172/11.6198)\,a = 0.724\,a$.
3. Only mode $(0, 2)$ stays silent. The five others ring, each turned so that the struck point sits on a crest of $\cos n\varphi$.
:::

::: answer chk:bsl-chain-cylinder
1. $f_1 = (2.4048/4\pi)\sqrt{9.81/1.20} = \qty{0.547}{Hz}$ and $f_2 = 2.295f_1 = \qty{1.256}{Hz}$.
2. The time goes as $a^2$, so it is four times as long: about \qty{275}{min}, or four and a half hours.
3. $J_0(j_{0,1}r/a)$ is $1$ only at the centre and falls to zero at the rim. To match a flat start on average, it must start above $1$. The higher modes then pull the centre back down to $\theta_0$; their coefficients alternate in sign.
:::

::: answer chk:bsl-spherical
1. With $u = \sin kr$, $R = u/(kr)$ gives $R'' + (2/r)R' = u''/(kr) = -k^2R$, so the equation holds. $\cos kr/(kr)$ is infinite at $r = 0$, and the centre is part of the ball.
2. $j_1 = -j_0' = -\bigl(\cos x/x - \sin x/x^2\bigr) = \sin x/x^2 - \cos x/x$.
3. $f = 2.0816\times\qty{343}{m/s}/(2\pi\times\qty{0.050}{m}) = \qty{2.27}{kHz}$. The air sloshes from one side to the other, and a plane through the centre stays at the mean pressure.
:::

::: answer chk:bsl-airy
1. $\sin\theta_1 = 1.22\times\qty{650e-9}{m}/\qty{1.0e-4}{m} = \qty{7.9e-3}{rad}$. On the wall the dark ring has the radius \qty{2.4}{cm}, so it is \qty{4.8}{cm} across.
2. The amplitude is $2J_1(v)/v$, which is dark where $J_1$ is zero. $J_0$ appears only inside the integral over the opening.
3. The smallest angle is half as large. The opening has four times the area, so it gathers four times the light.
:::

::: answer chk:bsl-drum-lab
1. $350/142 = 2.46$. A strike at the centre feeds only the modes with $n = 0$, so the peaks are $(0, 1)$ and $(0, 2)$. The ratio lies above the ideal $2.295$, because the air lowers $(0, 1)$, the mode with the longest wave, the most.
2. Mode $(1, 1)$ has a nodal diameter through the centre. The head does not move there, so a fingertip there takes no energy from it.
3. Above the centre the sound from the two halves of a mode with $n \ge 1$ arrives together with opposite signs, and it cancels. The phone would hear only the modes with $n = 0$.
:::

## The opening

::: answer exr:bsl-predict-check
(a) $J_n(0) = 0$ for $n \ge 1$. (b) $2.33$. (c) $0.147$. (d) Its nodal circle at $0.436\,a$ passes close to H.
:::

::: solution exr:bsl-predict-check
(a) Every mode with $n \ge 1$ has the factor $J_n(j_{n,k}r/a)$, which is zero at $r = 0$. A strike on a nodal point gives that mode no share by @eq:bsl-strike. (b) At the centre $\psi(0) = 1$ for both modes. The integrals are $\pi a^2J_1(j)^2$ for $n = 0$, so the ratio is $J_1(2.4048)^2/J_1(5.5201)^2 = 0.2695/0.1158 = 2.33$. (c) Now the tops are $J_0(2.7601)^2 = 0.0284$ and $J_0(1.2024)^2 = 0.4488$. The ratio is $(0.0284/0.1158)/(0.4488/0.2695) = 0.147$. (d) $\psi_{0,2}$ is zero at $0.436\,a$, so at $0.5\,a$ it is still small. A strike at C sets only $(0, 1)$ and $(0, 2)$ ringing. A strike at H sets all six ringing, with $(0, 2)$ weak.
:::

## Round problems

::: answer exr:bsl-head-press
(a) $\Delta u = (F/2\pi S)\ln(7/3)$. (b) $S = \qty{2.0e3}{N/m}$. (c) \qty{2.1}{mm}. (d) The difference does not depend on where the zero of the gauge sits.
:::

::: solution exr:bsl-head-press
(a) The dip at $r$ is $(F/2\pi S)\ln(a/r)$, so the difference between \qty{3}{cm} and \qty{7}{cm} is $(F/2\pi S)\ln(7/3)$, free of $a$. (b) $S = \qty{15}{N}\times 0.847/(2\pi\times\qty{1.0e-3}{m}) = \qty{2.0e3}{N/m}$. (c) $(15/(2\pi\times 2023))\ln(18/3) = \qty{2.11e-3}{m}$, as read. (d) The gauge reads from a zero that is hard to set on a curved, loaded head. A difference cancels that zero, and it does not need the radius of the coin or of the rim.
:::

## The Bessel functions

::: answer exr:bsl-series-check
(a) Every power cancels. (b), (c) The series agree term by term.
:::

::: solution exr:bsl-series-check
(a) With $y = 1 - x^2/4 + x^4/64$, $x^2y'' = -x^2/2 + 3x^4/16$ and $xy' = -x^2/2 + x^4/16$. Also $x^2y = x^2 - x^4/4 + x^6/64$. The $x^2$ terms give $-\tfrac{1}{2} - \tfrac{1}{2} + 1 = 0$. The $x^4$ terms give $\tfrac{3}{16} + \tfrac{1}{16} - \tfrac{1}{4} = 0$. The $x^6$ term needs the next term of $J_0$. (b) The term $(-1)^j(x/2)^{2j}/(j!)^2$ has the derivative $(-1)^j(x/2)^{2j-1}/\bigl(j!\,(j - 1)!\bigr)$. Put $j = i + 1$, and it is $-(-1)^i(x/2)^{2i+1}/\bigl(i!\,(i + 1)!\bigr)$, minus the term $i$ of $J_1$. (c) $xJ_1 = \sum(-1)^j\,2(x/2)^{2j+2}/\bigl(j!\,(j + 1)!\bigr)$. Its derivative is $\sum(-1)^j\,2(j + 1)(x/2)^{2j+1}/\bigl(j!\,(j + 1)!\bigr) = x\sum(-1)^j(x/2)^{2j}/(j!)^2 = xJ_0$.
:::

::: answer exr:bsl-zeros-estimate
(a) $5.498$, $14.923$ and $7.069$, which are \qty{7.1}{\%}, \qty{0.9}{\%} and \qty{10.8}{\%} high. (b) The zeros of $J_0$ and $J_1$ from $k = 2$ on, and $j_{2,4}$. (c) The correction to the cosine grows as $n^2/x^2$.
:::

::: solution exr:bsl-zeros-estimate
(a) $(1 + 1 - \tfrac{1}{4})\pi = 5.498$ against $5.1356$; $(4 + 1 - \tfrac{1}{4})\pi = 14.923$ against $14.796$; $(1 + \tfrac{3}{2} - \tfrac{1}{4})\pi = 7.069$ against $6.3802$. (b) Within \qty{1}{\%} are $j_{0,2}$ to $j_{0,4}$ ($-0.40$ to $-0.09$ percent), $j_{1,2}$ to $j_{1,4}$ ($+0.76$ to $+0.21$ percent) and $j_{2,4}$ ($+0.86$ percent). (c) The form comes from $v'' + \bigl(1 - (n^2 - \tfrac{1}{4})/x^2\bigr)v = 0$ with the fraction dropped. For a larger $n$ the fraction is larger at the same $x$, and the first zeros of a larger order sit at only a little larger $x$.
:::

::: answer exr:bsl-half-order
(a) $\Gamma(\tfrac{3}{2}) = \tfrac{1}{2}\sqrt{\pi}$ and $\Gamma(\tfrac{5}{2}) = \tfrac{3}{4}\sqrt{\pi}$. (b) $\sqrt{2x/\pi}\,(1 - x^2/6 + x^4/120)$. (c) The terms in $v'$ cancel.
:::

::: solution exr:bsl-half-order
(a) $\Gamma(s + 1) = s\Gamma(s)$ gives $\Gamma(\tfrac{3}{2}) = \tfrac{1}{2}\Gamma(\tfrac{1}{2})$ and $\Gamma(\tfrac{5}{2}) = \tfrac{3}{2}\Gamma(\tfrac{3}{2})$. Also $\Gamma(\tfrac{7}{2}) = \tfrac{15}{8}\sqrt{\pi}$. (b) The term $j = 0$ is $(x/2)^{1/2}/\Gamma(\tfrac{3}{2}) = \sqrt{2x/\pi}$. The term $j = 1$ is $-(x/2)^{5/2}/\Gamma(\tfrac{5}{2})$, which is $-x^2/6$ times the first. The term $j = 2$ is $(x/2)^{9/2}/\bigl(2\,\Gamma(\tfrac{7}{2})\bigr)$, which is $x^4/120$ times the first. And $\sqrt{2/(\pi x)}\,\sin x = \sqrt{2x/\pi}\,(1 - x^2/6 + x^4/120 - \dots)$. (c) $y' = x^{-1/2}v' - \tfrac{1}{2}x^{-3/2}v$ and $y'' = x^{-1/2}v'' - x^{-3/2}v' + \tfrac{3}{4}x^{-5/2}v$. Then $x^2y'' + xy' + (x^2 - n^2)y = x^{3/2}v'' + (\tfrac{1}{4} + x^2 - n^2)x^{-1/2}v$. Divide by $x^{3/2}$.
:::

::: hint exr:bsl-sector
Use Newton's method on $g(x) = \sin x - x\cos x$, with $g'(x) = x\sin x$, from $x = 4.5$.
:::

::: answer exr:bsl-sector
(a) $\nu = \tfrac{3}{2}, 3, \tfrac{9}{2}, \dots$. (b) $4.4934$. (c) $1.869$.
:::

::: solution exr:bsl-sector
(a) $\Phi'' = -\nu^2\Phi$ with $\Phi(0) = 0$ gives $\Phi = \sin\nu\varphi$. The other edge needs $\sin(2\pi\nu/3) = 0$, so $\nu = 3m/2$. The radial part then solves @eq:bsl-bessel of order $\nu$, and only $J_\nu$ stays finite at the corner. (b) $J_{3/2}$ is zero where $\sin x = x\cos x$, that is $\tan x = x$. Newton from $4.5$ gives $g = -0.02895$, $g' = -4.3989$ and $x = 4.49342$. One more step gives $4.49341$, so the zero is $4.4934$. (c) The lowest mode of the slice has $m = 1$ and $ka = 4.4934$. The ratio of frequencies is $4.4934/2.4048 = 1.869$. The slice is smaller and held on more edges, so it is higher.
:::

::: hint exr:bsl-annulus
For (c) write the two cosines and the two sines with the angles $\alpha = kb - \pi/4$ and $\beta = ka - \pi/4$, and use $\sin(\beta - \alpha)$.
:::

::: answer exr:bsl-annulus
(a) The centre is not part of the ring. (b) The two edges give two equations in $A$ and $B$. (c) The bracket is $\sin k(a - b)$. (d) $k = \pi/(a - b) = \qty{41.89}{m^{-1}}$, \qty{0.6}{\%} above the exact value. (e) Over the ring the Bessel functions are close to sines in $r$.
:::

::: solution exr:bsl-annulus
(a) $Y_0$ is infinite only at $r = 0$, which lies in the hole. The two edges give two conditions, and two constants are needed to meet them. (b) $AJ_0(kb) + BY_0(kb) = 0$ and $AJ_0(ka) + BY_0(ka) = 0$ have a solution other than $A = B = 0$ only when the determinant $J_0(kb)Y_0(ka) - J_0(ka)Y_0(kb)$ is zero. (c) With the far forms the determinant is $\bigl(2/(\pi k\sqrt{ab})\bigr)(\cos\alpha\sin\beta - \cos\beta\sin\alpha) = \bigl(2/(\pi k\sqrt{ab})\bigr)\sin(\beta - \alpha)$, and $\beta - \alpha = k(a - b)$. (d) $k = \pi/\qty{0.075}{m} = \qty{41.89}{m^{-1}}$, against $41.64$. (e) In this mode $kb = 3.1$, already in the range where @eq:bsl-large holds well. The mode is close to $\sin\bigl(k(r - b)\bigr)/\sqrt{r}$, a string shape with a slow factor that makes it a little higher near the inner edge.
:::

## The modes of a drum

::: answer exr:bsl-tuning
(a) $S = \qty{1.17e3}{N/m}$. (b) \qty{234}{Hz} and \qty{337}{Hz}. (c) \qty{12.2}{\%}.
:::

::: solution exr:bsl-tuning
(a) $f = j_{0,1}\sqrt{S/\sigma}/(2\pi a)$ gives $S = \sigma(2\pi af/j_{0,1})^2 = 0.26 \times (2\pi \times 0.175 \times 147/2.4048)^2 = \qty{1.17e3}{N/m}$. (b) $147 \times 1.593 = \qty{234}{Hz}$ and $147 \times 2.295 = \qty{337}{Hz}$. (c) $f$ goes as $\sqrt{S}$, so $S$ must grow by $2^{1/6} = 1.122$.
:::

::: answer exr:bsl-patterns
(a) (a) is $(2, 2)$, (b) is $(0, 2)$, (c) is $(3, 1)$ and (d) is $(1, 3)$. (b) (b), (c), (a), (d). (c) $0.610\,a$; $0.436\,a$; none; $0.377\,a$ and $0.690\,a$.
:::

::: solution exr:bsl-patterns
(a) The diameters count $n$, and the circles count $k - 1$. (b) The zeros are $j_{0,2} = 5.5201$, $j_{3,1} = 6.3802$, $j_{2,2} = 8.4172$ and $j_{1,3} = 10.1735$. (c) The circles sit at the earlier zeros over the last: $5.1356/8.4172 = 0.610$, $2.4048/5.5201 = 0.436$, and $3.8317/10.1735 = 0.377$ and $7.0156/10.1735 = 0.690$.
:::

::: answer exr:bsl-strike-point
(a) $r_0 = 0.436\,a$. (b) $E \propto (j_{n,1}r_0/2a)^{2n}$. (c) Mode $(3, 1)$, with $n = 3$ the largest.
:::

::: solution exr:bsl-strike-point
(a) On the nodal circle of $(0, 2)$, at $(2.4048/5.5201)\,a$. (b) Near the centre $\psi_{n,1}(r_0) \approx (j_{n,1}r_0/2a)^n/n!$, and the bottom of @eq:bsl-strike does not depend on $r_0$. So $E$ grows as $r_0^{2n}$. (c) At $a/4$ the energies over that of $(0, 1)$ are $0.73$, $0.18$, $0.94$, $0.038$ and $2.43$ for $(1, 1)$, $(2, 1)$, $(0, 2)$, $(3, 1)$ and $(1, 2)$. Mode $(3, 1)$ carries $r_0^6$ and is weakest. Mode $(1, 2)$ is strong, since the strike sits near its crest inside its nodal circle.
:::

## The chain and the can

::: answer exr:bsl-chain-drum
(a) $c^2 = ga^2/(4L)$. (b) \qty{35.9}{cm}. (c) \qty{6.18}{cm} and \qty{32.55}{cm} above the lower end, as in Chapter 8.
:::

::: solution exr:bsl-chain-drum
(a) With $x = Lr^2/a^2$, $\mathrm{d}x = (2Lr/a^2)\,\mathrm{d}r$, so $\partial_x = (a^2/2Lr)\,\partial_r$ and $x\,\partial_xu = \tfrac{1}{2}r\,u_r$. Then $\partial_x(x\,\partial_xu) = (a^2/4L)(1/r)(r\,u_r)_r$, and @eq:stl-chain becomes $u_{tt} = (ga^2/4L)(1/r)(r\,u_r)_r$. (b) $L = g\bigl(j_{0,1}/(4\pi f)\bigr)^2 = 9.81 \times 0.0366 = \qty{0.359}{m}$. (c) Mode 3 is $J_0(8.6537\sqrt{x/L})$, zero where $8.6537\sqrt{x/L}$ is $2.4048$ or $5.5201$. Then $x = 0.0772\,L = \qty{6.18}{cm}$ and $x = 0.4069\,L = \qty{32.55}{cm}$.
:::

::: answer exr:bsl-hot-dog
(a) About \qty{260}{s}, or four and a half minutes. (b) It is $2\times10^{-4}$ against $0.32$. (c) Four times as long, about \qty{17}{min}.
:::

::: solution exr:bsl-hot-dog
(a) $a = \qty{1.1}{cm}$, and the centre must close the gap from $95$ to \qty{30}{°C}. So $30/95 = 1.602\,e^{-5.783\,Dt/a^2}$ and $Dt/a^2 = \ln(5.073)/5.783 = 0.281$. With $a^2/D = \qty{931}{s}$, $t = \qty{261}{s}$. Cooked sausages are warmed in boiling water for about five minutes, which fits. (b) $1.065\,e^{-30.47 \times 0.281} = 2.0\times10^{-4}$. (c) The time goes as $a^2$: \qty{1045}{s}.
:::

::: answer exr:bsl-finite-can
(a) The two factors solve their own heat equations. (b) About \qty{63}{min}. (c) About \qty{5}{min}.
:::

::: solution exr:bsl-finite-can
(a) Let $C(r, t)$ solve the long cylinder and $P(z, t)$ the slab, each starting at $1$ and zero on its edges. Then $(CP)_t = C_tP + CP_t = D(\nabla_r^2C)P + DC\,P_{zz} = D\nabla^2(CP)$. The product is zero on the side and on the ends, and it starts at $1$. So $\theta = \theta_0CP$. (b) The two rates are $5.783D/a^2 = \qty{6.34e-4}{s^{-1}}$ and $\pi^2D/H^2 = \qty{1.16e-4}{s^{-1}}$. Then $6/51 = 1.602 \times 1.273\,e^{-(\qty{7.50e-4}{s^{-1}})t}$, so $t = \ln(17.34)/\qty{7.50e-4}{s^{-1}} = \qty{3810}{s}$, \qty{63}{min}. The full series gives \qty{63.2}{min}. (c) $69 - 63$, about five minutes.
:::

## Spheres

::: answer exr:bsl-spherical-check
(a) $j_2 = (3/x^3 - 1/x)\sin x - (3/x^2)\cos x$. (b) $j_1 \approx x/3$. (c) $j_1 \approx -\cos x/x = \sin(x - \pi/2)/x$.
:::

::: solution exr:bsl-spherical-check
(a) $j_1' = \sin x/x + 2\cos x/x^2 - 2\sin x/x^3$. Then $j_2 = j_1/x - j_1'$ gives $\sin x/x^3 - \cos x/x^2 - \sin x/x - 2\cos x/x^2 + 2\sin x/x^3$, which collects to the form in the answer. (b) $\sin x/x^2 \approx 1/x - x/6$ and $\cos x/x \approx 1/x - x/2$. The two $1/x$ cancel, and $-x/6 + x/2 = x/3$. (c) For a large $x$ the term $\sin x/x^2$ is smaller than $\cos x/x$ by a factor of $x$. What is left is $-\cos x/x$, and $-\cos x = \sin(x - \pi/2)$.
:::

::: answer exr:bsl-helium-ball
(a) \qty{1136}{Hz}, \qty{1825}{Hz} and \qty{2453}{Hz}. (b) \qty{3336}{Hz}, \qty{5356}{Hz} and \qty{7202}{Hz}, all $2.94$ times as high, with the same ratios. (c) No.
:::

::: solution exr:bsl-helium-ball
(a) $c/(2\pi a) = \qty{343}{m/s}/(2\pi\times\qty{0.100}{m}) = \qty{545.9}{Hz}$. The three lowest zeros of @eq:bsl-ball are $2.0816$, $3.3421$ and $4.4934$, for $\ell = 1$, $2$ and $0$. (b) Every frequency is $z\,c/(2\pi a)$, so all of them scale with $c$, by $1007/343 = 2.94$. The zeros do not change, and so the ratios do not change. (c) In a gas $c = \sqrt{\gamma p/\rho}$. At a fixed temperature the density grows in step with the pressure, so $c$ stays the same. Only a stretch of the ball from the higher pressure would lower the frequencies a little.
:::

::: answer exr:bsl-potato
(a) The ball needs $j_0(qa) = 0$, so $qa = k\pi$. (b) After about \qty{1170}{s}, or \qty{20}{min}. (c) The second term is $-0.0025$, against $0.375$.
:::

::: solution exr:bsl-potato
(a) With no dependence on angle the heat equation in a ball keeps only the radial part of the Laplacian. Its modes are $j_0(qr)$, as in @eq:bsl-spherical-radial with $\ell = 0$, where we write $q$ for the wavenumber so that $k$ can count the modes. Each fades as $e^{-q^2Dt}$. The skin at a fixed temperature needs $\sin(qa) = 0$, so $qa = k\pi$. (b) Count $\theta$ from \qty{100}{°C}, so $\theta_0 = \qty{-80}{K}$. At \qty{70}{°C}, $\theta/\theta_0 = 30/80 = 0.375$. The time constant is $a^2/(\pi^2D) = (\qty{0.030}{m})^2/(\pi^2\times\qty{1.3e-7}{m^2/s}) = \qty{701}{s}$. Then $2e^{-t/701} = 0.375$ gives $t = 701\ln 5.33 = \qty{1174}{s}$. (c) The second term is $-2e^{-4t/701} = -2\times 0.1875^4 = -0.0025$. It is under \qty{1}{\%} of the first term, so one term is enough.
:::

::: hint exr:bsl-dome
$P_\ell^m(-\cos\theta) = (-1)^{\ell+m}P_\ell^m(\cos\theta)$.
:::

::: answer exr:bsl-dome
(a) A hard floor needs no flow through it, which the mirror image gives. (b) The modes with $\ell + m$ even. (c) \qty{22.7}{Hz} ($\ell = 1$, $m = \pm 1$), \qty{36.5}{Hz} ($\ell = 2$, $m = 0, \pm 2$) and \qty{49.1}{Hz} ($\ell = 0$).
:::

::: solution exr:bsl-dome
(a) At a hard floor the air cannot move through it, so the pressure has no slope across the floor. Put the mirror image of the pressure below the floor. The whole ball then has a field that solves the wave equation, is the same on both sides and meets the hard dome everywhere. So it is a mode of the ball. (b) The angle part is $P_\ell^m(\cos\theta)$ times $\cos m\varphi$ or $\sin m\varphi$. Below the floor $\cos\theta$ changes sign, and by the hint the mode is the same on both sides when $\ell + m$ is even. (c) $c/(2\pi a) = \qty{343}{m/s}/(2\pi\times\qty{5.0}{m}) = \qty{10.92}{Hz}$. The zero $2.0816$ of $\ell = 1$ gives \qty{22.7}{Hz}, kept with $m = \pm 1$ but not with $m = 0$. The zero $3.3421$ of $\ell = 2$ gives \qty{36.5}{Hz}, with $m = 0$ and $\pm 2$. The zero $4.4934$ of $\ell = 0$ gives \qty{49.1}{Hz}. Next comes $\ell = 3$ with $m = \pm 1, \pm 3$ at \qty{49.3}{Hz}.
:::

## The Airy disc

::: answer exr:bsl-pinhole
(a) \qty{0.10}{mm}. (b) At \qty{2.6}{cm}. (c) Yes, $D^2/\lambda = \qty{1.6}{cm}$.
:::

::: solution exr:bsl-pinhole
(a) The dark ring has the radius \qty{1.95}{cm}, so $\theta_1 = \qty{0.0195}{m}/\qty{2.5}{m} = \qty{7.8e-3}{rad}$. Then $D = 1.22\lambda/\theta_1 = 1.22\times\qty{650e-9}{m}/(7.8\times 10^{-3})$, which is \qty{1.02e-4}{m}. (b) The bright ring is at $v = 5.1356$, the dark ring at $v = 3.8317$. The angles stand in the same ratio, $1.340$, so the radius is $1.340\times\qty{1.95}{cm} = \qty{2.6}{cm}$. (c) $D^2/\lambda = (\qty{1.02e-4}{m})^2/\qty{650e-9}{m} = \qty{0.016}{m}$, far less than \qty{2.5}{m}.
:::

::: answer exr:bsl-headlights
(a) About \qty{15}{km}. (b) The lens of the eye blurs at a wide pupil, and the cones of the retina are too far apart. (c) About \qty{6}{km}.
:::

::: solution exr:bsl-headlights
(a) $\theta_1 = 1.22\times\qty{550e-9}{m}/\qty{7e-3}{m} = \qty{9.6e-5}{rad}$, and $\qty{1.4}{m}/\theta_1 = \qty{14.6}{km}$. (b) At a wide pupil the light also passes the edge of the lens, which does not bring it to the same point as the middle. The cones in the middle of the retina are about half a minute of arc apart, so the eye cannot sample an angle much smaller than \qty{1}{′}. Bright lamps also scatter light inside the eye. (c) $\theta_1 = \qty{2.24e-4}{rad}$ gives \qty{6.3}{km}. The limit of \qty{1}{′} gives about \qty{4.8}{km}.
:::

::: hint exr:bsl-encircled
From $(xJ_1)' = xJ_0$ you get $J_1' = J_0 - J_1/x$.
:::

::: answer exr:bsl-encircled
(a) The terms in $J_0J_1$ cancel. (b) The share is $1 - J_0(v_0)^2 - J_1(v_0)^2$. (c) $0.838$ inside the first dark ring and $0.910$ inside the second.
:::

::: solution exr:bsl-encircled
(a) $\bigl(J_0^2 + J_1^2\bigr)' = 2J_0J_0' + 2J_1J_1' = -2J_0J_1 + 2J_1\bigl(J_0 - J_1/x\bigr) = -2J_1^2/x$. (b) The integral is $4\int_0^{v_0}J_1^2/v\,\mathrm{d}v$. By (a) it is $-2\bigl[J_0^2 + J_1^2\bigr]_0^{v_0} = 2\bigl(1 - J_0(v_0)^2 - J_1(v_0)^2\bigr)$, since $J_0(0) = 1$ and $J_1(0) = 0$. For a large $v_0$ both functions fade, and the whole is $2$. (c) At a dark ring $J_1 = 0$. So the shares are $1 - 0.4028^2 = 0.838$ and $1 - 0.3001^2 = 0.910$.
:::

::: answer exr:bsl-magnification
(a) \qty{1.38}{″}. (b) About $43$. (c) \qty{13.8}{′}, a soft round blob with no more detail.
:::

::: solution exr:bsl-magnification
(a) $\theta_1 = 1.22\times\qty{550e-9}{m}/\qty{0.10}{m} = \qty{6.7e-6}{rad}$, which is \qty{1.38}{″}. (b) $\qty{60}{″}/\qty{1.38}{″} = 43$. (c) $600\times\qty{1.38}{″} = \qty{830}{″}$, or \qty{13.8}{′}. The disc then looks a little under half as wide as the full Moon, which is about \qty{31}{′} across. The extra magnification only spreads the same blur over more of the eye. The seeing of about \qty{1}{″} blurs the image as much as the lens does.
:::

## Lab: the overtones of a real drum

::: answer exr:bsl-lab-peaks
(a) $n = 0$: $112$ and $281$. $n \ge 1$: $189$, $260$, $328$ and $363$. (b) $1.376$, $1.735$ and $1.921$, the modes $(2, 1)$, $(3, 1)$ and $(1, 2)$, with $189$ as $(1, 1)$. (c) $1.69$ and $2.51$, against $1.593$ and $2.295$. All the ratios are too high, because the air lowers the lower mode of each pair the most.
:::

::: solution exr:bsl-lab-peaks
(a) A strike at C feeds only the modes with $n = 0$. The fingertip at C damps them and leaves the others. (b) The ideal ratios to $(1, 1)$ are $5.1356/3.8317 = 1.340$, $6.3802/3.8317 = 1.665$ and $7.0156/3.8317 = 1.831$. The measured ratios are nearest to these, so the peaks are $(2, 1)$, $(3, 1)$ and $(1, 2)$. Mode $(4, 1)$ would come near $2.09$, at about \qty{394}{Hz}, above the last peak. All three ratios are \qty{3}{\%} to \qty{5}{\%} high. (c) $189/112 = 1.69$ is \qty{6}{\%} above $1.593$, and $281/112 = 2.51$ is \qty{9}{\%} above $2.295$. Every ratio is too high. The air adds $2\rho_\mathrm{air}a/j_{n,k}$ to the mass of the head by @eq:bsl-air-load, which is most for the mode with the smallest zero. In each pair the lower mode has the smaller zero, so the air lowers it more than the upper one, and the ratio grows.
:::

::: hint exr:bsl-lab-speed
In (c) the frequency still fixes the speed $c$ of waves on the head, but now $c^2 = S/(\sigma + \sigma_\mathrm{air})$.
:::

::: answer exr:bsl-lab-speed
(a) \qty{62}{m/s}. (b) About \qty{1.9e3}{N/m}. (c) \qty{0.125}{kg/m^2}, and $S \approx \qty{2.4e3}{N/m}$, a quarter more. Then $(2, 1)$ comes at \qty{260}{Hz}, the peak of @exr:bsl-lab-peaks.
:::

::: solution exr:bsl-lab-speed
(a) $f = j_{1,1}c/(2\pi a)$ gives $c = 2\pi\times\qty{0.20}{m}\times\qty{189}{Hz}/3.8317 = \qty{62.0}{m/s}$. (b) $S = \sigma c^2 = \qty{0.50}{kg/m^2}\times(\qty{62.0}{m/s})^2 = \qty{1.9e3}{N/m}$. (c) For $(1, 1)$ the wavenumber is $q = 3.8317/\qty{0.20}{m} = \qty{19.2}{m^{-1}}$, so the air adds $2\rho_\mathrm{air}/q = 2\times\qty{1.2}{kg/m^3}/\qty{19.2}{m^{-1}} = \qty{0.125}{kg/m^2}$. The frequency fixes the speed $c = \sqrt{S/(\sigma + \sigma_\mathrm{air})}$, which is still the \qty{62.0}{m/s} of (a). So $S = \qty{0.625}{kg/m^2}\times(\qty{62.0}{m/s})^2 = \qty{2.4e3}{N/m}$, a quarter more than in (b). For $(2, 1)$, $q = 5.1356/\qty{0.20}{m} = \qty{25.7}{m^{-1}}$ and the air adds only \qty{0.093}{kg/m^2}. Then $c = \sqrt{\qty{2.4e3}{N/m}/\qty{0.593}{kg/m^2}} = \qty{63.6}{m/s}$ and $f = 5.1356\times\qty{63.6}{m/s}/(2\pi\times\qty{0.20}{m}) = \qty{260}{Hz}$, the peak that @exr:bsl-lab-peaks names $(2, 1)$. The tension of (b) would put it at $189\times 1.340 = \qty{253}{Hz}$ instead.
:::
