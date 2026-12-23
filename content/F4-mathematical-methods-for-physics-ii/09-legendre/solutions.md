---
title: Solutions
---

## Check yourself

::: answer chk:lgd-ready
1. For $r\cos\theta$ the radial part is $(1/r^2)(r^2\cos\theta)' = 2\cos\theta/r$, and the angle part is $(1/(r^2\sin\theta))(-r\sin^2\theta)' = -2\cos\theta/r$. For $\cos\theta/r^2$ the parts are $2\cos\theta/r^4$ and $-2\cos\theta/r^4$. Both sums are zero.
2. $(1 - x^2)X' = \tfrac{1}{2}(-15x^4 + 18x^2 - 3)$, whose derivative is $-30x^3 + 18x$. Adding $12P_3 = 30x^3 - 18x$ gives zero.
3. $1 - \tfrac{1}{2}u + \tfrac{3}{8}u^2$.
4. Exactly, $\qty{8.9876e9}{N.m^2/C^2}\times\qty{1.0e-9}{C}\times(1/\qty{0.195}{m} - 1/\qty{0.205}{m}) = \qty{2.2483}{V}$. The dipole formula gives $kp/r^2 = \qty{2.2469}{V}$, \qty{0.06}{\%} low.
5. $c_n = \int_{-1}^{1} f X_n\,\mathrm{d}x \big/ \int_{-1}^{1} X_n^2\,\mathrm{d}x$.
:::

::: answer chk:lgd-spherical
1. $r^3$ and $r^{-4}$. Only $r^3$ is finite at the centre.
2. Yes, everywhere except the centre. $r^2P_2$ is a solution everywhere, and $1/r$ for $r > 0$.
3. $\nu(\nu + 1) = 3$ gives $\nu = 1.303$, not a whole number. The solution that is finite at one pole is infinite at the other.
:::

::: answer chk:lgd-polynomials
1. $4P_4 = 7xP_3 - 3P_2 = \tfrac{1}{2}(35x^4 - 30x^2 + 3)$, so $P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3)$.
2. It is $1$. At $x = 1$ the left side is $1/(1 - t) = 1 + t + t^2 + t^3 + \dots$, and $P_3(1) = 1$.
3. $c_0 = \tfrac{1}{3}$ and $c_2 = \tfrac{2}{3}$, since $x^2 = \tfrac{1}{3} + \tfrac{2}{3}P_2$.
:::

::: answer chk:lgd-multipoles
1. $Q_0 = 0$ and $Q_1 = 0$, but $Q_2 = -2qd^2$. The quadrupole wins, and the potential falls as $1/r^3$.
2. The dipole. A metre is far compared with the size of the magnet, and each higher term carries one more factor of size over distance.
3. The point is inside the sphere $r = d$ through the outer charges. There $d^2/r^2 = 4$, and the geometric series diverges.
:::

::: answer chk:lgd-spheres
1. $\ell = 0$ and $\ell = 2$, since $\cos^2\theta = \tfrac{1}{3} + \tfrac{2}{3}P_2$.
2. \qty{600}{V/m} at P and $0$ at Q.
3. $-qa/d = \qty{-0.05}{nC}$, or \qty{-50}{pC}.
:::

## The opening

::: answer exr:lgd-predict-check
(a) $3E_0$ at P and $0$ at Q. (b) Both terms are solutions of the form $rP_1$ and $P_1/r^2$; $\partial\phi/\partial r = U(1 - a^3/r^3)\cos\theta$ vanishes at $r = a$. (c) $0$ at P and $1.5U$ at Q. (d) The metal fixes the potential on the surface; the ball stops the flow through it.
:::

::: solution exr:lgd-predict-check
(a) By @eq:lgd-ball-sigma the field right outside is $3E_0\cos\theta$. At P, $\theta = 0$, and the field is $3E_0$. At Q, $\theta = \qty{90}{°}$, and it is zero.

(b) $\phi$ is $U\,rP_1 + \tfrac{1}{2}Ua^3P_1/r^2$, a sum of two terms of @eq:lgd-axial, so $\nabla^2\phi = 0$. The radial velocity is $\partial\phi/\partial r = U(1 - a^3/r^3)\cos\theta$, which is zero on $r = a$ for every $\theta$. No water goes through the ball.

