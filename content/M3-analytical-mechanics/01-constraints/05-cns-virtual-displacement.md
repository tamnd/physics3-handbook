---
title: Virtual displacements and the forces of constraint
---

The wire of the hoop did no work on the bead, and the string of the Atwood machine did no net work on the two masses. Both facts made the energy method work in @sec:cns-generalized-coordinates and @sec:cns-holonomic. Is there one rule behind them? This section finds it. The rule needs a new kind of displacement, one that the constraints allow at a single instant.

## A displacement at a frozen time

Split the force on each particle $i$ into two parts. The [applied force]{.idx} $\mathbf{F}_i^{(\mathrm{a})}$ is given in advance, as the weight or the pull of a spring is. The [force of constraint]{.idx} $\mathbf{F}_i^{(\mathrm{c})}$ is whatever force keeps the constraints, as the push of the wire is. Newton's second law for each particle reads $\mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})} = m_i\ddot{\mathbf{r}}_i$.

A **virtual displacement** is a set of small changes $\delta\mathbf{r}_i$ of the positions that the constraints allow, all made at one fixed time. Nothing moves during it, and no time passes. It compares the configuration with its neighbours at the same instant. In generalized coordinates, change each $q_j$ by $\delta q_j$ and keep $t$ fixed in @eq:cns-positions:

$$
\delta\mathbf{r}_i = \sum_{j=1}^{n} \frac{\partial\mathbf{r}_i}{\partial q_j}\,\delta q_j .
$$ {#eq:cns-virtual-displacement}

The sign $\delta$ marks a virtual change, as $\mathrm{d}$ marks a real one. A real displacement in the time $\mathrm{d}t$ follows from @eq:cns-velocity:

$$
\mathrm{d}\mathbf{r}_i = \sum_{j=1}^{n} \frac{\partial\mathbf{r}_i}{\partial q_j}\,\mathrm{d}q_j + \frac{\partial\mathbf{r}_i}{\partial t}\,\mathrm{d}t .
$$ {#eq:cns-real-displacement}

The two differ by the last term, which is the motion of the constraints themselves. When the constraints are fixed, every real displacement is also a virtual one. When a constraint moves, the real displacement is not virtual.

The turning hoop of @sec:cns-holonomic shows the difference (@fig:cns-virtual-real). In the time $\mathrm{d}t$ the bead slides along the hoop, and the hoop carries it round the axle by $R\Omega\sin\theta\,\mathrm{d}t$. So the real displacement leaves the circle on which the hoop stood at the start. A virtual displacement freezes the hoop where it is. It moves the bead by $R\,\delta\theta$ along the wire as the wire stands at that instant.

::: figure fig:cns-virtual-real {fig=m3-01-virtual-real width=0.75}
The turning hoop seen from above, at two instants. The real displacement $\mathrm{d}\mathbf{r}$ of the bead in the time $\mathrm{d}t$ has a part along the hoop and a part round the axle, because the hoop moves. The virtual displacement $\delta\mathbf{r}$ lies along the hoop as it stands at one instant. The push of the smooth hoop is at right angles to the wire, so it does no work in $\delta\mathbf{r}$.
:::

## Forces that do no virtual work

Now compute the work of the forces of constraint in a virtual displacement, their [virtual work]{.idx}, for the constraints met so far (@fig:cns-ideal).

A smooth wire or surface pushes at right angles to itself, along its normal. A virtual displacement of a bead on it lies along the wire or the surface. So $\mathbf{F}^{(\mathrm{c})}\cdot\delta\mathbf{r} = 0$. This holds for the turning hoop too: at each instant its push is at right angles to the wire, wherever the wire is going.

A light rigid rod between two particles pulls or pushes them with equal and opposite forces along the rod, $\lambda(\mathbf{r}_2 - \mathbf{r}_1)$ on particle 2 and $-\lambda(\mathbf{r}_2 - \mathbf{r}_1)$ on particle 1. Their virtual work is

$$
\lambda(\mathbf{r}_2 - \mathbf{r}_1)\cdot(\delta\mathbf{r}_2 - \delta\mathbf{r}_1) = \tfrac12\lambda\,\delta\lvert\mathbf{r}_2 - \mathbf{r}_1\rvert^2 = 0 ,
$$

because the rod keeps the distance fixed. Each force does work, but the two works cancel.

A light string over a smooth pulley pulls up on the two masses of the Atwood machine with the same tension. A virtual displacement moves one mass up by $\delta y$ and the other down by $\delta y$, so the two works cancel, as they did in @ex:cns-atwood.

A body that [[rolling-without-slipping|rolls without slipping]] has its point of contact at rest for an instant (@def:rolling-without-slipping). The friction and the normal force of the ground act at that point, and a virtual displacement that keeps the rolling constraint leaves that point where it is. So the two forces do no virtual work. M1 found that static friction does no work on a body that rolls; this is the same fact.

::: figure fig:cns-ideal {fig=m3-01-ideal width=1}
Four ideal constraints, with the forces of constraint dashed and a virtual displacement dotted. (a) A smooth surface: the push is at right angles to $\delta\mathbf{r}$. (b) A rigid rod: the two forces are opposite, and the rod keeps its length. (c) A string over a smooth pulley: one mass goes up by as much as the other goes down. (d) A wheel that rolls: the point of contact does not move.
:::

In each case the total virtual work of the forces of constraint is zero:

$$
\sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{c})}\cdot\delta\mathbf{r}_i = 0 \quad \text{for every virtual displacement.}
$$ {#eq:cns-ideal}

Constraints whose forces obey @eq:cns-ideal are **ideal constraints**. Smooth surfaces, rigid rods, light strings over smooth pulleys and rolling without slipping are ideal. Sliding friction is not. A block that slides on a rough floor can be moved along the floor in a virtual displacement, and the friction points against that motion, so its virtual work is negative. The methods of this chapter treat such a friction as an applied force, with the size $\mu_\mathrm{k}F_\mathrm{N}$ of M1.

@eq:cns-ideal does not follow from Newton's laws. It is a statement about the constraints, true for the ones listed and for all the others that this volume uses. It is also the one fact about the forces of constraint that the rest of the chapter needs.

## Real work on a moving constraint

The turning hoop seemed to break the rule. In @sec:cns-holonomic it did work on the bead, and the motor paid for it. There is no conflict. The push of the smooth hoop has two parts: one along the radius of the hoop, and one sideways, across the plane of the hoop. Both are at right angles to the wire, so both do no virtual work. But the hoop moves sideways at the speed $R\Omega\sin\theta$, and the sideways push does real work at that rate times its size.

So an ideal constraint does no virtual work, and it may still do real work. For a fixed constraint the two statements are the same, because a real displacement is then a virtual one. For a moving constraint only the first holds. That is why the energy method failed for the turning hoop, and why the methods of the next two sections work for it.

::: check chk:cns-virtual
1. A bead slides on a fixed straight wire that slopes at $30^\circ$. Describe its virtual displacements. Is its real displacement one of them?
2. The wire of question 1 is carried upward at a steady speed by a lift. Is the real displacement of the bead now a virtual one?
3. A ball rolls without slipping down a slope. Which forces on it do no virtual work, and which force does?
4. A block slides down a rough slope. Is the constraint ideal? How do the methods of this chapter handle the friction?
:::
