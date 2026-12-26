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
