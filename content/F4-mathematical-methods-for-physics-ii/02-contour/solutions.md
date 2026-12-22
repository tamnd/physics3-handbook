---
title: Solutions
---

## Check yourself

::: answer chk:ctr-ready
1. $z(t) = 1 + i + 2e^{it}$, and $\mathrm{d}z/\mathrm{d}t = 2ie^{it}$.
2. $1/(1 - w)$. With $w = z/2$, $1/(1 - z/2) = 1 + z/2 + z^2/4 + \cdots$, which converges for $|z| < 2$.
3. With $x = \cos t$ and $y = \sin t$, $-y\,\mathrm{d}x + x\,\mathrm{d}y = (\sin^2 t + \cos^2 t)\,\mathrm{d}t$, and the integral is $2\pi$.
4. $\partial F_y/\partial x - \partial F_x/\partial y = 1 + 1 = 2$, times the area $\pi$ of the disc: $2\pi$.
5. $-1/(z - 2)^2$. The function is analytic at every $z \ne 2$.
:::

::: answer chk:ctr-paths
1. $(1 + i)^3/3 = (-2 + 2i)/3$. It does not depend on the path, because $z^3/3$ is an antiderivative in the whole plane.
2. Round $|z| = 1$ the point $2$ is outside and the integral is $0$. Round $|z| = 3$ it is inside, and the integral is $2\pi i$, as round a circle about $2$.
3. $0$: $z^{-2}$ has the antiderivative $-1/z$, which has one value on the circle.
4. $\Phi' = U + (m/2\pi)/z$, and $\oint\Phi'\,\mathrm{d}z = 0 + (m/2\pi)\,2\pi i = im$. The real part, the circulation, is zero; the imaginary part is the flux $m$ out of the circle, the output of the source.
:::

::: answer chk:ctr-cauchy-formula
1. With $f = \cos z$ and $n = 2$, the integral is $2\pi i f''(0)/2! = 2\pi i \times (-1)/2 = -\pi i$.
2. The mean on the circle, \qty{3.0}{V}: the term in $\cos\theta$ has the mean zero.
3. The function $x^2 - y^2$ is harmonic and has these edge values, so it is the function. At the centre it is $0$, the mean of $\cos 2\theta$ on the edge. Its maximum, $1$, is on the edge at $(\pm 1, 0)$.
4. $|e^z| = e^x$, which grows without bound as $x$ grows. On the line $x = 2$, $|e^z| = e^2 = 7.389056$ at every point.
:::

::: answer chk:ctr-laurent
1. $e^z/z^2 = 1/z^2 + 1/z + \tfrac{1}{2} + \cdots$, with the residue $1$.
2. $g/h' = 2/(2 \times 2) = \tfrac{1}{2}$.
3. $0$: the series is the single term $(z - 1)^{-2}$, with no $(z - 1)^{-1}$.
4. $0$. By @eq:ctr-residue-order with $p = 2$, the residue is the derivative at $0$ of $z^2/(z\sin z) = z/\sin z = 1 + z^2/6 + \cdots$, an even function, whose derivative at $0$ is zero.
:::

::: answer chk:ctr-residues
1. The pole $2i$ has the residue $1/(4i)$, so the integral is $2\pi i/(4i) = \pi/2$.
2. $x^2 + 2x + 2 = (x + 1)^2 + 1$ has the poles $-1 \pm i$. At $-1 + i$ the residue is $1/(2i)$, and the integral is $\pi$.
3. For $1/(1 + x^2)$ and $x^2/(1 + x^4)$, where $|zf| \approx 1/R$. For $x/(1 + x^2)$, $|zf| \to 1$, and the simple bound does not shrink.
4. By @eq:ctr-cos-integral with $a = 1$ and $k = 1$: $\pi/e = 1.155727$.
:::

