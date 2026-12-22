---
title: Solutions
---

## Check yourself

::: answer chk:anf-ready
1. $|-1 - i| = \sqrt{2}$ and the angle is $-3\pi/4$, so $-1 - i = \sqrt{2}\,e^{-3\pi i/4}$.
2. $(2 + i)(1 - 3i) = 2 - 6i + i + 3 = 5 - 5i$, and $1/(1 + i) = (1 - i)/2$.
3. $\partial u/\partial x = 2x$, $\partial u/\partial y = -2y$, and $\nabla^2 u = 2 - 2 = 0$.
4. $\nabla \ln s = \hat{\mathbf{s}}/s = (x, y)/s^2$, the unit vector away from the origin divided by $s$.
5. $\phi = \cos t \sin t = \tfrac{1}{2}\sin 2t$, so $\mathrm{d}\phi/\mathrm{d}t = \cos 2t$.
:::

::: answer chk:anf-maps
1. On $y = 1$, $z = x + i$ and $w = x^2 - 1 + 2ix$, so $u = v^2/4 - 1$, a parabola that opens to the right. It crosses the real axis at $w = -1$, the image of $z = i$.
2. The circle $|w| = \tfrac{1}{2}$, and the point $1/(2i) = -\tfrac{1}{2}i$.
3. $e^{\ln 2}\,e^{i\pi/2} = 2i$.
4. $\ln(-e) = 1 + i\pi$ and $\sqrt{-9} = 3i$.
5. The smooth $\ln z$ grows by $4\pi i$. The smooth $\sqrt{z}$ is $e^{it/2}$, which is $e^{2\pi i} = 1$ after two rounds: back at the start.
:::

::: answer chk:anf-derivative
1. $z^3$ and $e^{-z}$. For $\operatorname{Re} z = x$ and for $z + \bar{z} = 2x$, $v = 0$ and $u_x \ne v_y$.
2. $3(1 + i)^2 = 3 \times 2i = 6i$.
3. $f' = -1/z^2 = -\tfrac{1}{4}$: the stretch is $\tfrac{1}{4}$ and the turn $180^\circ$.
4. $u_x = e^x \cos y = v_y$ and $v_x = e^x \sin y = -u_y$. The function is $e^z$.
:::

::: answer chk:anf-potentials
1. No: $\nabla^2(x^2 + y^2) = 4$. Yes: $\partial^2/\partial x^2$ gives $-e^{-y}\cos x$ and $\partial^2/\partial y^2$ gives $+e^{-y}\cos x$. It is the real part of $e^{iz}$.
2. $\Phi = -(\lambda/2\pi\varepsilon_0)\ln(z - 2i)$.
3. $E_x - iE_y = -\Phi' = E_0$, so the field is $E_0$ along $x$. The equipotentials are the lines $x = \text{const}$, and the field lines are the lines $y = \text{const}$, on which $\psi = -E_0 y$ is constant.
4. The flux is $\psi(\theta = 0) - \psi(\theta = \pi/2) = (\lambda/2\pi\varepsilon_0)(\pi/2) = \lambda/(4\varepsilon_0) = \qty{28.2352}{V}$, a quarter of $\lambda/\varepsilon_0$.
:::

::: answer chk:anf-flows
1. $\Phi = -(\qty{0.010}{m^2/s}/2\pi)\ln(z - 1)$, with the speed $\qty{0.010}{m^2/s}/(2\pi \times \qty{0.10}{m}) = \qty{0.0159155}{m/s}$ toward the sink.
2. $2U\sin 45^\circ = \sqrt{2}\,U = 1.41421U$.
3. $\Gamma/(2\pi s) = \qty{0.20}{m^2/s}/(2\pi \times \qty{0.050}{m}) = \qty{0.63662}{m/s}$.
:::

::: answer chk:anf-conformal
1. $w = z^3$, which triples angles. The flow is $\Phi = Az^3$.
2. $2a + a/2 = 2.5a$, and $ia + a^2/(ia) = ia - ia = 0$.
3. $2A \times \qty{0.050}{m} = \qty{0.010}{m/s}$, down along the wall.
:::

::: answer chk:anf-edges
1. A corner of $180^\circ$ is a flat surface: $n = 1$, and the field does not depend on $s$.
2. By the factor $\sqrt{10} = 3.16228$.
3. $C' = 2\pi\varepsilon_0/\ln e = \qty{55.6325}{pF/m}$.
:::

## Exercises

::: answer exr:anf-predict-check
(a) $0.65 + 0.72i$, $1.05 + 0.88i$, $0.85 + 1.32i$, $0.45 + 1.08i$. (b) $0.43081$, $0.48332$, $0.46648$, $0.41183$; the mean $0.44811$ is within 0.2 percent of $0.2\sqrt{5} = 0.44721$. (c) $92.64^\circ$.
:::