(c) The velocity on the surface is all along it: $(1/r)\,\partial\phi/\partial\theta = -U(1 + a^3/(2r^3))\sin\theta$, which is $-1.5U\sin\theta$ at $r = a$. At P the speed is $0$; at Q it is $1.5U$.

(d) Both obey the Laplace equation with a $P_1$ far away, but their conditions on the ball differ. On the metal the potential is fixed, so the field has no part along the surface and meets it at right angles. For the water the velocity has no part across the surface, so it runs along it. The dipole term changes sign and size, $-a^3$ against $+a^3/2$, and the factor $3$ at P becomes $1.5$ at Q.
:::

::: answer exr:lgd-earth-ratio
(a) $2B_0$ against $B_0$. (b) \qty{29.733}{\mu T} on its equator and \qty{59.466}{\mu T} at its poles. (c) $3.02$; the weakest field is \qty{25.7}{\%} below the dipole's, the strongest \qty{12.1}{\%} above. (d) The weak end.
:::

::: solution exr:lgd-earth-ratio
(a) At a pole $\cos^2\theta = 1$ and $B = B_0\sqrt{4} = 2B_0$. On the equator $\cos\theta = 0$ and $B = B_0$.

(b) The weakest field is $B_0 = \qty{29.733}{\mu T}$, all along the dipole's equator, and the strongest is $2B_0 = \qty{59.466}{\mu T}$ at its poles.

(c) The ratio is $66.644/22.094 = 3.02$. The weakest field is $22.094/29.733 = 0.743$ of the dipole's, \qty{25.7}{\%} lower. The strongest is $66.644/59.466 = 1.121$ times the dipole's, \qty{12.1}{\%} higher.

(d) The weak end, by \qty{25.7}{\%} against \qty{12.1}{\%}. In microtesla the two misses are close, \qty{7.6}{\mu T} and \qty{7.2}{\mu T}. The percentage is larger at the weak end because the dipole field there is half as strong.
:::

## Laplace in spherical coordinates

::: answer exr:lgd-cartesian
(a) $z^3 - \tfrac{3}{2}z(x^2 + y^2)$. (b) $6z - 3z - 3z = 0$. (c) $\partial(1/r)/\partial z = -z/r^3$.
:::

::: solution exr:lgd-cartesian
(a) $r^3P_3 = \tfrac{1}{2}(5z^3 - 3zr^2) = \tfrac{1}{2}\bigl(5z^3 - 3z(x^2 + y^2 + z^2)\bigr) = z^3 - \tfrac{3}{2}z(x^2 + y^2)$.

(b) The second derivative in $z$ is $6z$. The second derivatives of $-\tfrac{3}{2}zx^2$ in $x$ and of $-\tfrac{3}{2}zy^2$ in $y$ are $-3z$ each. The sum is zero.

(c) $\partial(1/r)/\partial z = -z/r^3 = -\cos\theta/r^2$. The function $1/r$ solves the Laplace equation for $r > 0$, and $\nabla^2$ does not care whether we take $\partial/\partial z$ first. So $\partial(1/r)/\partial z$ is a solution too. A dipole is two opposite charges close together along $z$, and the difference of their two $1/r$ is this derivative times the spacing.
:::

::: answer exr:lgd-shell
(a) $\cos^2\theta = \tfrac{1}{3} + \tfrac{2}{3}P_2$. (b) $V = \tfrac{1}{3}V_0\bigl(1 + 2(r/a)^2P_2\bigr)$ inside and $\tfrac{1}{3}V_0\bigl(a/r + 2(a/r)^3P_2\bigr)$ outside. (c) $\sigma = \bigl(\varepsilon_0V_0/(3a)\bigr)(1 + 10P_2)$: \qty{3.25e-9}{C/m^2} at a pole, \qty{-1.18e-9}{C/m^2} on the equator. (d) \qty{37.1}{pC}.
:::

::: solution exr:lgd-shell
(a) $P_2 = \tfrac{1}{2}(3x^2 - 1)$, so $x^2 = \tfrac{1}{3}(1 + 2P_2)$.

(b) By @eq:lgd-sphere with $c_0 = V_0/3$ and $c_2 = 2V_0/3$, $V = \tfrac{1}{3}V_0\bigl(1 + 2(r/a)^2P_2\bigr)$ inside and $V = \tfrac{1}{3}V_0\bigl(a/r + 2(a/r)^3P_2\bigr)$ outside.

