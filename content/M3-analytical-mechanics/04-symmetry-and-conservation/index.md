---
title: Symmetry and conservation
---

::: figure fig:noe-opening {fig=m3-04-opening width=1}
A marble that slides in a round bowl of radius \qty{0.15}{m}, computed. (a) Seen from above, its path is a rosette between two circles. It goes round fast on the inner circle and slowly on the outer one. (b) Seen from the side, it swings between half height and a point near the bottom.
:::

Set a marble moving round the inside of a salad bowl, a little below the rim. It does not stay at one height. It slides down, climbs back, and slides down again, and from above its path is a rosette (@fig:noe-opening). Watch its speed round the bowl. Near the bottom it goes round fast, and up near the rim it goes round slowly. Yet nothing pushes it along the rim: the bowl pushes it straight out from the surface, and gravity pulls it down.

M1 had a name for what stays the same: the angular momentum about the axis of the bowl (@sec:conservation-of-angular-momentum). Near the axis the same angular momentum needs a larger speed. M1 got this from the torques, which are zero about the axis. This chapter gets it in another way. The bowl looks the same after any turn about its axis, and that sameness is the reason the angular momentum stays fixed.

The rule is general. When the Lagrangian does not change under a shift of all the positions, the total momentum is conserved. When it does not change under a turn, the angular momentum is. When it does not change as time goes on, a quantity close to the energy is. Emmy Noether turned these into one theorem in 1918, and later sections state it.

The chapter starts with the simplest case, a coordinate that does not appear in the Lagrangian. Its generalized momentum stays constant, as Chapter 2 found for two examples. Then it treats shifts and turns of whole systems, and the sameness of time, which keeps a quantity called the energy function. On a hoop that a motor turns, that quantity is kept and the energy is not.

The chapter uses Lagrange's equations of Chapter 2 (@eq:lag-euler-lagrange) and the bead on a turning hoop (@sec:lag-turning-hoop). It also uses the conservation of momentum and of angular momentum of M1 (@sec:conservation-of-momentum, @sec:conservation-of-angular-momentum) and the energy diagrams of M1, Chapter 6 (@sec:energy-diagrams).

## Goals

After this chapter you can:

- find the cyclic coordinates of a Lagrangian, and the conserved generalized momenta that go with them;
- get the conservation of momentum from the sameness of space in every place, and of angular momentum from its sameness in every direction;
- get the conserved energy function from the sameness of time, and say when it differs from the energy;
- state and use Noether's theorem for a continuous symmetry, with a Lagrangian that changes by a total derivative;
- meet a symmetry that is not a motion of space, in the oscillator that pulls the same way in every direction;
- measure the places of rest of a bead on a turning hoop, and the fork at $\Omega^2 = g/R$.

## Are you ready?

This chapter uses Lagrange's equations, the angular momentum of a particle, the centre of mass and energy diagrams. Try the questions. If an answer is wrong, reread @sec:lag-recipe, @sec:conservation-of-angular-momentum, @sec:centre-of-mass or @sec:energy-diagrams.

::: check chk:noe-ready
1. Write the Lagrangian of a free particle in the polar coordinates $r$ and $\phi$ of a plane, and find $\partial\mathcal{L}/\partial\dot\phi$.
2. A puck of \qty{0.10}{kg} moves at \qty{2.0}{m/s} in a straight line that passes \qty{0.50}{m} from a point. Find its angular momentum about that point.
3. Two carts of \qty{1.0}{kg} and \qty{3.0}{kg} roll on a level track at \qty{2.0}{m/s} and \qty{-1.0}{m/s}. Find their total momentum and the speed of their centre of mass.
4. For $\mathcal{L} = \tfrac12 m\dot x^2 - mgx\sin\alpha$, find Lagrange's equation. Which force does the right side give?
5. A skater spins at 2 turns a second with her arms out and pulls them in. Her moment of inertia falls to a third. How fast does she spin, and where does the extra kinetic energy come from?
:::

## Predict

::: figure fig:noe-predict {fig=m3-04-predict width=0.6}
A marble in a round bowl, seen from the side. It moves level round the bowl at half height, out of the page, at \qty{0.60}{m/s}. The dashed line is a lower height it can reach.
:::

Before you read on, look at @fig:noe-predict. The marble starts at half height and moves level round the bowl, too slowly to stay at that height. It slides down. When it is lower, closer to the axis, does it go round the bowl faster, slower or at the same speed? Does the answer change if the bowl is a cone instead? Write down your guess and a reason. @sec:noe-cyclic answers it.