::: solution exr:anf-predict-check
(a) The corners are $0.9 + 0.4i$, $1.1 + 0.4i$, $1.1 + 0.6i$ and $0.9 + 0.6i$. Squaring, $(0.9 + 0.4i)^2 = 0.81 - 0.16 + 0.72i = 0.65 + 0.72i$, $(1.1 + 0.4i)^2 = 1.21 - 0.16 + 0.88i = 1.05 + 0.88i$, $(1.1 + 0.6i)^2 = 1.21 - 0.36 + 1.32i = 0.85 + 1.32i$ and $(0.9 + 0.6i)^2 = 0.81 - 0.36 + 1.08i = 0.45 + 1.08i$.

(b) The chord from $z_1^2$ to $z_2^2$ is $z_2^2 - z_1^2 = (z_2 - z_1)(z_2 + z_1)$, of length $0.2\,|z_1 + z_2|$. The bottom side gives $0.2\,|2.0 + 0.8i| = 0.43081$, the right side $0.2\,|2.2 + 1.0i| = 0.48332$, the top $0.2\,|2.0 + 1.2i| = 0.46648$ and the left $0.2\,|1.8 + 1.0i| = 0.41183$. The mean is $0.44811$. The derivative $2z_0 = 2 + i$ predicts $0.2 \times \sqrt{5} = 0.44721$ for every side. The sides differ from it by up to 8 percent, since $|2z|$ changes across the square, but the mean agrees within 0.2 percent.

(c) At $1.05 + 0.88i$ the chord from the image of the lower left corner is $0.40 + 0.16i$, at $\arctan(0.16/0.40) = 21.80^\circ$, and the chord to the image of the upper right corner is $-0.20 + 0.44i$, at $114.44^\circ$. The angle between them is $92.64^\circ$. The image is close to a square, larger by about $2.24$ and turned by about $22^\circ$ to $27^\circ$, and the angle tends to $90^\circ$ as the square shrinks.
:::

::: answer exr:anf-inverse-circle
(a) The circle is $x^2 + y^2 = 2x$, and $\operatorname{Re}(1/z) = x/(x^2 + y^2) = \tfrac{1}{2}$; the point $z = 0$ has no image. (b) $\tfrac{1}{2}$. (c) The line $v = -u$, without $0$.
:::

::: solution exr:anf-inverse-circle
(a) The circle $|z - 1| = 1$ is $(x - 1)^2 + y^2 = 1$, or $x^2 + y^2 = 2x$. For $w = 1/z = (x - iy)/(x^2 + y^2)$, the real part is $u = x/(x^2 + y^2) = x/(2x) = \tfrac{1}{2}$ at every point of the circle but $z = 0$, where $1/z$ is not defined. As $z$ runs round the circle toward $0$, $w$ runs off along the line to infinity, so the line is the whole image. (b) $1/2 = \tfrac{1}{2}$, on the line, with $v = 0$. (c) On $y = x$, $z = t(1 + i)$ with real $t \ne 0$, and $w = 1/\bigl(t(1 + i)\bigr) = (1 - i)/(2t)$. As $t$ runs over the real numbers but $0$, $w$ runs over the line $v = -u$ but $0$: a line through the origin goes to a line through the origin, with its angle $45^\circ$ turned to $-45^\circ$.
:::

::: answer exr:anf-log-values
(a) $1.083141 + 0.219564i$. (b) $0.693147 + 3.141593i$ and $1.570796i$. (c) $e^{-\pi/2} = 0.207880$. (d) $1 + 2i$. (e) $0.693147 + 4.712389i$ and $0.693147 - 1.570796i$, which differ by $2\pi i$.
:::

::: solution exr:anf-log-values
(a) $e^{0.1}(\cos 0.2 + i \sin 0.2) = 1.105171 \times (0.980067 + 0.198669i) = 1.083141 + 0.219564i$.

(b) $-2$ has the size $2$ and the angle $\pi$, so $\ln(-2) = \ln 2 + i\pi = 0.693147 + 3.141593i$. The number $i$ has the size $1$ and the angle $\pi/2$, so $\ln i = i\pi/2 = 1.570796i$.

(c) $i^i = e^{i \ln i} = e^{i \cdot i\pi/2} = e^{-\pi/2} = 0.207880$, a real number.

(d) $-3 + 4i$ has the size $5$ and the angle $\pi - \arctan(4/3) = 2.214297$. The principal root has the size $\sqrt{5} = 2.236068$ and the angle $1.107149$: $2.236068 \times (0.447214 + 0.894427i) = 1 + 2i$. Check: $(1 + 2i)^2 = 1 + 4i - 4 = -3 + 4i$.