(c) For the term $\ell$, $E_r$ is $(\ell + 1)c_\ell P_\ell/a$ right outside and $-\ell c_\ell P_\ell/a$ right inside. The jump is $(2\ell + 1)c_\ell P_\ell/a$. So
$$ \sigma = \frac{\varepsilon_0}{a}\left(\frac{V_0}{3} + 5\cdot\frac{2V_0}{3}P_2\right) = \frac{\varepsilon_0V_0}{3a}\bigl(1 + 10P_2\bigr) . $$
At a pole $P_2 = 1$, and $\sigma = 11\varepsilon_0V_0/(3a) = \qty{3.25e-9}{C/m^2}$. On the equator $P_2 = -\tfrac{1}{2}$, and $\sigma = -4\varepsilon_0V_0/(3a) = \qty{-1.18e-9}{C/m^2}$.

(d) The term $P_2$ integrates to zero over the sphere, so $Q = 4\pi a^2\,\varepsilon_0V_0/(3a) = 4\pi\varepsilon_0aV_0/3 = \qty{37.1}{pC}$. Far away the potential is $V_0a/(3r)$, which is $Q/(4\pi\varepsilon_0 r)$ with the same $Q$.
:::

::: hint exr:lgd-non-integer
For (a), $\mathrm{d}/\mathrm{d}x = -\tfrac{1}{2}\,\mathrm{d}/\mathrm{d}u$ and $1 - x^2 = 4u(1 - u)$. For (d), compare with $-\ln(1 - u) = u + u^2/2 + u^3/3 + \dots$.
:::

::: answer exr:lgd-non-integer
(b) $a_{k+1}(k + 1)^2 = a_k\bigl(k(k + 1) - \nu(\nu + 1)\bigr)$. (c) The series stops when $k = \nu$; for $\nu = 2$ it is $1 - 6u + 6u^2 = P_2$. (d) $a_1 = -7.04$, $a_2 = 8.8704$, $a_3 = -1.0250$, $a_4 = -0.31776$. $k\,a_k$ tends to $-0.187$, and the series runs to $-\infty$ at $u = 1$ as $0.187\ln(1 - u)$.
:::

::: solution exr:lgd-non-integer
(a) With $x = 1 - 2u$, $\mathrm{d}/\mathrm{d}x = -\tfrac{1}{2}\,\mathrm{d}/\mathrm{d}u$ and $1 - x^2 = (1 - x)(1 + x) = 4u(1 - u)$. So
$$ \frac{\mathrm{d}}{\mathrm{d}x}\left((1 - x^2)\frac{\mathrm{d}\Theta}{\mathrm{d}x}\right) = \frac{\mathrm{d}}{\mathrm{d}u}\bigl(u(1 - u)\Theta'\bigr) = u(1 - u)\Theta'' + (1 - 2u)\Theta' , $$
and adding $\nu(\nu + 1)\Theta$ gives the equation.

(b) Put in the series and collect the power $u^k$. The terms $u\Theta''$ and $\Theta'$ give $a_{k+1}\bigl((k + 1)k + (k + 1)\bigr) = a_{k+1}(k + 1)^2$. The terms $-u^2\Theta''$, $-2u\Theta'$ and $\nu(\nu + 1)\Theta$ give $a_k\bigl(-k(k - 1) - 2k + \nu(\nu + 1)\bigr)$. The sum must vanish, so
$$ \frac{a_{k+1}}{a_k} = \frac{k(k + 1) - \nu(\nu + 1)}{(k + 1)^2} = \frac{(k - \nu)(k + \nu + 1)}{(k + 1)^2} . $$

(c) The series stops only if a factor $k - \nu$ is zero for some $k = 0, 1, 2, \dots$, which needs a whole number $\nu$. For $\nu = 2$: $a_1 = -6$, $a_2 = -6\times(2 - 6)/4 = 6$ and $a_3 = 0$. With $u = (1 - x)/2$, $1 - 6u + 6u^2 = 1 - 3(1 - x) + \tfrac{3}{2}(1 - x)^2 = \tfrac{3}{2}x^2 - \tfrac{1}{2} = P_2$.

(d) With $\nu(\nu + 1) = 7.04$: $a_1 = -7.04$, $a_2 = -7.04\times(-5.04)/4 = 8.8704$, $a_3 = 8.8704\times(-1.04)/9 = -1.02502$ and $a_4 = -1.02502\times4.96/16 = -0.31776$. From then on the signs stay the same. For large $k$ the ratio is $1 - (k + 1 + 7.04)/(k + 1)^2 \approx 1 - 1/k \approx k/(k + 1)$, so $k\,a_k$ tends to a constant. Its products are $10\,a_{10} = -0.38$, $100\,a_{100} = -0.201$ and $1000\,a_{1000} = -0.188$, on the way to $-\sin(\nu\pi)/\pi = -0.187$. The tail is then $-0.187\sum u^k/k = 0.187\ln(1 - u)$, which runs to $-\infty$ at the south pole, as the dashed curve for $\nu = 2.2$ in @fig:lgd-ends does. Only a series that stops avoids it.
:::

## The Legendre polynomials

::: answer exr:lgd-rodrigues
(a) $P_3 = \tfrac{1}{2}(5x^3 - 3x)$. (b) $P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3)$, and $P_4(1) = 8/8 = 1$. (c) $\tfrac{1}{4}(18/5 - 4 + 2) = 2/5$.
:::