::: answer chk:ctr-response
1. For $\gamma = \qty{3}{s^{-1}}$, $\omega_\mathrm{d} = \sqrt{25 - 9} = 4$, and the poles are $\pm 4 + 3i$ in $\unit{s^{-1}}$. For $\gamma = \qty{13}{s^{-1}}$ they are $i(13 \pm \sqrt{169 - 25}) = i(13 \pm 12)$, so $i$ and $25i$ in $\unit{s^{-1}}$. All four are in the upper half plane.
2. No. A causal response is analytic in the lower half plane, and $2 - 0.1i$ lies there. In the convention $e^{-i\omega t}$ it could be.
3. For $t < 0$, at $\omega = u - iv$ with $v > 0$, $|e^{i\omega t}| = e^{vt} \le 1$, and $|\chi|$ falls as $1/R^2$ on the half circle of radius $R$, so its part is at most $\pi R$ times a quantity of the order of $1/R^2$, which goes to zero. For $t > 0$, $|e^{i\omega t}| = e^{vt}$ grows without bound in the lower half plane, and the part of the half circle does not go to zero.
4. The one with the poles farther out has twice the damping rate, so its swing dies twice as fast. Its poles are also closer to the imaginary axis, since $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, so it swings a little more slowly.
:::

::: answer chk:ctr-kramers-kronig
1. $[\ln|x - 1|]_0^3 = \ln 2 - \ln 1 = \ln 2 = 0.693147$: the parts from $0$ to $1 - \varepsilon$ and from $1 + \varepsilon$ to $2$ cancel, and $\int_2^3$ is left.
2. Above 1, since the weight $1/(\omega_1^2 - \omega^2)$ of a line at $\omega_1$ above $\omega$ is positive. It grows toward the blue, since the weight grows as $\omega$ comes closer to $\omega_1$.
3. At $\omega = \omega_0$, $\chi' = 0$ and $\chi'' = 2\gamma\omega_0/(m \cdot 4\gamma^2\omega_0^2) = 1/(2m\gamma\omega_0) = \qty{0.5}{m/N}$. Then $\bar P = (\omega_0/2)\,\chi''|\tilde F|^2 = 2.5 \times 0.5 \times 0.01\ \unit{W} = \qty{0.0125}{W}$.
4. The peak value $1/(2m\gamma\omega_0)$ halves, and the line becomes twice as wide. Far from the line $\chi'$ does not change: by @eq:ctr-narrow-line it depends only on the strength $S$.
:::

## Exercises

::: answer exr:ctr-predict-check
(a) $0.489957$, $0.218669$, $-0.927295$ and $0.218669$, for the right, top, left and bottom sides. (b) $0$, $-0.611888$, $0$ and $0.611888$. (c) $0$.
:::

::: solution exr:ctr-predict-check
(a) Along each side, the imaginary part of $\int\mathrm{d}z/z$ is the change of the angle of $z$. The corners have the angles $\arg(4 - i) = -0.244979$, $\arg(4 + i) = 0.244979$, $\arg(2 + i) = 0.463648$ and $\arg(2 - i) = -0.463648$. The right side, from $4 - i$ to $4 + i$, turns through $0.489957$; the top, from $4 + i$ to $2 + i$, through $0.218669$; the left, from $2 + i$ to $2 - i$, through $-0.927295$; the bottom, from $2 - i$ to $4 - i$, through $0.218669$.

(b) The real part is the change of $\ln|z|$. The right and the left side join corners of the same size, so they give $0$. The top side goes from $|4 + i| = \sqrt{17}$ to $|2 + i| = \sqrt{5}$ and gives $\ln\sqrt{5/17} = -0.611888$; the bottom side gives $0.611888$.

(c) The four angles add to $0.489957 + 0.218669 - 0.927295 + 0.218669 = 0$, and the real parts to $0$. The integral is $0$: the path does not wind round $0$, and in the region it encloses $1/z$ is analytic, as Cauchy's theorem requires. The length of the path and its distance from $0$ play no part, only whether it encloses the point.
:::

::: answer exr:ctr-path-parabola
(a) $\int z^2\,\mathrm{d}z = (-2 + 2i)/3$ and $\int\bar{z}\,\mathrm{d}z = 1 + i/3$. (b) $z^2$ gives the same on every path; $\bar{z}$ gives $1$ on the straight path and $1 + i$ on the bent one. (c) $i/3 = 2i \times \tfrac{1}{6}$.
:::

::: solution exr:ctr-path-parabola
(a) With $z = t + it^2$, $z' = 1 + 2it$. The function $z^2$ has the antiderivative $z^3/3$, so the integral is $(1 + i)^3/3 = (-2 + 2i)/3$ on this path as on any other. For the conjugate, $\bar{z} = t - it^2$ and
$$ \bar{z}\,z' = (t - it^2)(1 + 2it) = t + 2t^3 + it^2 , $$
whose integral from $0$ to $1$ is $\tfrac{1}{2} + \tfrac{1}{2} + \tfrac{i}{3} = 1 + i/3$.