(e) From @ex:anf-log-jump, $\ln(-1 + i) = 0.346574 + 2.356194i$, so the sum is $0.693147 + 4.712389i$. The square is $(-1 + i)^2 = 1 - 2i - 1 = -2i$, with the size $2$ and the principal angle $-\pi/2$, so $\ln(-2i) = 0.693147 - 1.570796i$. The two differ by $6.283185i = 2\pi i$. The angles add to $3\pi/2$, outside the range $(-\pi, \pi]$, and the principal value brings the angle back by $2\pi$. The rule $\ln(z_1 z_2) = \ln z_1 + \ln z_2$ holds for principal values only up to a multiple of $2\pi i$.
:::

::: answer exr:anf-cr-test-more
(a) A derivative $f' = 2x$ on the line $y = x$ only; analytic nowhere. (b) No derivative anywhere. (c) Analytic for $z \ne 0$, with $f' = -1/z^2$.
:::

::: solution exr:anf-cr-test-more
(a) $u = x^2$, $v = y^2$. The first equation asks $u_x = 2x = 2y = v_y$, which holds on the line $y = x$; the second asks $v_x = 0 = -u_y = 0$, which holds everywhere. So the derivative exists on the line $y = x$, where it is $u_x + iv_x = 2x$, and nowhere else. A line holds no open region, so $f$ is analytic nowhere.

(b) $u = e^x \cos y$, $v = -e^x \sin y$. The first equation asks $e^x \cos y = -e^x \cos y$, so $\cos y = 0$; the second asks $-e^x \sin y = e^x \sin y$, so $\sin y = 0$. The two never hold together, so $f$, which is $e^{\bar{z}}$, has no derivative at any point.

(c) With $s^2 = x^2 + y^2$: $u_x = (y^2 - x^2)/s^4$, $u_y = -2xy/s^4$, $v_x = 2xy/s^4$ and $v_y = (y^2 - x^2)/s^4$. So $u_x = v_y$ and $v_x = -u_y$ at every $z \ne 0$, with continuous partial derivatives there: $f$ is analytic in the plane without $0$. The derivative is $u_x + iv_x = (y^2 - x^2 + 2ixy)/s^4 = -(x - iy)^2/s^4 = -\bar{z}^2/(z\bar{z})^2 = -1/z^2$.
:::

::: answer exr:anf-exp-estimate
Estimate: side $0.07$, turn $29^\circ$, area $0.005$. Computed: side $0.073891$, turn $28.648^\circ$, area $0.0054598$.
:::

::: solution exr:anf-exp-estimate
The derivative is $e^{z_0} = e^2\,e^{0.5i}$: the stretch is $e^2$ and the turn $0.5$ rad. With $e \approx 2.7$, $e^2 \approx 7.3$, so the side is about $0.073$, close to $0.07$. Half a radian is $0.5 \times 57^\circ \approx 29^\circ$. The area grows by the square of the stretch, so it is about $0.073^2 \approx 0.005$. Computed: $e^2 = 7.389056$, the side is $0.073891$, the turn $28.648^\circ$ and the area $e^4 \times 10^{-4} = 0.0054598$.
:::

::: answer exr:anf-read-map
(a) The centre is close to $0.5 - 0.5i$; the image of $h_1$ is about $0.11$ long and points up, so $f(z_0) \approx 0.5 - 0.5i$ and $f'(z_0) \approx 0.5i$. (b) $w = 1/z$. (c) A linear map sends segments to segments.
:::

::: solution exr:anf-read-map
(a) The image sits in the middle of the grid square from $0.45$ to $0.55$ and from $-0.55$ to $-0.45$, so its centre is close to $0.5 - 0.5i$. The image of $h_1$ runs from close to $(0.555, -0.555)$ to close to $(0.545, -0.445)$: about $0.11$ long and nearly straight up. The side $h_1$ is $0.2$ long and points along $+x$. So the map stretches by about $0.11/0.2 = 0.55$ and turns by about $90^\circ$: $f'(z_0) \approx 0.5i$ within the reading. The side lies $0.1$ below $z_0$, where the stretch is somewhat larger than at $z_0$, which is why the reading comes out above $0.5$.

(b) For $w = iz/2$, $f' = i/2$, but $f(z_0) = (i - 1)/2 = -0.5 + 0.5i$, the wrong place. For $w = 1/z$, $f(z_0) = 1/(1 + i) = 0.5 - 0.5i$ and $f'(z_0) = -1/(1 + i)^2 = -1/(2i) = i/2$: both fit. For $w = z^2/4$, $f(z_0) = 2i/4 = 0.5i$ and $f'(z_0) = z_0/2 = 0.5 + 0.5i$, with the stretch $0.707$ and the turn $45^\circ$: neither fits. The map is $w = 1/z$.

