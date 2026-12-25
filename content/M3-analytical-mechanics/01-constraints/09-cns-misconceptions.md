---
title: Misconceptions
---

Six [wrong ideas]{.idx key="misconceptions!about constraints"} about constraints and virtual work are common, also among students who can solve the problems of this chapter. Each one below comes with the evidence against it.

::: misconception mis:cns-force-perpendicular (The force of a constraint is always at right angles to the motion)
The push of a smooth fixed wire is at right angles to the wire, and so to the motion of the bead. A moving wire breaks the rule. The turning hoop pushes the bead sideways, in the direction in which the bead moves round the axle, and does work on it (@sec:cns-holonomic). A rigid rod pulls each of its two particles along the rod, which need not be at right angles to the motion of either; only the sum of the two works is zero. What does hold for every ideal constraint is weaker: its forces do no work in a virtual displacement (@eq:cns-ideal, @fig:cns-virtual-real).
:::

::: misconception mis:cns-virtual-is-real (A virtual displacement is a small real displacement)
A real displacement happens in a time $\mathrm{d}t$, and the constraints may move during it. A virtual displacement is made at one frozen time, and it need not happen at all (@sec:cns-virtual-displacement). The two differ by the motion of the constraints, the term $(\partial\mathbf{r}_i/\partial t)\,\mathrm{d}t$ of @eq:cns-real-displacement. On the turning hoop the real displacement of the bead leaves the hoop as it stood, while every virtual one stays on it (@fig:cns-virtual-real). A bead at rest at the bottom of a fixed hoop has no real displacement, but it has virtual ones in both directions along the wire.
:::

::: misconception mis:cns-always-3n (A system of N particles has 3N degrees of freedom)
Only free particles do. Each independent holonomic constraint removes one degree of freedom, so $n = 3N - k$ (@eq:cns-count). A double pendulum has two particles and two degrees of freedom, not six (@ex:cns-double-pendulum-count). A rigid body has some $10^{23}$ atoms and six degrees of freedom, because three of its points fix all the others (@sec:cns-degrees-of-freedom). Rolling makes it subtler still: a coin on a table has four coordinates but only two independent velocities (@sec:cns-rolling).
:::

::: misconception mis:cns-rolling-work (The friction at a rolling contact does work)
For a body that rolls without slipping, the point of contact is at rest for an instant (@def:rolling-without-slipping). The friction acts at that point, so it does no work, real or virtual (@sec:cns-virtual-displacement, @fig:cns-ideal). It shifts energy between the motion of the centre and the turning, and the two shifts sum to zero. A real ball does slow down as it rolls on a carpet. That loss comes from the carpet and the ball that deform at the contact, not from the friction of the rolling constraint.
:::

::: misconception mis:cns-nonholonomic-fewer (A nonholonomic system can reach fewer places)
A rolling coin cannot slide sideways, but it can reach every position and every heading on the table, with its face turned any way (@sec:cns-rolling). A car cannot move sideways either, and it parks in three moves (@fig:cns-parking). A nonholonomic constraint limits the velocities at each instant, not the places that the system can reach. That is why it cannot be written as an equation between the coordinates: such an equation would forbid some places. Two paths with the same ends can leave the face of the coin turned by different amounts (@fig:cns-two-paths).
:::

::: misconception mis:cns-coordinates-units (Generalized coordinates must be lengths or angles)
Any set of $n$ numbers that fixes the configuration will do (@sec:cns-generalized-coordinates). The height $z = -R\cos\theta$ of the bead fixes it on one half of the hoop. A coordinate may also be an area, a volume, or a number with no unit. Its generalized force then has the unit of energy divided by the unit of the coordinate, as @eq:cns-generalized-force shows. Lengths and angles are common because they make the kinetic energy simple, not because the method needs them.
:::
