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

::: answer exr:ctr-bell-poles
(a) Near $\pm\qty{2764.60}{s^{-1}} + \qty{0.346574}{s^{-1}}\,i$; the distance from the real axis is $1.254 \times 10^{-4}$ of the distance from $0$. (b) About \qty{0.110}{Hz}.
:::

::: solution exr:ctr-bell-poles
(a) Take the half as the half of the amplitude, which falls as $e^{-\gamma t}$ by @eq:ctr-kick-response. Then $e^{-\gamma \times 2.0\,\mathrm{s}} = \tfrac{1}{2}$ gives $\gamma = \ln 2/\qty{2.0}{s} = \qty{0.346574}{s^{-1}}$. The angular frequency is $\omega_0 = 2\pi \times \qty{440}{Hz} = \qty{2764.6015}{s^{-1}}$, and $\omega_\mathrm{d}$ differs from it by about $\gamma^2/(2\omega_0) = \qty{2.2e-5}{s^{-1}}$. By @eq:ctr-oscillator-poles the poles are at $\pm\qty{2764.60}{s^{-1}} + \qty{0.346574}{s^{-1}}\,i$, and $\gamma/\omega_0 = 1.254 \times 10^{-4}$: the poles lie almost on the real axis.

(b) Near $\omega_0$, write $\omega_0^2 - \omega^2 = (\omega_0 + \omega)(\omega_0 - \omega) \approx 2\omega_0(\omega_0 - \omega)$ and $4\gamma^2\omega^2 \approx 4\gamma^2\omega_0^2$ in @eq:ctr-oscillator-parts. Then $D \approx 4\omega_0^2\bigl((\omega - \omega_0)^2 + \gamma^2\bigr)$ and
$$ \chi'' \approx \frac{\gamma}{2m\omega_0\bigl((\omega - \omega_0)^2 + \gamma^2\bigr)} , $$
which is half its peak value where $|\omega - \omega_0| = \gamma$. The width is $2\gamma = \qty{0.693}{s^{-1}}$ in angular frequency, or $2\gamma/(2\pi) = \qty{0.110}{Hz}$. The width of the peak is the distance of the poles from the real axis, twice over: a sound that lasts long belongs to a sharp peak.
:::

::: answer exr:ctr-overdamped-kick
(a) $i$ and $25i$, in \unit{s^{-1}}. (b) $x = \qty{0.0083333}{m}\,\bigl(e^{-t/\mathrm{s}} - e^{-25t/\mathrm{s}}\bigr)$ for $t > 0$, and $0$ before. (c) At $t_1 = \qty{0.134120}{s}$, with $x(t_1) = \qty{0.0069959}{m} \approx \qty{7.00}{mm}$.
:::

::: solution exr:ctr-overdamped-kick
(a) With $\omega_0^2 = k/m = \qty{25}{s^{-2}}$, the denominator of @eq:ctr-oscillator-response is $m(25 - \omega^2 + 26i\omega)$, with $\omega$ in \unit{s^{-1}}. Since $(\omega - i)(\omega - 25i) = \omega^2 - 26i\omega - 25$, it is $-m(\omega - i)(\omega - 25i)$, and the poles are $i$ and $25i$: both on the imaginary axis, in the upper half plane. The formula $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$ is imaginary here, $\sqrt{25 - 169} = 12i$, and $\pm\omega_\mathrm{d} + i\gamma$ gives the same two points.

(b) For $t < 0$ the path closes below round no pole, as in @sec:ctr-response, and $G = 0$. For $t > 0$ it closes above round both poles. The residues of $\chi e^{i\omega t}$ are
$$ \operatorname{Res}_{i} = \frac{-e^{-t}}{m(i - 25i)} = \frac{e^{-t}}{24im} , \qquad \operatorname{Res}_{25i} = \frac{-e^{-25t}}{m(25i - i)} = -\frac{e^{-25t}}{24im} , $$
so $G = (2\pi i/2\pi)\bigl(e^{-t} - e^{-25t}\bigr)/(24im) = \bigl(e^{-t} - e^{-25t}\bigr)/(24m)$, with $t$ in seconds. With $J = \qty{0.10}{N s}$ and $m = \qty{0.50}{kg}$, $J/(24m) = \qty{0.0083333}{m}$, so $x = \qty{0.0083333}{m}\,\bigl(e^{-t} - e^{-25t}\bigr)$. *Check:* $\dot x(0) = \qty{0.0083333}{m} \times (-1 + 25)\,\unit{s^{-1}} = \qty{0.200000}{m/s} = J/m$.

