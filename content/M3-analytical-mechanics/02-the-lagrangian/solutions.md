---
title: Solutions
---

## Check yourself

::: answer chk:lag-ready
1. $\partial f/\partial v = mvx^2$ and $\partial f/\partial x = mv^2x$. Along a motion, $\mathrm{d}f/\mathrm{d}t = mvx^2\,\dot v + mv^2x\,\dot x$.
2. $K = \tfrac12 mR^2\dot\theta^2$ and $U = -mgR\cos\theta$.
3. About its end, $I = \tfrac{1}{12}ml^2 + m(l/2)^2 = \tfrac13 ml^2$, so $K = \tfrac16 ml^2\omega^2$.
4. In the slow mode the blocks move together and the middle spring does not stretch: $\omega = \sqrt{k/m} = \qty{10}{rad/s}$. In the fast mode they move apart: $\omega = \sqrt{3k/m} = \qty{17.3}{rad/s}$.
5. It moves at $\Omega\rho$ round the axis. Its centrifugal potential energy is $-\tfrac12 m\Omega^2\rho^2$.
:::

::: answer chk:lag-from-dalembert
1. $\partial K/\partial\dot x = m(1 + x^2/a^2)\,\dot x$ and $\partial K/\partial x = mx\dot x^2/a^2$.
2. $\dot x = R\cos\theta\,\dot\theta$, so $\partial\dot x/\partial\dot\theta = R\cos\theta$, which is $\partial x/\partial\theta$.
3. $\partial\mathcal{L}/\partial\dot z = m\dot z$ and $\partial\mathcal{L}/\partial z = -mg$, so $m\ddot z = -mg$. No: $K + U$ stays the same, so $\mathcal{L} = (K + U) - 2U$ falls as the ball rises and grows as it falls.
4. Rolling is a nonholonomic constraint. The $\delta q_j$ of the coin are tied together by the conditions of rolling, so they are not independent, and each bracket need not be zero by itself.
:::

::: answer chk:lag-recipe
1. $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 kx^2$, so $m\ddot x = -kx$. The period is $2\pi\sqrt{m/k}$.
2. $\omega_0 = \sqrt{3g/(2l)}$ with $l = \qty{1.00}{m}$, so the period is $2\pi\sqrt{2l/(3g)} = \qty{1.64}{s}$.
3. All three terms have the unit $\mathrm{m/s^2}$. In the middle term, $x\dot x^2/a^2$ is $\mathrm{m}\cdot\mathrm{m^2/s^2}/\mathrm{m^2}$.
4. $\ddot y = (1.0/5.0)\,g = \qty{1.96}{m/s^2}$, a fifth of $g$. If one mass is much heavier, the acceleration approaches $g$: the heavy mass falls freely.
:::

::: answer chk:lag-worked-systems
1. A ring adds its whole mass, since $I = Mr^2$: $\ddot y = (0.5/2.9)\,g = \qty{1.69}{m/s^2}$.
2. The momentum $p_x$ stays zero, so $(M + m)\,\Delta x = -ml\,\Delta(\sin\theta)$. This gives $\Delta x = -(0.50)(0.40)(0.347)/2.5$ in metres, \qty{2.8}{cm}, against the swing of the bob.
3. With all rates zero, $8\ddot\theta_1 + 3\ddot\theta_2 = -9(g/l)\theta_1$ and $3\ddot\theta_1 + 2\ddot\theta_2 = 0$. So $\ddot\theta_1 = -\tfrac{18}{7}(g/l)\theta_1$ and $\ddot\theta_2 = +\tfrac{27}{7}(g/l)\theta_1$. The upper ruler swings back, and drags the top of the lower ruler with it.
4. The period of the slow mode is \qty{1.28}{s}, so it makes $10/1.28 = 7.8$ swings.
:::

::: answer chk:lag-turning-hoop
1. $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.90}{rad/s}$. At \qty{5.0}{rad/s}, $\omega = \sqrt{98.1 - 25}$ in $\mathrm{rad/s}$, \qty{8.55}{rad/s}.
2. $\cos\theta$ and $\sin^2\theta$ do not change when $\theta$ changes sign. The two tilted places are mirror images, of equal depth, and the start decides which one the bead takes.
3. $\cos\theta_\mathrm{b} = 0.5$ needs $\Omega^2 = 2g/R$, so $\Omega = \qty{11.4}{rad/s}$.
4. No. At $180^\circ$, $U_\mathrm{eff}'' = -mgR - mR^2\Omega^2$, which is negative at every rate.
:::