::: solution exr:lgd-rodrigues
(a) $(x^2 - 1)^3 = x^6 - 3x^4 + 3x^2 - 1$. Its third derivative is $120x^3 - 72x$. Dividing by $2^3\cdot3! = 48$ gives $\tfrac{5}{2}x^3 - \tfrac{3}{2}x$.

(b) $4P_4 = 7xP_3 - 3P_2 = \tfrac{1}{2}(35x^4 - 21x^2) - \tfrac{1}{2}(9x^2 - 3)$, so $P_4 = \tfrac{1}{8}(35x^4 - 30x^2 + 3)$. At $x = 1$ this is $(35 - 30 + 3)/8 = 1$.

(c) $P_2^2 = \tfrac{1}{4}(9x^4 - 6x^2 + 1)$. Over $-1 < x < 1$ the three powers give $2/5$, $2/3$ and $2$, so the integral is $\tfrac{1}{4}(18/5 - 4 + 2) = 2/5$, as @eq:lgd-norm says.
:::

::: answer exr:lgd-generating-check
(a) $1/(1 + t) = \sum(-t)^\ell$. (b) $P_2(0) = -\tfrac{1}{2}$, $P_4(0) = \tfrac{3}{8}$, $P_6(0) = -\tfrac{5}{16}$; the odd ones vanish because the left side is even in $t$. (c) $t(1 - t)^{-3} = \sum \tfrac{1}{2}\ell(\ell + 1)\,t^\ell$.
:::

::: solution exr:lgd-generating-check
(a) At $x = -1$, $1 - 2xt + t^2 = (1 + t)^2$, so the left side is $1/(1 + t) = 1 - t + t^2 - \dots$. The coefficient of $t^\ell$ is $(-1)^\ell$.

(b) At $x = 0$ the left side is $(1 + t^2)^{-1/2} = 1 - \tfrac{1}{2}t^2 + \tfrac{3}{8}t^4 - \tfrac{5}{16}t^6 + \dots$. So $P_2(0) = -\tfrac{1}{2}$, $P_4(0) = \tfrac{3}{8}$ and $P_6(0) = -\tfrac{5}{16}$. The expansion has only even powers of $t$, so every odd $P_\ell(0)$ is zero. This is $P_\ell(-x) = (-1)^\ell P_\ell(x)$ at $x = 0$.

(c) $\partial g/\partial x = t\,(1 - 2xt + t^2)^{-3/2}$, which at $x = 1$ is $t\,(1 - t)^{-3}$. Since $(1 - t)^{-3} = \sum \tfrac{1}{2}(k + 1)(k + 2)\,t^k$, the coefficient of $t^\ell$ in $t\,(1 - t)^{-3}$ is $\tfrac{1}{2}\ell(\ell + 1)$. For $\ell = 2$ this is $3$, and indeed $P_2' = 3x$ is $3$ at $x = 1$.
:::

::: answer exr:lgd-abs
(a) $|x|$ is even and the odd $P_\ell$ are odd. (b) $c_0 = \tfrac{1}{2}$, $c_2 = \tfrac{5}{8}$, $c_4 = -\tfrac{3}{16}$. (c) $0.25$, $0.0156$ and $0.0039$. (d) The step misses $0.25$, $0.141$ and $0.098$ after $\ell = 1$, $3$ and $5$. A kink is gentler than a jump.
:::

