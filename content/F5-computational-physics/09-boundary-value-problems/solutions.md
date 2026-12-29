---
title: Solutions
---

## Check yourself

::: answer chk:bvp-ready
1. With $p = y'$: $y' = p$ and $p' = -y$.
2. $(1.331 - 2 + 0.729)/0.01 = 6.0$, the same as $f''(1) = 6$. The error term of the second difference has $f''''$, which is zero for a cubic.
3. $f(1) = -1$ and $f(2) = 2$, so $s_2 = 2 - 2 \times (2 - 1)/(2 + 1) = 4/3$.
4. $(2 - \lambda)^2 - 1 = 0$, so $\lambda = 1$ and $\lambda = 3$.
:::

::: answer chk:bvp-shooting
1. Twice the weight doubles $k$, so the sag $kL^2/8$ doubles to 15 m. The catenary gives 15.05 m.
2. The equation of the box is linear in $\psi$. Another starting slope multiplies the whole shot by a constant and leaves its zeros where they are. The cable equation is not linear, and the slope at the start decides where the cable ends.
3. Large and positive: `Example_harmonicShoot` with $\varepsilon = 4$ ends at $+8.4 \times 10^4$. The energy lies between the levels $\varepsilon = 3$ and 5, and the shot crosses the axis twice, once more than the wave function of the level 3.
:::

::: answer chk:bvp-differences
1. $-(2 + q)\theta_1 + \theta_2 = -\theta_\mathrm{b}$ and $2\theta_1 - (2 + q)\theta_2 = 0$. The second gives $\theta_1 = (2 + q)\theta_2/2$. Then $\theta_2 = 2\theta_\mathrm{b}/((2 + q)^2 - 2)$ and $\theta_1 = (2 + q)\theta_\mathrm{b}/((2 + q)^2 - 2)$. For $q \to 0$ both tend to $\theta_\mathrm{b}$, as they should for a pin that loses no heat.
2. Four times the intervals divide an error of order $h^2$ by 16: $6.0 \times 10^{-7}$ K.
3. The condition at the tip gives $\theta_{n+1} = \theta_{n-1}$. Putting that into the last row removes the ghost point, and only $\theta_1$ to $\theta_n$ are left.
:::

::: answer chk:bvp-eigen
1. $h = 1/5$, so $\lambda_1^{(h)} = 100\sin^2(\pi/10) = 9.549$, against $\pi^2 = 9.870$: 3.2 percent low.
2. The pivots are $-0.5$, then $-0.5 - 1/(-0.5) = 1.5$, then $-0.5 - 1/1.5 = -1.17$. Two are negative, and two eigenvalues, 0.59 and 2, lie below 2.5.
3. It lies above the top of the well, so an electron with that energy is not held by the well. The eigenvector is a standing wave between the ends of the grid at $\pm 10$ nm, where the program set $\psi = 0$. It moves when the ends move, as @exr:bvp-well-walls shows.
:::

## Shooting

::: answer exr:bvp-predict-check
(a) Three. (b) By 4. (c) Yes: 1.000000000, 3.000000002, 5.000000007 and 7.000000018.
:::

::: solution exr:bvp-predict-check
(a) The ratios of `Example_box` are 0.993, 0.973 and 0.940 for the three lowest levels, and 0.896 for the fourth, which is 10.4 percent low. So three lie within 10 percent, the third choice. The rest fall further and further below, down to less than half for $k = 10$.

(b) `Example_boxError` prints errors that fall from $-6.69 \times 10^{-2}$ to $-1.84 \times 10^{-2}$ and $-4.83 \times 10^{-3}$ as $N$ goes from 10 to 20 and 40. The step nearly halves each time, and the error falls by close to 4, as @eq:bvp-box-error says.

(c) Yes. The misses grow to millions, but their sign flips at each level, so every level sits in a bracket and bisection closes it. The errors of the nine decimals come from the Runge-Kutta steps, as @exr:bvp-harmonic-steps shows.
:::

::: answer exr:bvp-cable-parabola
(b) $s = -kL/2 = -0.1$. (c) The true slope is 0.17 percent steeper. The first secant step is off by $4.9 \times 10^{-4}$, because the square root bends the miss a little.
:::

::: solution exr:bvp-cable-parabola
(a) With 1 in place of the square root, $y'' = k$. Two integrations with $y(0) = 0$ and $y'(0) = s$ give $y = sx + kx^2/2$, so $m(s) = y(L) = sL + kL^2/2$, a straight line in $s$.

(b) The secant through two points of a straight line is the line itself, so its zero is the zero of $m$: $s = -kL/2$. For $k = 1/1500$ per m and $L = 300$ m that is $-0.1$, the slope of the parabola with the sag 7.5000 m.

(c) The catenary needs $-\sinh(kL/2) = -0.100167$, steeper by 0.17 percent, since $\sinh u = u + u^3/6 + \cdots$. The full miss bends a little away from a straight line, because $\sqrt{1 + y'^2}$ depends on the slope. The first secant step, $-0.10066$, lands $4.9 \times 10^{-4}$ too steep, with a miss of $-0.148$ m. The later steps work on a much shorter piece of the curve, where it is straighter still, and they converge fast.
:::

::: answer exr:bvp-harmonic-steps
(a) 1.0000000000, 3.0000000001, 5.0000000004 and 7.0000000013: the errors fall by about 16. (b) The same nine decimals as before. (c) The Runge-Kutta steps.
:::

::: solution exr:bvp-harmonic-steps
(a) With 2400 steps the levels are 1.0000000000, 3.0000000001, 5.0000000004 and 7.0000000013. The errors of about $2 \times 10^{-9}$, $7 \times 10^{-9}$ and $1.8 \times 10^{-8}$ for the three upper levels fall to $1 \times 10^{-10}$, $4 \times 10^{-10}$ and $1.3 \times 10^{-9}$, by about 16 each, as the order four of Runge-Kutta predicts for half the step.

(b) From $-7$ to 7 with 1400 steps the levels are 1.0000000001, 3.0000000016, 5.0000000068 and 7.0000000182, the same as with 1200 steps from $-6$ to nine decimals. Starting further out does not change them.

(c) So the errors come from the steps, not from the start at a finite distance. The tail that the start leaves out is near $e^{-18}$ of the peak, and it moves the level by about its square, $e^{-36} \approx 2 \times 10^{-16}$, far below these errors. Inside the well the shot oscillates with the wave number $\sqrt{\varepsilon - x^2}$. A higher level has a larger wave number and more turns of the oscillation per step, and the error of each step grows as a high power of the wave number times $h$.
:::

::: answer exr:bvp-half-well
(a) 1.000000000 and 5.000000007. (b) 3.000000002 and 7.000000018. (c) The same levels, with half the steps a shot.
:::

::: solution exr:bvp-half-well
(a) With $\psi(0) = 1$ and $\psi'(0) = 0$ the shot is even, and `Levels` finds the even levels 1.000000000 and 5.000000007. Between them $\psi(6)$ is again of the order of millions, $-1.7 \times 10^6$ at $\varepsilon = 2$.

(b) With $\psi(0) = 0$ and $\psi'(0) = 1$ the shot is odd, and `Levels` finds 3.000000002 and 7.000000018.

(c) Together the two lists are the levels of `Example_harmonicShoot`, digit for digit. Each shot now takes 600 steps instead of 1200, so the work is halved, and each list has only every second level, so neighbouring levels never share a bracket. The price is that you must know the symmetry. A tilted well, like that of the LED, has none.
:::

## Finite differences

::: answer exr:bvp-fin-heat
(b) One-sided: 0.272778, 0.288408 and 0.296242 W. Trapezoid: 0.304194, 0.304116 and 0.304096 W. (c) The one-sided estimate is of order $h$, the trapezoid sum of order $h^2$.
:::

::: solution exr:bvp-fin-heat
(a) The heat through the base is $-kA\,\theta'(0)$. From @eq:bvp-fin-exact, $\theta'(x) = -\theta_\mathrm{b}\,\mu\sinh\mu(L - x)/\cosh\mu L$, so $\theta'(0) = -\theta_\mathrm{b}\,\mu\tanh\mu L$. With $A = \pi D^2/4 = 1.963 \times 10^{-5}$ m$^2$, $kA = 3.927 \times 10^{-3}$ W m/K. With $\mu = 6.3246$ per m and $\tanh 0.3162 = 0.3061$, the heat is 0.304090 W.

(b) For $n = 5$, 10 and 20 the one-sided difference gives 0.272778, 0.288408 and 0.296242 W. The trapezoid sum of $\alpha P\theta$, with $P = \pi D$, gives 0.304194, 0.304116 and 0.304096 W.

(c) The errors of the one-sided difference are 0.0313, 0.0157 and 0.0078 W: each doubling of $n$ halves them, so they are of order $h$. Those of the trapezoid sum are $1.0 \times 10^{-4}$, $2.6 \times 10^{-5}$ and $6 \times 10^{-6}$ W, falling by 4: order $h^2$. The grid values are good to order $h^2$, but a one-sided difference of them is not. A central difference with a ghost point at the base gives the same numbers as the trapezoid sum.
:::

::: answer exr:bvp-fin-tip
(a) 37.988150 K. (c) 37.988823 K for $n = 5$, with errors that fall by 4 at each doubling. The tip is 0.092 K cooler than an insulated one.
:::

::: solution exr:bvp-fin-tip
(a) Try $\theta = \theta_\mathrm{b}\,[\cosh\mu(L - x) + \beta\sinh\mu(L - x)]/[\cosh\mu L + \beta\sinh\mu L]$. It solves @eq:bvp-fin and has $\theta(0) = \theta_\mathrm{b}$. At the tip $\theta(L) = \theta_\mathrm{b}/[\cosh\mu L + \beta\sinh\mu L]$ and $\theta'(L) = -\mu\beta\,\theta(L)$. The condition $-k\theta'(L) = \alpha\theta(L)$ holds for $\beta = \alpha/k\mu = 0.0079$. With $\cosh 0.3162 = 1.0504$ and $\sinh 0.3162 = 0.3215$, the tip is at 37.988150 K.

(b) The central difference turns the condition into $-k(\theta_{n+1} - \theta_{n-1})/2h = \alpha\theta_n$, so $\theta_{n+1} = \theta_{n-1} - 2h(\alpha/k)\,\theta_n$. Put it into @eq:bvp-fin-row at $i = n$: $2\theta_{n-1} - (2 + \mu^2h^2 + 2h\alpha/k)\,\theta_n = 0$.

(c) Only the last diagonal entry of `Fin` changes. The tip comes out 37.988823, 37.988318, 37.988192 and 37.988161 K for $n = 5$, 10, 20 and 40. The errors $6.73 \times 10^{-4}$, $1.68 \times 10^{-4}$, $4.21 \times 10^{-5}$ and $1.05 \times 10^{-5}$ K fall by 4: still order $h^2$, since the new row is a central difference too. The tip is 0.092 K cooler than the insulated one, which shows that the insulated tip was a fair model for this pin.
:::

::: answer exr:bvp-fin-march
(c) $+1.54 \times 10^{-4}$, $1.54 \times 10^{-6}$, $1.54 \times 10^{-8}$, $1.54 \times 10^{-10}$, $4.8 \times 10^{-13}$ and $-3.4 \times 10^{-12}$ K for $n = 10$ to $10^6$.
:::

::: solution exr:bvp-fin-march
(a) The row @eq:bvp-fin-row is $(\theta_{i+1} - \theta_i) - (\theta_i - \theta_{i-1}) = \mu^2h^2\,\theta_i$, that is $\delta_{i+1} - \delta_i = \mu^2h^2\,\theta_i$. At the tip the ghost point gives $\delta_{n+1} = \theta_{n-1} - \theta_n = -\delta_n$, so $-2\delta_n = \mu^2h^2\,\theta_n$.

(b) Start with $\theta_n = 1$ and $\delta_n = -\mu^2h^2/2$. For $i$ from $n$ down to 1, set $\theta_{i-1} = \theta_i - \delta_i$ and then $\delta_{i-1} = \delta_i - \mu^2h^2\,\theta_{i-1}$. At the end multiply by $\theta_\mathrm{b}/\theta_0$.

(c) The errors of the tip are $+1.54 \times 10^{-4}$, $1.54 \times 10^{-6}$, $1.54 \times 10^{-8}$ and $1.54 \times 10^{-10}$ K for $n = 10$ to $10^4$, the law $h^2$ throughout. For $10^5$ and $10^6$ they are $4.8 \times 10^{-13}$ and $-3.4 \times 10^{-12}$ K, the level of rounding, where `Fin` gave $-1.0 \times 10^{-7}$ and $1.5 \times 10^{-3}$ K. The small number $\mu^2h^2$ is never added to 2. It multiplies $\theta_i$ and is added to $\delta_i$, which is itself small, so it keeps its digits.

(d) The solutions of @eq:bvp-fin are $\cosh\mu x$ and $\sinh\mu x$. Over the pin they grow by at most $e^{\mu L} = 1.37$, so no solution can swamp another, in either direction. In the harmonic well the growing solution gained a factor near $e^{18}$ from the turning point to $x = 6$.
:::

::: hint exr:bvp-fin-march
Write the row as the difference of two neighbouring differences. For (d), compare how much $\cosh\mu x$ and $\sinh\mu x$ can grow over the pin with what the growing solution of the harmonic well gained beyond its turning point.
:::

## Eigenvalues

::: answer exr:bvp-count-hand
(a) 3. (b) 1: only 0.59. (c) The brackets $[0, 2]$, $[0, 1]$ and $[0.5, 1]$.
:::

::: solution exr:bvp-count-hand
(a) At $x = 3.5$ the pivots are $-1.5$, then $-1.5 - 1/(-1.5) = -0.833$, then $-1.5 - 1/(-0.833) = -0.3$. All three are negative, and all three eigenvalues lie below 3.5.

(b) The first pivot $q_1 = 0$ becomes $10^{-300}$. Then $q_2 = 0 - 1/10^{-300} = -10^{300}$, and $q_3 = 0 - 1/(-10^{300}) = 10^{-300}$. One pivot is negative. The count is that of a point a little below 2: it counts 0.59, and not the eigenvalue 2 itself.

(c) Count at the middle of $[0, 4]$, $x = 2$: the count is 1, more than 0, so the lowest eigenvalue lies in $[0, 2]$. At $x = 1$ the pivots are 1, then 0, which becomes $10^{-300}$, then $-10^{300}$: count 1, so $[0, 1]$. At $x = 0.5$ the pivots are 1.5, 0.833 and 0.3: count 0, so $[0.5, 1]$, which holds $2 - \sqrt 2 = 0.586$.
:::

::: answer exr:bvp-points-per-wave
(b) 18.1 steps per wavelength for 1 percent, 57.4 for 0.1 percent. (c) Only the lowest. (d) Up to level 110.
:::

::: solution exr:bvp-points-per-wave
(a) From @eq:bvp-box-exact, $\lambda_k^{(h)}/(k\pi)^2 = (4/h^2)\sin^2(k\pi h/2)/(k\pi)^2 = (\sin z/z)^2$ with $z = k\pi h/2$. With $p = 2/(kh)$, $z = \pi/p$.

(b) For small $z$, $(\sin z/z)^2 \approx 1 - z^2/3$. A ratio of 0.99 needs $z = 0.1736$, so $p = 18.1$. A ratio of 0.999 needs $z = 0.0548$, so $p = 57.4$.

(c) With $h = 1/11$, $p = 22/k$, which is at least 18.1 only for $k = 1$. Indeed `Example_box` gives the ratio 0.993 for the lowest level and 0.973 for the next.

(d) With $h = 1/1001$, $p = 2002/k \ge 18.1$ for $k \le 110$. A grid of 1000 points gives about a tenth of its eigenvalues to 1 percent.
:::

::: answer exr:bvp-well-walls
(a) $-0.4063$, $-0.0954$ and 0.0105 eV. (b) The two bound levels stay; the third falls from 0.0250 eV. (c) The estimate is 0.0111 eV.
:::

::: solution exr:bvp-well-walls
(a) With the ends at $\pm 15$ nm and 5999 points, $h$ is still 0.005 nm, and the three lowest eigenvalues are $-0.4063$, $-0.0954$ and 0.0105 eV.

(b) The bound levels are the same to four decimals. Their wave functions have died off long before the ends. With a decay length of at most 1.5 nm they fall by a factor near $e^{-8.5/1.5} = 0.003$ over the 8.5 nm from the well to the old ends, and moving the ends further out changes nothing that shows. The third eigenvalue falls from 0.0250 to 0.0105 eV.

(c) A level of a box goes as the inverse square of its width. The width grows from 20 to 30 nm, so the estimate is $0.0250 \times (20/30)^2 = 0.0111$ eV, near the 0.0105 eV found. The estimate leaves out the well and the field, which account for the rest. An eigenvalue that moves with the ends of the grid belongs to the grid, not to the physics.
:::

::: answer exr:bvp-red-shift
(a) 2.755 eV. (b) 452.8 nm: 2.8 nm to the red. (c) It adds.
:::

::: solution exr:bvp-red-shift
(a) $E = hc/\lambda = 1239.84/450 = 2.755$ eV.

(b) $2.7552 - 0.0168 = 2.7384$ eV, and $\lambda = 1239.84/2.7384 = 452.8$ nm, 2.8 nm longer. The rule for a small change, $\Delta\lambda = \lambda^2\,\Delta E/hc$, gives 2.7 nm.

(c) The field pushes the electron to the low side of the well and the hole to the other side. Each level moves toward the edge of its own band, so both shifts lower the energy of the photon, and the red shift of the light is larger than that of the electron by itself. A reverse voltage across the diode works against the field of the layer and moves the light back toward the blue, and from that shift Takeuchi's group found the field [@takeuchi1998].
:::
