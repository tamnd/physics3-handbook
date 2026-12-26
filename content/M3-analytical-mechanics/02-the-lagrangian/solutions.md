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

::: answer chk:lag-multipliers
1. Now $\partial f/\partial r = 2r = 2R$, so the new multiplier is $\lambda/(2R)$. The push is the multiplier times $\partial f/\partial r$, which is $\lambda$ again: the same push.
2. At the bottom $T = mg(3 - 2\cos 30^\circ) = 1.27\,mg = \qty{6.22}{N}$. At the turning point $\dot\theta = 0$, so $T = mg\cos 30^\circ = \qty{4.25}{N}$.
3. The friction can be at most $\mu_\mathrm{s}$ times the push $\lambda$. The push falls to zero at $54.0^\circ$, while the friction it needs grows. Before the push reaches zero, the friction needed is larger than $\mu_\mathrm{s}\lambda$ for any $\mu_\mathrm{s}$.
4. The wire pushes neither way. For that instant the bead moves as if it were free, with the weight as the only force on it.
:::

::: answer chk:lag-other-forces
1. $b_i$ has the unit $\mathrm{kg/s}$ and $\dot r_i^2$ the unit $\mathrm{m^2/s^2}$. The product is $\mathrm{kg\,m^2/s^3}$, a joule per second, which is a watt.
2. $\gamma = b/m = \qty{0.050}{s^{-1}}$. With $\omega_0 = \sqrt{g/l} = \qty{3.50}{rad/s}$, $Q = \omega_0/\gamma = 70$.
3. The bolt rubs only when one ruler turns against the other, at the rate $\dot\theta_2 - \dot\theta_1$. If the rulers swing together as one straight rod, nothing slides in the bolt and nothing is lost there.
4. No. The torque is the force of the constraint $\phi = \Omega t$, which moves. It feeds energy into the bead and takes it back, as @exr:lag-motor-torque shows, so $K + U$ of the bead is not constant.
:::

::: answer chk:lag-lab
1. An angle comes from the ratio of two differences of coordinates, so the scale cancels. A period is a count of frames divided by the frame rate, and a wrong rate changes every period in the same ratio.
2. The fast period, which grows from \qty{0.575}{s} to \qty{0.585}{s}, by \qty{1.7}{\%}. The slow period falls by \qty{0.3}{\%}, to \qty{1.216}{s}. In the fast mode the joint swings almost as far as the lower end, so its mass carries a larger share of the motion.
3. In $\theta_2$ the slow mode has the weight $1.59$ for each unit of $\theta_1$, and the fast mode $2.52$. In $\theta_2 - \theta_1$ the weights are $0.59$ and $3.52$. A small leftover of the slow mode disturbs the timing about four times less.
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
(c) To first order the mass matrix is $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ and the stiffness matrix is $(g/L)\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$. With $\omega^2 = \beta g/L$, @eq:cpl-det gives $2(1 - \beta)^2 - \beta^2 = 0$, so $\beta = 2 \mp \sqrt2$, and $\omega = 0.765$ and $1.848$ times $\sqrt{g/L}$, as in @eq:cpl-double-pendulum.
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

::: answer exr:lag-can-dome
(c) At $\cos\theta = 4/7$, $\theta = 55.2^\circ$: later than the ice ($48.2^\circ$) and the marble ($54.0^\circ$).
:::

::: solution exr:lag-can-dome
(a) Let $\rho = R + a$, with $R$ the radius of the log and $a$ that of the can. Rolling makes the can spin at $\rho\dot\theta/a$, and a solid cylinder has $I = \tfrac12 ma^2$. Its spin energy is $\tfrac14 m\rho^2\dot\theta^2$, written with the fixed $\rho$. So $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) + \tfrac14 m\rho^2\dot\theta^2 - mgr\cos\theta$. (b) The equation for $r$, at $r = \rho$, gives $\lambda = mg\cos\theta - m\rho\dot\theta^2$. Energy gives $\tfrac34 m\rho^2\dot\theta^2 = mg\rho(1 - \cos\theta)$, so $m\rho\dot\theta^2 = \tfrac43 mg(1 - \cos\theta)$. Then $\lambda = mg(7\cos\theta - 4)/3$. (c) The push is zero at $\cos\theta = 4/7$. The can puts a third of its energy into spin, the marble two sevenths, the ice none. The more energy goes into spin, the slower the body moves at each angle, and the later the log lets it go.
:::