(c) The map $Az + B$ multiplies every step by the same number $A$, so it sends each straight side to a straight segment. Curved sides need a derivative that changes across the square, as $-1/z^2$ does.
:::

::: answer exr:anf-harmonic-partner
(a) $v = x^2 - y^2 + 2y$. (b) $f = iz^2 + 2z$. (c) At $z = i$, the point $(0, 1)$. (d) $\nabla^2(x^2 + y^2) = 4 \ne 0$.
:::

::: solution exr:anf-harmonic-partner
(a) $u_{xx} = 0$ and $u_{yy} = 0$, so $\nabla^2 u = 0$. The first Cauchy-Riemann equation asks $v_y = u_x = 2 - 2y$, so $v = 2y - y^2 + g(x)$. The second asks $v_x = g'(x) = -u_y = 2x$, so $g = x^2 + C$, and $v(0) = 0$ gives $C = 0$: $v = x^2 - y^2 + 2y$.

(b) $iz^2 = i(x^2 - y^2) - 2xy$ and $2z = 2x + 2iy$, so $iz^2 + 2z = (2x - 2xy) + i(x^2 - y^2 + 2y) = u + iv$.

(c) By @eq:anf-field the field has the size $|f'|$, and $f' = 2iz + 2$ is zero at $z = i$. Check: $\nabla u = (2 - 2y, -2x)$ is zero at $(0, 1)$.

(d) $\nabla^2(x^2 + y^2) = 2 + 2 = 4$, so $u$ is not harmonic, and by @eq:anf-laplace it is not the real part of an analytic function. The attempt fails as well: $v_y = u_x = 2x$ gives $v = 2xy + g(x)$, and then $v_x = 2y + g'(x)$ would have to equal $-u_y = -2y$, which needs $g'(x) = -4y$, but $g$ cannot depend on $y$.
:::

::: answer exr:anf-two-wires
(a) $\Phi = -(\lambda/2\pi\varepsilon_0)\ln(z^2 - a^2)$. (b) $\Phi'(0) = 0$. (c) Straight up, \qty{719.004}{V/m}. (d) $\Phi' = 0$ at the origin, where the map does not keep angles.
:::

::: solution exr:anf-two-wires
(a) Each wire adds $-K\ln(z \mp a)$ with $K = \lambda/(2\pi\varepsilon_0) = \qty{35.9502}{V}$, and the logarithms add: $\Phi = -K\ln(z + a) - K\ln(z - a) = -K\ln(z^2 - a^2)$.

(b) $\Phi' = -2Kz/(z^2 - a^2)$, which is zero at $z = 0$. The two wires push a test charge at the midpoint equally hard in opposite directions.

(c) At $z = ia$, $z^2 - a^2 = -2a^2$ and $\Phi' = -2K(ia)/(-2a^2) = iK/a$. By @eq:anf-field, $E_x + iE_y = -\overline{iK/a} = iK/a$: the field points straight up, with the size $K/a = \qty{35.9502}{V}/\qty{0.050}{m} = \qty{719.004}{V/m}$. Check: each wire is $\sqrt{2}\,a = \qty{0.070711}{m}$ from $ia$ and gives $K/(\sqrt{2}\,a) = \qty{508.4129}{V/m}$, pointing away from it along $(\pm 1, 1)/\sqrt{2}$. The $x$ parts cancel and the $y$ parts add to $2 \times 508.4129/\sqrt{2} = \qty{719.004}{V/m}$.

(d) @eq:anf-orthogonal says that the level curves cross at right angles where the gradients are not zero, and the gradients have the size $|\Phi'|$, which is zero at the origin. Near the origin, $\ln(z^2 - a^2) = \ln(-a^2) + \ln(1 - z^2/a^2) \approx \ln(-a^2) - z^2/a^2$, so $\Phi \approx \text{const} + Kz^2/a^2$: the potential looks like $z^2$, which doubles angles at its zero. Its level curves through the origin are the lines $y = \pm x$, and its field lines there are the axes, as in @fig:anf-harmonic-pair.
:::

::: answer exr:anf-flux-jump
(a) $(\lambda/\pi\varepsilon_0)\arctan(b/a)$. (b) The same, from $\int_0^b 2aK/(y^2 + a^2)\,\mathrm{d}y$. (c) A quarter, $\lambda/(4\varepsilon_0) = \qty{56.4705}{V}$, and all of it.
:::

