---
title: Solutions
---

## Check yourself

::: answer chk:ham-ready
1. $E = (0 + 1)/2 = 1/2$. The point moves round the circle of radius 1 about the origin.
2. The step gives $q = 1$ and $\dot q = -0.1$. So $q^2 + \dot q^2 = 1.01$, larger by the factor $1 + h^2 = 1.01$.
3. $|1 \times 1 - 0.5 \times (-0.5)| = 1.25$.
4. $E = -4\pi^2/2 = -2\pi^2 = -19.74\ \mathrm{au^2/yr^2}$.
:::

::: answer chk:ham-phase-space
1. $\dot q = \partial H/\partial p = p$ and $\dot p = -\partial H/\partial q = -q^3$.
2. 0.2. By Liouville's theorem the patch keeps its area, though its shape changes.
3. The determinant is $1 + h^2\cos q$. At $q = 0$ it is $1.04$, and at $q = \pi$ it is $0.96$.
:::

::: answer chk:ham-leapfrog
1. The half kick gives $p = -0.25$, the drift $q = 0.875$, and the second half kick $p = -0.25 - 0.25 \times 0.875 = -0.46875$. Then $q^2 + p^2 = 0.765625 + 0.219727 = 0.98535$.
2. 1001: one before the first step, and one in each step.
3. $h < 2/\omega = 0.2$ s.
:::

::: answer chk:ham-energy
1. Here $\omega h = 2\pi/32 = 0.196$, and $\omega^2h^2/4 = 0.00964$, about 0.96 percent.
2. Each step loses $h^6/72 - h^8/576 = 8.84 \times 10^{-7}$ of the energy. A period has $2\pi/0.2 = 31.4$ steps, so it loses $2.78 \times 10^{-5}$.
3. It keeps $\tilde H = p^2/2 + (1 - h^2/4)\,q^2/2$ of @eq:ham-shadow-osc. It does not keep $H$, which moves within its band. It does not keep the phase either: the computed oscillator runs fast.
:::

## Phase space

::: answer exr:ham-predict-check
(a) 1.85, by the stretch of areas. (b) 45 percent. (c) Between 0.997590 and 1 of its start. (d) It stays the same.
:::

::: solution exr:ham-predict-check
(a) With $h = 2\pi/64$, $(1 + h^2)^{64} = 1.84762$. The matrix of Euler's step has the determinant $1 + h^2$, so the step stretches every area by that factor. For the oscillator the energy is proportional to the area inside the circle of the state, so it grows with it.

(b) The test gives 0.451617. Each step multiplies the energy by $|R(ih)|^2 = 1 - 1.24 \times 10^{-8}$. The factor is the same at every step and below 1, so the losses multiply up. Nothing in the step gives the energy back.

(c) The leapfrog keeps $\tilde H$ exactly, and @eq:ham-band holds $H$ between $\tilde H$ and $\tilde H/(1 - h^2/4)$. The run starts at the top of that band, so $H/H_0$ stays between 0.997590 and 1 for all million periods.

(d) By Liouville's theorem the area is kept. In @fig:ham-phase the disk of area 0.38485 is drawn out into a thin arc by $t = 19$. The polygon of 720 states on its edge keeps its area 0.38484 to within 0.00001.
:::

::: answer exr:ham-hamilton-check
(a) $\dot z = p/m$ and $\dot p = -mg$. (b) $p = p_0 - mgt$ and $z = z_0 + p_0t/m - \tfrac12 gt^2$. (c) Parabolas. (d) The matrix $\begin{pmatrix} 1 & t/m \\ 0 & 1 \end{pmatrix}$ has the determinant 1.
:::

::: solution exr:ham-hamilton-check
(a) $\partial H/\partial p = p/m$ and $-\partial H/\partial z = -mg$. Then $m\ddot z = \dot p = -mg$, which is Newton's second law with the weight.

(b) $\dot p = -mg$ is constant, so $p = p_0 - mgt$. Then $\dot z = p_0/m - gt$, and $z = z_0 + p_0t/m - \tfrac12 gt^2$.

(c) On a curve $H = E$, $z = E/(mg) - p^2/(2m^2g)$. Each curve is a parabola, highest at $p = 0$, where the ball turns.