::: answer exr:lag-swing-tension
(a) \qty{288}{N} in all, \qty{144}{N} in each chain. (b) At $\cos\theta = -1/3$, $\theta = 109.5^\circ$.
:::

::: solution exr:lag-swing-tension
(a) By @eq:lag-tension at the bottom, $T = mg(3 - 2\cos 40^\circ) = 1.47\,mg = \qty{288}{N}$, shared by the two chains. The length of the chains does not matter. (b) With $\cos\theta_0 = \cos 120^\circ = -\tfrac12$, the tension is $T = mg(3\cos\theta + 1)$. It falls to zero at $\cos\theta = -\tfrac13$, which is $19.5^\circ$ above the level of the bar. From there the child moves as a thrown body and the chains jerk tight again later.
:::

::: answer exr:lag-atwood-tension
(b) $\ddot d_1 = g(m_1 - m_2)/(m_1 + m_2)$ and $\lambda = -2m_1m_2 g/(m_1 + m_2)$. (c) \qty{11.8}{N}.
:::

::: solution exr:lag-atwood-tension
(a) With $U = -m_1 g d_1 - m_2 g d_2$, $\mathcal{L} = \tfrac12 m_1\dot d_1^2 + \tfrac12 m_2\dot d_2^2 + m_1 g d_1 + m_2 g d_2$. Since $\partial f/\partial d_1 = \partial f/\partial d_2 = 1$, the equations are $m_1\ddot d_1 - m_1 g = \lambda$ and $m_2\ddot d_2 - m_2 g = \lambda$. (b) The constraint gives $\ddot d_2 = -\ddot d_1$. Subtract the two equations: $(m_1 + m_2)\,\ddot d_1 = (m_1 - m_2)\,g$, the result of @sec:lag-recipe. Then $\lambda = m_1(\ddot d_1 - g) = -2m_1m_2 g/(m_1 + m_2)$. (c) The force of the string on the first mass, along $d_1$, is $\lambda\,\partial f/\partial d_1 = \lambda$. It points up, against growing depth, so $\lambda = -T$. For \qty{1.0}{kg} and \qty{1.5}{kg}, $T = 2(1.0)(1.5)\,g/2.5 = \qty{11.8}{N}$, between the two weights $m_1 g$ and $m_2 g$.
:::

::: answer exr:lag-turning-push
(a) $\lambda = -mR\dot\theta^2 - mR\Omega^2\sin^2\theta - mg\cos\theta$. (c) $5.125\,mg$ at $\cos\theta = 0.75$, $\theta = 41.4^\circ$.
:::

::: hint exr:lag-turning-push
The speed round the axis adds $\tfrac12 mr^2\Omega^2\sin^2\theta$ to $K$, so the equation for $r$ gains one term. Take $R\dot\theta^2$ from the constant of the motion, which has its value at the top, where the bead is at rest.
:::

::: solution exr:lag-turning-push
(a) With $r$ kept, $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2 + r^2\Omega^2\sin^2\theta) + mgr\cos\theta$. The equation for $r$ at $r = R$ gives the $\lambda$ above, and the push toward the centre is $-\lambda$. (b) Let go at the top, the constant of @sec:lag-turning-hoop is $mgR$. So $\tfrac12 mR^2\dot\theta^2 = mgR(1 + \cos\theta) + \tfrac12 mR^2\Omega^2\sin^2\theta$, which gives $mR\dot\theta^2 = 2mg(1 + \cos\theta) + mR\Omega^2\sin^2\theta$. Put this into $-\lambda$, and write $R\Omega^2 = g\,(\Omega/\Omega_\mathrm{c})^2$. (c) With $c = \cos\theta$ and $\Omega = \Omega_\mathrm{c}$, the push is $mg(4 + 3c - 2c^2)$. Its derivative $3 - 4c$ is zero at $c = 0.75$, where the push is $5.125\,mg$. On a fixed hoop the largest push, $5\,mg$, is at the bottom.
:::

::: answer exr:lag-motor-torque
(d) Positive while $\theta < 90^\circ$: the hoop pushes the bead forward, and the motor does work.
:::

::: hint exr:lag-motor-torque
The speed round the axis is $R\sin\theta\,\dot\phi$. The constraint has $\partial f/\partial\phi = 1$, so $\lambda$ is the rate of change of $\partial\mathcal{L}/\partial\dot\phi$.
:::