::: hint exr:anf-flux-jump
Go up the axis from $0$ to $ib$, so that $+x$ is on your right, and use the flux $\psi(\text{start}) - \psi(\text{end})$ of @sec:anf-potentials. At $z = iy$ the angle of $z + a$ is $\arctan(y/a)$ and the angle of $z - a$ is $\pi - \arctan(y/a)$. For (b), put $z = iy$ into the $\Phi'$ of @ex:anf-line-pair.
:::

::: solution exr:anf-flux-jump
(a) With $K = \lambda/(2\pi\varepsilon_0)$, $\psi = K\bigl(\arg(z - a) - \arg(z + a)\bigr)$. At $0$, $\arg(-a) = \pi$ and $\arg(a) = 0$, so $\psi(0) = K\pi$. At $ib$, $\arg(ib - a) = \pi - \arctan(b/a)$ and $\arg(ib + a) = \arctan(b/a)$, so $\psi(ib) = K\bigl(\pi - 2\arctan(b/a)\bigr)$. Going up from $0$ to $ib$, the $+x$ side is on the right, so the flux in the $+x$ direction is $\psi(0) - \psi(ib) = 2K\arctan(b/a) = (\lambda/\pi\varepsilon_0)\arctan(b/a)$.

(b) On the axis $z = iy$, $\Phi' = 2aK/(z^2 - a^2) = -2aK/(y^2 + a^2)$, a real number, so by @eq:anf-field $E_x = 2aK/(y^2 + a^2)$ and $E_y = 0$. The flux per unit length is
$$ \int_0^b \frac{2aK}{y^2 + a^2}\,\mathrm{d}y = 2K\arctan\frac{b}{a} , $$
as in (a).

(c) For $b = a$, $\arctan 1 = \pi/4$ and the flux is $K\pi/2 = \lambda/(4\varepsilon_0)$, a quarter of $\lambda/\varepsilon_0$: $\qty{2.0e-9}{C/m}/(4 \times \const{epsilon_0}) = \qty{56.4705}{V}$. For $b \to \infty$ the flux is $K\pi = \lambda/(2\varepsilon_0)$, and the lower half of the axis carries the same by symmetry, so the whole axis carries $\lambda/\varepsilon_0$: every field line that leaves the positive line crosses the axis once on its way to the negative line or, for the line along the negative real axis, far out.
:::

::: answer exr:anf-polar-cr
(a) $u_r = v_\theta/r$, $v_r = -u_\theta/r$, $f' = e^{-i\theta}(u_r + iv_r)$. (b) $u_r = 1/r = v_\theta/r$, $v_r = 0 = -u_\theta/r$, $(\ln z)' = e^{-i\theta}/r = 1/z$. (c) $(\sqrt{z})' = 1/(2\sqrt{z})$.
:::

::: hint exr:anf-polar-cr
By the chain rule in two variables (math3:N2), with $x = r\cos\theta$ and $y = r\sin\theta$: $u_r = u_x\cos\theta + u_y\sin\theta$ and $u_\theta = r(-u_x\sin\theta + u_y\cos\theta)$, and the same for $v$. Replace $v_x$ and $v_y$ by the Cartesian equations.
:::

::: solution exr:anf-polar-cr
(a) Write $c = \cos\theta$ and $s = \sin\theta$. By the chain rule, $u_r = u_x c + u_y s$ and $v_\theta = r(-v_x s + v_y c)$. With $v_x = -u_y$ and $v_y = u_x$, $v_\theta = r(u_y s + u_x c) = r u_r$. In the same way $v_r = v_x c + v_y s = -u_y c + u_x s$ and $u_\theta = r(-u_x s + u_y c) = -r v_r$. For the derivative, $u_r + iv_r = (u_x c + u_y s) + i(v_x c + v_y s) = (u_x c - v_x s) + i(v_x c + u_x s) = (u_x + iv_x)(c + is)$, so $f' = u_x + iv_x = e^{-i\theta}(u_r + iv_r)$.

(b) For $\ln z$, $u = \ln r$ and $v = \theta$ off the cut. Then $u_r = 1/r$ and $v_\theta/r = 1/r$; $v_r = 0$ and $-u_\theta/r = 0$. Both equations hold, with continuous partial derivatives off the cut and away from $0$, so $\ln z$ is analytic there, and $(\ln z)' = e^{-i\theta}(1/r) = 1/(re^{i\theta}) = 1/z$.