(b) For $z^2$ the straight and the bent path give $(-2 + 2i)/3$ too. For $\bar{z}$ the three paths give $1$, $1 + i/3$ and $1 + i$: the integral depends on the path.

(c) With $f = \bar{z}$, $u = x$ and $v = -y$, so @eq:ctr-two-line-integrals gives $\oint\bar{z}\,\mathrm{d}z = \oint(x\,\mathrm{d}x + y\,\mathrm{d}y) + i\oint(x\,\mathrm{d}y - y\,\mathrm{d}x)$. In the first, $P = x$ and $Q = y$, and Green's theorem gives $\iint(0 - 0)\,\mathrm{d}A = 0$. In the second, $P = -y$ and $Q = x$, and it gives $\iint 2\,\mathrm{d}A = 2A$. So $\oint\bar{z}\,\mathrm{d}z = 2iA$. The parabola $y = x^2$ lies below the line $y = x$ for $0 < x < 1$, so out along the parabola and back along the line is counterclockwise. The loop gives $(1 + i/3) - 1 = i/3$, and the area between the curves is $\int_0^1(x - x^2)\,\mathrm{d}x = \tfrac{1}{6}$, with $2i \times \tfrac{1}{6} = i/3$.
:::

::: answer exr:ctr-cauchy-integrals
(a) $-2\pi i$. (b) $2\pi i$. (c) $\pi i$. (d) $0$.
:::

::: solution exr:ctr-cauchy-integrals
(a) The point $i$ is inside $|z| = 2$, and $f = z^2$ is analytic, so @eq:ctr-cauchy-formula gives $2\pi i \times i^2 = -2\pi i = -6.283185i$.

(b) $\sin z/z^2$ is $f(z)/(z - 0)^2$ with $f = \sin z$, so @eq:ctr-derivatives with $n = 1$ gives $2\pi i f'(0) = 2\pi i\cos 0 = 2\pi i$.

(c) $1/(z^2 - 1) = \bigl(1/(z + 1)\bigr)/(z - 1)$. The circle $|z - 1| = 1$ encloses $1$ and leaves $-1$ outside, at the distance $2$ from its centre, so $f = 1/(z + 1)$ is analytic on and inside it, and the integral is $2\pi i f(1) = 2\pi i/2 = \pi i$.

(d) The circle $|z| = 3$ encloses both $1$ and $-1$. Split $1/(z^2 - 1) = \tfrac{1}{2}\bigl(1/(z - 1) - 1/(z + 1)\bigr)$; each term gives $2\pi i$ times its factor, so the integral is $\tfrac{1}{2}(2\pi i - 2\pi i) = 0$.
:::

::: answer exr:ctr-flow-loops
(a) Round $|z - 1| = \tfrac{1}{2}$: $im$, no circulation and the flux $m$. Round $|z + 1| = \tfrac{1}{2}$: $\Gamma$, the circulation $\Gamma$ and no flux. Round $|z| = 2$: $\Gamma + im$. (b) Cauchy's theorem.
:::

::: solution exr:ctr-flow-loops
(a) $\Phi' = U + (m/2\pi)/(z - 1) - (i\Gamma/2\pi)/(z + 1)$. The constant $U$ has the antiderivative $Uz$ and gives zero round every closed path. Round a circle about $1$ that leaves $-1$ outside, the second term gives $(m/2\pi)\,2\pi i = im$ by @eq:ctr-one-over-z, shifted to the centre $1$, and the third gives zero by Cauchy's theorem. So $\oint\Phi'\,\mathrm{d}z = im$: by $\oint\Phi'\,\mathrm{d}z = \Gamma + iQ$ the circulation is $0$ and the flux out of the circle is $m$, the output of the source. Round $|z + 1| = \tfrac{1}{2}$ only the third term counts: $-(i\Gamma/2\pi)\,2\pi i = \Gamma$, the circulation of the vortex, with no flux. The circle $|z| = 2$ encloses both points, and the integral is $\Gamma + im$.

(b) The circle $|z| = \tfrac{1}{2}$ stays at the distance $\tfrac{1}{2}$ from both $1$ and $-1$, so $\Phi'$ is analytic on and inside it, and Cauchy's theorem @eq:ctr-cauchy-theorem makes $\oint\Phi'\,\mathrm{d}z = 0$: no circulation and no flux.
:::