## Exercises

::: answer exr:lag-total-derivative
(c) $F = mgtz$.
:::

::: solution exr:lag-total-derivative
(a) By the chain rule, $\mathrm{d}F/\mathrm{d}t = \sum_k (\partial F/\partial q_k)\,\dot q_k + \partial F/\partial t$. Only one term holds $\dot q_j$, and its factor is $\partial F/\partial q_j$. (b) The extra terms in Lagrange's equation are $\frac{\mathrm{d}}{\mathrm{d}t}(\partial F/\partial q_j) - \partial(\mathrm{d}F/\mathrm{d}t)/\partial q_j$. The two derivatives trade places, as in @eq:lag-swap, so the difference is zero. (c) $\mathcal{L}' - \mathcal{L} = mgz + mgt\dot z$, which is the rate of $mgtz$. Then $\partial\mathcal{L}'/\partial\dot z = m\dot z + mgt$, whose rate is $m\ddot z + mg$, and $\partial\mathcal{L}'/\partial z = 0$. So $\ddot z = -g$.
:::

::: answer exr:lag-units-slip
(a) The middle term should be $x\dot x^2/a^2$. (b) The limit of small swings.
:::

::: solution exr:lag-units-slip
(a) $(1 + x^2/a^2)\,\ddot x$ and $(g/a)\,x$ have the unit $\mathrm{m/s^2}$, but $x\dot x^2/a$ has the unit $\mathrm{m^2/s^2}$. A factor $1/a$ is missing. (b) For small swings the term is of third order and is dropped, so the period $2\pi\sqrt{a/g}$ comes out right with or without the slip. Only a large swing, or the units, shows it.
:::

::: answer exr:lag-slope-atwood
(a) $a = (m_2 - m_1\sin 30^\circ)\,g/(m_1 + m_2) = \qty{1.40}{m/s^2}$, with the hanging mass going down.
:::

::: solution exr:lag-slope-atwood
(a) Let $x$ be the distance that the hanging mass falls. The block moves up the slope by $x$ and rises by $x\sin\alpha$. So $\mathcal{L} = \tfrac12 (m_1 + m_2)\,\dot x^2 + m_2 gx - m_1 gx\sin\alpha$, and $(m_1 + m_2)\,\ddot x = (m_2 - m_1\sin\alpha)\,g$. With the numbers, $\ddot x = (0.5/3.5)\,g = \qty{1.40}{m/s^2}$. (b) At $\alpha = 90^\circ$ this is the Atwood machine, @eq:atwood-a. At $\alpha = 0$ it is $m_2 g/(m_1 + m_2)$: a hanging mass pulls a block across a smooth table.
:::

::: answer exr:lag-spring-pendulum
(c) \qty{0.398}{m}; bounces at \qty{10.0}{rad/s}, swings at \qty{4.96}{rad/s}.
:::

::: hint exr:lag-spring-pendulum
Write the position of the bob as $r(\sin\theta, -\cos\theta)$ and differentiate it. The bob moves at $\dot r$ along the spring and at $r\dot\theta$ across it, at right angles, so $v^2 = \dot r^2 + r^2\dot\theta^2$. Its height is $-r\cos\theta$, and the spring stores $\tfrac12 k(r - l_0)^2$.
:::

::: solution exr:lag-spring-pendulum
(a) The bob is at $r(\sin\theta, -\cos\theta)$, so $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) - \tfrac12 k(r - l_0)^2 + mgr\cos\theta$. (b) For $r$: $m\ddot r - mr\dot\theta^2 + k(r - l_0) - mg\cos\theta = 0$. For $\theta$: $\frac{\mathrm{d}}{\mathrm{d}t}(mr^2\dot\theta) + mgr\sin\theta = 0$, or $r\ddot\theta + 2\dot r\dot\theta + g\sin\theta = 0$. (c) At rest, $k(r - l_0) = mg$, so $r = l_0 + mg/k = \qty{0.398}{m}$. Small bounces with $\theta = 0$ have $\omega = \sqrt{k/m} = \qty{10.0}{rad/s}$. Small swings at this length have $\omega = \sqrt{g/r} = \qty{4.96}{rad/s}$. (d) An infinitely stiff spring keeps $r = l_0$, $\dot r = 0$, and the $\theta$ equation becomes the pendulum, @eq:sho-pendulum. The first equation then gives the tension $k(r - l_0) = mg\cos\theta + ml_0\dot\theta^2$.
:::

