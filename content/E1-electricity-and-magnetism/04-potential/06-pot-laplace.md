---
title: Poisson's and Laplace's equations
---

So far we started from the charges and added up their potentials. In a real device we often know something else. The terminals of a battery hold two electrodes at \qty{9}{V} and \qty{0}{V}, as in @fig:pot-opening, but nobody tells us where the charges on the electrodes sit. In this section we turn Gauss's law into an equation for $V$ itself. Then we solve it on a grid by a simple rule that a computer repeats many times.

## The equations

Gauss's law in differential form, @eq:gau-differential, says $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, where $\rho$ is the charge per volume at the point. By @eq:pot-gradient the field is $\mathbf{E} = -\nabla V$. Put the second into the first. The divergence of a gradient is the sum of the second derivatives, so:

::: derivation der:pot-poisson (Poisson's equation)
In components, $\mathbf{E} = -(\partial V/\partial x, \partial V/\partial y, \partial V/\partial z)$. The divergence adds the derivative of each component along its own axis:
$$ \nabla\cdot\mathbf{E} = -\left(\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} + \frac{\partial^2 V}{\partial z^2}\right) = \frac{\rho}{\varepsilon_0} . $$
The sum in brackets is written $\nabla^2 V$, and $\nabla^2$ is called the [Laplacian]{.idx}. So
$$ \nabla^2 V = -\frac{\rho}{\varepsilon_0} . $$ {#eq:pot-poisson}
:::

::: lean der:pot-poisson
Lean checks this derivation for any function $V$ of $x$, $y$ and $z$, with the partial derivatives of Mathlib along each axis. With $\mathbf{E} = -(\partial V/\partial x, \partial V/\partial y, \partial V/\partial z)$, it shows that $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ holds exactly when @eq:pot-poisson holds. Gauss's law in the form @eq:gau-differential is an assumption here.
:::

This is **Poisson's equation**. It links the second derivatives of the potential at a point to the charge at that same point. The potential itself depends on all the charges. In the space between conductors, and in the air round a charged body, there is no charge, and the equation becomes
$$ \nabla^2 V = 0 . $$ {#eq:pot-laplace}
This is **Laplace's equation**. Most problems with conductors are problems for Laplace's equation: the potential is known on the conductors, and we want it in the empty space between them.

We can test @eq:pot-poisson on the charged ball of @eq:pot-ball. Inside the ball $V = kQ(3R^2 - r^2)/(2R^3)$, and $r^2 = x^2 + y^2 + z^2$. Each of $x^2$, $y^2$ and $z^2$ has the second derivative 2 along its own axis, so $\nabla^2 r^2 = 6$ and $\nabla^2 V = -6kQ/(2R^3) = -3kQ/R^3$. The charge per volume is $\rho = Q/(\tfrac43\pi R^3)$, so $\rho/\varepsilon_0 = 3Q/(4\pi\varepsilon_0R^3) = 3kQ/R^3$. The two sides agree. Outside the ball $V = kQ/r$ satisfies Laplace's equation, as @exr:pot-laplace-check asks you to show.

## The mean of the neighbours

Laplace's equation has a plain meaning. Take a problem that does not change along $z$, as for long conductors or for the thin layer of water in the tray of @fig:pot-opening. Lay a square grid with the step $h$ over the plane. Near a node, a Taylor expansion along $x$ gives
$$ V(x+h) + V(x-h) = 2V(x) + h^2\,\frac{\partial^2 V}{\partial x^2} + \ldots , $$
where the dots are terms of order $h^4$. The same holds along $y$. Add the two, and the sum of the second derivatives is zero by @eq:pot-laplace. So the four neighbours $V_1$ to $V_4$ of a node have the mean, up to terms of order $h^4$,
$$ V_0 = \frac{V_1 + V_2 + V_3 + V_4}{4} . $$ {#eq:pot-mean-value}
In empty space, the potential at each point is the mean of the potentials round it. The same is true for the mean over a circle round the point, of any radius that stays in empty space. If the potential changes along all three axes, the same holds for the mean over a sphere round the point. @fig:pot-mean-value tests it on the tray.

::: figure fig:pot-mean-value {fig=e1-04-mean-value width=1}
(a) A node of a square grid with the step $h$ and its four neighbours. Where there is no charge, $V_0$ is the mean of $V_1$ to $V_4$, @eq:pot-mean-value. (b) The computed potential of the tray of @fig:pot-opening on a circle of radius \qty{2}{cm}, against the angle $\theta$ round the circle. The centre of the circle is \qty{5}{cm} to the right of and \qty{4}{cm} above the centre of the $+$ electrode. The potential changes by about \qty{2.5}{V} round the circle, but its mean (dashed) equals the potential at the centre (dot) to \qty{0.01}{V}.
:::

The rule has a strong consequence. A mean cannot be larger than all the values it is the mean of. So in empty space the potential has no maximum and no minimum: the highest and the lowest values of $V$ lie on the conductors or on the edge of the region. For a charge $q$ the potential energy is $qV$, so in a region with no other charge it also has no minimum. A charge cannot rest in stable equilibrium in an electrostatic field in empty space. Push it, and in at least one direction the force pushes it further away. This is [Earnshaw's theorem]{.idx}, and it is why [traps for single ions]{.idx key="ion trap"} use fields that change in time, or magnetic fields.

A second consequence is that the potential on the edge of a region fixes the potential inside it, if the charges inside the region are given. Take two solutions with the same charges inside and the same values on the edge. Their difference has no charge, so it satisfies Laplace's equation, and it is zero on the edge. It has no maximum or minimum inside, so it is zero everywhere. Chapter 5 uses this [uniqueness]{.idx key="uniqueness theorem"} for the method of images (@sec:cap-images).

## Relaxation

@eq:pot-mean-value gives a way to compute $V$. Fix the potentials on the conductors and on the edge. Guess the potential at the free nodes, for example zero. Then replace the value at each free node by the mean of its four neighbours, and do it again and again. Each pass over the grid is a sweep. The values settle down, and when they stop changing, every free node is the mean of its neighbours: the grid satisfies Laplace's equation. This method is called [relaxation]{.idx key="relaxation method"}. It needs no formula for the field and no knowledge of where the charges sit. [Lewis Fry Richardson]{.idx key="Richardson, Lewis Fry"} used it in 1911, with sweeps done by hand, to find the stresses in a dam [@richardson1911].

::: example ex:pot-relax-hand (Relaxation by hand)
A square box has $3 \times 3$ free nodes inside. The top side of the box is at $V_\text{top} = \qty{100}{V}$ and the other three sides are at \qty{0}{V}. Start with \qty{0}{V} at every free node, and in each sweep compute all the new values from the old ones. @fig:pot-relax-steps shows the grids.

In the first sweep, each node of the top row has the neighbour \qty{100}{V} above it and \qty{0}{V} on its other three sides, so it gets $\qty{100}{V}/4 = \qty{25}{V}$. The other nodes stay at \qty{0}{V}. In the second sweep the top middle node gets $(100 + 25 + 25 + 0)/4 = 37.5$, in volts, and the top corner nodes get $(100 + 25 + 0 + 0)/4 = 31.25$. The middle row gets $25/4 = 6.25$.

The values keep growing, more and more slowly. After 13 sweeps every node is within \qty{0.5}{V} of its final value, and after 19 sweeps within \qty{0.05}{V}. The final values are $300/7 = 42.86$, $1475/28 = 52.68$ and $42.86$ in the top row, $18.75$, $25$ and $18.75$ in the middle row, and $7.14$, $9.82$ and $7.14$ in the bottom row. Check the centre: $(52.68 + 18.75 + 18.75 + 9.82)/4 = 25.00$.

The centre value has a reason. Put each of the four sides in turn at \qty{100}{V}, with the others at \qty{0}{V}. The four grids add up to the grid with all four sides at \qty{100}{V}, which has \qty{100}{V} at every node. By symmetry the four problems give the centre the same value, so each gives it \qty{25}{V}. @fig:pot-four-sides shows the four grids and their sum.
:::

::: figure fig:pot-relax-steps {fig=e1-04-relax-steps width=1 interactive=relaxation}
Relaxation by hand, @ex:pot-relax-hand. The top side of the box is at \qty{100}{V} and the other sides at \qty{0}{V}; the $3 \times 3$ free nodes start at \qty{0}{V}. Each sweep replaces each free value by the mean of its four neighbours from the sweep before. (a) The start. (b) After one sweep. (c) After two sweeps. (d) After many sweeps, the solution: each free value is the mean of its neighbours, and the centre is \qty{25}{V}, a quarter of \qty{100}{V}. The shade of each node shows its value.
:::

::: figure fig:pot-four-sides {fig=e1-04-four-sides width=1}
Why the centre of @fig:pot-relax-steps is at \qty{25}{V}. Each grid is the solution with one side at \qty{100}{V} (colour) and the other three at \qty{0}{V}. The four are the same solution turned by a quarter turn, so they give the centre (outlined) the same value. Their sum has all four sides at \qty{100}{V}, and its solution is \qty{100}{V} at every node, so each grid gives the centre \qty{25}{V}.
:::

Two changes make relaxation much faster. First, use each new value as soon as it is computed, in the same sweep. This is the [Gauss-Seidel method]{.idx}. On the grid of @ex:pot-relax-hand it reaches \qty{0.05}{V} after 10 sweeps instead of 19. Second, move each value past the mean: set
$$ V_\text{new} = V_\text{old} + \omega\,(\bar V - V_\text{old}) , $$
where $\bar V$ is the mean of the four neighbours and the factor $\omega$ lies between 1 and 2. This is [successive over-relaxation]{.idx}. The values creep toward the solution, so a step that goes a little too far saves many steps.

@fig:pot-relax-converge shows the effect on a larger grid, $39 \times 39$ free nodes, with the same boundary. To bring the largest change in a sweep below one millionth of \qty{100}{V}, Gauss-Seidel ($\omega = 1$) needs 1269 sweeps. With $\omega = 1.854$ it needs 90, fourteen times fewer. The best factor for a square of $N \times N$ free nodes is $2/(1 + \sin(\pi/(N+1)))$ [@young1954], which is $1.854$ for $N = 39$. A factor too close to 2 makes the values swing past the solution, and the count of sweeps grows again.

::: figure fig:pot-relax-converge {fig=e1-04-relax-converge width=1}
Over-relaxation on a square box of $39 \times 39$ free nodes, top side at \qty{100}{V}, the other sides at \qty{0}{V}. (a) The number of sweeps until no value changes by more than $10^{-6}$ of \qty{100}{V}, against the factor $\omega$. Gauss-Seidel ($\omega = 1$) needs 1269 sweeps; the best factor, 1.854, needs 90. (b) The largest change in a sweep against the number of sweeps, on a log scale, for $\omega = 1$ (grey) and $\omega = 1.854$ (colour).
:::

::: simulation sim:pot-laplace (Relaxation for conductors at fixed potentials) {sim=laplace}
The program `sims/E1/laplace` solves Laplace's equation on a square grid in a grounded box by over-relaxation, with the best factor for the box. The nodes in a conductor keep its potential. It finds the charge on each conductor from Gauss's law on the grid, and it traces the equipotentials and the field lines for the figures. It tests itself on two coaxial cylinders, where the exact potential is known. Set the exact potential on the nodes inside the inner cylinder and outside the outer one. Then with 20 cells across the box the largest error is $4.2 \times 10^{-3}$ of the voltage, and with 320 cells it is $1.0 \times 10^{-5}$. The error falls as $h^2$, as the Taylor expansion above predicts. If the cylinders are drawn as staircases of whole cells, the shape of the staircase adds an error that falls only as $h$. Change the step with the flag `-h` and the number of field lines with `-lines`. Chapter 5 uses the same program for a capacitor.
:::

## The field at a sharp point

Chapter 5 shows why the charge on a conductor crowds at its sharp points (@sec:cap-conductors). Relaxation shows by how much. @fig:pot-sharp-point is the result of `sims/E1/laplace` for a long conductor with a pointed nose. In cross section it is a circle of radius $R$ with two straight flanks that meet at a tip of $45^\circ$, $2.6R$ from the centre. It is held at the potential $V$ inside a grounded square box of side $12R$, and the grid has the step $0.025R$.

The field lines start at equal steps of the flux, so where they crowd, the field is strong. Of the 26 lines, 14 leave the flanks and the tip, which are a small part of the surface. Along an equipotential close to the surface, the field is $1.74\,V/R$ at the tip and $0.49\,V/R$ at the round back, 3.6 times less on this grid. On the flat flanks it is weaker than on the back.

The flux of $\mathbf{E}$ through that equipotential is $3.91\,\varepsilon_0V$ for each unit of length of the conductor. By Gauss's law it equals $Q/\varepsilon_0$, and the charge that the grid finds on the conductor is $3.92\,\varepsilon_0V$. This is a check of the whole computation.

The tip value needs care. At a true point, with no radius at all, the field has no upper bound. On the grid the tip is as sharp as the step, so the tip value grows as the step shrinks: it is $1.14\,V/R$ with the step $0.05R$ and $1.74\,V/R$ with the step $0.025R$. The number shows the trend, not a limit. A real tip has a radius of curvature, and that radius sets the field.

::: figure fig:pot-sharp-point {fig=e1-04-sharp-point width=1}
A conductor with a sharp point at the potential $V$, computed by `sims/E1/laplace` on a grid with the step $0.025R$. It is a circle of radius $R$ with two flanks that meet at a $45^\circ$ tip, $2.6R$ from the centre, in a grounded box of side $12R$. (a) The field lines start at equal steps of the flux: 14 of the 26 lines leave the flanks and the tip, and they crowd at the tip. The dashed equipotentials, $0.3V$ to $0.9V$, follow the shape of the conductor near it and become round further out. (b) The size of the field along the equipotential $0.95V$, against the arc length $s$ from the tip. It is $1.74\,V/R$ at the tip and $0.49\,V/R$ at the round back, 3.6 times less, and weaker on the flanks than on the back. The dashed line is the mean, $0.43\,V/R$.
:::

## Corona discharge

Near a sharp point the field reaches the breakdown field of air at a low voltage. Treat the tip of a needle of radius \qty{0.1}{mm} as a small sphere. By @eq:pot-sphere-limit its field reaches $E_\mathrm{b}$ at $\qty{3e6}{V/m} \times \qty{1e-4}{m} = \qty{300}{V}$. The real onset is higher. Near a small sphere an electron must gain its energy in a thin layer of strong field, so the onset field grows as the radius shrinks. The surface field at which a sphere in air keeps a visible corona fits [Peek's law]{.idx}, $E_\mathrm{c} = \qty{2.97e6}{V/m} \times (1 + 0.485/\sqrt{r/\mathrm{cm}})$, for radii from \qty{1.5}{mm} to \qty{12}{mm} [@riba2018]. A sphere of radius \qty{1.5}{mm} needs about \qty{6.7e6}{V/m}, more than twice $E_\mathrm{b}$. Carried down to \qty{0.1}{mm}, below the measured range, the fit gives \qty{1.7e7}{V/m}, about six times $E_\mathrm{b}$, and so \qty{1.7}{kV} on a lone sphere. @fig:pot-peek shows the fit and the voltage. A needle also has a long shank, which takes charge too and lowers the field at the tip for a given voltage. So a needle starts to glow at a few kilovolts. That is still far below the hundreds of kilovolts of a school Van de Graaff generator.

::: figure fig:pot-peek {fig=e1-04-peek width=1}
Peek's law for a sphere in air. (a) The surface field $E_\mathrm{c}$ at which a corona appears, solid over the measured radii from \qty{1.5}{mm} to \qty{12}{mm} and dashed outside them. It is \qty{6.7e6}{V/m} at \qty{1.5}{mm} and \qty{1.7e7}{V/m} at \qty{0.1}{mm}, far above $E_\mathrm{b}$ (dashed). (b) The voltage $E_\mathrm{c}r$ of a lone sphere at the start of a corona, against $E_\mathrm{b}r$ of @eq:pot-sphere-limit: \qty{1.7}{kV} against \qty{300}{V} at \qty{0.1}{mm}.
:::

In the strong field near the tip, a free electron gains enough energy between collisions to knock electrons out of molecules of the air. The air near the tip glows faintly and conducts, and the charge leaks off into the air as a steady stream of ions. This glow is a **corona discharge**. The field falls fast away from the tip, so the glow stays in a thin layer round it and does not grow into a spark across the gap. Sailors saw it on the masts of ships in storms and called it [St Elmo's fire]{.idx}.

The dome of a high-voltage machine is a large smooth ball for this reason (@sec:cap-conductors). A bump or a speck of dust on the dome raises the field near it above $E_\mathrm{b}$, and the dome leaks its charge there by corona. A Van de Graaff generator also uses corona on purpose: combs of sharp points spray charge onto its belt and take it off again.

::: check chk:pot-laplace
1. The four neighbours of a node in empty space are at \qty{2.0}{V}, \qty{3.0}{V}, \qty{5.0}{V} and \qty{6.0}{V}. What is the potential at the node?
2. Why can the potential in a region with no charge not have a minimum inside the region?
3. Over-relaxation with $\omega = 1.854$ needs 90 sweeps on a grid where Gauss-Seidel needs 1269. What happens if $\omega$ is close to 2?
4. Why does a charged needle lose its charge in air faster than a charged ball at the same potential?
:::