::: solution exr:lag-motor-torque
(a) $\mathcal{L} = \tfrac12 mR^2(\dot\theta^2 + \sin^2\theta\,\dot\phi^2) + mgR\cos\theta$, and $\partial f/\partial\phi = 1$. The equation for $\phi$ is $\frac{\mathrm{d}}{\mathrm{d}t}(mR^2\sin^2\theta\,\dot\phi) = \lambda$. With $\dot\phi = \Omega$ this gives $\lambda = 2mR^2\Omega\sin\theta\cos\theta\,\dot\theta$. (b) $mR^2\sin^2\theta\,\dot\phi$ is the angular momentum of the bead about the axis. Its rate is the torque about the axis, and only the hoop can give it. (c) $E = K + U = C + mR^2\Omega^2\sin^2\theta$, where $C$ is the constant of @sec:lag-turning-hoop. So $\mathrm{d}E/\mathrm{d}t = 2mR^2\Omega^2\sin\theta\cos\theta\,\dot\theta = \lambda\Omega$, the power of the torque. (d) Rising from the bottom, $\dot\theta > 0$ and $\sin\theta\cos\theta > 0$ below the side, so $\lambda > 0$. A bead that moves out from the axis needs more angular momentum, and the motor gives it.
:::

::: answer exr:lag-rim-friction
(a) $\lambda = -mR\dot\theta^2$, so the push is $mR\dot\theta^2$. (c) $e^{-0.2\pi} = 0.53$.
:::

::: hint exr:lag-rim-friction
The friction acts along the rim, against the motion. Its generalized force on $\theta$ is the friction times $R$, with a minus sign. For (b), write $\ddot\theta = \dot\theta\,\mathrm{d}\dot\theta/\mathrm{d}\theta$.
:::

::: solution exr:lag-rim-friction
(a) $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2)$, with no weight in the plane of the table. The equation for $r$ at $r = R$ gives $\lambda = -mR\dot\theta^2$, so the rim pushes inward with $F_\mathrm{N} = mR\dot\theta^2$. (b) The friction $\mu_\mathrm{k}F_\mathrm{N}$ acts along the rim, against the motion, so $Q_\theta' = -\mu_\mathrm{k}F_\mathrm{N}R = -\mu_\mathrm{k}mR^2\dot\theta^2$. The equation for $\theta$ is $mR^2\ddot\theta = -\mu_\mathrm{k}mR^2\dot\theta^2$. Write $\ddot\theta = \dot\theta\,\mathrm{d}\dot\theta/\mathrm{d}\theta$: then $\mathrm{d}\dot\theta/\mathrm{d}\theta = -\mu_\mathrm{k}\dot\theta$, and $\dot\theta = \omega_0 e^{-\mu_\mathrm{k}\theta}$. (c) One turn is $\theta = 2\pi$, so the factor is $e^{-0.2\pi} = 0.53$. A faster puck is pushed harder and rubbed harder, both as $v^2/R$. So the loss per turn is the same share of the speed at any speed and on any rim.
:::

::: answer exr:lag-sliding-drag
(b) $\mathrm{d}p_x/\mathrm{d}t = -b\dot x$. (c) $\mathrm{d}E/\mathrm{d}t = -b\dot x^2$.
:::

::: solution exr:lag-sliding-drag
(a) $\mathcal{F} = \tfrac12 b\dot x^2$, so $\partial\mathcal{F}/\partial\dot x = b\dot x$ and $\partial\mathcal{F}/\partial\dot\theta = 0$. The equation for $\theta$ is the same as in @ex:lag-sliding-support. The equation for $x$ becomes $\frac{\mathrm{d}}{\mathrm{d}t}\bigl[(M + m)\,\dot x + ml\cos\theta\,\dot\theta\bigr] = -b\dot x$. (b) The bracket is $p_x$, and its rate is $-b\dot x$, the outside force of the rail. (c) By @eq:lag-energy-loss, $\mathrm{d}E/\mathrm{d}t = -2\mathcal{F} = -b\dot x^2$: the drag force times the speed of the block.
:::

::: answer exr:lag-shaken-pendulum
(c) $2.0^\circ$, with the hand.
:::

::: hint exr:lag-shaken-pendulum
The bob is at $(x_\mathrm{s} + l\sin\theta, -l\cos\theta)$. The term $\tfrac12 m\dot x_\mathrm{s}^2$ depends only on $t$, so it drops out of the equation. For (b), try $\theta = \Theta\cos\omega t$.
:::

