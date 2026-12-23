---
title: Solving the equation of motion
---

When a sprinter leaves the blocks, how hard does the ground push? No scale is under the track, but the times at each \qty{10}{m} are known, and in this section you will find the force from them. A free-body diagram and the second law give the equation of motion @eq:equation-of-motion, $m\ddot{x} = F(t, x, v)$. To predict the motion we must solve it. Three kinds of force give an equation that we can solve by hand: a force that depends only on the time, only on the velocity, or only on the position. For most other forces, a computer takes small steps in time. This section does the three cases by hand, fits a model of a [sprinter]{.idx key="sprinter model"} to a real race, and then makes the first steps of a numerical method.

## A force that depends on the time

When the force is a known function $F(t)$, the second law is $\mathrm{d}v/\mathrm{d}t = F(t)/m$. Integrate it once for the velocity and once more for the position:
$$ v(t) = v_0 + \frac{1}{m}\int_0^t F(t')\,\mathrm{d}t', \qquad x(t) = x_0 + \int_0^t v(t')\,\mathrm{d}t'. $$ {#eq:force-of-t}
The integral of the force over the time is the impulse of the force. Chapter 5 uses it for collisions.

::: example ex:kick (A push that dies away)
A foot kicks a ball of mass \qty{0.45}{kg} that is at rest. Model the force of the foot as $F(t) = F_0 e^{-t/\tau}$, with $F_0 = \qty{2000}{N}$ and $\tau = \qty{5.0}{ms}$. Find the velocity of the ball against time and its final velocity.

The free-body diagram is in @fig:force-of-t. During the kick the weight of the ball, \qty{4.4}{N}, is about 450 times smaller than $F_0$, and we neglect it. With $v_0 = 0$, @eq:force-of-t gives
$$ v(t) = \frac{F_0}{m}\int_0^t e^{-t'/\tau}\,\mathrm{d}t' = \frac{F_0\tau}{m}\left(1 - e^{-t/\tau}\right). $$
The final velocity is $F_0\tau/m = \qty{2000}{N} \times \qty{0.0050}{s} / \qty{0.45}{kg} = \qty{22.2}{m/s}$. After one time $\tau$ the ball has 63 percent of it, \qty{14.0}{m/s}, and after $3\tau$ it has 95 percent. Check the units: N s/kg = m/s.
:::

::: figure fig:force-of-t {fig=m1-03-force-of-t width=1 alt="Left: the free-body diagram of the ball with one force arrow from the foot. Centre: the force against time in milliseconds, which falls from 2000 newtons. Right: the velocity against time, which rises toward 22.2 metres per second."}
A push that dies away. (a) The free-body diagram of the ball during the kick: the force $\mathbf{F}$ of the foot. The weight is too small to draw at this scale. (b) The force $F = F_0 e^{-t/\tau}$ with $F_0$ = \qty{2000}{N} and $\tau$ = \qty{5.0}{ms}. (c) The velocity of the ball.
:::

A real kick has a force that first grows and then falls, over about \qty{10}{ms}. The final velocity depends only on the area under $F(t)$, here $F_0\tau = \qty{10}{N s}$. Two kicks with the same area give the ball the same velocity.

## A force that depends on the velocity

Ride a bicycle faster, and the air pushes harder against you. The [drag]{.idx} of air or of water depends on the velocity. When the force is $F(v)$, the second law is $m\,\mathrm{d}v/\mathrm{d}t = F(v)$. Put all the $v$ on one side and $t$ on the other, and integrate both sides. This method is the separation of the variables (math3:N1, Chapter 17).

::: derivation der:linear-drag-velocity (The velocity under a constant force and a linear drag)
A body of mass $m$ starts from rest. A constant force $F_0$ pushes it, and a drag $bv$ holds it back. Write $\tau = m/b$, so that the drag is $mv/\tau$. The second law is
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = F_0 - \frac{mv}{\tau}, \qquad \text{or} \qquad \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{v_t - v}{\tau}, \quad v_t = \frac{F_0\tau}{m}. $$
For $v < v_t$, separate the variables and integrate from $0$ to $t$:
$$ \int_0^v \frac{\mathrm{d}v'}{v_t - v'} = \int_0^t \frac{\mathrm{d}t'}{\tau}, \qquad -\ln\frac{v_t - v}{v_t} = \frac{t}{\tau}. $$
So
$$ v(t) = v_t\left(1 - e^{-t/\tau}\right), \qquad x(t) = v_t\left(t - \tau\left(1 - e^{-t/\tau}\right)\right), $$ {#eq:linear-drag-v}
where $x(t)$ is the integral of $v$ with $x(0) = 0$. The units agree: $F_0\tau/m$ is N s/kg = m/s.
:::

The speed rises toward the terminal speed $v_t$, at which the drag is equal to the push and the net force is zero. It never reaches $v_t$, but after $3\tau$ it is within 5 percent and after $5\tau$ within 1 percent. @fig:force-of-v shows the approach for three values of $\tau$ with the same push. A larger $\tau$ means less drag: the body takes longer to reach its terminal speed, and the terminal speed is higher. Chapter 2 used the same equation for a projectile with linear drag, and Chapter 4 gives the drag of the air.

::: figure fig:force-of-v {fig=m1-03-force-of-v interactive=force-of-v width=0.9 alt="Three curves of speed against time for a constant push per kilogram of 10 newtons and drag times of 0.5, 1 and 2 seconds. Each curve rises and flattens toward its own dashed line at 5, 10 and 20 metres per second."}
The speed under a constant push $F_0/m$ = \qty{10}{N/kg} and a linear drag, from rest, for $\tau$ = \qty{0.5}{s}, \qty{1.0}{s} and \qty{2.0}{s}. Each curve tends to its terminal speed $v_t = F_0\tau/m$ (grey dashed line). The tangent at $t = 0$ (dotted) has the slope $F_0/m$ for all three curves. This tangent reaches $v_t$ at $t = \tau$. In the moving figure, you set $F_0/m$ and $\tau$.
:::

## A force that depends on the position

The more you stretch a spring, the harder it pulls back: its force depends on the position. When the force is $F(x)$, we cannot separate $v$ from $t$, because $x$ is in the way. Multiply both sides of $m\,\mathrm{d}v/\mathrm{d}t = F(x)$ by $v = \mathrm{d}x/\mathrm{d}t$. The left side is the time derivative of $\tfrac{1}{2}mv^2$. Integrate over the time:
$$ \tfrac{1}{2}mv^2 - \tfrac{1}{2}mv_0^2 = \int_{x_0}^{x} F(x')\,\mathrm{d}x'. $$ {#eq:force-of-x}
This gives the speed at each position, and a second integral gives the time. The left side is the change of the kinetic energy, and the right side is the work of the force. Chapter 6 starts from this equation.

## A model of a sprinter

At the start of a \qty{100}{m} race, a sprinter speeds up fast. Then the acceleration falls, and after about \qty{50}{m} the speed hardly changes. The simplest model of this run is the linear-drag equation of @der:linear-drag-velocity, with a time $\tau$ that we fit to the data.

::: model mod:sprinter (The sprinter model)
A sprinter of mass $m$ runs on a straight line from rest at $t = 0$. The mean horizontal force on the runner over each step is
$$ F = F_0 - \frac{mv}{\tau}, $$
so that $v(t)$ and $x(t)$ are those of @eq:linear-drag-v with the top speed $v_\text{max} = F_0\tau/m$. The assumptions are:

- the force averaged over one step is a smooth function of the speed only, and the changes of speed within each step do not matter;
- the force falls on a straight line from $F_0$ at rest to zero at $v_\text{max}$;
- $t = 0$ is the start of the motion, the time of the gun plus the reaction time;
- the runner does not slow down near the end of the race.
:::

The only horizontal forces on the runner are the push of the ground on the feet and the drag of the air. So the model does not say that a force $F_0$ pushes and a drag $mv/\tau$ holds back. It says that the faster the runner goes, the less forward push the legs can get from the ground. Muscles give less force when they shorten faster, and the time of contact of each foot gets shorter.

@fig:sprinter-model fits the model to the \qty{10}{m} split times of Usain Bolt in the \qty{100}{m} final of the World Championships in Berlin, 2009 [@graubner2011]. The source gives the times to \qty{0.01}{s}, with an uncertainty of \qty{0.02}{s} on each. We subtract the reaction time of \qty{0.146}{s} from each time. The two parameters are $v_\text{max}$ and $\tau$. A fit by least squares gives $v_\text{max} = \qty{12.21}{m/s} \pm \qty{0.05}{m/s}$ and $\tau = \qty{1.24}{s} \pm \qty{0.02}{s}$. The sum of the squares of the residuals, each divided by \qty{0.02}{s}, is 3.4 for 8 degrees of freedom. All residuals are less than \qty{0.025}{s}, so the model fits the race to within the errors of the times. The model gives \qty{9.57}{s} for the \qty{100}{m}, and the race took \qty{9.58}{s}. The two uncertainties above are not independent: a larger $v_\text{max}$ goes with a larger $\tau$ (correlation 0.94).

::: figure fig:sprinter-model {fig=m1-03-sprinter-model width=1 alt="Top: the time at each 10 metre mark of Bolt's 2009 final, after the reaction time, with error bars of 0.02 seconds, and the fitted curve of the sprinter model through them. Bottom: the residuals, all within 0.025 seconds of zero, with error bars."}
The sprinter model fitted to the \qty{10}{m} split times of Bolt, Berlin 2009 [@graubner2011], after the reaction time of \qty{0.146}{s}. (a) The position against the time. The error bars of \qty{0.02}{s} on each time are shorter than the dots are wide. The curve is @eq:linear-drag-v with the fitted parameters. (b) The residuals, the measured time minus the time of the model at each mark.
:::

::: example ex:sprinter (The top speed and the force of a sprinter)
From the fit, find the top speed of Bolt in the model and his acceleration at the start. Then find the forward force on a runner of \qty{90}{kg} at the start, after \qty{1}{s} and at \qty{3}{s}.

The fit gives $\tau = \qty{1.24}{s}$, and the top speed of the model is $v_\text{max} = \qty{12.21}{m/s}$, or \qty{44.0}{km/h}. At $t = 0$ the speed is zero, so the force is $F_0$ and the acceleration is $F_0/m = v_\text{max}/\tau$. With the values of the fit before rounding, this is $\qty{9.9}{m/s^2} \pm \qty{0.1}{m/s^2}$. This is about $g$. For a runner of mass $m = \qty{90}{kg}$, $F_0 = \qty{90}{kg} \times \qty{9.9}{m/s^2} = \qty{890}{N}$, about the weight of the runner. The net force is $m\,\mathrm{d}v/\mathrm{d}t = F_0 e^{-t/\tau}$, as @fig:sprinter-force shows. After \qty{1}{s} it is $\qty{890}{N} \times e^{-1/1.24} = \qty{400}{N}$, and at \qty{3}{s} it is \qty{79}{N}. The model reaches 95 percent of the top speed at $t = \tau\ln 20 = \qty{3.7}{s}$, after about \qty{31}{m}.

The laser record of the same race gives a top speed of \qty{12.34}{m/s} at \qty{68}{m} [@graubner2011]. The model is 1 percent lower. It cannot have a peak, because it has no slowing down at the end.
:::

::: figure fig:sprinter-force {fig=m1-03-sprinter-force width=1 alt="Left: the free-body diagram of a sprinter with the weight down, the push of the ground up and forward, and a small drag of the air back. Right: the net forward force per kilogram against time, which falls from 9.9 newtons per kilogram at the start toward zero after 5 seconds."}
The force on the sprinter. (a) The free-body diagram, averaged over one step: the weight $\mathbf{F}_g$, the push $\mathbf{F}_\text{ground}$ of the ground and the drag $\mathbf{F}_D$ of the air. (b) The net horizontal force per kilogram of the model, $(F_0/m)e^{-t/\tau}$. It falls to half its start value after $\tau\ln 2$ = \qty{0.86}{s}.
:::

The air does push the runner back, so part of the term $mv/\tau$ is real drag. An estimate shows how small this part is.

::: estimate est:sprinter-air-drag (The drag of the air on a sprinter)
The drag of the air is $\tfrac{1}{2}C_\mathrm{D}\rho Av^2$ (Chapter 4). Take the density of air $\rho = \qty{1.2}{kg/m^3}$ and, for an upright runner, a drag area $C_\mathrm{D}A$ of about \qty{0.4}{m^2}, a value that we assume. At \qty{12.2}{m/s} the drag is $\tfrac{1}{2} \times \qty{0.4}{m^2} \times \qty{1.2}{kg/m^3} \times (\qty{12.2}{m/s})^2 \approx \qty{36}{N}$. For a runner of \qty{90}{kg} the model term $mv/\tau$ at the same speed is $F_0 = \qty{890}{N}$. The air is about 4 percent of it. Most of the fall of the net force comes from the legs, not from the air.
:::

## The Euler method

Many forces depend on $t$, $x$ and $v$ together, and then there is usually no formula that solves the equation. A computer then takes small steps in time. Write $x_n$ and $v_n$ for the position and the velocity at $t_n = n\,\Delta t$, with a step $\Delta t$. Over one short step, take the acceleration and the velocity as constant at their values at the start of the step:
$$ v_{n+1} = v_n + a_n\,\Delta t, \qquad x_{n+1} = x_n + v_n\,\Delta t, \qquad a_n = \frac{F(t_n, x_n, v_n)}{m}. $$ {#eq:euler}
This is the [Euler method]{.idx} (math3:N1, Chapter 17). Each step uses only what we know at the start of the step.

::: example ex:euler-step (One Euler step by hand)
Take a rounded sprinter model with $F/m = (\qty{10}{m/s^2}) - v/(\qty{1.0}{s})$, from rest, and a step $\Delta t = \qty{0.1}{s}$. Make three Euler steps and compare with @eq:linear-drag-v.

At $t_0 = 0$: $v_0 = 0$, so $a_0 = \qty{10}{m/s^2}$. The first step gives $v_1 = 0 + \qty{10}{m/s^2} \times \qty{0.1}{s} = \qty{1.0}{m/s}$ and $x_1 = 0 + 0 \times \qty{0.1}{s} = 0$. Then $a_1 = \qty{10}{m/s^2} - \qty{1.0}{m/s^2} = \qty{9.0}{m/s^2}$, so $v_2 = \qty{1.0}{m/s} + \qty{0.90}{m/s} = \qty{1.9}{m/s}$ and $x_2 = 0 + \qty{1.0}{m/s} \times \qty{0.1}{s} = \qty{0.10}{m}$. The third step gives $a_2 = \qty{8.1}{m/s^2}$, $v_3 = \qty{2.71}{m/s}$ and $x_3 = \qty{0.29}{m}$. The exact values at $t = \qty{0.3}{s}$ are $v = \qty{10}{m/s} \times (1 - e^{-0.3}) = \qty{2.59}{m/s}$ and $x = \qty{0.41}{m}$. Euler's speed is 5 percent too high, because it uses the largest acceleration of each step for the whole step. Its position is 29 percent too low, because it uses the smallest speed of each step for the whole step.
:::

The program `examples/M1/newton1d` makes these steps. Its Euler step is the listing below.

```go file=examples/M1/newton1d/newton1d.go region=euler
a := f(s.T, s.X, s.V) / m // acceleration at the start of the step
return State{
    T: s.T + h,
    X: s.X + s.V*h,
    V: s.V + a*h,
}
```

The [midpoint method]{.idx} makes the step with the acceleration and the velocity at the middle of the step. It first takes a half step with Euler's method, then uses the values there for the whole step:

```go file=examples/M1/newton1d/newton1d.go region=midpoint
a := f(s.T, s.X, s.V) / m
tm := s.T + h/2 // the middle of the step
xm := s.X + s.V*h/2
vm := s.V + a*h/2
am := f(tm, xm, vm) / m // acceleration at the middle
return State{
    T: s.T + h,
    X: s.X + vm*h,
    V: s.V + am*h,
}
```

The tests of the program compare both methods with the exact solutions for a constant force and for the linear drag. For a constant force the midpoint method is exact, and Euler's position is too small by $F_0 t\,\Delta t/(2m)$.

@fig:euler-steps shows the Euler steps against the exact solution, and @fig:euler-error shows how the error depends on the step. When the step is halved, the error of the Euler method at a fixed time falls by a factor 2, and that of the midpoint method by a factor 4. The Euler method is of the first order and the midpoint method of the second order (math3:N1, Chapter 13). With $\Delta t = \qty{0.1}{s}$, the error of the speed at $t = \qty{2}{s}$ is \qty{0.14}{m/s} for Euler and \qty{0.0049}{m/s} for the midpoint method. The midpoint method needs two forces for each step instead of one, but for the same error it needs far fewer steps.

::: figure fig:euler-steps {fig=m1-03-euler-steps width=0.9 alt="Speed against time from 0 to 3 seconds for the rounded sprinter model. The exact curve rises toward 10 metres per second. Euler points with a step of 0.5 seconds lie above the curve, and points with a step of 0.1 seconds lie close to it. Midpoint points with a step of 0.5 seconds lie almost on the curve."}
The Euler method for the rounded sprinter model, $F/m = \qty{10}{m/s^2} - v/(\qty{1.0}{s})$, from rest. The line is the exact speed. Euler steps of $\Delta t$ = \qty{0.5}{s} overshoot the curve, and steps of \qty{0.1}{s} lie near it. Midpoint steps of \qty{0.5}{s} lie about as close as Euler steps of \qty{0.1}{s}, with less than half the computations of the force.
:::

::: figure fig:euler-error {fig=m1-03-euler-error width=0.8 alt="Log-log plot of the error of the speed at 2 seconds against the step from 0.0125 to 0.4 seconds. The Euler points lie on a line of slope 1 and the midpoint points on a steeper line of slope 2, below the Euler line."}
The error of the speed at $t$ = \qty{2}{s} against the step $\Delta t$, for the model of @fig:euler-steps, from `newton1d`. The Euler error falls as $\Delta t$ (slope 1) and the midpoint error as $(\Delta t)^2$ (slope 2).
:::

::: check chk:equations-of-motion
1. A constant force of \qty{6.0}{N} acts on a body of \qty{2.0}{kg} at rest from $t = 0$. Find its velocity and its position at $t = \qty{3.0}{s}$.
2. In the sprinter model, what is the speed at $t = \tau$, as a fraction of $v_\text{max}$?
3. One Euler step with $\Delta t = \qty{0.2}{s}$ starts with $x = \qty{1.0}{m}$, $v = \qty{2.0}{m/s}$ and $a = \qty{-3.0}{m/s^2}$. What are $x$ and $v$ after the step?
:::