(d) The map is $(z, p) = \begin{pmatrix} 1 & t/m \\ 0 & 1 \end{pmatrix}(z_0, p_0) + \bigl(-\tfrac12 gt^2,\ -mgt\bigr)$. The shift moves every point by the same amount and does not change areas. The matrix is a shear with the determinant $1 \times 1 - 0 = 1$. So the map keeps areas, as Liouville's theorem says.
:::

::: answer exr:ham-friction
(a) $\dot q = p$ and $\dot p = -q - \gamma p$. (b) $-\gamma$. (d) $\ln 2/\gamma = 6.93$. (e) No.
:::

::: solution exr:ham-friction
(b) The divergence is $\partial\dot q/\partial q + \partial\dot p/\partial p = 0 + (-\gamma) = -\gamma$.

(c) In a short time $\delta t$, $(q, p)$ goes to $\bigl(q + p\,\delta t,\ p - (q + \gamma p)\,\delta t\bigr)$. The matrix of derivatives is $\begin{pmatrix} 1 & \delta t \\ -\delta t & 1 - \gamma\,\delta t \end{pmatrix}$. Its determinant is $1 - \gamma\,\delta t + \delta t^2$, that is $1 - \gamma\,\delta t$ up to $\delta t^2$. Over a time $t$ the area changes by $(1 - \gamma\,\delta t)^{t/\delta t}$, which tends to $e^{-\gamma t}$.

(d) $e^{-0.1t} = 1/2$ gives $t = \ln 2/0.1 = 6.93$, in the units of time of the oscillator.

(e) Every $H(q, p)$ with continuous second derivatives gives a flow of zero divergence, as in @sec:ham-phase-space. This flow has the divergence $-\gamma$, so no such $H$ with $p = \dot q$ produces it.
:::

::: answer exr:ham-euler-area
(b) $n = 3968$. (c) 62 times as many.
:::

::: solution exr:ham-euler-area
(a) One period is $2\pi$, so $h = 2\pi/n$ and $h^2 = 4\pi^2/n^2$. The $n$ steps multiply the energy by $(1 + 4\pi^2/n^2)^n$.

(b) Take the logarithm. For large $n$, $n\ln(1 + 4\pi^2/n^2) \approx 4\pi^2/n$. A gain below 1 percent needs $4\pi^2/n < \ln 1.01 = 0.0099503$, so $n > 39.478/0.0099503 = 3967.5$. The exact factor confirms it: 1.0100014 for $n = 3967$ and 1.0099988 for $n = 3968$.

(c) $3968/64 = 62$. And this is for one period only: over ten periods, Euler's method with 3968 steps a period still gains $1.01^{10} - 1 = 10.5$ percent.
:::

## The leapfrog

::: answer exr:ham-symplectic-matrix
(b) An ellipse close to the unit circle, with its axes along $q = \pm p$. (c) Stable for $0 < h < 2$. (d) $(0.75, -0.5)$, $(0.3125, -0.875)$ and $(-0.203125, -1.03125)$, each with $K = 1$.
:::

::: solution exr:ham-symplectic-matrix
(a) One step gives $q' = (1 - h^2)q + hp$ and $p' = -hq + p$. Expand $q'^2 + p'^2 - hq'p'$ and collect the terms:

- in $q^2$: $(1 - h^2)^2 + h^2 + h^2(1 - h^2) = 1$;
- in $qp$: $2h(1 - h^2) - 2h - h(1 - 2h^2) = -h$;
- in $p^2$: $h^2 + 1 - h^2 = 1$.

So $K' = q^2 - hqp + p^2 = K$.

(b) $K = 1$ is a quadratic curve with a small cross term, an ellipse. On the line $q = p$ it reaches the distance $1/\sqrt{1 - h/2}$ from the origin, and on $q = -p$ the distance $1/\sqrt{1 + h/2}$.

(c) The trace is $2 - h^2$ and the determinant 1, as for the leapfrog. The eigenvalues lie on the unit circle when $|2 - h^2| < 2$, that is $0 < h < 2$.

(d) The steps give:

- $p = -0.5$, $q = 0.75$, and $K = 0.5625 + 0.25 + 0.1875 = 1$;
- $p = -0.875$, $q = 0.3125$, and $K = 0.09765625 + 0.765625 + 0.13671875 = 1$;
- $p = -1.03125$, $q = -0.203125$, and $K = 0.041259765625 + 1.0634765625 - 0.104736328125 = 1$.
:::

::: answer exr:ham-verlet-stormer
(c) Subtract the two expressions for $q_{n\pm1}$. (d) The first equation of @eq:ham-velocity-verlet: $q_1 = q_0 + hp_0 + \tfrac{h^2}{2}a(q_0)$.
:::

::: solution exr:ham-verlet-stormer
(a) Put $p_{n+1/2} = p_n + \tfrac{h}{2}a(q_n)$ into the drift: $q_{n+1} = q_n + hp_n + \tfrac{h^2}{2}a(q_n)$. Add the two half kicks: $p_{n+1} = p_n + \tfrac{h}{2}\bigl(a(q_n) + a(q_{n+1})\bigr)$.

(b) With $-h$, the half kick gives $p_n - \tfrac{h}{2}a(q_n)$, which is $p_{n-1/2}$. The drift gives $q_n - h\,p_{n-1/2} = q_{n-1}$. In terms of $p_n$, this is $q_n - hp_n + \tfrac{h^2}{2}a(q_n)$.

(c) Subtract (b) from the first equation of @eq:ham-velocity-verlet. The terms in $h^2$ cancel, and $q_{n+1} - q_{n-1} = 2hp_n$.

(d) The first equation of @eq:ham-velocity-verlet, with $n = 0$.
:::

::: answer exr:ham-leapfrog-order
(b) $q_1 = 1 - h^2/2$ is off by $-h^4/24$, and $p_1 = -h + h^3/4$ by $h^3/12$. (c) 46.6 periods. (d) As $h^2$.
:::

::: solution exr:ham-leapfrog-order
(a) $q(t \pm h) = q \pm h\dot q + \tfrac12 h^2\ddot q \pm \tfrac16 h^3\dddot q + \tfrac{1}{24}h^4q^{(4)} \pm \dots$. In the sum the odd terms cancel, which leaves $2q + h^2\ddot q + \tfrac{1}{12}h^4q^{(4)} + O(h^6)$. Subtract $2q$.

(b) The first column of @eq:ham-leapfrog-matrix gives $q_1 = 1 - h^2/2$ and $p_1 = -h + h^3/4$. The exact values are $\cos h = 1 - h^2/2 + h^4/24 - \dots$ and $-\sin h = -h + h^3/6 - \dots$. So $q_1$ is off by $-h^4/24$ and $p_1$ by $h^3/4 - h^3/6 = h^3/12$. The error of one step is of the order $h^3$. A fixed time takes $1/h$ times as many steps, so the error there is of the order $h^2$.

(c) Each period the leapfrog gains 0.010721 of a period. Half a period takes $0.5/0.010721 = 46.6$ periods.

(d) Each step turns the state by $\theta \approx h + h^3/24$ in place of $h$. A time $T$ takes $T/h$ steps, so the error of the phase is about $Th^2/24$. It goes as $h^2$ and grows in proportion to $T$.
:::

::: answer exr:ham-hexagon
(a) $\begin{pmatrix} 0.5 & 1 \\ -0.75 & 0.5 \end{pmatrix}$. (b) Back at $(1, 0)$. (d) 4.7 percent.
:::

::: solution exr:ham-hexagon
(a) With $h = 1$, $1 - h^2/2 = 0.5$ and $-h(1 - h^2/4) = -0.75$.

(b) The steps go from $(1, 0)$ to $(0.5, -0.75)$, $(-0.5, -0.75)$, $(-1, 0)$, $(-0.5, 0.75)$, $(0.5, 0.75)$ and back to $(1, 0)$. The angle of a step solves $\cos\theta = 1 - h^2/2 = 0.5$, so $\theta = \pi/3$, and six steps make a full turn.

(c) At $(1, 0)$, $\tfrac34 \times 1 + 0 = \tfrac34$. At $(0.5, \pm0.75)$, $\tfrac34 \times 0.25 + 0.5625 = 0.75$. The other points follow by symmetry. With $h = 1$, @eq:ham-shadow-osc gives $2\tilde H = p^2 + \tfrac34 q^2$, so the ellipse is the level curve of the shadow.