(c) For $\sqrt{z}$, $u = \sqrt{r}\cos(\theta/2)$ and $v = \sqrt{r}\sin(\theta/2)$. Then $u_r = \cos(\theta/2)/(2\sqrt{r})$ and $v_\theta/r = \sqrt{r}\cos(\theta/2)/(2r)$, the same; $v_r = \sin(\theta/2)/(2\sqrt{r})$ and $-u_\theta/r = \sqrt{r}\sin(\theta/2)/(2r)$, the same. So $\sqrt{z}$ is analytic off its cut, and $(\sqrt{z})' = e^{-i\theta}\,e^{i\theta/2}/(2\sqrt{r}) = e^{-i\theta/2}/(2\sqrt{r}) = 1/(2\sqrt{z})$.
:::

::: answer exr:anf-half-body
(a) $\Phi = Uz + (m/2\pi)\ln z$, with the stagnation point at $z = -m/(2\pi U) = \qty{-1.59155}{cm}$. (b) $\psi = m/2 = \qty{0.010}{m^2/s}$ on the upper half of the wall, and $-m/2$ on the lower half. (c) \qty{2.50}{cm} at $x = 0$, and the width $m/U = \qty{10.0}{cm}$ far downstream.
:::

::: solution exr:anf-half-body
(a) $\Phi' = U + m/(2\pi z)$ is zero at $z = -m/(2\pi U) = -\qty{0.020}{m^2/s}/(2\pi \times \qty{0.20}{m/s}) = \qty{-0.0159155}{m}$, on the axis upstream of the source.

(b) $\psi = Uy + m\theta/2\pi$. At the stagnation point $y = 0$ and $\theta = \pi$, so $\psi = m/2$. Below the axis the principal angle is close to $-\pi$, so the lower half of the same wall has $\psi = -m/2$: the jump $m$ across the cut is the volume that the source puts out.

(c) At $x = 0$ on the upper wall, $\theta = \pi/2$ and $Uy + m/4 = m/2$, so $y = m/(4U) = \qty{0.0250}{m}$. Far downstream $\theta \to 0$ and $Uy = m/2$, so $y = m/(2U) = \qty{0.050}{m}$ and the width is $m/U = \qty{0.100}{m}$, twice the width at $x = 0$. Check: far downstream all the volume $m$ of the source moves inside the body at the speed $U$, and $U \times m/U = m$.
:::

::: answer exr:anf-lift
(a) $\Phi' = ie^{-i\theta}\bigl(2U\sin\theta + \Gamma/(2\pi a)\bigr)$ on the wall. (b) $p = p_\infty + \tfrac{1}{2}\rho U^2 - \tfrac{1}{2}\rho\bigl(2U\sin\theta + \Gamma/(2\pi a)\bigr)^2$. (c) $F_x = 0$, $F_y = \rho U\Gamma$. (d) \qty{37.6991}{N/m}, upward.
:::

::: hint exr:anf-lift
In (c) the terms of $p$ that do not depend on $\theta$ or that hold $\sin^2\theta$ give nothing; only the term in $\sin\theta$ survives, and $\int_0^{2\pi}\sin^2\theta\,\mathrm{d}\theta = \pi$.
:::

::: solution exr:anf-lift
(a) $\Phi' = U(1 - a^2/z^2) + i\Gamma/(2\pi z)$. At $z = ae^{i\theta}$, $U(1 - e^{-2i\theta}) = 2iUe^{-i\theta}\sin\theta$ and $i\Gamma/(2\pi a e^{i\theta}) = ie^{-i\theta}\,\Gamma/(2\pi a)$. The sum is $ie^{-i\theta}\bigl(2U\sin\theta + \Gamma/(2\pi a)\bigr)$, of size $q = |2U\sin\theta + \Gamma/(2\pi a)|$.

(b) By @eq:anf-pressure, $p = p_\infty + \tfrac{1}{2}\rho U^2 - \tfrac{1}{2}\rho q^2$, with $q^2 = 4U^2\sin^2\theta + 2U\Gamma\sin\theta/(\pi a) + \Gamma^2/(4\pi^2 a^2)$.

(c) $F_x = -a\int_0^{2\pi} p\cos\theta\,\mathrm{d}\theta$. The terms of $p$ are a constant, a multiple of $\sin^2\theta$ and a multiple of $\sin\theta$; times $\cos\theta$ each integrates to zero over a full turn, so $F_x = 0$. For $F_y = -a\int_0^{2\pi} p\sin\theta\,\mathrm{d}\theta$, the constant and the $\sin^3\theta$ terms integrate to zero, and the remaining term gives
$$ F_y = -a\int_0^{2\pi}\Bigl(-\frac{\rho U\Gamma}{\pi a}\sin\theta\Bigr)\sin\theta\,\mathrm{d}\theta = \frac{\rho U\Gamma}{\pi} \times \pi = \rho U\Gamma . $$