::: solution exr:lgd-abs
(a) The overlap of an even function with an odd one over $-1 < x < 1$ is zero.

(b) For even $\ell$, $c_\ell = (2\ell + 1)\int_0^1 x\,P_\ell\,\mathrm{d}x$. So $c_0 = \tfrac{1}{2}$, $c_2 = 5\int_0^1 \tfrac{1}{2}(3x^3 - x)\,\mathrm{d}x = 5\cdot\tfrac{1}{8} = \tfrac{5}{8}$, and $c_4 = 9\int_0^1 \tfrac{1}{8}(35x^5 - 30x^3 + 3x)\,\mathrm{d}x = 9\cdot\bigl(-\tfrac{1}{48}\bigr) = -\tfrac{3}{16}$.

(c) The mean square is $\tfrac{1}{2}\int_{-1}^{1}x^2\,\mathrm{d}x = \tfrac{1}{3}$. The terms of @eq:lgd-parseval are $\tfrac{1}{4}$, $(5/8)^2/5 = 0.078125$ and $(3/16)^2/9 = 0.0039063$. What is left is $0.083333$, $0.0052083$ and $0.0013021$, or the fractions $0.25$, $0.0156$ and $0.0039$ of the mean square.

(d) The step misses $0.25$, $0.141$ and $0.098$ after its first three terms; $|x|$ misses $0.25$, $0.0156$ and $0.0039$. The step jumps, and its weights fall about as $\ell^{-1/2}$. The pattern $|x|$ only has a kink, and its weights fall about as $\ell^{-3/2}$, one power faster. With $c_6 = \tfrac{13}{128}$, the ratio $c_6/c_4 = 0.54$ is close to $(4/6)^{3/2} = 0.54$. A sine series behaves in the same way, with $1/n$ for a jump and $1/n^2$ for a kink.
:::

## Multipoles

::: answer exr:lgd-axis-charges
(a) $Q_0 = 0$, $Q_1 = 2qd$, $Q_2 = 0$, $Q_3 = 2qd^3$; the even moments vanish because the charges change sign under $z \to -z$. (b) $0.25$, $0.2222$ and $0.2469$. (c) Zero.
:::

::: solution exr:lgd-axis-charges
(a) $Q_\ell = q\,d^\ell - q\,(-d)^\ell$, which is $2q\,d^\ell$ for odd $\ell$ and $0$ for even $\ell$. Turning the picture upside down swaps the two charges, which changes the sign of the potential. Only the odd $P_\ell$ change sign that way.

(b) Exactly, $kq\bigl(1/(2d) - 1/(4d)\bigr) = 0.25\,kq/d$. The dipole gives $kQ_1/r^2 = 2kqd/(9d^2) = 0.2222\,kq/d$, \qty{11}{\%} low. The octupole adds $kQ_3/r^4 = 2kq/(81d) = 0.0247\,kq/d$, and the sum $0.2469\,kq/d$ is \qty{1.2}{\%} low.

(c) Every point of the equator is equally far from the two charges, so the exact potential is zero. Each term has an odd $P_\ell(0)$, which is zero too.
:::

::: answer exr:lgd-magnet-phone
(a) \qty{20}{\mu T}, \qty{5.93}{\mu T}, \qty{2.50}{\mu T} and \qty{0.741}{\mu T}. (b) Read the chip with the magnet far away, and subtract that reading. (c) The slope is $-3$; $m = 2\pi r^3B/\mu_0$ from the line. (d) Inside \qty{6.44}{cm}.
:::

::: solution exr:lgd-magnet-phone
(a) $\mu_0 m/(2\pi) = \qty{2e-8}{T.m^3}$. Dividing by $r^3$ gives \qty{20}{\mu T} at \qty{10}{cm}, \qty{5.93}{\mu T} at \qty{15}{cm}, \qty{2.50}{\mu T} at \qty{20}{cm} and \qty{0.741}{\mu T} at \qty{30}{cm}.

(b) The field of the Earth and the offset of the phone stay the same as long as the phone does not move or turn. Take a reading with the magnet far away, and subtract it from each reading with the magnet. Beyond about \qty{7.6}{cm} the magnet's field is smaller than the Earth's, so the phone must lie still on the table.

