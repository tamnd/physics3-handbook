---
title: Equations on a grid
---

A wall with a window, a plate with a hole and a soil whose diffusivity changes with depth have no formula for their answer. A computer still solves them. It keeps the values only at the points of a grid, and it replaces each derivative by a difference of neighbouring values. This section builds the differences and solves Laplace's equation by repeated sweeps. It then finds the time step that keeps the heat equation on a grid from blowing up.

## The second difference

Let the grid points be $x_i = ih$, with the spacing $h$, and write $u_i = u(x_i)$. Taylor's series about $x_i$ gives $u_{i \pm 1} = u_i \pm hu' + \tfrac{1}{2}h^2u'' \pm \tfrac{1}{6}h^3u''' + \tfrac{1}{24}h^4u'''' + \dots$. Add the two series, and the odd terms cancel:
$$ \frac{u_{i+1} - 2u_i + u_{i-1}}{h^2} = u''(x_i) + \frac{h^2}{12}\,u''''(x_i) + \dots $$ {#eq:pde-second-difference}
The error falls as $h^2$, so half the spacing gives a quarter of the error. For a quadratic the fourth derivative is zero, and the difference is exact: $u = x^2$ gives $\bigl((i+1)^2 - 2i^2 + (i-1)^2\bigr)h^2/h^2 = 2$.

The second difference reads the curvature as the equation does. It compares $u_i$ with the mean of its two neighbours, and it is negative at a bump, as $u''$ is.

## Five points in the plane

On a square grid with the spacing $h$ in both directions, the two second differences add up to the five-point Laplacian (@fig:pde-stencil):
$$ \nabla^2 u \approx \frac{u_\mathrm{E} + u_\mathrm{W} + u_\mathrm{N} + u_\mathrm{S} - 4u_\mathrm{P}}{h^2} , $$ {#eq:pde-five-point}
with the point P and its neighbours to the east, west, north and south. Laplace's equation on the grid sets this to zero, so
$$ u_\mathrm{P} = \tfrac{1}{4}\bigl(u_\mathrm{E} + u_\mathrm{W} + u_\mathrm{N} + u_\mathrm{S}\bigr) . $$
Each value is the mean of its four neighbours. This is the mean-value rule of @sec:pde-laplace on the smallest circle that the grid has. It also gives a grid answer with no maximum inside, as for the true equation.

::: figure fig:pde-stencil {fig=f4-06-stencil width=1}
Differences on a grid. (a) In one dimension the second difference uses a point and its two neighbours, with the weights $1$, $-2$ and $1$ over $h^2$. For a parabola (accent) the chord through the outer two points lies above the middle one by exactly $\tfrac{1}{2}h^2u''$. (b) The five-point Laplacian on a square grid of spacing $h$. The point P has the weight $-4$, and its neighbours E, W, N and S the weight $1$.
:::

## Relaxation

The rule of the mean suggests a way to solve it. Guess the inner values, then replace each one by the mean of its four neighbours, and sweep again and again: this is Jacobi's method. Lewis Fry Richardson used such sweeps, done by hand, for the stresses in a dam in 1911 [@richardson1911].

Take a square plate with three edges at \qty{20}{°C} and the fourth at \qty{60}{°C}, and start all the inner values at \qty{20}{°C}. The centre must end at \qty{30}{°C}. Turn the plate by a right angle three times, and add the four problems. Every edge of the sum is at $60 + 3\times20 = \qty{120}{°C}$, so the sum is \qty{120}{°C} everywhere. Each turn gives the centre the same value, a quarter of that. With 8 intervals on each side, the centre is at \qty{22.968}{°C} after 10 sweeps, \qty{29.698}{°C} after 50 and \qty{29.994}{°C} after 100 (@fig:pde-relax).

How many sweeps are enough? After the first few, the error falls by the same factor in each sweep. For $n$ intervals on a side the factor is $\cos(\pi/n)$, $0.92388$ for 8 and $0.98079$ for 16. With 8 intervals the centre is within \qty{0.1}{K} of the answer after 64 sweeps, and with 16 intervals after 262. For large $n$ the factor is about $1 - \pi^2/(2n^2)$, so half the spacing needs four times as many sweeps, each on four times as many points. Better methods exist, but the plain sweep shows the idea.

::: figure fig:pde-relax {fig=f4-06-relax width=1}
Jacobi sweeps on a square plate with one edge at \qty{60}{°C} and three at \qty{20}{°C}. (a) The temperatures in \unit{°C} on a grid of 8 intervals after 100 sweeps, rounded, with the hot edge at the top. Each inner value is close to the mean of its four neighbours, and the centre (accent) is at \qty{30}{°C}. (b) The centre against the number of sweeps, for 8 intervals (accent) and 16 intervals (dashed). Both rise to \qty{30}{°C}, but the finer grid takes about four times as many sweeps.
:::

## A step in time

The heat equation needs a step in time as well. Let $u_i^n$ be the value at $x_i$ and the time $t_n = n\,\Delta t$. Replace $\partial u/\partial t$ by the forward difference $(u_i^{n+1} - u_i^n)/\Delta t$, and $\partial^2 u/\partial x^2$ by @eq:pde-second-difference at the time $t_n$. Then
$$ u_i^{n+1} = u_i^n + r\,\bigl(u_{i+1}^n - 2u_i^n + u_{i-1}^n\bigr) , \qquad r = \frac{D\,\Delta t}{h^2} . $$ {#eq:pde-explicit}
Each new value comes from three old ones, with no equation to solve, so this is called the explicit method. The number $r$ compares the time step with the time $h^2/D$ in which heat crosses one grid cell.

Does any step work? Take a spike \qty{40}{K} high at one point of 41, with the ends held at zero, and run 50 steps (@fig:pde-stability). For $r = 0.45$ the result is a smooth bump. Its peak is \qty{2.3677}{K}, against \qty{2.3788}{K} for the true Gaussian of the width $\sqrt{2r \cdot 50}\,h = 6.7082\,h$. For $r = 0.55$ the run is useless: the values flip sign from point to point, and the largest is \qty{21351}{K}.

## The largest stable step

The worst shape on a grid is the zigzag, $u_i = (-1)^i$, the shortest wave the grid can hold. Its second difference is $-4$ at every point, so @eq:pde-explicit multiplies it by
$$ g = 1 - 4r $$
in each step. The true equation makes it decay. On the grid it decays only if $|g| \le 1$, that is
$$ r = \frac{D\,\Delta t}{h^2} \le \frac{1}{2} . $$ {#eq:pde-stability}
A smooth wave of wavelength $\lambda$ has the factor $1 - 4r\sin^2(\pi h/\lambda)$, which lies between $g$ and $1$. So the zigzag sets the limit for all of them. At $r = 0.55$, $g = -1.2$ and $1.2^{50} = 9100$, the growth of the run above. The spike holds a little of every wave, and the zigzag grows from it until it swamps the rest.

::: figure fig:pde-stability {fig=f4-06-stability width=1 interactive=pde-stability}
The explicit method on a spike \qty{40}{K} high at one point of 41, after 50 steps. (a) $r = 0.45$: the grid values (dots) follow the Gaussian of the true equation (line). (b) $r = 0.55$: the zigzag has grown, and the values reach $\pm\qty{2e4}{K}$. (c) The zigzag factor $|g| = |1 - 4r|$ against $r$. It passes $1$ at $r = 1/2$ (dotted), the limit of @eq:pde-stability. In the moving figure, the slider sets $r$ from $0.05$ to $0.6$, and the run blows up above $0.5$.
:::

::: example ex:pde-grid-step (A grid for heat in water)
Heat spreads through still water with $D = \qty{1.43e-7}{m^2/s}$, on a grid of spacing $h = \qty{1}{mm}$. What is the largest stable time step of the explicit method? How many steps does the heat take to spread to the width \qty{1}{cm}?

*Estimate.* Heat crosses \qty{1}{mm} of water in about $h^2/D = \qty{7}{s}$, and the step must be a fraction of that.

*Solution.* By @eq:pde-stability,
$$ \Delta t_\mathrm{max} = \frac{h^2}{2D} = \frac{(\qty{1e-3}{m})^2}{2\times\qty{1.43e-7}{m^2/s}} = \qty{3.4965}{s} . $$
By @eq:pde-width, the width \qty{1}{cm} takes $\sigma^2/(2D) = (\qty{1e-2}{m})^2/(2\times\qty{1.43e-7}{m^2/s}) = \qty{349.65}{s}$, which is $100$ steps.

*Check.* The number of steps is $(\sigma/h)^2 = 100$, whatever the material. For a grid of \qty{0.5}{mm} the step falls to \qty{0.87413}{s} and the run needs 400 steps on twice as many points, eight times the work.
:::

The limit belongs to the explicit method, not to the equation. Methods that solve for all the new values at once, such as that of Crank and Nicolson, are stable for any step. The wave equation has a limit of its own, $c\,\Delta t \le h$, found by Courant, Friedrichs and Lewy in 1928 [@courant1928]. On the grid a signal moves at most one cell in each step, so the step must not let the true wave outrun it.

::: check chk:pde-grids
1. Use @eq:pde-second-difference with $h = 0.1$ to find the second difference of $u = x^3$ at $x = 1$. Compare it with $u''(1) = 6$.
2. A grid has the inner value \qty{20}{°C} and the neighbours \qty{20}{°C}, \qty{20}{°C}, \qty{20}{°C} and \qty{60}{°C}. What is the value after one Jacobi sweep?
3. Copper has $D = \qty{1.16e-4}{m^2/s}$. Find the largest stable step for a grid of \qty{1}{mm}.
:::
