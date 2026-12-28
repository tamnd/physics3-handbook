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

::: answer chk:ham-orbits
1. The turn goes as $h^2$, and the step is 4 times shorter. So the turn is $-0.0150/16 = -9.4 \times 10^{-4}$ rad an orbit.
2. The size $a$ of an orbit is fixed by its energy, $a = -GM/(2E)$. The leapfrog keeps the energy in a narrow band, so $a$ stays right. No quantity that it keeps fixes the direction. The force of the shadow is not exactly $1/r^2$, so $\mathbf{A}$ is not constant. The error of the direction adds up from orbit to orbit, like the phase of the oscillator.
3. Choose each step from both of its ends, so that the rule reads the same backwards. The method is then reversible, which stops the drift on such orbits, but in general it has no shadow Hamiltonian. Or change the time, so that a fixed step in the new time is short near perihelion. Only this second way keeps a shadow, because the step in the new time is fixed.
:::

::: answer chk:ham-reversal
1. The half kick with $-1$ gives $p = -0.75 + 0.5 \times 0.5 = -0.5$. The drift gives $q = 0.5 + 0.5 = 1$. The second half kick gives $p = -0.5 + 0.5 \times 1 = 0$. The step is back at $(1, 0)$.
2. Each pair multiplies the amplitude by $|R(0.5i)|^2 = 0.999790$. After 1000 pairs the factor is $0.999790^{1000} = 0.810$.
3. Each operation rounds its result, so a little of each number is lost. The step back works on the rounded numbers, and cannot recover what was lost.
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

## Orbits

::: answer exr:ham-lrl
(c) $\mathbf{A} = (GMe, 0)$. (d) $r = (\ell^2/GM)/(1 + e\cos\phi)$, an ellipse with the Sun at a focus.
:::

::: hint exr:ham-lrl
For (b), write $\dot r = (q_xp_x + q_yp_y)/r$, put everything over $r^3$, and use $q_x^2 + q_y^2 = r^2$.
:::

::: solution exr:ham-lrl
(a) By the product rule, $\dot \ell = \dot q_xp_y + q_x\dot p_y - \dot q_yp_x - q_y\dot p_x$. Put in the equations of motion. The terms $p_xp_y$ cancel, and so do the terms $GMq_xq_y/r^3$. So $\dot \ell = 0$.

(b) Since $\ell$ is constant, the first term of $A_x$ has the derivative $\dot p_y\ell = -GMq_y(q_xp_y - q_yp_x)/r^3$. The second term $GMq_x/r$ has the derivative $GM(p_x/r - q_x\dot r/r^2)$. With $\dot r = (q_xp_x + q_yp_y)/r$, this is $GM\bigl(p_xr^2 - q_x^2p_x - q_xq_yp_y\bigr)/r^3$.

Subtract the second from the first. The terms $q_xq_yp_y$ cancel, and what is left is $-GMp_x(r^2 - q_x^2 - q_y^2)/r^3$. The bracket is 0, so $dA_x/dt = 0$.

(c) Here $\ell = a(1 - e)v$. So $A_x = v\ell - GM = a(1 - e)v^2 - GM$. The given $v^2$ makes $a(1 - e)v^2 = GM(1 + e)$, so $A_x = GMe$. Both terms of $A_y$ contain $p_x = 0$ or $q_y = 0$, so $A_y = 0$. The vector points along $\mathbf{q}$, to the perihelion, and has the length $GMe$.

(d) $\mathbf{A} \cdot \mathbf{q} = \ell(q_xp_y - q_yp_x) - GM(q_x^2 + q_y^2)/r = \ell^2 - GMr$. The left side is also $GMe\,r\cos\phi$. So $r(GM + GMe\cos\phi) = \ell^2$, which gives the orbit. Its smallest $r$ is at $\phi = 0$, so $\mathbf{A}$ points to the perihelion.
:::

::: answer exr:ham-earth-step
(a) $C = 61.33$ rad. (b) $-6.13 \times 10^{-5}$ rad an orbit. (c) About 35 600 steps a year. (d) On the shape only.
:::