::: answer exr:lag-cylinder-pipe
(c) $\omega = \qty{6.60}{rad/s}$ and the period is \qty{0.952}{s}. The sliding bead has \qty{8.09}{rad/s} and \qty{0.777}{s}.
:::

::: hint exr:lag-cylinder-pipe
Rolling without slipping means that the point of contact is at rest. So the speed $(R - r)\dot\theta$ of the axis equals $r$ times the rate of spin. For (b), add the kinetic energy of the axis and the kinetic energy of the spin, with $I = \tfrac12 mr^2$.
:::

::: solution exr:lag-cylinder-pipe
(a) The point of the cylinder that touches the pipe is at rest. The axis of the cylinder moves at $(R - r)\dot\theta$, so the cylinder turns at $(R - r)\dot\theta/r$ about its axis. (b) $K = \tfrac12 m(R - r)^2\dot\theta^2 + \tfrac12\bigl(\tfrac12 mr^2\bigr)(R - r)^2\dot\theta^2/r^2 = \tfrac34 m(R - r)^2\dot\theta^2$, and $U = -mg(R - r)\cos\theta$. Lagrange's equation is $\tfrac32 (R - r)\,\ddot\theta = -g\sin\theta$, so $\omega^2 = 2g/(3(R - r))$ for small rolls. (c) With $R - r = \qty{0.15}{m}$, $\omega = \qty{6.60}{rad/s}$ and the period is \qty{0.952}{s}. A sliding bead has $\omega^2 = g/(R - r)$, \qty{8.09}{rad/s} and \qty{0.777}{s}. The cylinder is slower, because a third of its kinetic energy goes into its spin.
:::

::: answer exr:lag-turning-parabola
(c) $\Omega = \sqrt{g/a} = \qty{4.43}{rad/s}$.
:::

::: hint exr:lag-turning-parabola
Take the speed along the wire from @ex:lag-parabola, $\dot x\sqrt{1 + x^2/a^2}$. The turning adds the speed $\Omega x$ round the axis. The two motions are at right angles, so the squares of their speeds add.
:::

::: solution exr:lag-turning-parabola
(a) The bead moves at $\Omega x$ round the axis, as well as along the wire. So $\mathcal{L} = \tfrac12 m(1 + x^2/a^2)\,\dot x^2 + \tfrac12 m\Omega^2x^2 - mgx^2/(2a)$. (b) The two terms with no $\dot x$ give $U_\mathrm{eff} = \tfrac12 m(g/a - \Omega^2)\,x^2$. This has a minimum at the bottom when $\Omega^2 < g/a$. (c) At $\Omega^2 = g/a$, $U_\mathrm{eff}$ is zero everywhere, and the bead can rest at any $x$. In the turning frame the bead feels its weight $mg$ down and the centrifugal force $m\Omega^2x$ outward. The wire has the slope $x/a$ at $x$. The two forces have equal parts along the wire when $m\Omega^2x = mg\,x/a$, which holds for every $x$ at this rate. Water in a bucket that turns has a surface of this shape, for the same reason.
:::

::: answer exr:lag-wedge
(b) $\ddot s = \qty{6.04}{m/s^2}$ down the slope, and $\ddot X = \qty{-1.31}{m/s^2}$: the wedge moves back.
:::

::: hint exr:lag-wedge
Call the angle $\alpha$. The block moves with the wedge at $(\dot X, 0)$ and along the slope at $\dot s(\cos\alpha, -\sin\alpha)$. Add the two and square the sum for its $K$. For (c), note that $X$ is missing from $\mathcal{L}$.
:::

