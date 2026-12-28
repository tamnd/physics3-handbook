---
title: Hamilton's principle
---

The throw of @sec:act-action had a stationary action at its true path, and nowhere else in its family. Is that luck, a property of a ball in uniform gravity? Or does every system with a Lagrangian pick its path this way? This section bends a general path, finds the first-order change of its action, and gets Lagrange's equations from the demand that this change be zero.

## Paths with fixed ends

Take a system with one coordinate $q$ and a path $q(t)$ from $t_1$ to $t_2$. Bend it into the path $q(t) + \varepsilon\eta(t)$, where $\eta$ is any smooth function with

$$ \eta(t_1) = \eta(t_2) = 0 , $$ {#eq:act-fixed-ends}

and $\varepsilon$ is a small number (@fig:act-variation). Every bent path leaves the same place at the same time and arrives at the same place at the same time. For a fixed $\eta$ the action of the bent path is a function $S(\varepsilon)$ of one number. The path $q(t)$ makes the action stationary if $\mathrm{d}S/\mathrm{d}\varepsilon = 0$ at $\varepsilon = 0$, for every $\eta$ that keeps the ends. The first-order change $\delta S = \varepsilon\,(\mathrm{d}S/\mathrm{d}\varepsilon)$ at $\varepsilon = 0$ is the first variation of the action.

::: figure fig:act-variation {fig=m3-03-variation width=0.75}
A path $q(t)$ (ink) and a bent path $q(t) + \varepsilon\eta(t)$ (grey) between the same two ends, at $t_1$ and $t_2$. Below, the bend $\eta(t)$, which is zero at both ends.
:::

## From the action to Lagrange's equation

The first variation has a form that holds for any Lagrangian. The derivation is the one of F4, Chapter 13 for the integral of any function of a curve and its slope.

::: derivation der:act-euler-lagrange (Lagrange's equation from a stationary action)
Along the bent path, $\mathcal{L}$ is $\mathcal{L}(q + \varepsilon\eta, \dot q + \varepsilon\dot\eta, t)$. Differentiate the action with respect to $\varepsilon$ under the integral, and set $\varepsilon = 0$:
$$ \frac{\mathrm{d}S}{\mathrm{d}\varepsilon}\Big|_0 = \int_{t_1}^{t_2} \Bigl(\frac{\partial\mathcal{L}}{\partial q}\,\eta + \frac{\partial\mathcal{L}}{\partial\dot q}\,\dot\eta\Bigr)\,\mathrm{d}t . $$
Integrate the second term by parts:
$$ \int_{t_1}^{t_2} \frac{\partial\mathcal{L}}{\partial\dot q}\,\dot\eta\,\mathrm{d}t = \Bigl[\frac{\partial\mathcal{L}}{\partial\dot q}\,\eta\Bigr]_{t_1}^{t_2} - \int_{t_1}^{t_2} \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q}\,\eta\,\mathrm{d}t . $$
The bracket is zero by @eq:act-fixed-ends. So
$$ \delta S = \varepsilon\int_{t_1}^{t_2} \Bigl(\frac{\partial\mathcal{L}}{\partial q} - \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q}\Bigr)\,\eta\,\mathrm{d}t . $$ {#eq:act-first-variation}
This must vanish for every $\eta$. Suppose the bracket were positive at some time $t_0$. Then it is positive on a short span around $t_0$. A bump $\eta$ that is positive on that span and zero outside it gives $\delta S > 0$ (@fig:act-bump). So the bracket is zero at every time, and
$$ \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q} - \frac{\partial\mathcal{L}}{\partial q} = 0 . $$
The step from "zero for every $\eta$" to "the bracket is zero" is the fundamental lemma of the calculus of variations.
:::

::: figure fig:act-bump {fig=m3-03-bump width=0.75}
Why the bracket of @eq:act-first-variation must be zero everywhere. Suppose it is positive near the time $t_0$ (upper curve). Then the bump $\eta$ that is positive there and zero elsewhere (lower curve) gives a positive $\delta S$.
:::

The result is Lagrange's equation, @eq:lag-euler-lagrange, which Chapter 2 got from d'Alembert's principle. A holonomic system with $n$ independent generalized coordinates has $n$ bends $\eta_j(t)$. They are independent, since each coordinate can be bent without the others. So each bracket is zero on its own, and the $n$ equations of @eq:lag-euler-lagrange follow.

