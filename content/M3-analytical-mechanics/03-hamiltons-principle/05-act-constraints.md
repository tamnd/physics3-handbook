---
title: Constraints and equivalent Lagrangians
---

Chapter 2 handled a constraint it did not want to solve with a multiplier (@sec:lag-multipliers). It also found that many Lagrangians give one motion (@mis:lag-unique). Both ideas take a simpler form in the language of paths. This section puts a constraint into the action, hangs a chain from two nails, and changes the Lagrangian by a total derivative.

## Constraints in the action

Suppose the coordinates $q_1, \dots, q_n$ are tied by a constraint $f(q, t) = 0$. Then the bends $\eta_j$ cannot be chosen freely, and the last step of @der:act-euler-lagrange fails. Lagrange's way out is to add the constraint to the integrand, with an unknown function $\lambda(t)$:

$$ S' = \int_{t_1}^{t_2} \bigl(\mathcal{L} + \lambda f\bigr)\,\mathrm{d}t . $$ {#eq:act-constrained-action}

Treat $\lambda$ as one more coordinate, and bend every coordinate freely. A bend of $\lambda$ by itself changes $S'$ by $\int f\,\delta\lambda\,\mathrm{d}t$. For a stationary $S'$ this must vanish for every $\delta\lambda$, so $f = 0$ at every instant: the constraint comes back. A bend of $q_j$ gives Lagrange's equation of $\mathcal{L} + \lambda f$, and that is @eq:lag-multiplier. The multiplier is the size of the force of constraint, as in Chapter 2.

A body at rest is a path that does not move. Its kinetic energy is zero, so its action is $-U\,(t_2 - t_1)$. Among states of rest, a stationary action is a stationary potential energy. Statics is the case of Hamilton's principle with no motion, and a constraint enters it in the same way.

::: example ex:act-chain (A chain between two nails)
*Problem.* A chain \qty{1.0}{m} long, of mass \qty{0.10}{kg}, hangs from two nails \qty{0.80}{m} apart at the same height. Find its shape, its sag and the tension at its lowest point and at the nails.

*Solution.* Let $y(x)$ be the height of the chain, with $x$ from the middle, and let $\mu = \qty{0.10}{kg/m}$ be its mass per length. Its potential energy is $\int\mu g y\,\mathrm{d}s$, with $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$. The length $\int\mathrm{d}s = \ell$ is fixed for the whole chain, so the multiplier is one number $\lambda$. Make $\int(\mu g y - \lambda)\sqrt{1 + y'^2}\,\mathrm{d}x$ stationary. With $Y = y - \lambda/(\mu g)$ the integrand is $\mu g\,Y\sqrt{1 + Y'^2}$. It does not contain $x$, so $Y'\,\partial G/\partial Y' - G$ is the same at every $x$, for $G = Y\sqrt{1 + Y'^2}$. Multiply Lagrange's equation by $Y'$ to see it. This gives $Y/\sqrt{1 + Y'^2} = b$, a constant, and so