(d) The computed period is 6 and the true one $2\pi = 6.2832$. The leapfrog runs $2\pi/6 - 1 = 4.7$ percent fast.
:::

## Energy over long runs

::: answer exr:ham-drift-cost
(b) $n = 205$. (c) 820 forces a period, 12.8 times as many.
:::

::: hint exr:ham-drift-cost
After $N$ steps the energy is $(|R|^2)^N$ of the start. While the fall is small, it is about $N(1 - |R|^2)$. Here $N = 10^6 n$ and $h = 2\pi/n$.
:::

::: solution exr:ham-drift-cost
(a) A million periods take $N = 10^6 n$ steps, each losing $h^6/72 = (2\pi)^6/(72\,n^6)$. While the fall is small, it is $N$ times that, $10^6(2\pi)^6/(72\,n^5)$.

(b) $(2\pi)^6 = 61{,}529$, and $61{,}529/72 = 854.57$. The condition $8.5457 \times 10^8/n^5 \le 0.0024096$ gives $n^5 \ge 3.5465 \times 10^{11}$, so $n \ge 204.2$. The exact factor with the term in $h^8$ agrees. After 204 steps, 0.997584 of the energy is left, a little below the band. After 205 steps, 0.997643 is left. So $n = 205$.

(c) $4 \times 205 = 820$ forces a period, and $820/64 = 12.8$.
:::

::: answer exr:ham-shadow-check
(a) $H + h^2(p^2/12 - q^2/24)$. (d) $\tilde H_0 - H_0 = -h^2/24 = -4.17 \times 10^{-4}$.
:::

::: hint exr:ham-shadow-check
Write $H$ through $\tilde H$ of @eq:ham-shadow-osc, as $H = \tilde H + h^2q^2/8$, and keep the terms up to $h^2$.
:::

::: solution exr:ham-shadow-check
(a) For $V = q^2/2$, $V' = q$ and $V'' = 1$. @eq:ham-shadow gives $H + h^2(p^2/12 - q^2/24)$.

(b) Put in $H = \tilde H + h^2q^2/8$. The result is $\tilde H + h^2(q^2/8 - q^2/24 + p^2/12) = \tilde H + h^2(p^2 + q^2)/12$. The bracket is $2H/12 = H/6$, and $H = \tilde H + O(h^2)$. So the result is $(1 + h^2/6)\tilde H + O(h^4)$.

(c) If $\tilde H$ has the same value after each step, so does any function of $\tilde H$. So a shadow is fixed only up to such a change. $(1 + h^2/6)\tilde H$ has the same level curves as $\tilde H$, and both give the band of @eq:ham-band up to terms in $h^4$.

(d) At $q = \pi/2$ and $p = 0$, the term $V''p^2/12$ is 0 and $V'^2 = \sin^2(\pi/2) = 1$. So $\tilde H_0 - H_0 = -h^2/24 = -0.01/24 = -4.17 \times 10^{-4}$.
:::

::: answer exr:ham-energy-size
(a) 9.02 fs and $\omega h = 0.697$. (b) 0.121, or 12 percent. (c) 2.87 fs. (d) 0.287 fs.
:::

::: solution exr:ham-energy-size
(a) $T = 1/(2.99792458 \times 10^{10} \times 3700)$ s $= 9.015 \times 10^{-15}$ s $= 9.02$ fs. Then $\omega = 2\pi/T = 0.6970\ \mathrm{fs^{-1}}$, and with $h = 1$ fs, $\omega h = 0.697$.

(b) $\omega^2h^2/4 = 0.697^2/4 = 0.121$. The energy of the bond swings by 12 percent of its largest value. By @eq:ham-band this width is exact, not only the first term of a series: the band runs from $\tilde H$ to $\tilde H/(1 - \omega^2h^2/4)$.

(c) $h < 2/\omega = 2.87$ fs. A step of 1 fs is about a third of that.

(d) $\omega^2h^2/4 = 0.01$ needs $\omega h = 0.2$, so $h = 0.2/0.6970 = 0.287$ fs. Simulations of water often hold the length of this bond fixed, so that a slower motion sets the step.
:::