::: solution exr:lag-shaken-pendulum
(a) The bob is at $(x_\mathrm{s} + l\sin\theta,\ -l\cos\theta)$, with the velocity $(\dot x_\mathrm{s} + l\cos\theta\,\dot\theta,\ l\sin\theta\,\dot\theta)$. So $\mathcal{L} = \tfrac12 m(\dot x_\mathrm{s}^2 + 2l\cos\theta\,\dot x_\mathrm{s}\dot\theta + l^2\dot\theta^2) + mgl\cos\theta$. The two terms with $\sin\theta\,\dot x_\mathrm{s}\dot\theta$ cancel, and $ml^2\ddot\theta + ml\cos\theta\,\ddot x_\mathrm{s} + mgl\sin\theta = 0$. Put in $\ddot x_\mathrm{s} = -a\omega^2\cos\omega t$. (b) To first order, $\ddot\theta + \omega_0^2\theta = (a\omega^2/l)\cos\omega t$ with $\omega_0^2 = g/l$. Try $\theta = \Theta\cos\omega t$: $\Theta = (a/l)\,\omega^2/(\omega_0^2 - \omega^2)$. (c) $\Theta = 0.020 \times 0.64/0.36 = \qty{0.0356}{rad} = 2.0^\circ$. It is positive, so the bob swings out on the side the hand moves to. The bob moves $a + l\Theta = \qty{2.8}{cm}$, against \qty{1.0}{cm} for the hand.
:::

::: answer exr:lag-bolt-mass
(c) \qty{5.00}{rad/s} and \qty{10.88}{rad/s}. (d) The fast mode, which slows by \qty{17}{\%}.
:::

::: hint exr:lag-bolt-mass
The joint moves on a circle of radius $l$ about the nail, at the speed $l\dot\theta_1$. Its kinetic and potential energy depend only on $\theta_1$.
:::

::: solution exr:lag-bolt-mass
(a) The joint is at $l(\sin\theta_1, -\cos\theta_1)$ and moves at $l\dot\theta_1$. It adds $\tfrac12\mu ml^2\dot\theta_1^2$ to $K$ and $-\mu mgl\cos\theta_1$ to $U$. (b) In units of $ml^2/6$ the first term adds $6\mu$ to the top left of the first matrix. In units of $mgl/6$ the second adds $6\mu$ to the top left of the second. (c) With $\mu = 1/2$ and $\omega^2 = \beta g/l$, the condition is $(12 - 11\beta)(3 - 2\beta) - 9\beta^2 = 13\beta^2 - 57\beta + 36 = 0$. So $\beta = 0.7651$ and $3.6195$, and with $g/l = \qty{32.7}{s^{-2}}$, $\omega = \qty{5.00}{rad/s}$ and \qty{10.88}{rad/s}. The shapes are $\theta_2/\theta_1 = 1.56$ and $-2.56$. (d) The ideal rulers have \qty{4.89}{rad/s} and \qty{13.1}{rad/s}. The slow mode speeds up by \qty{2}{\%}, since the joint adds weight and inertia almost in proportion. In the fast mode the joint swings against the lower ruler, so the added inertia counts much more than the added weight.
:::

::: answer exr:lag-lab-angles
(a) $\theta_1 = 20.05^\circ$ and $\theta_2 = 49.89^\circ$. (b) \qty{0.280}{m} and \qty{0.290}{m}.
:::

::: solution exr:lag-lab-angles
(a) $\tan\theta_1 = 0.096/0.263$ and $\tan\theta_2 = (0.318 - 0.096)/(0.450 - 0.263) = 0.222/0.187$. (b) $OB = \sqrt{0.096^2 + 0.263^2} = \qty{0.2800}{m}$ and $BE = \sqrt{0.222^2 + 0.187^2} = \qty{0.2903}{m}$. They match the holes \qty{280}{mm} apart and the \qty{290}{mm} from the joint to the end of the lower ruler. The marks sit where they should, and the camera sees the swing square on.
:::

::: answer exr:lag-lab-frames
(a) 293 and 139 frames at 240 a second, 37 and 17 at 30. (b) \qty{3.3}{cm} or $7^\circ$ at 240, \qty{27}{cm} or $53^\circ$ at 30.
:::

::: solution exr:lag-lab-frames
(a) $1.221 \times 240 = 293$ and $0.579 \times 240 = 139$; at 30 a second, 37 and 17. (b) $8/240$ of a metre is \qty{3.3}{cm}, and $8/30$ is \qty{27}{cm}. On the lower ruler, \qty{0.29}{m} from the joint, these are $0.11$ and $0.92$ of a radian. (c) At 30 a second the fast mode is timed only to a few frames in 17, and in a large swing the lower ruler turns up to $53^\circ$ between frames. Tracker loses the mark, and the frames blur.
:::