(c) $\dot x = 0$ where $e^{-t} = 25e^{-25t}$, that is $e^{24t} = 25$ and $t_1 = \ln 25/24 = \qty{0.134120}{s}$. There $e^{-t_1} = 0.874485$ and $e^{-25t_1} = 0.034979$, whose difference is $0.839506$, so $x(t_1) = \qty{0.0083333}{m} \times 0.839506 = \qty{0.0069959}{m} \approx \qty{7.00}{mm}$. The body creeps back from there without swinging. The underdamped body of @ex:ctr-kick went \qty{3.549}{cm} in \qty{0.299}{s}; the oil holds this one to a fifth of that distance, and it reaches its largest $x$ sooner.
:::

::: answer exr:ctr-debye
(a) At $\omega = i/\tau$, in the upper half plane. (b) $G = (\chi_0/\tau)\,e^{-t/\tau}$ for $t > 0$ and $0$ for $t < 0$; Jordan's lemma removes the half circle. (c) $\chi' = \chi_0/(1 + \omega^2\tau^2)$ and $\chi'' = \chi_0\omega\tau/(1 + \omega^2\tau^2)$; the relation gives $\chi'(0) = \chi_0$.
:::

::: solution exr:ctr-debye
(a) $1 + i\omega\tau = 0$ at $\omega = -1/(i\tau) = i/\tau$, a simple pole on the positive imaginary axis (@fig:ctr-exr-debye). There is no pole in the lower half plane, and $\chi$ goes to zero as $|\omega|$ grows, so the argument of @sec:ctr-response gives $G = 0$ for $t < 0$: the response is causal.

(b) Write $\chi = \chi_0/\bigl(i\tau(\omega - i/\tau)\bigr)$. For $t > 0$ close the path above. The residue of $\chi e^{i\omega t}$ at $i/\tau$ is $\chi_0 e^{-t/\tau}/(i\tau)$, so $G = (2\pi i/2\pi)\,\chi_0 e^{-t/\tau}/(i\tau) = (\chi_0/\tau)\,e^{-t/\tau}$. For $t < 0$ close the path below round no pole, and $G = 0$. On a half circle of radius $R$, $|\chi|$ falls only as $\chi_0/(R\tau)$, and the length $\pi R$ times this does not go to zero, so the bound used for the oscillator fails. The factor $e^{i\omega t}$ saves it: by @eq:ctr-jordan, with $k = |t|$, the part of the half circle is at most $\pi M_R/|t|$, with $M_R \approx \chi_0/(R\tau)$, and goes to zero for each $t \ne 0$. The polarization answers a kick by a jump, then relaxes with the time constant $\tau$.

