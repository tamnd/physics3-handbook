---
title: Paths on a grid
---

Hamilton's principle turns the search for a motion into the search for a stationary number. A computer can make that search directly. Cut the time into steps, let the path be a list of places, and the action becomes a sum. This section makes the sum stationary in two ways: by moving the points of a path downhill, and by marching forward one step at a time.

## The discrete action

Cut the time from $t_1$ to $t_2$ into $N$ steps of length $\Delta t$, with $t_k = t_1 + k\,\Delta t$. A path on this grid is a list of places $q_0, q_1, \dots, q_N$, and the ends $q_0$ and $q_N$ are fixed. Between two points take the speed as $(q_{k+1} - q_k)/\Delta t$ and the potential energy as the mean of its two end values. The action becomes the discrete action

$$ S_\mathrm{d} = \sum_{k=0}^{N-1}\Delta t\left[\frac{m}{2}\left(\frac{q_{k+1} - q_k}{\Delta t}\right)^2 - \frac{U(q_k) + U(q_{k+1})}{2}\right] , $$ {#eq:act-discrete-action}

a function of the $N - 1$ inner points. Each inner point $q_k$ appears in two terms of the sum. Set $\partial S_\mathrm{d}/\partial q_k = 0$: the two kinetic terms give $m(q_k - q_{k-1})/\Delta t - m(q_{k+1} - q_k)/\Delta t$, and the potential gives $-\Delta t\,U'(q_k)$. So a stationary grid path obeys

$$ m\,\frac{q_{k+1} - 2q_k + q_{k-1}}{\Delta t^2} = -U'(q_k) . $$ {#eq:act-grid-rule}

The left side is the mass times the second difference, the grid form of the acceleration. So the grid rule is Newton's second law on the grid. It came from a sum, with no force drawn.

::: example ex:act-grid-throw (A throw on a grid)
*Problem.* A ball of \qty{0.15}{kg} is thrown straight up and caught at the same height after $T = \qty{1.0}{s}$. Cut the time into $N = 10$ steps. Find the stationary grid path and its discrete action, and compare them with the smooth true path.

*Solution.* Here $U = mgq$ and $U' = mg$, so @eq:act-grid-rule asks for the second difference $-g\,\Delta t^2$ at every inner point. The parabola $q = \tfrac12 g\,t(T - t)$ has exactly this second difference, since a quadratic has a constant second difference. So the grid points lie on the true path, with $q_5 = gT^2/8 = \qty{1.226}{m}$ in the middle. The sum @eq:act-discrete-action gives $S_\mathrm{d} = \qty{-0.5955}{J.s}$. The smooth path has $-mg^2T^3/24 = \qty{-0.6015}{J.s}$.

*Check.* The two actions differ by \qty{0.0060}{J.s}, which is $mg^2T\,\Delta t^2/24$. The difference shrinks as $\Delta t^2$: with 20 steps it is a quarter as large. The points are exact, and only the sum that rates them differs from the integral.
:::

Lift one inner point of the stationary path by $\delta$, as in @fig:act-grid (a). The two kinetic terms next to it change, and so does the potential term. The first-order changes cancel, as the grid rule says they must. What remains is a rise of $m\delta^2/\Delta t$, the grid form of the second-order change of @sec:act-minimum.

::: figure fig:act-grid {fig=m3-03-grid interactive=act-grid width=1}
The throw of @ex:act-grid-throw on a grid of ten steps. (a) The stationary grid path (dots) lies on the smooth parabola. One point lifted by $\delta$ (open dot) bends the two segments next to it, and raises the discrete action. (b) Relaxation from the straight path $q = 0$: the grid path after 5, 20 and 50 sweeps (grey to ink), each lower in $S_\mathrm{d}$, closing on the parabola.
:::

## Relaxation

For the ball, the grid rule can be solved for the middle point: $q_k = \tfrac12(q_{k-1} + q_{k+1}) + \tfrac12 g\,\Delta t^2$. This place makes $S_\mathrm{d}$ stationary with the two neighbours held. Start from the straight path $q = 0$, and visit the inner points in turn, moving each one to this place. Each move lowers $S_\mathrm{d}$, because $S_\mathrm{d}$ is a parabola in each $q_k$ that opens upward. Sweep after sweep, the path relaxes onto the parabola (@fig:act-grid (b)).

| sweeps | $S_\mathrm{d}$ (J s) | $q_5$ (m) | largest error (m) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1.226 |
| 5 | -0.366 | 0.438 | 0.788 |
| 20 | -0.584 | 1.051 | 0.175 |
| 50 | -0.5954 | 1.218 | 0.009 |

After 100 sweeps the error is below \qty{0.1}{mm}. The action falls fast at first and then creeps. A low action is a good path, but the last millimetres cost the most sweeps.

Relaxation goes downhill, so it finds minima. @sec:act-minimum found that the path of an oscillator past half a period is a saddle. Try the oscillator of @ex:act-oscillator, from $x = 0$ to $x = \qty{0.10}{m}$, with $\Delta t = \qty{0.1}{s}$. For $T = \qty{0.8}{s}$ the sweeps settle on the true path. For $T = \qty{1.2}{s}$ they run away. After 100 sweeps the middle of the path is \qty{2.98}{m} out, thirty times the end value, and $S_\mathrm{d}$ falls with every sweep. Downhill moves cannot find a saddle.

## Marching forward

The grid rule can also be read the other way. Solve it for the next point:

$$ q_{k+1} = 2q_k - q_{k-1} - \frac{\Delta t^2}{m}\,U'(q_k) . $$ {#eq:act-leapfrog}

Given the first two points, it gives the third, then the fourth, and so on. This is the leapfrog rule. Verlet used it in 1967 to follow the atoms of a liquid model, and it often carries his name [@verlet1967]. It needs no end point: it marches from the start, as Newton's laws do. So the ball does not need to know where it will land. Two ends and a start are two ways to pin down the same path (@sec:act-principle).

Why take a rule from the action? The plainest rule from Newton's law is Euler's. It steps the place and the speed forward with their values at the start of each step: $x_{k+1} = x_k + \Delta t\,v_k$ and $v_{k+1} = v_k - \Delta t\,\omega_0^2 x_k$. The next example compares the two.

::: example ex:act-two-rules (Two rules for an oscillator)
*Problem.* An oscillator of \qty{1.0}{kg} with a period of \qty{2.0}{s} is let go from rest at \qty{0.10}{m}. Follow it for \qty{10}{s} in steps of $\Delta t = \qty{0.02}{s}$, with Euler's rule and with the leapfrog. Compare their energies.

*Solution.* With Euler's rule, $v_{k+1}^2 + \omega_0^2 x_{k+1}^2 = (1 + \omega_0^2\Delta t^2)(v_k^2 + \omega_0^2 x_k^2)$; expand both squares to see it. So the energy grows by the factor $1 + \omega_0^2\Delta t^2 = 1.0039$ at every step. After 500 steps it is 7.17 times the start. For the leapfrog, start with $x_1 = x_0(1 - \tfrac12\omega_0^2\Delta t^2)$, the place after one step from rest. Take the speed at step $k$ as $(x_{k+1} - x_{k-1})/(2\Delta t)$. The energy then stays between 0.9990 and 1.0000 times the start for the whole run (@fig:act-energy).

*Check.* The growth of Euler's energy does not depend on the place or the speed, only on $\omega_0\Delta t$. Halving the step makes each factor $1 + \omega_0^2\Delta t^2/4$ over twice as many steps, so the growth after \qty{10}{s} falls from 7.17 to 2.68. It goes as $\mathrm{e}^{\omega_0^2\Delta t\,t}$, so a smaller step slows the growth but never stops it.
:::

::: figure fig:act-energy {fig=m3-03-energy width=1}
The oscillator of @ex:act-two-rules, in steps of \qty{0.02}{s}. (a) The energy over its starting value, against time. With Euler's rule it grows at every step; with the leapfrog it stays at 1. (b) The leapfrog magnified: the energy wobbles twice in each period, and stays within a part in a thousand.
:::

The leapfrog does not keep the energy exactly. It keeps a nearby quantity exactly (@exr:act-leapfrog-energy), so its error cannot pile up from step to step. This comes from its origin: it makes a discrete action stationary. Rules built this way are called variational integrators [@marsden2001]. They are the tool of choice for long runs of planets and molecules [@hairer2003]. The leapfrog pays in the period instead: at $\Delta t = \qty{0.02}{s}$ it swings with a period of \qty{1.99967}{s}, not \qty{2}{s} (@exr:act-leapfrog-period).

::: check chk:act-numerical
1. Find the second difference $q_{k+1} - 2q_k + q_{k-1}$ of $q = t^2$ on a grid of step $\Delta t$.
2. In @ex:act-grid-throw with $\Delta t = \qty{0.05}{s}$, how much does a lift of one point by \qty{0.10}{m} raise $S_\mathrm{d}$?
3. Use @eq:act-leapfrog for the ball of @ex:act-grid-throw, from $q_0 = 0$ and $q_1 = \qty{0.4415}{m}$. Find $q_2$, and compare it with the parabola at $t = \qty{0.2}{s}$.
4. Why can relaxation not find the true path of an oscillator that lasts \qty{1.2}{s}?
:::