(d) $\Gamma = 2\pi \times \qty{10}{m/s} \times \qty{0.050}{m} = \qty{3.14159}{m^2/s}$, and $F_y = \qty{1.20}{kg/m^3} \times \qty{10}{m/s} \times \qty{3.14159}{m^2/s} = \qty{37.6991}{N/m}$. The force is upward, toward the side where the liquid moves faster.
:::

::: answer exr:anf-outside-corner
(a) $\psi = As^{2/3}\sin(2\theta/3)$, which is zero at $\theta = 0$ and $\theta = 270^\circ$. (b) \qty{1.07722}{m/s} and \qty{2.32079}{m/s}. (c) \qty{2568.04}{Pa}.
:::

::: solution exr:anf-outside-corner
(a) $z^{2/3} = s^{2/3}e^{2i\theta/3}$, so $\psi = As^{2/3}\sin(2\theta/3)$. It is zero at $\theta = 0$ and at $\theta = 3\pi/2$, where $2\theta/3 = \pi$, so both walls are streamlines.

(b) The speed is $|\Phi'| = \tfrac{2}{3}A s^{-1/3}$, in proportion to $s^{-1/3}$. Going ten times closer multiplies it by $10^{1/3} = 2.15443$: \qty{1.07722}{m/s} at \qty{1.0}{mm} and $0.50 \times 10^{2/3} = \qty{2.32079}{m/s}$ at \qty{0.10}{mm}.

(c) By Bernoulli's law the pressure is lower by $\tfrac{1}{2}\rho(q_2^2 - q_1^2) = 500 \times (5.38609 - 0.25)\,\unit{Pa} = \qty{2568.04}{Pa}$. Past the corner the liquid slows down again, and the pressure rises along the wall. The layer next to the wall, slowed by the viscosity that the ideal flow leaves out, cannot climb this rise of pressure; it stops and leaves the wall, as behind the cylinder of @sec:anf-flows.
:::

::: answer exr:anf-joukowski-ellipse
(a) The ellipse with the half-axes \qty{2.05}{cm} along $u$ and \qty{0.45}{cm} along $v$. (b) $2U/1.64 = 1.21951U$.
:::

::: solution exr:anf-joukowski-ellipse
(a) On the circle $z = 1.25e^{i\theta}$ in \unit{cm}, $w = 1.25e^{i\theta} + 0.8e^{-i\theta} = 2.05\cos\theta + 0.45i\sin\theta$: an ellipse with the half-axes \qty{2.05}{cm} and \qty{0.45}{cm}.

(b) The speed in the $w$ plane is $|\mathrm{d}\Phi/\mathrm{d}w| = |\Phi'(z)|/|w'(z)|$. The top of the ellipse, $w = 0.45i$, is the image of $z = 1.25i$. There $\Phi'(z) = U(1 - R^2/z^2) = 2U$ and $w'(z) = 1 - a^2/z^2 = 1 + 0.64 = 1.64$, so the speed is $2U/1.64 = 1.21951U$. Far away $w \approx z$, so the stream has the speed $U$ in both planes. Check: the thin ellipse speeds the stream up by $1 + 0.45/2.05 = 1.21951$, the result for an ellipse along the stream, and less than the factor $2$ of a cylinder.
:::

::: answer exr:anf-coax-field
(a) $E(a) = V/\bigl(a\ln(b/a)\bigr)$. (b) $a = b/e$. (c) $eV/b = \qty{1.84917}{MV/m}$ at $a = \qty{0.540783}{mm}$, against \qty{1.87724}{MV/m} for $a = \qty{0.45}{mm}$, \qty{1.5}{\%} more.
:::

::: solution exr:anf-coax-field
(a) Between the conductors $E = \lambda/(2\pi\varepsilon_0\varepsilon_\mathrm{r}s)$, and @eq:anf-coax gives $\lambda/(2\pi\varepsilon_0\varepsilon_\mathrm{r}) = V/\ln(b/a)$, so $E(s) = V/\bigl(s\ln(b/a)\bigr)$, and at the inner surface $E(a) = V/\bigl(a\ln(b/a)\bigr)$.

(b) The field is least where $g(a) = a\ln(b/a)$ is largest. $g'(a) = \ln(b/a) - 1 = 0$ at $a = b/e$, where $g = b/e$ and $E = eV/b$. A thinner inner conductor has a larger curvature, and a thicker one leaves a smaller gap; $b/e$ balances the two.