(c) $\log B = \log\bigl(\mu_0m/(2\pi)\bigr) - 3\log r$, a line of slope $-3$. Its value at $r = \qty{1}{m}$ is $\mu_0m/(2\pi)$, which gives $m$. A slope near $-3$ shows that the dipole term wins at these distances.

(d) The factor $(1 - \ell_\mathrm{m}^2/(4r^2))^{-2}$ exceeds $1.05$ when $\ell_\mathrm{m}^2/(4r^2) > 1 - 1.05^{-1/2} = 0.0241$, that is for $r < \qty{6.44}{cm}$. At \qty{10}{cm} the factor is $1.020$, and at \qty{30}{cm} it is $1.002$. The first correction is the octupole, of relative size $\ell_\mathrm{m}^2/(2r^2)$.
:::

## Spheres in fields

::: answer exr:lgd-sphere-charge
(a) $\sigma = Q/(4\pi a^2) + 3\varepsilon_0E_0\cos\theta$. (b) $Q = 12\pi\varepsilon_0a^2E_0 = \qty{83.4}{pC}$. (c) About \qty{1}{MV/m}; the field at P is three times the outer field.
:::

::: solution exr:lgd-sphere-charge
(a) The charge adds $Q/(4\pi\varepsilon_0 r)$, the term $\ell = 0$, which is constant on the ball. So the ball is still an equipotential, now at $Q/(4\pi\varepsilon_0 a)$. Its field at $r = a$ adds $Q/(4\pi\varepsilon_0a^2)$ to $E_r$, and $\sigma = Q/(4\pi a^2) + 3\varepsilon_0E_0\cos\theta$.

(b) The density is smallest where $\cos\theta = -1$. It is nowhere negative if $Q/(4\pi a^2) \ge 3\varepsilon_0E_0$, or $Q \ge 12\pi\varepsilon_0a^2E_0 = \qty{83.4}{pC}$. That is four times the charge of \qty{20.9}{pC} on one half of the uncharged ball, since the charge $Q$ spreads over the whole surface.

(c) The largest field on the uncharged ball is $3E_0$, at P and at the point opposite. It reaches \qty{3}{MV/m} when $E_0$ is about \qty{1}{MV/m}. A ball concentrates the field by a factor $3$, and a thin rod with a round tip concentrates it much more, which is why sparks start at points.
:::

::: hint exr:lgd-image-force
Outside the ball the field is that of $q$ and its image, so the force on $q$ is the pull of the image and nothing else. For (c), a charge $+qa/d$ at the centre keeps the surface an equipotential and makes the total charge zero.
:::

::: answer exr:lgd-image-force
(a) $kq^2ad/(d^2 - a^2)^2 = \qty{7.99e-7}{N}$, toward the ball; the image at the centre gives \qty{4.49e-7}{N}. (b) $(d^2 - a^2)^2 \to d^4$. (c) \qty{3.50e-7}{N}, falling as $2kq^2a^3/d^5$.
:::

::: solution exr:lgd-image-force
(a) The image $-qa/d$ sits at $a^2/d$, at the distance $d - a^2/d = (d^2 - a^2)/d$ from $q$. The pull is
$$ F = \frac{k\,q\,(qa/d)}{\bigl((d^2 - a^2)/d\bigr)^2} = \frac{k\,q^2\,a\,d}{(d^2 - a^2)^2} = \qty{7.99e-7}{N} . $$
With the image at the centre, $F = kq^2a/d^3 = \qty{4.49e-7}{N}$, \qty{44}{\%} low. The true image is closer to $q$, by a quarter of $d$ here.

(b) For $d \gg a$, $(d^2 - a^2)^2 \approx d^4$, and both give $kq^2a/d^3$.

(c) Add $+qa/d$ at the centre. It pushes on $q$ with $kq^2a/d^3$, so
$$ F = k\,q^2\,a\left(\frac{d}{(d^2 - a^2)^2} - \frac{1}{d^3}\right) = \qty{3.50e-7}{N} . $$
Far away, $d/(d^2 - a^2)^2 \approx (1 + 2a^2/d^2)/d^3$, and $F \approx 2kq^2a^3/d^5$. The field of $q$ at the ball falls as $1/d^2$ and makes a dipole in proportion to it. The pull of a dipole on a charge falls as $1/d^3$ more, so the force falls as $1/d^5$.
:::