::: solution exr:lag-wedge
(a) Let the slope go down toward $+x$. The block moves at $(\dot X + \dot s\cos\alpha, -\dot s\sin\alpha)$, so $\mathcal{L} = \tfrac12 (M + m)\,\dot X^2 + m\cos\alpha\,\dot X\dot s + \tfrac12 m\dot s^2 + mgs\sin\alpha$. (b) The equations are $(M + m)\,\ddot X + m\cos\alpha\,\ddot s = 0$ and $m\cos\alpha\,\ddot X + m\ddot s = mg\sin\alpha$. Their solution is
$$ \ddot s = \frac{(M + m)\,g\sin\alpha}{M + m\sin^2\alpha} = \qty{6.04}{m/s^2} , \qquad \ddot X = -\frac{mg\sin\alpha\cos\alpha}{M + m\sin^2\alpha} = \qty{-1.31}{m/s^2} . $$
(c) For $M \to \infty$, $\ddot s \to g\sin\alpha$, a block on a fixed slope, and $\ddot X \to 0$. The coordinate $X$ is missing from $\mathcal{L}$, so $\partial\mathcal{L}/\partial\dot X = (M + m)\,\dot X + m\cos\alpha\,\dot s$ stays the same. This is the horizontal momentum, and it stays zero.
:::

::: answer exr:lag-double-atwood
(c) $m_1$ goes down at \qty{0.577}{m/s^2}, $m_2$ goes up at \qty{4.04}{m/s^2}, and $m_3$ goes down at \qty{2.89}{m/s^2}.
:::

::: hint exr:lag-double-atwood
Measure all depths downward. The movable pulley is at the depth $c_1 - x$, $m_2$ at $c_1 - x + y$, and $m_3$ at $c_1 - x + c_2 - y$, with constant $c_1$ and $c_2$. Then $U = -g\sum m_i(\text{depth})$.
:::

::: solution exr:lag-double-atwood
(a) Three masses on a vertical line and two strings: two degrees of freedom, $x$ and $y$ of the figure. (b) With the depths of the hint, $K = \tfrac12 m_1\dot x^2 + \tfrac12 m_2(\dot y - \dot x)^2 + \tfrac12 m_3(\dot x + \dot y)^2$ and $U = -g\,[m_1x + m_2(y - x) - m_3(x + y)]$, up to a constant. The equations are
$$ (m_1 + m_2 + m_3)\,\ddot x + (m_3 - m_2)\,\ddot y = (m_1 - m_2 - m_3)\,g , \qquad (m_3 - m_2)\,\ddot x + (m_2 + m_3)\,\ddot y = (m_2 - m_3)\,g . $$
(c) With the numbers, $m_1 = m_2 + m_3$, so $6\ddot x + \ddot y = 0$ and $\ddot x + 3\ddot y = -g$. So $\ddot x = \qty{0.577}{m/s^2}$ and $\ddot y = \qty{-3.46}{m/s^2}$. Mass 2 goes down at $\ddot y - \ddot x = \qty{-4.04}{m/s^2}$, that is up, and mass 3 goes down at $-\ddot x - \ddot y = \qty{2.89}{m/s^2}$. As a check, the tension above $m_1$ is $m_1(g - \ddot x) = \qty{27.7}{N}$, twice the tension $m_2(g + 4.04) = \qty{13.85}{N}$ in the lower string, as a light pulley needs. (d) For $m_2 = m_3$ the second equation gives $\ddot y = 0$, and the first becomes the Atwood machine with $m_1$ against $2m_2$.
:::

::: answer exr:lag-point-double
(c) $\omega^2 = (2 \mp \sqrt2)\,g/L$.
:::

::: solution exr:lag-point-double
(a) With equal masses and lengths, $\mathcal{L} = mL^2\dot\theta_1^2 + \tfrac12 mL^2\dot\theta_2^2 + mL^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 + 2mgL\cos\theta_1 + mgL\cos\theta_2$. (b) In the same way as @ex:lag-rulers, after division by $mL^2$:
$$ 2\ddot\theta_1 + \cos\Delta\,\ddot\theta_2 + \sin\Delta\,\dot\theta_2^2 + 2\,\frac{g}{L}\sin\theta_1 = 0 , \qquad \cos\Delta\,\ddot\theta_1 + \ddot\theta_2 - \sin\Delta\,\dot\theta_1^2 + \frac{g}{L}\sin\theta_2 = 0 . $$
(c) To first order the mass matrix is $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ and the stiffness matrix is $(g/L)\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$. With $\omega^2 = \lambda g/L$, @eq:cpl-det gives $2(1 - \lambda)^2 - \lambda^2 = 0$, so $\lambda = 2 \mp \sqrt2$, and $\omega = 0.765$ and $1.848$ times $\sqrt{g/L}$, as in @eq:cpl-double-pendulum.
:::