$$ Y = b\cosh\frac{x}{b} . $$ {#eq:act-catenary}

This curve is the catenary. Let $s = \qty{0.40}{m}$ be half the distance between the nails. The length is $2b\sinh(s/b) = \qty{1.0}{m}$, which gives $b = \qty{0.338}{m}$. The sag is $b\cosh(s/b) - b = \qty{0.265}{m}$. Each nail holds up half the weight, \qty{0.491}{N}. The slope there is $\sinh(s/b) = 1.48$, so the horizontal pull is $F_0 = \qty{0.491}{N}/1.48 = \qty{0.332}{N}$, the same as $\mu g b$. The tension is $F_0\sqrt{1 + Y'^2} = \mu g Y$. It is \qty{0.332}{N} at the lowest point and \qty{0.592}{N} at the nails.

*Check.* At the nails $\sqrt{0.332^2 + 0.491^2} = 0.592$, as it should be. The tension $\mu g Y$ would vanish at $Y = 0$, which lies \qty{0.338}{m} below the lowest point. That level is fixed by $\lambda$, so here the multiplier sets the tension, as for the rope of @eq:lag-tension. A parabola of the same length sags \qty{0.270}{m}, and its potential energy is \qty{0.14}{mJ} higher.
:::

The catenary and the parabola of the same length are hard to tell apart by eye (@fig:act-chain). The difference in energy is small because the catenary is stationary: a curve near it changes $U$ only to second order.

::: figure fig:act-chain {fig=m3-03-chain width=0.6}
The chain of @ex:act-chain, to scale. The catenary (ink) hangs between the nails. A parabola of the same length (dashed) sags a little lower. The dashed line below marks the level $Y = 0$ of zero tension, fixed by the multiplier.
:::

## Equivalent Lagrangians

Add to $\mathcal{L}$ the time derivative of any function $F(q, t)$. The action of a path changes by

$$ S' - S = \int_{t_1}^{t_2}\frac{\mathrm{d}F}{\mathrm{d}t}\,\mathrm{d}t = F(q_2, t_2) - F(q_1, t_1) . $$ {#eq:act-total-derivative}

The change depends only on the ends, and every path between the same ends shares them. So all paths shift by the same amount, and the stationary one stays where it was. Two Lagrangians that differ by a total time derivative are **equivalent Lagrangians**: they give the same motion. Chapter 2 found this by working out Lagrange's equations (@exr:lag-total-derivative). With the action it takes one line.

::: example ex:act-cyclist (The throw seen by a cyclist)
*Problem.* A cyclist rides beside the throw of @ex:act-throw at $v_x = \qty{4.0}{m/s}$. She passes the thrower at the throw and the catcher at the catch. She uses $x' = x - v_x t$ and her own Lagrangian $\tfrac12 m(\dot x'^2 + \dot z^2) - mgz$. Show that hers differs from the thrower's by a total derivative. Find her action of the true path.

*Solution.* With $\dot x = \dot x' + v_x$, the thrower's Lagrangian is $\tfrac12 m(\dot x' + v_x)^2 + \tfrac12 m\dot z^2 - mgz$. This is hers plus $mv_x\dot x' + \tfrac12 mv_x^2$, the time derivative of $F = mv_x x' + \tfrac12 mv_x^2 t$. For her the ball leaves and lands at $x' = 0$. By @eq:act-total-derivative her action is lower by $F(T) - F(0) = \tfrac12 mv_x^2 T = \qty{1.20}{J.s}$. So it is $\qty{0.599}{J.s} - \qty{1.20}{J.s} = \qty{-0.601}{J.s}$.

*Check.* For her the ball goes straight up and down, and $-mg^2T^3/24 = \qty{-0.601}{J.s}$ from @eq:act-throw with $v_x = 0$. Each trial path $z_a$ loses the same \qty{1.20}{J.s}, so both actions are lowest at $a = 1$ (@fig:act-shift).
:::

::: figure fig:act-shift {fig=m3-03-shift width=0.6}
The actions of the trial paths $z_a$ of a throw, against $a$. The upper parabola uses the Lagrangian of the thrower, the lower one that of the cyclist. They differ by the same amount for every path, so both have their lowest point at the true path $a = 1$.
:::

A frame that speeds up gives more. A lift rises with the steady acceleration $A$, and $z'$ is the height of a ball above its floor, $z = z' + Z(t)$. Expand $\tfrac12 m\dot z^2 - mgz$, and drop the terms that are a total derivative. The term $m\dot z'\dot Z$ is $\frac{\mathrm{d}}{\mathrm{d}t}(mz'\dot Z) - mz'A$, and terms in $t$ only are total derivatives too. What is left is

$$ \mathcal{L}' = \tfrac12 m\dot z'^2 - m(g + A)\,z' . $$ {#eq:act-lift}

Inside the lift the ball moves as if gravity were $g + A$. No force was added. The change of frame changed the Lagrangian only by a total derivative and a new constant in $U$.

## Forces with no potential

Friction and drag have no potential, and Hamilton's principle as it stands cannot hold them. Chapter 2 kept such forces as $Q_j'$ on the right of Lagrange's equations (@eq:lag-nonpotential). The same can be done for paths. Ask that

$$ \delta S + \int_{t_1}^{t_2}\sum_j Q_j'\,\delta q_j\,\mathrm{d}t = 0 $$ {#eq:act-nonpotential}

for every bend with fixed ends. The steps of @der:act-euler-lagrange then give @eq:lag-nonpotential. But the rule is no longer the statement that one number is stationary. The extra term is the work of $Q_j'$ along the bend, and it is not the change of any integral. Friction comes from many atoms whose forces do have a potential. The energy it takes goes into their motion, which the coordinates $q_j$ do not follow.

::: check chk:act-constraints
1. Why does a bend of $\lambda$ by itself in @eq:act-constrained-action bring back the constraint?
2. A chain \qty{2.0}{m} long hangs between nails \qty{1.6}{m} apart at the same height. Use @ex:act-chain to find its sag without a new computation.
3. Which function $F(z, t)$ turns $\tfrac12 m\dot z^2 - mgz$ into $\tfrac12 m\dot z^2 + mgt\dot z$?
4. A lift going up slows down at \qty{2.0}{m/s^2}. With what acceleration does a ball fall inside it?
:::