::: solution exr:ham-earth-step
(a) $C = 3.7432 \times 10^{-3} \times 128^2 = 61.33$ rad. The rows with 32 and 64 steps give 59.80 and 61.62, so the law $C/n^2$ holds well only from about 64 steps on.

(b) $61.33/1000^2 = 6.13 \times 10^{-5}$ rad an orbit, backward. That is 0.0035 degrees.

(c) A century holds 100 orbits of the Earth. One arcsecond a century is $4.848 \times 10^{-6}/100 = 4.848 \times 10^{-8}$ rad an orbit. So $n^2 \ge 61.33/(4.848 \times 10^{-8}) = 1.265 \times 10^9$, and $n \ge 35\,567$. About 35 600 steps a year are needed.

(d) Measure lengths in units of $a$ and times in units of the period. Then every orbit with the same $e$ obeys the same equations, and the same number of steps an orbit makes the same error. So $C$ depends on $e$ only. It is 61.33 for the Earth, with $e = 0.0167$, and 71.32 for Mercury, with $e = 0.2056$.
:::

::: answer exr:ham-adaptive-cost
(a) $1.0 \times 10^{-7}$ an orbit, so after about 58 000 orbits. (b) 16.2, order 2. (c) 65. (d) The fixed step, or a step that changes in a reversible way or through a change of time.
:::

::: solution exr:ham-adaptive-cost
(a) The error of the step from $r$ is $9.99 \times 10^{-5}$ after 1000 orbits. It grows by about $1.0 \times 10^{-7}$ an orbit. It reaches the $5.76 \times 10^{-3}$ of the fixed step after $5.76 \times 10^{-3}/(9.99 \times 10^{-8}) \approx 58\,000$ orbits. That is four times as many orbits as with 1000 steps. A shorter step puts the crossing off, but does not remove it.

(b) $9.33 \times 10^{-2}/5.76 \times 10^{-3} = 16.2$. The step is 4 times shorter and the error 16 times smaller, as for a method of order 2.

(c) The growth per orbit falls from $6.52 \times 10^{-6}$ to $9.99 \times 10^{-8}$, by the factor 65. That is close to $4^3 = 64$.

(d) With 4000 steps an orbit, the step from $r$ drifts by about $1.0 \times 10^{-7} \times 10^6 = 0.1$ in a million orbits. The fixed step stays at $5.76 \times 10^{-3}$, 17 times smaller. The fixed step wins. Better still is a step that is short at perihelion and does not drift, as at the end of @sec:ham-orbits. A step chosen from both ends keeps the method reversible, which stops the drift on such orbits, though it gives no shadow Hamiltonian in general. A change of time, with a fixed step in the new time, does keep a shadow.
:::

## Time reversal

::: answer exr:ham-reverse-euler
(a) $(1 + h^2)$ times the unit matrix. (b) The product is $\begin{pmatrix} 1 - h^2 + h^4 & -h^3 \\ -h^3 & 1 + h^2 \end{pmatrix}$, not the unit matrix.
:::

::: solution exr:ham-reverse-euler
(a) $E(-h)E(h) = \begin{pmatrix} 1 & -h \\ h & 1 \end{pmatrix}\begin{pmatrix} 1 & h \\ -h & 1 \end{pmatrix} = \begin{pmatrix} 1 + h^2 & 0 \\ 0 & 1 + h^2 \end{pmatrix}$. A step forward and a step back multiply both $q$ and $p$ by $1 + h^2$. So the state ends $1 + h^2$ times as far from the origin.

(b) On the oscillator, symplectic Euler has the matrix $S(h) = \begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$. Multiply $S(-h)S(h)$. The result has $1 - h^2 + h^4$ and $1 + h^2$ on its diagonal and $-h^3$ off it. With $h = 0.5$ from $(1, 0)$, the run ends at $(0.8125, -0.125)$.

(c) The kick and drift give $p' = p + h\,a(q)$ and $q' = q + h\,p'$. The drift with $-h$ gives $q' - h\,p' = q$. The kick with $-h$ then gives $p' - h\,a(q) = p$. Each stage undoes the last stage before it, in the opposite order. No property of $a$ was used, so this holds for any system.

