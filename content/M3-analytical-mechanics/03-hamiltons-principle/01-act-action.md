---
title: The action of a path
---

A thrown ball could follow many curves from your hand to a friend's hand in one second. Lagrange's equations pick one of them by looking at each instant in turn. Is there a way to rate a whole curve at once, so that the true one stands out? This section gives each path a number, its action, and computes it for a throw and for the paths near it.

## A number for each path

Take a system with the Lagrangian $\mathcal{L}(q, \dot q, t)$ of Chapter 2. A path is any choice of the coordinates as functions of time, $q(t)$, from the time $t_1$ to the time $t_2$. It need not obey any law of motion. Along it the rates $\dot q(t)$ follow from the path itself, so $\mathcal{L}$ is a known function of time. The **action** of the path is the integral

$$ S = \int_{t_1}^{t_2} \mathcal{L}(q, \dot q, t)\,\mathrm{d}t . $$ {#eq:act-action}

Each path gets one number. A function that turns a whole function into a number is a functional, in the language of F4, Chapter 13. The unit of the action is the joule second, which is also $\mathrm{kg\,m^2/s}$, the unit of angular momentum. Since $\mathcal{L} = K - U$, the action grows where the path is fast and falls where it is high.

## The action of a throw

The throw of @fig:act-opening is a fair test. Its true path is known from M1, so the action of every other path can be held against it.

::: example ex:act-throw (The action of a throw)
*Problem.* A ball of \qty{0.15}{kg} goes from one hand to another \qty{4.0}{m} away, at the same height, in $T = \qty{1.0}{s}$. Compare the action of the paths $z_a(t) = a\,\tfrac12 g\,t(T - t)$ for $a = 0$, $0.5$, $1$, $1.5$ and $2$, with $x = v_x t$ in each.

*Solution.* The true path is $a = 1$. By @eq:projectile-position it starts upward at $\tfrac12 gT = \qty{4.91}{m/s}$ and rises to $gT^2/8 = \qty{1.23}{m}$. Along every path $\dot x = v_x = \qty{4.0}{m/s}$ and $\dot z_a = a\,\tfrac12 g\,(T - 2t)$. With $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot z^2) - mgz$, the integrals of @chk:act-ready give