(c) $E_\mathrm{min} = e \times \qty{1000}{V}/\qty{1.47e-3}{m} = \qty{1.84917e6}{V/m}$ at $a = \qty{0.540783}{mm}$. With $a = \qty{0.45}{mm}$, $E(a) = \qty{1000}{V}/(\qty{0.45e-3}{m} \times 1.18377) = \qty{1.87724e6}{V/m}$, 1.0152 times the least field. The minimum is flat, so a cable can be built for other reasons near it.
:::

::: answer exr:anf-graphite-current
(a) $R = R_\mathrm{s}\ln(b/a)/2\pi$. (b) $R = \qty{17190.5}{\ohm}$ and $R_\mathrm{s} = \qty{46908.6}{\ohm}$, about \qty{47}{k\ohm} to the two figures of the current. (c) \qty{0.600884}{mA}, about \qty{0.60}{mA}.
:::

::: solution exr:anf-graphite-current
(a) The map $w = \ln z$ sends the ring $a < |z| < b$ onto the rectangle $\ln a < u < \ln b$, $-\pi < v \le \pi$, and the electrodes onto its two long sides, as in @fig:anf-coax. It keeps the voltages and the current through each line between the electrodes, so it keeps the resistance, as it keeps the capacitance in @sec:anf-edges. The rectangle has the length $\ln(b/a)$ along the current and the width $2\pi$, so $R = R_\mathrm{s}\ln(b/a)/2\pi$.

(b) The voltage across the sheet is $V_a - V_b = \qty{7.22}{V}$, so $R = \qty{7.22}{V}/\qty{0.42e-3}{A} = \qty{17190.5}{\ohm}$ and $R_\mathrm{s} = 2\pi R/\ln 10 = \qty{46908.6}{\ohm}$.

(c) With $a = \qty{1.0}{cm}$, $\ln(b/a) = \ln 5$, so the resistance is $R\ln 5/\ln 10 = \qty{17190.5}{\ohm} \times 0.698970 = \qty{12015.6}{\ohm}$, and the current at the same voltage is $I\ln 10/\ln 5 = \qty{0.42}{mA} \times 1.430677 = \qty{0.600884}{mA}$. The larger disc shortens the path, and the current grows by the factor 1.430677.
:::

::: answer exr:anf-strip-charge
(a) $E = \lambda/\bigl(2\pi\varepsilon_0\sqrt{c^2 - x^2}\bigr)$, at right angles to the strip and away from it. (b) $\sigma = \lambda/\bigl(\pi\sqrt{c^2 - x^2}\bigr)$. (c) $\int_{-c}^{c}\sigma\,\mathrm{d}x = \lambda$. (d) \qty{31.8310}{nC/m^2} and \qty{225.644}{nC/m^2}.
:::

::: hint exr:anf-strip-charge
Write $\sqrt{z^2 - c^2} = \sqrt{z - c}\,\sqrt{z + c}$ with principal roots, and use $\sigma = \varepsilon_0|\mathbf{E}|$ on each face.
:::

::: solution exr:anf-strip-charge
(a) At $z = x + i0$ with $|x| < c$, $z - c$ is a negative number approached from above, so $\sqrt{z - c} = i\sqrt{c - x}$, and $\sqrt{z + c} = \sqrt{c + x}$. The product is $i\sqrt{c^2 - x^2}$. With $K = \lambda/(2\pi\varepsilon_0)$, $\Phi' = -K/\sqrt{z^2 - c^2} = iK/\sqrt{c^2 - x^2}$, and by @eq:anf-field $E_x - iE_y = -iK/\sqrt{c^2 - x^2}$: $E_x = 0$ and $E_y = K/\sqrt{c^2 - x^2}$, up and away from the strip. Below the strip the field has the same size and points down.

(b) On each face $\sigma = \varepsilon_0 |\mathbf{E}| = \lambda/\bigl(2\pi\sqrt{c^2 - x^2}\bigr)$, so both faces together carry $\lambda/\bigl(\pi\sqrt{c^2 - x^2}\bigr)$ per unit area.

(c) With $x = c\sin t$, $\int_{-c}^{c}\mathrm{d}x/\sqrt{c^2 - x^2} = \int_{-\pi/2}^{\pi/2}\mathrm{d}t = \pi$, so the charge adds up to $\lambda$.

(d) At the middle, $\lambda/(\pi c) = \qty{1.0e-9}{C/m}/(\pi \times \qty{0.010}{m}) = \qty{3.18310e-8}{C/m^2}$. At \qty{0.10}{mm} from an edge, $c^2 - x^2 = 2cd - d^2 = \qty{1.99e-6}{m^2}$, and $\sigma = \qty{1.0e-9}{C/m}/(\pi \times \qty{1.41067e-3}{m}) = \qty{2.25644e-7}{C/m^2}$, 7.0888 times the value at the middle: the charge crowds at the edges.
:::