::: answer exr:ctr-mean-potential
(a) \qty{5.00}{V}. (b) $\partial\phi/\partial x = \qty{59.8753}{V/m}$ and $\partial\phi/\partial y = \qty{-39.9758}{V/m}$, so $\mathbf{E} = (-59.8753, 39.9758)\,\unit{V/m}$, of size \qty{71.9938}{V/m}, at $146.27^\circ$ from the $x$ axis.
:::

::: solution exr:ctr-mean-potential
(a) The potential is harmonic, so by @eq:ctr-mean-value its value at the centre is its mean on the circle. The eight probes stand at equal steps, and their mean is $40.00/8 = \qty{5.00}{V}$.

(b) On the circle of radius $r$, the form of $\phi$ is a Fourier series in $\theta$ with the coefficients $r^nA_n$ and $r^nB_n$. Over eight equal steps, $\sum\cos\theta\cos n\theta$ is $4$ for $n = 1$ and zero for $n = 0$, $2$, $3$, $\ldots$, $6$, and the same holds for the sines, so $(2/8)\sum\phi\cos\theta = rA_1$ and $(2/8)\sum\phi\sin\theta = rB_1$, up to the terms of order $r^7$. The sums over the probes are $\sum\phi\cos\theta = \qty{4.790021}{V}$ and $\sum\phi\sin\theta = \qty{-3.198061}{V}$, so $rA_1 = \qty{1.197505}{V}$ and $rB_1 = \qty{-0.799515}{V}$. With $r = \qty{0.0200}{m}$, $\partial\phi/\partial x = A_1 = \qty{59.8753}{V/m}$ and $\partial\phi/\partial y = B_1 = \qty{-39.9758}{V/m}$. The field is $\mathbf{E} = -\nabla\phi = (-59.8753, 39.9758)\,\unit{V/m}$, of size \qty{71.9938}{V/m}, pointing at $146.27^\circ$ from the $x$ axis, up and to the left. The readings are rounded to \qty{0.01}{V}; the numbers suggest a field of $(-60, 40)\,\unit{V/m}$.
:::

::: hint exr:ctr-liouville
In (a), apply @eq:ctr-cauchy-estimate with $n = 2$ on a circle of radius $r$ about any point $z_0$, where $|f| \le A(|z_0| + r) + B$, and let $r$ grow. In (b), $\cos(iy) = (e^{-y} + e^{y})/2$.
:::

::: answer exr:ctr-liouville
(a) $f'' = 0$ everywhere, so $f$ is linear. (b) $y = \pm 2.993223$.
:::

::: solution exr:ctr-liouville
(a) Fix $z_0$. On the circle of radius $r$ about it, $|z| \le |z_0| + r$, so $|f| \le M = A(|z_0| + r) + B$. By @eq:ctr-cauchy-estimate with $n = 2$,
$$ |f''(z_0)| \le \frac{2\bigl(A(|z_0| + r) + B\bigr)}{r^2} , $$
which goes to zero as $r$ grows, since the top grows as $r$ and the bottom as $r^2$. So $f''(z_0) = 0$ for every $z_0$. Then $f'$ is a constant $c_1$, and $f - c_1 z$ has the derivative zero everywhere, so it is a constant $c_0$.

(b) $\cos(iy) = (e^{i \cdot iy} + e^{-i \cdot iy})/2 = (e^{-y} + e^{y})/2 = \cosh y$, real and positive, so $|\cos(iy)| = \cosh y$. It is $10$ where $y = \pm\operatorname{arccosh} 10 = \pm\ln(10 + \sqrt{99}) = \pm 2.993223$. The cosine is analytic in the whole plane and not a constant, so by Liouville's theorem it cannot be bounded: there must be points where $|\cos z|$ passes $10$, or any other number. On the real axis it never passes $1$, so the large values are off the axis.
:::

::: answer exr:ctr-residue-practice
(a) $-1$ at $1$ and $2$ at $2$. (b) $\tfrac{1}{2}$. (c) $-(1 + i)/(4\sqrt{2}) = -0.176777 - 0.176777i$. (d) $1$.
:::

::: solution exr:ctr-residue-practice
(a) Both poles are simple. At $1$: $\lim(z - 1)f = 1/(1 - 2) = -1$. At $2$: $\lim(z - 2)f = 2/(2 - 1) = 2$.