$$ S(a) = \tfrac12 m v_x^2 T + \frac{m g^2 T^3}{24}\,(a^2 - 2a) . $$ {#eq:act-throw}

The first term is \qty{1.20}{J.s} and the factor $mg^2T^3/24$ is \qty{0.601}{J.s}. So the straight line, $a = 0$, has $S = \qty{1.20}{J.s}$. The arcs with $a = 0.5$ and $a = 1.5$ have \qty{0.749}{J.s}. The true path has \qty{0.599}{J.s}, and the arc with $a = 2$ has \qty{1.20}{J.s} again.

*Check.* The unit of $mg^2T^3$ is $\mathrm{kg\,(m/s^2)^2\,s^3} = \mathrm{kg\,m^2/s}$, a joule second. @eq:act-throw is $S(1) + (mg^2T^3/24)(a - 1)^2$, a parabola in $a$ with its lowest point at the true path.
:::

::: figure fig:act-family {fig=m3-03-family width=1}
The paths of @ex:act-throw. (a) The paths $z_a(t)$ between the two hands for $a = 0$, $0.5$, $1$, $1.5$ and $2$; the true path $a = 1$ is in ink. (b) The action of each path against $a$, from @eq:act-throw: a parabola whose lowest point is the true path.
:::

This answers the question of @fig:act-predict. The straight line and the high arc tie at \qty{1.20}{J.s}, and the low arc has less, \qty{0.749}{J.s}. The true path, which the figure does not show, has less than all three. The shortest path in space is not the one of smallest action, because the action weighs time, speed and height, not length.

## Where the action comes from

The action of a path is the area under the graph of $\mathcal{L}$ against time, with the parts below zero counted as negative (@fig:act-integrand). Along the true throw the ball is fast and low near the hands, so $\mathcal{L}$ is large there. Near the top it is slow and high, and $\mathcal{L}$ falls below zero.

::: figure fig:act-integrand {fig=m3-03-integrand width=0.8}
The kinetic energy $K$, the potential energy $U$ and the Lagrangian $\mathcal{L} = K - U$ along the true throw of @ex:act-throw, against time. The action is the shaded area under $\mathcal{L}$: the part above zero less the part below it, \qty{0.599}{J.s} in all.
:::

The two terms pull against each other. A higher arc spends more time where $U$ is large, which lowers the action. But to rise higher in the same second the ball must move faster, which raises it. Along the true path the integral of $K$ is \qty{1.80}{J.s} and the integral of $U$ is \qty{1.20}{J.s}. A bend of the path in either direction upsets this balance and raises $S$.

## Bend the true path

The family of @ex:act-throw stretches the true path up and down. A general bend adds any curve $\eta(t)$ to the height, with $\eta = 0$ at both ends. The ball still leaves and reaches the hands on time. For the throw $\mathcal{L}$ is a quadratic in $\dot z$ with no power of $z$ above the first. So the change of the action is exact:

$$ S[z + \eta] = S[z] + \int_0^T \bigl(m\dot z\dot\eta - mg\eta\bigr)\,\mathrm{d}t + \tfrac12 m\int_0^T \dot\eta^2\,\mathrm{d}t . $$ {#eq:act-throw-bend}

Integrate the first term in the middle by parts. The part at the ends holds $\eta(0)$ and $\eta(T)$, which are zero, so the middle integral is $-\int_0^T m(\ddot z + g)\,\eta\,\mathrm{d}t$. Along the true path $\ddot z = -g$, and this term is zero for every bend. What is left is $\tfrac12 m\int\dot\eta^2\,\mathrm{d}t$, which is positive for any bend that is not zero.

::: example ex:act-sine-bend (A sine bend)
*Problem.* Bend the true throw of @ex:act-throw by $\eta = \varepsilon\sin(\pi t/T)$. Find the change of the action for $\varepsilon = \qty{0.10}{m}$ and $\varepsilon = \qty{0.50}{m}$.

*Solution.* Here $\dot\eta = (\pi\varepsilon/T)\cos(\pi t/T)$, and the integral of $\cos^2$ over the throw is $T/2$. So

$$ S - S_\mathrm{true} = \tfrac12 m\,\frac{\pi^2\varepsilon^2}{T^2}\,\frac{T}{2} = \frac{\pi^2 m\varepsilon^2}{4T} . $$ {#eq:act-sine-bend}

With $m = \qty{0.15}{kg}$ and $T = \qty{1.0}{s}$ the factor $\pi^2 m/(4T)$ is \qty{0.370}{J.s/m^2}. A bend of \qty{0.10}{m} raises the action by \qty{0.0037}{J.s}, under one percent of $S$. A bend of \qty{0.50}{m} raises it by \qty{0.093}{J.s}.

*Check.* A bend ten times larger raises the action a hundred times more: the change goes as $\varepsilon^2$. The unit of $m\varepsilon^2/T$ is $\mathrm{kg\,m^2/s}$, a joule second.
:::

::: figure fig:act-bend {fig=m3-03-bend interactive=act-paths width=1}
Bending the true throw by $\eta = \varepsilon\sin(\pi t/T)$. (a) The true path in ink, and the paths bent by $\varepsilon = \qty{0.5}{m}$ up and down in grey; the two ends stay at the hands. (b) The rise of the action against $\varepsilon$, from @eq:act-sine-bend: a parabola with no slope at $\varepsilon = 0$.
:::

This is the main fact of the chapter. A change of the path of the first order in $\varepsilon$ changes the action only at the second order (@fig:act-bend). The same happens to a smooth function $f(x)$ at its lowest point $x_0$: there $f'(x_0) = 0$, and $f$ rises as $\tfrac12 f''(x_0)\,\delta x^2$. A path at which the action has no first-order change is a path of stationary action. @sec:act-principle shows that the true path of every system with a Lagrangian has this property, and that the property gives Lagrange's equations. The lab of this chapter measures the parabola of @fig:act-bend with a filmed throw.

::: check chk:act-action
1. Show that a joule second is the unit of angular momentum, $\mathrm{kg\,m^2/s}$.
2. A ball of \qty{0.15}{kg} is thrown straight up and caught after \qty{2.0}{s}. Find the action of its true path with @eq:act-throw, with $v_x = 0$. Compare it with the action of a ball held still in the hand for the same time.
3. Find the rise of the action of @ex:act-sine-bend for a bend of \qty{0.20}{m}.
4. Why do all the paths of @ex:act-throw share the term $\tfrac12 m v_x^2 T$?
:::