::: definition def:act-hamilton (Hamilton's principle)
**Hamilton's principle**: take all the paths $q_j(t)$ that leave given places at the time $t_1$ and reach given places at the time $t_2$. The motion of the system follows the one whose action is stationary. For a holonomic system whose forces come from a potential, it says the same as Lagrange's equations.
:::

In symbols, with the ends of @eq:act-fixed-ends,

$$ \delta S = \delta\int_{t_1}^{t_2} \mathcal{L}\,\mathrm{d}t = 0 . $$ {#eq:act-hamilton}

## A wrong path changes the action at first order

@eq:act-first-variation gives the slope of the action at any path, true or not. At a wrong path the bracket is not zero, and most bends change the action at first order.

::: example ex:act-first-order (The slope of the action at a wrong path)
*Problem.* Take the paths $z_a$ of @ex:act-throw. Find the first-order change of the action for the bend $\eta = \sin(\pi t/T)$, and evaluate it for $a = 0.5$ and a bend of $\varepsilon = \qty{1.0}{cm}$.

*Solution.* For the height, $\partial\mathcal{L}/\partial z = -mg$ and $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}/\partial\dot z) = m\ddot z_a = -amg$. The bracket of @eq:act-first-variation is $-(1 - a)\,mg$ at every time. The integral of $\sin(\pi t/T)$ over the throw is $2T/\pi$, so

$$ \delta S = -(1 - a)\,\frac{2mgT}{\pi}\,\varepsilon . $$ {#eq:act-first-order}

The factor $2mgT/\pi$ is \qty{0.937}{J.s/m}. For $a = 0.5$ a bend of \qty{1.0}{cm} upward lowers the action by \qty{0.0047}{J.s}.

*Check.* A bend upward makes the low arc more like the true path, so it should lower $S$, and it does. For $a = 1$ the slope is zero for this bend and for every other, as @sec:act-action found. For $a = 2$ the sign turns, and a bend upward raises $S$.
:::

So a wrong path has a slope in the space of paths, and the true path has none. Newton's second law for the height is the statement that the bracket $-mg - m\ddot z$ is zero.

## Two ends instead of a start

Newton's laws and Lagrange's equations need a start: the place and the velocity at one time. Hamilton's principle needs two places at two times instead. Each way gives two numbers for each coordinate, enough to fix one solution of a second-order equation. For the throw, the two hands and the time of one second fix the starting velocity: \qty{4.0}{m/s} across and \qty{4.91}{m/s} up.

The two ways ask different questions about the same motion. Newton asks where a ball goes from a given start. Hamilton asks how a ball gets from here to there in a given time. The ball does not know its end in advance. The principle only picks, among all paths with those ends, the one that obeys Newton's laws at each instant. Usually one path has the two ends. @sec:act-minimum meets a case with many, at the end of half a period of an oscillator.

## One number, any coordinates

The action is the integral of one number, $\mathcal{L}$, over time. Its value for a given motion does not depend on the coordinates that name the positions. So a path that makes the action stationary does so in any coordinates. Lagrange's equations hold in all of them, with no need to change the accelerations from one set to another. Chapter 2 needed @eq:lag-dots and @eq:lag-swap for this. Here it comes free. @ex:lag-polar is an example: the term $r\dot\phi^2$ of a free particle in polar coordinates comes from $\partial\mathcal{L}/\partial r$, with no unit vectors to differentiate.

The principle also reaches past particles. Chapter 14 writes the action of a string as an integral over its length and time, and gets the wave equation of M2 from it. Principles of the same form hold for particles, for fields and, with the time in place of the action, for light.

::: check chk:act-principle
1. Why must the bend $\eta$ be zero at both ends? Which term of the derivation would survive if it were not?
2. Apply @eq:act-first-variation to $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 kx^2$, and find the equation of motion.
3. Use @eq:act-first-order to find $\delta S$ for the path $a = 2$ and a bend of \qty{1.0}{cm} upward.
4. A ball leaves a hand and reaches another hand \qty{6.0}{m} away at the same height after \qty{1.2}{s}. Find the starting velocity that the two ends fix.
:::
