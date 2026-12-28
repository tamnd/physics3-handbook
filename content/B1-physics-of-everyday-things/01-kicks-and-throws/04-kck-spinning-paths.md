---
title: Paths with drag and spin
---

The circle of @sec:kck-magnus needs three conditions: a constant $C_\mathrm{L}$, a spin axis at right angles to the plane of the turn, and no other force in that plane. A real kick breaks all three a little. The ball rises and falls, the drag slows it, and at a fixed spin a slower ball has a larger spin parameter. No formula gives the whole path. In this section we write the equations of motion, solve them by steps, check the steps, and find two effects that the circle misses: the spiral and the knuckleball.

## The equations of motion

Take $x$ along the ground toward the target, $y$ to the left and $z$ up. The ball feels its weight, the drag along $-\hat v$ and the Magnus force along $\hat\omega \times \hat v$. Divide each force by $m$, and use @eq:kck-drag-length and @eq:kck-curve-radius for the two lengths:
$$ \frac{\mathrm{d}\vec r}{\mathrm{d}t} = \vec v , \qquad \frac{\mathrm{d}\vec v}{\mathrm{d}t} = \vec g - \frac{v}{L_\mathrm{D}}\,\vec v + \frac{v}{R}\,(\hat\omega \times \vec v) . $$ {#eq:kck-motion}
These are six equations of the first order, for the three parts of $\vec r$ and the three parts of $\vec v$. The six numbers at a time $t$ are the state of the ball. Given the state at the kick, the equations fix the state at each later time.

The equations hold for still air, a spin axis that keeps its direction, and coefficients $C_\mathrm{D}$ and $C_\mathrm{L}$ that we know along the path. Dupeux and his colleagues found that the spin of a ball moving through water stays almost constant while its speed falls [@dupeux2010]. We assume the same for a kicked ball over its short flight, so we keep $\vec\omega$ fixed. The coefficients can change with the speed: we can put a $C_\mathrm{L}$ that depends on $S$ into $R$, or a $C_\mathrm{D}$ that depends on $\mathrm{Re}$ into $L_\mathrm{D}$, and the method below does not change.

## Runge-Kutta by hand

M1 computed paths in air by the fourth-order Runge-Kutta method, RK4 (M1, @sec:projectiles-in-air). Here we do two steps by hand, to see what the method does. Take one equation $\mathrm{d}v/\mathrm{d}t = a(v)$, with a step of time $h$. From the value $v_n$ at the start of a step, RK4 takes four slopes:

1. $a_1 = a(v_n)$, the slope at the start;
2. $a_2 = a(v_n + \tfrac12 h a_1)$, the slope at the middle of the step, reached with $a_1$;
3. $a_3 = a(v_n + \tfrac12 h a_2)$, the slope at the middle again, reached with the better slope $a_2$;
4. $a_4 = a(v_n + h a_3)$, the slope at the end, reached with $a_3$.

The step then uses a weighted mean of the four slopes:
$$ v_{n+1} = v_n + \frac{h}{6}\,(a_1 + 2a_2 + 2a_3 + a_4) . $$ {#eq:kck-rk4}
For the state of @eq:kck-motion, each slope is a list of six numbers, the six right sides, and each step moves all six at once. The weights $1, 2, 2, 1$ are those of Simpson's rule for an integral, which @exr:kck-rk4-simpson uses.

::: example ex:kck-rk4-steps (Two RK4 steps for a football)
A football on a level path has $\mathrm{d}v/\mathrm{d}t = -v^2/L_\mathrm{D}$, with $L_\mathrm{D} = \qty{75.4}{m}$, from @eq:kck-drag-length. It starts at $\qty{25}{m/s}$. Take two steps of $h = \qty{0.5}{s}$, and compare with the exact speed.

The slope at the start is $a_1 = -(\qty{25}{m/s})^2/\qty{75.4}{m} = \qty{-8.2891}{m/s^2}$. At the middle, with this slope, the speed is $\qty{25}{m/s} + \qty{0.25}{s} \times a_1 = \qty{22.9277}{m/s}$, so $a_2 = -(\qty{22.9277}{m/s})^2/\qty{75.4}{m} = \qty{-6.9719}{m/s^2}$. With $a_2$ the middle speed is $\qty{23.2570}{m/s}$ and $a_3 = \qty{-7.1736}{m/s^2}$. With $a_3$ the end speed is $\qty{21.4132}{m/s}$ and $a_4 = \qty{-6.0812}{m/s^2}$. By @eq:kck-rk4,
$$ v_1 = \qty{25}{m/s} + \frac{\qty{0.5}{s}}{6}\,(-8.2891 - 2 \times 6.9719 - 2 \times 7.1736 - 6.0812)\ \mathrm{m/s^2} = \qty{21.4449}{m/s} . $$
The second step starts from $v_1$ and gives the slopes $\qty{-6.0993}{m/s^2}$, $\qty{-5.2627}{m/s^2}$, $\qty{-5.3738}{m/s^2}$ and $\qty{-4.6666}{m/s^2}$, and $v_2 = \qty{18.7750}{m/s}$ at $t = \qty{1}{s}$.

The exact solution follows from $\mathrm{d}(1/v)/\mathrm{d}t = 1/L_\mathrm{D}$, so $1/v = 1/v_0 + t/L_\mathrm{D}$, and
$$ v = \frac{v_0}{1 + v_0 t/L_\mathrm{D}} . $$
It gives $\qty{21.4448}{m/s}$ at $\qty{0.5}{s}$ and $\qty{18.7749}{m/s}$ at $\qty{1}{s}$. Two steps of half a second miss by less than $\qty{1e-4}{m/s}$.
:::

@fig:kck-rk4-slopes shows the four slopes of the first step. The slope $a_1$ is too steep for the whole step, because the ball slows and the drag falls. The slopes at the middle and at the end correct it, and the mean lands on the curve.

::: figure fig:kck-rk4-slopes {fig=b1-01-rk4-slopes width=0.9}
The first RK4 step of @ex:kck-rk4-steps. The grey curve is the exact speed. Each short line is one slope, drawn through the point where RK4 computes it: $a_1$ at the start, $a_2$ and $a_3$ at the middle of the step, and $a_4$ at the end. The dot $v_1$ is the result of the step.
:::

## Checking the step

How small must the step be? We do not know the exact path of a kick, so we test the method on itself. Compute the same flight with the step $h$ and with $h/2$. For RK4 the error over a fixed time falls as $h^4$ when the right side of the equations is smooth, so halving the step divides the error by about $2^4 = 16$. The difference between the two results is then about $15/16$ of the error of the coarser one. If that difference is smaller than the precision that you need, the step is small enough. The simplest method, Euler's, uses only the slope at the start of each step, $v_{n+1} = v_n + h a_1$. Its error falls only as $h$.

@fig:kck-step-error shows the test on a free kick: the football at $\qty{25}{m/s}$, $\qty{17}{°}$ up, with $C_\mathrm{D} = C_\mathrm{L} = 0.25$ and spin about a vertical axis. After $\qty{1}{s}$ the ball is $\qty{20.45}{m}$ down the pitch and $\qty{2.88}{m}$ to the side. With $h = \qty{0.1}{s}$ the Euler method puts it $\qty{0.533}{m}$ from that point, and RK4 puts it $\qty{1.85e-6}{m}$ from it. Here the reference point comes from RK4 with $h = \qty{1e-4}{s}$, whose own error is far below the errors that we plot. Each halving of the step divides the RK4 error by 16 and the Euler error by 2.

::: figure fig:kck-step-error {fig=b1-01-step-error width=0.9}
The error of the position of a free kick after $\qty{1}{s}$ against the step $h$, on logarithmic axes, for the Euler method and for RK4. The error is the distance from the result of RK4 with $h = \qty{1e-4}{s}$. The Euler points fall with slope 1, and the RK4 points with slope 4.
:::

## The spiral

At a fixed spin, the Magnus force does not grow as $v^2$. Dupeux and his colleagues model the Magnus force on a spinning ball as proportional to $\omega v$ [@dupeux2010]. In our notation, $C_\mathrm{L}$ is proportional to $S$, so $C_\mathrm{L} = C_\mathrm{L0}\, v_0/v$, where $C_\mathrm{L0}$ is the value at the kick. As the drag slows the ball, $C_\mathrm{L}$ grows and the radius of the curve shrinks.

::: derivation der:kck-spiral (The spiral of a spinning ball)
Take a level path with a vertical spin axis, and leave out gravity, and let $s$ be the distance along the path and $\theta$ the direction of the velocity. The drag acts along the path, so @eq:kck-speed-decay holds with $s$ in place of $x$: $v = v_0 e^{-s/L_\mathrm{D}}$. The direction turns at the rate $\mathrm{d}\theta/\mathrm{d}s = 1/R$, with $R$ from @eq:kck-curve-radius. With $C_\mathrm{L} = C_\mathrm{L0}\, v_0/v$, the radius is $R = R_\mathrm{k}\, v/v_0$, where $R_\mathrm{k}$ is the radius at the kick. So
$$ \frac{\mathrm{d}\theta}{\mathrm{d}s} = \frac{1}{R_\mathrm{k}}\, e^{s/L_\mathrm{D}} . $$
With $\theta = 0$ at $s = 0$, the integral is
$$ \theta(s) = \frac{L_\mathrm{D}}{R_\mathrm{k}}\left(e^{s/L_\mathrm{D}} - 1\right) . $$ {#eq:kck-spiral}
:::

For $s$ much less than $L_\mathrm{D}$, $e^{s/L_\mathrm{D}} - 1 \approx s/L_\mathrm{D}$ and $\theta \approx s/R_\mathrm{k}$: the circle. Farther on, the turn grows faster and faster, and the path winds into a spiral, as in @fig:kck-spiral. Dupeux and his colleagues filmed this spiral with spinning balls shot into water, where the drag length is a few centimetres [@dupeux2010]. For our football, $L_\mathrm{D} = R_\mathrm{k} = \qty{75.4}{m}$. At the goal line, $\qty{25}{m}$ away, @eq:kck-spiral gives $\theta = \qty{0.393}{rad}$, or $\qty{22.5}{°}$, against $\qty{19.0}{°}$ on the circle. At $\qty{35}{m}$ it gives $\qty{33.8}{°}$ against $\qty{26.6}{°}$. The ball turns most near the end of its flight, close to the goal, where the goalkeeper has the least time. Dupeux and his colleagues explain the free kick of Roberto Carlos against France in 1997 in this way. It was struck from about $\qty{35}{m}$, a distance comparable with the drag length, and the ball bent sharply toward the goal near the end of its flight [@dupeux2010].

::: figure fig:kck-spiral {fig=b1-01-spiral width=0.7}
A football seen from above on an ideal level path, with a fixed spin, so that $C_\mathrm{L}$ grows as the ball slows. The solid curve is the spiral of @eq:kck-spiral with $L_\mathrm{D} = R_\mathrm{k} = \qty{75.4}{m}$, and the dashed curve is the circle of radius $R_\mathrm{k}$. The dots mark $25$ and $\qty{35}{m}$ along the path. Gravity is left out: a real kick lands long before the spiral closes.
:::

## The knuckleball

A ball kicked with almost no spin has no Magnus force, but it does not fly straight either. The flow round a ball with no spin is not steady. The boundary layer leaves the ball at points that move, the wake swings from side to side, and the air pushes the ball sideways with a force that changes in size and sign. A ball that zigzags in this way is a **knuckleball**.

Texier and his colleagues studied the knuckleball in many sports [@texier2016]. In football it appears at kicks of 20 to $\qty{25}{m/s}$ [@texier2016]. These speeds are near the drag crisis, where the side forces change the most. The sideways shift grows with the distance that the ball travels, so the zigzag needs a long flight. Their model gives the shortest length of a zigzag,
$$ \lambda = 2\pi d\, \sqrt{\frac{4\rho_\mathrm{b}}{3\rho}} , $$ {#eq:kck-knuckle-length}
where $d$ is the diameter of the ball and $\rho_\mathrm{b}$ its mean density [@texier2016]. The length grows with the diameter and with the square root of the density, so a light ball has a short zigzag: Texier and his colleagues give $\qty{9.1}{m}$ for a volleyball [@texier2016]. In their model the sideways shift grows as $(x/\lambda)^2$, so a ball must fly farther than $\lambda$ for a shift larger than its diameter [@texier2016]. For a football they give $\lambda = \qty{13.5}{m}$, and a typical shot of $\qty{30}{m}$, which is $2.2\lambda$ and has room for a complete zigzag [@texier2016]. The football of @sec:kck-flight-without-air has $\rho_\mathrm{b} = \qty{77}{kg/m^3}$. For it @eq:kck-knuckle-length gives $\lambda = \qty{12.8}{m}$, close to their value. A short pass is shorter than $\lambda$. @fig:kck-knuckle shows a model of such paths.

::: figure fig:kck-knuckle {fig=b1-01-knuckle width=0.9}
A model of a knuckleball seen from above: the sideways shift $y$ of a football with no spin against the distance $x$, for a side force that changes its sign every half of $\lambda = \qty{13.5}{m}$. The four curves differ only in the phase of the force. The size of the force is chosen for the drawing, so that the shifts after $\qty{30}{m}$ are near one diameter of the ball.
:::

::: check chk:kck-spinning-paths
1. Write the three parts of the Magnus term of @eq:kck-motion for $\hat\omega = \hat z$ and $\vec v = (v_x, v_y, v_z)$.
2. A computed range is $\qty{40.130}{m}$ with the step $h$ and $\qty{40.112}{m}$ with $h/2$, by RK4. About how large is the error of the second value?
3. With $L_\mathrm{D} = R_\mathrm{k} = \qty{75.4}{m}$, through what angle has a spinning ball turned after $\qty{10}{m}$, by @eq:kck-spiral?
:::