(c) $\chi = \chi_0(1 - i\omega\tau)/(1 + \omega^2\tau^2)$, and with $\chi = \chi' - i\chi''$,
$$ \chi' = \frac{\chi_0}{1 + \omega^2\tau^2} , \qquad \chi'' = \frac{\chi_0\,\omega\tau}{1 + \omega^2\tau^2} . $$
At $\omega = 0$ the integrand of @eq:ctr-kk-even has no pole on the path, and
$$ \frac{2}{\pi}\int_0^\infty\frac{\omega'\chi''}{\omega'^2}\,\mathrm{d}\omega' = \frac{2\chi_0}{\pi}\int_0^\infty\frac{\tau\,\mathrm{d}\omega'}{1 + \omega'^2\tau^2} = \frac{2\chi_0}{\pi}\cdot\frac{\pi}{2} = \chi_0 = \chi'(0) . $$
:::

::: answer exr:ctr-acausal
(a) $\pm\omega_\mathrm{d} - i\gamma$, in the lower half plane. (b) $\tilde G = 0$ for $t > 0$, and $\tilde G = -e^{\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ for $t < 0$. (c) $\tilde G(t) = G(-t)$: the body moves before the kick and comes to rest at it. $\tilde\chi(\omega) = \chi(-\omega)$ is the right response for forces written as $e^{-i\omega t}$.
:::

::: solution exr:ctr-acausal
(a) $\omega_0^2 - \omega^2 - 2i\gamma\omega = 0$ gives $\omega^2 + 2i\gamma\omega - \omega_0^2 = 0$, so $\omega = -i\gamma \pm \sqrt{\omega_0^2 - \gamma^2} = \pm\omega_\mathrm{d} - i\gamma$. Write $\tilde\omega_\pm = \pm\omega_\mathrm{d} - i\gamma$; the denominator is $-m(\omega - \tilde\omega_+)(\omega - \tilde\omega_-)$.

(b) For $t > 0$, $e^{i\omega t}$ is small in the upper half plane; the path closes there round no pole, and $\tilde G = 0$. For $t < 0$ it closes below, clockwise, round both poles, and picks up $-2\pi i$ times the sum of the residues. With $\tilde\omega_+ - \tilde\omega_- = 2\omega_\mathrm{d}$ the residues of $\tilde\chi e^{i\omega t}$ are $-e^{i\tilde\omega_+ t}/(2m\omega_\mathrm{d})$ and $e^{i\tilde\omega_- t}/(2m\omega_\mathrm{d})$, whose sum is
$$ \frac{e^{\gamma t}\bigl(e^{-i\omega_\mathrm{d}t} - e^{i\omega_\mathrm{d}t}\bigr)}{2m\omega_\mathrm{d}} = \frac{-i\,e^{\gamma t}\sin\omega_\mathrm{d}t}{m\omega_\mathrm{d}} . $$
Then $\tilde G = (-2\pi i/2\pi)(-i)\,e^{\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d}) = -e^{\gamma t}\sin(\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ for $t < 0$.

(c) By @eq:ctr-kick-response, $G(-t) = e^{\gamma t}\sin(-\omega_\mathrm{d}t)/(m\omega_\mathrm{d})$ for $t < 0$, which is $\tilde G(t)$. The student's body swings with a growing amplitude before the kick and stops dead at it: the kick response run backward in time. The poles in the lower half plane are the sign of it. Changing $\omega$ to $-\omega$ in @eq:ctr-oscillator-response gives $\chi(-\omega) = \tilde\chi(\omega)$, so $\tilde\chi$ is the response to a force $\tilde F e^{-i\omega t}$. Books that write waves as $e^{-i\omega t}$, as much of physics does, use $\tilde\chi$; for them a causal response has its poles in the lower half plane and is analytic in the upper one.
:::

::: answer exr:ctr-glass-lines
(a) See the solution. (b) $n = 1.527001$, $1.511165$ and $1.507023$. (c) The ultraviolet line: $94.5\,\%$ of the change of $n^2$ is from it and $5.5\,\%$ from the infrared line.
:::

::: solution exr:ctr-glass-lines
(a) With $\omega = 2\pi c/\lambda$, $\omega_j^2 - \omega^2 = (2\pi c)^2(\lambda^2 - \lambda_j^2)/(\lambda_j^2\lambda^2)$, and $2S_j/\pi = b_j\omega_j^2 = b_j(2\pi c)^2/\lambda_j^2$. Then @eq:ctr-narrow-line gives
$$ \chi'_j = \frac{b_j(2\pi c)^2}{\lambda_j^2}\cdot\frac{\lambda_j^2\lambda^2}{(2\pi c)^2(\lambda^2 - \lambda_j^2)} = \frac{b_j\lambda^2}{\lambda^2 - \lambda_j^2} . $$

(b) With $\lambda$ in \unit{\mu m}, $n^2 = 1 + 1.25\lambda^2/(\lambda^2 - 0.01) + \lambda^2/(\lambda^2 - 100)$:

| $\lambda$ (\unit{\mu m}) | ultraviolet term | infrared term | $n^2$ | $n$ |
| --- | --- | --- | --- | --- |
| 0.400 | 1.3333333 | -0.0016026 | 2.3317308 | 1.527001 |
| 0.589 | 1.2871007 | -0.0034813 | 2.2836194 | 1.511165 |
| 0.700 | 1.2760417 | -0.0049241 | 2.2711175 | 1.507023 |

(c) From \qty{0.700}{\mu m} to \qty{0.400}{\mu m}, $n^2$ grows by $0.06061$: the ultraviolet term by $0.05729$, or $94.5\,\%$, and the infrared term by $0.00332$, or $5.5\,\%$. Both lines make the blue index larger: the ultraviolet line because the blue is nearer to it from below, and the infrared line because the red is nearer to it from above, where it lowers $\chi'$. The index grows by $0.019978$, mostly from the line in the ultraviolet, as the narrow-line picture of @sec:ctr-kramers-kronig says. A formula of this form, with fitted $b_j$ and $\lambda_j$, is how makers of glass give its index.
:::

::: answer exr:ctr-xray-index
(a) $N_\mathrm{e} = \qty{3.3328e29}{m^{-3}}$ and $\hbar\omega_\mathrm{p} = \qty{21.437}{eV}$. (b) $1 - n = 2.2977 \times 10^{-6}$. (c) $\theta_\mathrm{c} = \qty{2.1437}{mrad}$.
:::

::: solution exr:ctr-xray-index
(a) The number of molecules is $N_\mathrm{mol} = (\qty{997}{kg/m^3}/\qty{0.018015}{kg/mol}) \times \qty{6.02214076e23}{mol^{-1}} = \qty{3.3328e28}{m^{-3}}$, and $N_\mathrm{e} = 10N_\mathrm{mol} = \qty{3.3328e29}{m^{-3}}$. Then
$$ \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0 m_\mathrm{e}} = \frac{3.3328 \times 10^{29} \times (1.602177 \times 10^{-19})^2}{8.854188 \times 10^{-12} \times 9.109384 \times 10^{-31}}\ \unit{s^{-2}} = \qty{1.0607e33}{s^{-2}} , $$
so $\omega_\mathrm{p} = \qty{3.2568e16}{s^{-1}}$ and $\hbar\omega_\mathrm{p} = \qty{3.4346e-18}{J} = \qty{21.437}{eV}$.

(b) For \qty{10}{keV}, $\omega = E/\hbar = \qty{1.5193e19}{s^{-1}}$, and
$$ 1 - n = \frac{\omega_\mathrm{p}^2}{2\omega^2} = \frac{(\hbar\omega_\mathrm{p})^2}{2E^2} = \frac{21.437^2}{2 \times 10\,000^2} = 2.2977 \times 10^{-6} . $$
The index is below 1, as the sum rule says it must be far above all the lines, and it differs from 1 by two parts in a million.

(c) With $\delta = 1 - n$, $\cos\theta_\mathrm{c} = 1 - \delta$ and $\cos\theta \approx 1 - \theta^2/2$ for a small angle, so $\theta_\mathrm{c} = \sqrt{2\delta} = \sqrt{4.5955 \times 10^{-6}} = \qty{2.1437e-3}{rad}$. In this model $\theta_\mathrm{c} = \hbar\omega_\mathrm{p}/E$ exactly. X-ray mirrors work at such grazing angles, near \qty{0.1}{°}.
:::

::: answer exr:ctr-lab-prism
(a) $D = 24.30404^\circ$ for violet and $23.14236^\circ$ for red, $1.16168^\circ$ apart. (b) $24.89277^\circ$ and $23.27262^\circ$, $1.62015^\circ$ apart. (c) $0.717$.
:::

::: solution exr:ctr-lab-prism
(a) The lab gives $n = 1.3422$ at \qty{0.400}{\mu m} and $n = 1.3271$ at \qty{0.700}{\mu m}. For violet, $\arcsin(1.3422 \times 0.5) = \arcsin 0.6711 = 42.15202^\circ$, so $D = 84.30404^\circ - 60^\circ = 24.30404^\circ$. For red, $\arcsin 0.66355 = 41.57118^\circ$ and $D = 23.14236^\circ$. The colours leave $1.16168^\circ$ apart.

(b) The table gives $1.3498$ and $1.3288$. Then $\arcsin 0.6749 = 42.44639^\circ$ and $D = 24.89277^\circ$; $\arcsin 0.6644 = 41.63631^\circ$ and $D = 23.27262^\circ$. The colours leave $1.62015^\circ$ apart.

(c) $1.16168/1.62015 = 0.717$. The indices computed from the absorption are within $0.6\,\%$ of the table, yet the spread of the colours, which depends on their difference, is off by $28\,\%$. As the lab found, the difference of $n$ between violet and red is $0.0151$ against the measured $0.0210$: the far ultraviolet absorption in the table, which sets the slope of $n$ in the visible, is too weak or sits too far out.
:::

::: hint exr:ctr-sum-rule-residues
Since $\omega\chi''$ is even, the integral from $0$ to $\infty$ is half the one over the whole axis. Write $D = d(\omega)\,\bar d(\omega)$ with $d = \omega_0^2 - \omega^2 + 2i\gamma\omega$ and $\bar d = \omega_0^2 - \omega^2 - 2i\gamma\omega$, and close in the upper half plane, where only the zeros of $d$ lie. At a zero of $d$, $\omega_0^2 - \omega^2 = -2i\gamma\omega$.
:::

::: answer exr:ctr-sum-rule-residues
$\int_0^\infty\omega\chi''\,\mathrm{d}\omega = \pi/(2m)$, and $\chi \to -1/(m\omega^2)$ as $|\omega|$ grows.
:::

::: solution exr:ctr-sum-rule-residues
By @eq:ctr-oscillator-parts, $\omega\chi'' = 2\gamma\omega^2/(mD)$. It is even in $\omega$, so $\int_0^\infty = \tfrac{1}{2}\int_{-\infty}^\infty$. As polynomials in $\omega$, $D = d\,\bar d$ with $d = \omega_0^2 - \omega^2 + 2i\gamma\omega = -(\omega - \omega_+)(\omega - \omega_-)$ and $\bar d = \omega_0^2 - \omega^2 - 2i\gamma\omega$. The zeros of $d$ are $\omega_\pm = \pm\omega_\mathrm{d} + i\gamma$, in the upper half plane, and those of $\bar d$ are $\pm\omega_\mathrm{d} - i\gamma$, in the lower one. The integrand is a ratio of polynomials whose degrees differ by 2, so @eq:ctr-rational applies with the two poles $\omega_\pm$.

At $\omega_+$, $d(\omega_+) = 0$ gives $\omega_0^2 - \omega_+^2 = -2i\gamma\omega_+$, so $\bar d(\omega_+) = -4i\gamma\omega_+$. The factor of $d$ left after removing $\omega - \omega_+$ is $-(\omega_+ - \omega_-) = -2\omega_\mathrm{d}$. The residue is
$$ \frac{2\gamma\omega_+^2}{m(-2\omega_\mathrm{d})(-4i\gamma\omega_+)} = \frac{\omega_+}{4im\omega_\mathrm{d}} . $$
At $\omega_-$ the factor left is $-(\omega_- - \omega_+) = 2\omega_\mathrm{d}$, $\bar d(\omega_-) = -4i\gamma\omega_-$, and the residue is $-\omega_-/(4im\omega_\mathrm{d})$. The two add up to $(\omega_+ - \omega_-)/(4im\omega_\mathrm{d}) = 2\omega_\mathrm{d}/(4im\omega_\mathrm{d}) = 1/(2im)$. So $\int_{-\infty}^\infty\omega\chi''\,\mathrm{d}\omega = 2\pi i/(2im) = \pi/m$, and $\int_0^\infty\omega\chi''\,\mathrm{d}\omega = \pi/(2m)$, whatever $\gamma$ is.

For large $|\omega|$, $\omega_0^2 - \omega^2 + 2i\gamma\omega = -\omega^2\bigl(1 - 2i\gamma/\omega - \omega_0^2/\omega^2\bigr)$, so $\chi \to -1/(m\omega^2)$: the form $-\omega_\mathrm{p}^2/\omega^2$ of a free charge, with $1/m$ in place of $\omega_\mathrm{p}^2$. That is the limit the derivation of @eq:ctr-sum-rule uses, and the residues give the same $\pi/(2m)$. The damping moves the poles but not the sum of their residues; @fig:ctr-sum-rule shows the same result computed for three values of $\gamma$.
:::
