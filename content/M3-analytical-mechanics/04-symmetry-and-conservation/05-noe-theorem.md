---
title: Noether's theorem
---

Three sections have found three conserved quantities by the same steps. Make a small change of every path, find that $\mathcal{L}$ does not change, and use Lagrange's equations to turn that into a constant. Is there one rule behind the three? Emmy Noether found it in 1918, and this section states it, proves it and uses it on two new symmetries.

## A family of transformations

A shift, a turn and a step in time are each a family of changes, one for each size $\varepsilon$. For small $\varepsilon$ each moves every coordinate by an amount proportional to $\varepsilon$:

$$ q_j \to q_j + \varepsilon K_j , $$ {#eq:noe-family}

with $K_j$ a function that may depend on the coordinates, the rates and the time. A shift by $\varepsilon\mathbf{n}$ has $\mathbf{K}_i = \mathbf{n}$ for every particle. A turn by $\varepsilon$ about $\mathbf{n}$ has $\mathbf{K}_i = \mathbf{n}\times\mathbf{r}_i$, by @eq:noe-turn. The rates change by $\varepsilon\dot K_j$, since the change of a rate is the rate of the change.

The family is a symmetry when it takes true motions to true motions. @fig:noe-family shows a puck tied by a spring to a pin on an air table. Its path is an ellipse, and the same ellipse turned about the pin is again a path the puck can follow. When the pull of the spring differs between two directions, the turned ellipse is not a path at all.

::: figure fig:noe-family {fig=m3-04-family interactive=noe-symmetry width=1}
A puck on an air table, tied to a pin by springs, computed for \qty{1}{s}. (a) Springs that pull the same in every direction: the path (grey) and the path that starts from the turned start (ink) are the same ellipse, turned by $40^\circ$. (b) Springs twice as stiff along $y$: the path from the turned start (ink) is not the turned path (dashed).
:::

In the moving version of @fig:noe-family, you turn the start of the puck by any angle and set the stiffness along $y$. With equal springs the new path is always the old one turned, and the figure shows that $L_z$ stays the same along it. With unequal springs $L_z$ rises and falls, and the figure gives its least and greatest values.

## The theorem

Lagrange's equations do not change when $\mathcal{L}$ gains the rate of a function $F(q, t)$, as Chapter 3 showed (@eq:act-total-derivative). So a family is still a symmetry when it changes $\mathcal{L}$ by a total derivative, and the theorem allows this.

::: definition def:noe-noether (Noether's theorem)
**Noether's theorem**: suppose that the family @eq:noe-family changes the Lagrangian, for every path and to first order in $\varepsilon$, by the rate of a function: $\delta\mathcal{L} = \varepsilon\,\mathrm{d}F/\mathrm{d}t$. Then along every true motion the quantity
$$ Q = \sum_j p_j K_j - F $$ {#eq:noe-noether}
stays constant. Here $p_j = \partial\mathcal{L}/\partial\dot q_j$ are the generalized momenta.
:::

::: derivation der:noe-noether (Noether's theorem)
The change of $\mathcal{L}$ to first order in $\varepsilon$ is
$$ \delta\mathcal{L} = \varepsilon\sum_j\Bigl(\frac{\partial\mathcal{L}}{\partial q_j}K_j + \frac{\partial\mathcal{L}}{\partial\dot q_j}\dot K_j\Bigr) . $$
On a true motion, Lagrange's equations @eq:noe-lagrange-p replace $\partial\mathcal{L}/\partial q_j$ by $\dot p_j$. The bracket becomes $\dot p_jK_j + p_j\dot K_j$, the rate of $p_jK_j$. So
$$ \delta\mathcal{L} = \varepsilon\,\frac{\mathrm{d}}{\mathrm{d}t}\sum_j p_jK_j . $$
By the assumption the same change is $\varepsilon\,\mathrm{d}F/\mathrm{d}t$. Subtract the two: the rate of $\sum_j p_jK_j - F$ is zero.
:::

The proof uses Lagrange's equations once, and nothing else. It needs a family that depends smoothly on $\varepsilon$, so that a first-order change exists. A mirror is a symmetry of many systems, but it has no small version, and it gives no conserved quantity.

## The old results again

A cyclic coordinate $q_k$ is the simplest case. The family that shifts $q_k$ alone has $K_k = 1$, the other $K_j = 0$, and $F = 0$, so @eq:noe-noether gives $Q = p_k$. A shift of all particles by $\varepsilon\mathbf{n}$ gives $Q = \mathbf{n}\cdot\mathbf{P}$, and a turn about $\mathbf{n}$ gives

$$ Q = \sum_i m_i\dot{\mathbf{r}}_i\cdot(\mathbf{n}\times\mathbf{r}_i) = \mathbf{n}\cdot\sum_i \mathbf{r}_i\times m_i\dot{\mathbf{r}}_i = \mathbf{n}\cdot\mathbf{L} . $$

The step in time fits too, though it moves no point of space. Shift a motion later by $\varepsilon$: each coordinate becomes $q_j(t - \varepsilon) = q_j - \varepsilon\dot q_j$. Here $K_j = -\dot q_j$, which depends on the rates. If $t$ is missing from $\mathcal{L}$, the shifted path has the shifted Lagrangian, $\delta\mathcal{L} = -\varepsilon\,\mathrm{d}\mathcal{L}/\mathrm{d}t$, so $F = -\mathcal{L}$. Then $Q = -\sum_j p_j\dot q_j + \mathcal{L} = -h$, and the energy function of @eq:noe-energy-function is kept.

## A Lagrangian that changes by a total derivative

Lift a thrown ball by $\varepsilon$. The kinetic energy stays the same and $U = mgz$ grows by $mg\varepsilon$, so the Lagrangian changes. The change is a constant, $-mg\varepsilon$, and a constant is the rate of $-mgt$. So the lift is a symmetry with $K_z = 1$ and $F = -mgt$, and Noether's theorem keeps

$$ Q = m\dot z + mgt . $$ {#eq:noe-fall}

This is the vertical momentum, with the steady loss $mgt$ added back. The lifted path is a true path, as everyone who has thrown from a balcony knows. Momentum is not kept, but a conserved quantity still is.

## The Galilean boost

A train that runs at a steady speed is as good a laboratory as the platform. In it all particles get the extra velocity $\varepsilon\mathbf{n}$, so their places change by $\varepsilon\mathbf{n}\,t$ and $\mathbf{K}_i = \mathbf{n}\,t$. This change of frame is a Galilean transformation, a boost. The distances between the particles do not change, so $U$ does not. The kinetic energy changes, to first order, by

$$ \delta K = \varepsilon\sum_i m_i\dot{\mathbf{r}}_i\cdot\mathbf{n} = \varepsilon\,\frac{\mathrm{d}}{\mathrm{d}t}\bigl(M\mathbf{R}\cdot\mathbf{n}\bigr) , $$

with $\mathbf{R}$ the place of the centre of mass. That is a total derivative, with $F = M\mathbf{R}\cdot\mathbf{n}$. Noether's theorem keeps $Q = \sum_i m_i\dot{\mathbf{r}}_i\cdot\mathbf{n}\,t - M\mathbf{R}\cdot\mathbf{n}$, and for all three directions

$$ \mathbf{P}\,t - M\mathbf{R} = \text{constant} = -M\mathbf{R}(0) . $$ {#eq:noe-boost}

Since $\mathbf{P}$ is constant too, $\mathbf{R} = \mathbf{R}(0) + \mathbf{P}t/M$. The centre of mass moves in a straight line at a steady speed. M1 found this from the third law (@eq:cm-motion). Here it is the conserved quantity of the boost.

::: example ex:noe-boost (The conserved quantity of a boost)
*Problem.* Two carts of $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{3.0}{kg}$ on an air track are joined by a spring of stiffness \qty{12}{N/m}, at its natural length of \qty{0.50}{m}. At $t = 0$ cart 1 is at $x = 0$ and moves at \qty{0.40}{m/s}, and cart 2 is at $x = \qty{0.50}{m}$ and moves at \qty{-0.20}{m/s}. Find the conserved quantity of the boost along the track, and the place of the centre of mass at $t = \qty{2.0}{s}$.

*Solution.* The momentum is $P = (\qty{1.0}{kg})(\qty{0.40}{m/s}) + (\qty{3.0}{kg})(\qty{-0.20}{m/s}) = \qty{-0.20}{kg.m/s}$. At $t = 0$, $MX = (\qty{3.0}{kg})(\qty{0.50}{m}) = \qty{1.5}{kg.m}$. So @eq:noe-boost gives $Q = Pt - MX = \qty{-1.5}{kg.m}$, at every time. At \qty{2.0}{s}, $MX = Pt - Q = \qty{1.1}{kg.m}$, and $X = \qty{0.275}{m}$.

*Check.* The spring enters neither $P$ nor $Q$. It makes the carts swing about the centre of mass at $\omega = \sqrt{k(m_1 + m_2)/(m_1m_2)} = \qty{4.0}{rad/s}$. Their speeds about it at the start are $\pm\qty{0.60}{m/s}$ apart, so the spring stretches by at most $\qty{0.60}{m/s}/\omega = \qty{0.15}{m}$, and the carts never meet.
:::

::: figure fig:noe-boost {fig=m3-04-boost width=0.8}
The carts of @ex:noe-boost, computed for \qty{3}{s}. The places of the two carts (grey) swing as the spring stretches and shrinks. The centre of mass (ink) moves on a straight line, back along the track at \qty{0.05}{m/s}.
:::

The places of the carts wobble, but their centre of mass does not (@fig:noe-boost). The quantity $Q$ is the place where the centre of mass was at $t = 0$, times $-M$. It is a constant of a different kind from $P$, because its formula contains the time.

## Emmy Noether's paper

Noether proved the theorem in Göttingen in 1918, while Hilbert and Klein worked on the energy of Einstein's new theory of gravity [@noether1918]. Her paper treats families with any number of parameters, and also symmetries that may change from place to place, as in general relativity. The first case is the theorem of this section. The second explains why the energy of a field of gravity is hard to pin down.

The theorem also runs backwards. A conserved quantity $Q(q, p)$ generates a family of changes, and the family leaves $\mathcal{L}$ unchanged up to a total derivative. Chapter 10 shows this in the language of Hamilton.

::: check chk:noe-theorem
1. For a turn of a single particle in a plane, $\delta x = -\varepsilon y$ and $\delta y = \varepsilon x$. Find $K_x$, $K_y$ and the conserved $Q$.
2. A ball of \qty{0.20}{kg} is thrown up at \qty{5.0}{m/s}. Find $Q$ of @eq:noe-fall at $t = 0$ and at $t = \qty{0.80}{s}$.
3. Why does the mirror $x \to -x$ give no conserved quantity, though many Lagrangians do not change under it?
4. In @ex:noe-boost, where was the centre of mass at $t = \qty{-1.0}{s}$?
:::