(d) The kick and drift with $h/2$ give $p_1 = p + \tfrac{h}{2}a(q)$ and $q_1 = q + \tfrac{h}{2}p_1$. The drift with $h/2$ gives $q + h\,p_1$. The kick with $h/2$ gives $p_1 + \tfrac{h}{2}a(q + h\,p_1)$. These are the three lines of @eq:ham-leapfrog: a half kick, a whole drift and a half kick. So the leapfrog is symplectic Euler for half a step, followed by its reverse for half a step.
:::

::: answer exr:ham-rk4-return
(a) $4.4 \times 10^{-5}$ for $T = 10$ and $4.4 \times 10^{-3}$ for $T = 1000$. (b) The run to $T = 10$ agrees in size; the run to $T = 1000$ misses 130 times as far.
:::

::: solution exr:ham-rk4-return
(a) With $h = 0.2$, $|R(0.2i)|^2 = 1 - 8.889 \times 10^{-7} + 4.4 \times 10^{-9} = 1 - 8.844 \times 10^{-7}$. A run to $T = 10$ and back takes 50 pairs of steps. It multiplies the state by $(1 - 8.844 \times 10^{-7})^{50} = 0.999956$, so the end is $4.4 \times 10^{-5}$ from the start. A run to $T = 1000$ takes 5000 pairs. The factor is 0.995588, and the end is $4.4 \times 10^{-3}$ from the start.

(b) For $T = 10$ the pendulum misses by $8.7 \times 10^{-5}$, of the same size. For $T = 1000$ it misses by 0.59, about 130 times as far as the oscillator.

(c) $R(-ih)R(ih) = |R(ih)|^2$ is a positive real number. So a run forward and back multiplies the state of the oscillator by a number, and does not turn it. The period of the oscillator does not depend on its amplitude. The period of the pendulum does depend on its energy. RK4 changes that energy on the way out, so the run back goes at a different pace. The phase lost on the way out is not won back, and the end lies along the curve from the start.
:::

## The lab

::: answer exr:ham-lab-series
(a) 2.0025 s and 2.0397 s, short by 2.2 and 0.36 percent. (b) 0.40 rad, or 22.9 degrees.
:::

::: solution exr:ham-lab-series
(a) $T_0 = 2\pi\sqrt{0.75/9.81} = 1.7373$ s, and $\theta_0 = 1.5629$ rad. The second term is $\theta_0^2/16 = 0.1527$, so two terms give $1.1527 \times 1.7373 = 2.0025$ s. The third term is $11\theta_0^4/3072 = 0.0214$, and three terms give 2.0397 s. The leapfrog gives 2.0470 s. The two sums are short by 2.2 percent and 0.36 percent.

(b) The formula for small swings is 1 percent short when $\theta_0^2/16 = 0.01$. Then $\theta_0 = 0.40$ rad, or 22.9 degrees. The exact period gives 22.8 degrees.

(c) At 90 degrees the series needs many terms. Even with three terms, it is 7 ms short, nine times the spread of 0.82 ms between the measured and the leapfrog periods. Near 180 degrees the period grows without bound, and the series fails. The leapfrog with $h = 0.001$ gives the period at any amplitude to about $4 \times 10^{-8}$ of itself.
:::

::: answer exr:ham-lab-size
(a) 2.5 mm. (b) 0.17 percent, or 3.4 ms. (c) It is about 85 standard errors, so it would show.
:::

::: solution exr:ham-lab-size
(a) $I/(mL) = b^2/(12L) = 0.15^2/(12 \times 0.75) = 0.0025$ m, or 2.5 mm.

(b) The period goes as $\sqrt L$. So a small extra length $\Delta L$ lengthens it by the fraction $\Delta L/(2L) = 0.0025/1.5 = 0.0017$. A period of 2.047 s grows by 3.4 ms.

(c) $3.4/0.04 \approx 85$. Every measured period would be about 3.4 ms longer than the leapfrog. The mean difference would then lie about 85 standard errors from 0, so it would show.

(d) Use the length $L + I/(mL)$ in $\omega_0 = \sqrt{g/L}$. Or find the effective length from the record itself, by choosing the length that makes the mean difference 0.
:::