::: answer exr:lag-crane
(a) \qty{2.84}{s} with the trolley free, \qty{6.34}{s} with it held.
:::

::: solution exr:lag-crane
(a) By @ex:lag-sliding-support, $\omega^2 = (g/l)(M + m)/M = 5\,g/l$, so $\omega = \qty{2.21}{rad/s}$ and the period is \qty{2.84}{s}. Held still, the load swings with $2\pi\sqrt{l/g} = \qty{6.34}{s}$. (b) With the trolley free, the centre of mass stays on one vertical line. The load is four times as heavy as the trolley, so the trolley moves four times as far as the load, the other way. The swing would throw the trolley to and fro along the rail.
:::

::: answer exr:lag-push-bolt
(b) $\ddot\theta_1 = \tfrac{12}{7}F/(ml)$ and $\ddot\theta_2 = -\tfrac{18}{7}F/(ml)$. (c) $-\tfrac67 F/m$, against the push, the same as the bolt when the push is at the lower end.
:::

::: solution exr:lag-push-bolt
(a) The bolt is at $x = l\sin\theta_1$, so $Q_1 = Fl\cos\theta_1 = Fl$ and $Q_2 = 0$. (b) With all angles and rates zero, $8\ddot\theta_1 + 3\ddot\theta_2 = 6F/(ml)$ and $3\ddot\theta_1 + 2\ddot\theta_2 = 0$. So $\ddot\theta_2 = -\tfrac32\ddot\theta_1$ and $\tfrac72\ddot\theta_1 = 6F/(ml)$. (c) The lower end has $l(\ddot\theta_1 + \ddot\theta_2) = -\tfrac67 F/m$. A push at the bolt moves the lower end exactly as a push at the lower end moves the bolt. This holds because the matrix $\begin{pmatrix} 8 & 3 \\ 3 & 2 \end{pmatrix}$ is symmetric, and so is its inverse.
:::

::: answer exr:lag-hoop-numbers
(a) $\Omega_\mathrm{c} = \qty{9.90}{rad/s}$, so the bottom is unstable. (b) $47.1^\circ$ and \qty{8.78}{rad/s}. (c) It grows as $e^{st}$ with $s = \qty{6.77}{s^{-1}}$.
:::

::: solution exr:lag-hoop-numbers
(a) $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{9.90}{rad/s}$, below \qty{12}{rad/s}, so the bottom is a hump of $U_\mathrm{eff}$. (b) $\cos\theta_\mathrm{b} = g/(R\Omega^2) = 0.681$, so $\theta_\mathrm{b} = 47.1^\circ$, and $\omega = \Omega\sin\theta_\mathrm{b} = \qty{8.78}{rad/s}$. (c) Near the bottom $\ddot\theta = (\Omega^2 - g/R)\,\theta$, whose growing solution is $e^{st}$ with $s^2 = 144 - 98.1$ in $\mathrm{s^{-2}}$, so $s = \qty{6.77}{s^{-1}}$.
:::

::: answer exr:lag-governor
(b) \qty{21}{mm} per $\mathrm{rad/s}$ at $1.2\,\Omega_\mathrm{c}$, and \qty{4.6}{mm} per $\mathrm{rad/s}$ at $2\,\Omega_\mathrm{c}$.
:::

::: solution exr:lag-governor
(a) The ball is $R\cos\theta_\mathrm{b}$ below the pivot, and $R$ below it at its lowest. So $h = R - R\cos\theta_\mathrm{b} = R - g/\Omega^2$. (b) $\mathrm{d}h/\mathrm{d}\Omega = 2g/\Omega^3$. At $1.2\,\Omega_\mathrm{c} = \qty{9.70}{rad/s}$ this is \qty{0.021}{m} per $\mathrm{rad/s}$, and at $2\,\Omega_\mathrm{c} = \qty{16.2}{rad/s}$ it is \qty{0.0046}{m} per $\mathrm{rad/s}$. (c) At $1.2\,\Omega_\mathrm{c}$ the collar moves about five times as far for the same change of speed, so the valve answers a smaller change. But there $\omega = \Omega\sin\theta_\mathrm{b} = \qty{6.98}{rad/s}$, against \qty{15.7}{rad/s} at $2\,\Omega_\mathrm{c}$. The balls take longer to reach their new height.
:::