(b) $e^z/z^3 = (1 + z + z^2/2 + \cdots)/z^3 = 1/z^3 + 1/z^2 + \tfrac{1}{2}z^{-1} + \cdots$, so the residue is $\tfrac{1}{2}$. The rule @eq:ctr-residue-order with $p = 3$ gives the same: $\tfrac{1}{2}\,(e^z)''$ at $0$.

(c) With $g = 1$ and $h = z^4 + 1$, $h' = 4z^3$, and the residue is $1/(4z_0^3) = \tfrac{1}{4}e^{-3i\pi/4} = \tfrac{1}{4}\bigl(-\tfrac{1}{\sqrt{2}} - \tfrac{i}{\sqrt{2}}\bigr) = -0.176777 - 0.176777i$.

(d) $\cot z = g/h$ with $g = \cos z$, $h = \sin z$, $g(0) = 1$, $h(0) = 0$ and $h'(0) = \cos 0 = 1$. The pole is simple, with the residue $1/1 = 1$.
:::

::: answer exr:ctr-arc-estimate
The bound is $\pi R/(R^2 - 1)^2 \approx 0.003$ ($0.0032054$). The part of the arc is $0.000659$, about a fifth of the bound.
:::

::: solution exr:ctr-arc-estimate
On the arc $|1 + z^2| \ge R^2 - 1 = 99$, so $|1/(1 + z^2)^2| \le 1/99^2 \approx 1/10^4$, and the arc has the length $\pi R \approx 31$. The part of the arc is at most about $31/10^4 \approx 0.003$; with a calculator, $\pi \times 10/99^2 = 0.0032054$. The integral along the segment is $\tfrac{1}{2}\bigl(\arctan x + x/(1 + x^2)\bigr)$ from $-10$ to $10$, that is $\arctan 10 + 10/101 = 1.4711277 + 0.0990099 = 1.5701376$. The whole loop gives $\pi/2 = 1.5707963$, so the arc gives $1.5707963 - 1.5701376 = 0.0006587$, about a fifth of the bound. The bound takes the smallest value of $|1 + z^2|$, found only at the top of the arc, as if it held everywhere on it.
:::

::: answer exr:ctr-quartic
(a) $e^{i\pi/4}$, $e^{3i\pi/4}$, $e^{5i\pi/4}$, $e^{7i\pi/4}$; the first two are in the upper half plane. (b) $\pi/\sqrt{2} = 2.221441$. (c) $3\pi/80 = 0.117810$.
:::

::: solution exr:ctr-quartic
(a) $z^4 = -1 = e^{i\pi}$ has the four roots $e^{i(\pi + 2\pi k)/4}$, $k = 0$, $1$, $2$, $3$: the points $(\pm 1 \pm i)/\sqrt{2}$. The roots $e^{i\pi/4} = (1 + i)/\sqrt{2}$ and $e^{3i\pi/4} = (-1 + i)/\sqrt{2}$ lie in the upper half plane.

(b) Each pole is simple, with the residue $1/(4z_k^3) = z_k/(4z_k^4) = -z_k/4$, since $z_k^4 = -1$. The two upper residues add to $-\bigl((1 + i) + (-1 + i)\bigr)/(4\sqrt{2}) = -2i/(4\sqrt{2}) = -i/(2\sqrt{2})$. The degree of the bottom is 4, two more than needed, so @eq:ctr-rational gives
$$ \int_{-\infty}^{\infty}\frac{\mathrm{d}x}{1 + x^4} = 2\pi i\Bigl(-\frac{i}{2\sqrt{2}}\Bigr) = \frac{\pi}{\sqrt{2}} = 2.221441 . $$

(c) On the arc $|1 + z^4| \ge R^4 - 1 = 80$, and the length is $3\pi$, so the part of the arc is at most $3\pi/80 = 0.117810$.
:::

::: answer exr:ctr-read-poles
(a) At $1$ and at $-1$. (b) The pole at $1$ is simple, with $|a_{-1}| = 0.25$; the pole at $-1$ is double, with $|a_{-2}| = 0.5$. (c) The residues are $\tfrac{1}{4}$ at $1$ and $-\tfrac{1}{4}$ at $-1$. (d) $\pi i/2 = 1.570796i$ round $|z - 1| = 1$, and $0$ round $|z| = 3$.
:::

::: solution exr:ctr-read-poles
(a) The level curves close round two points of the real axis, at $1$ and at $-1$, where $|f|$ grows without bound.

(b) In panel (b) the graph from the pole on the right is a straight line of slope $-1$ at small $s$: when $s$ falls by a factor of 10, $|f|$ grows by a factor of 10. So the pole at $1$ is simple. At $s = 0.01$ the graph reads $|f| = 25$, so $|a_{-1}| = 25 \times 0.01 = 0.25$. The graph from the pole on the left has the slope $-2$, a factor of 100 for each factor of 10 in $s$: a double pole. At $s = 0.01$ it reads $|f| = 5000$, so $|a_{-2}| = 5000 \times 0.01^2 = 0.5$.

(c) Near $1$, $f = 1/\bigl((z - 1)(z + 1)^2\bigr) \approx (1/4)/(z - 1)$: a simple pole with $a_{-1} = \tfrac{1}{4}$. Near $-1$, $f \approx (-1/2)/(z + 1)^2$: a double pole with $|a_{-2}| = \tfrac{1}{2}$. Both fit. The residue at $1$ is $\tfrac{1}{4}$. At $-1$, by @eq:ctr-residue-order with $p = 2$, it is the derivative of $(z + 1)^2 f = 1/(z - 1)$ at $-1$: $-1/(z - 1)^2 = -1/4$.

(d) The circle $|z - 1| = 1$ encloses $1$ only, since $-1$ is at the distance $2$ from its centre: the integral is $2\pi i \times \tfrac{1}{4} = \pi i/2 = 1.570796i$. The circle $|z| = 3$ encloses both poles, and the integral is $2\pi i(\tfrac{1}{4} - \tfrac{1}{4}) = 0$. This fits the outer Laurent series: far out $f \approx 1/z^3$, with no term $1/z$.
:::

::: hint exr:ctr-shifted-lorentz
Integrate $e^{ikz}/\bigl((z - b)^2 + a^2\bigr)$ along the real axis and close the path in the upper half plane, as for @eq:ctr-cos-integral. The pole inside is $b + ia$. The real and the imaginary parts of the result are the two integrals.
:::

::: answer exr:ctr-shifted-lorentz
(b) $-1.585913$ and $3.465282$. (c) The cosine is negative near the centre $x = 2$ of the line, where most of its weight lies.
:::

::: solution exr:ctr-shifted-lorentz
(a) The function $e^{ikz}/\bigl((z - b)^2 + a^2\bigr)$ has simple poles at $b \pm ia$. For $k > 0$, $|e^{ikz}| \le 1$ in the upper half plane, and on the arc $|(z - b)^2 + a^2| \ge (R - |b|)^2 - a^2$, so the part of the arc is at most $\pi R/\bigl((R - |b|)^2 - a^2\bigr)$, which goes to zero. The pole inside is $b + ia$, with $h' = 2(z - b) = 2ia$ there, and the residue $e^{ik(b + ia)}/(2ia) = e^{-ka}e^{ikb}/(2ia)$. So
$$ \int_{-\infty}^{\infty}\frac{e^{ikx}}{(x - b)^2 + a^2}\,\mathrm{d}x = 2\pi i\,\frac{e^{-ka}e^{ikb}}{2ia} = \frac{\pi}{a}\,e^{-ka}(\cos kb + i\sin kb) . $$
With $e^{ikx} = \cos kx + i\sin kx$ and a real line shape, the real part is the integral with $\cos kx$ and the imaginary part the one with $\sin kx$. For $b = 0$ the first is @eq:ctr-cos-integral, and the second is zero, as it must be for an odd integrand.

(b) $\pi/a = 6.283185$, $e^{-ka} = e^{-0.5} = 0.606531$, $\cos 2 = -0.416147$ and $\sin 2 = 0.909297$. The integrals are $(\pi/a)\,e^{-ka}\cos 2 = -1.585913$ and $(\pi/a)\,e^{-ka}\sin 2 = 3.465282$. A numerical sum of the first from $-4000$ to $4000$ gives $-1.585913$.

(c) The line has most of its weight within a few half-widths of $x = b = 2$, and there $\cos x$ is negative, from $\cos 1.5 = 0.0707$ at the edge to $\cos 2 = -0.4161$ at the centre and $\cos 2.5 = -0.8011$. The integral weighs the cosine with the line, so it is negative.
:::
