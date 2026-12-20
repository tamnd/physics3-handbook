---
title: Statics
---

::: figure fig:opening-ladder-angles {fig=m1-10-opening-ladder-angles width=1}
A ruler of $\qty{30}{cm}$ leans against the side of a box on a sheet of paper, at five angles to the table. From $75^\circ$ down to $55^\circ$ it stays where you put it. At $48^\circ$ its foot slides out and it falls. With the coefficients of friction $\mu_f = 0.35$ at the foot and $\mu_w = 0.30$ at the box, the model of @sec:ladder predicts that a uniform ruler slips below $52^\circ$. The shaded band on the scale marks the angles below that limit.
:::

Lean a ruler against the side of a box, as @fig:opening-ladder-angles shows. Steep, it stays. Lower its top a little at a time, and at some angle its foot slides out and the ruler falls flat. A ladder against a wall does the same, and a fall from a ladder is one of the most common accidents at home. At what angle does a ladder slip? Why does a person high on the ladder make it more likely to slip, while the same person on the bottom rung does not?

Nothing in this chapter moves, and that is its subject. A body at rest has an acceleration of zero, so Newton's laws give equations, not motion. The forces on the body must add to zero, and their turning effects, the torques, must add to zero too. In the plane these are three equations. With them you find the force in the cable of a sign, the load on each support of a bridge and the pull of the muscle in your arm. You also find the angle at which the ruler slips. The same equations show where they stop: a table with four legs has more unknown forces than equations, and the rigid body of this chapter cannot say how the legs share the load.

The last question is whether a body at rest stays at rest after a small push. A box that you tilt a little falls back; a box that you tilt far falls over. The height of its centre of gravity decides which, through the energy diagram of Chapter 6. The leaning Tower of Pisa leaned more and more for eight centuries. It came close to failure at a tilt far below the limit of a rigid tower, because the soil under it gave way.

## Goals

After this chapter you can:

- write the two conditions of equilibrium for a rigid body, as three equations in the plane, and solve them for the unknown forces;
- prove that the torque of a set of forces with a zero sum is the same about every point, and use this to choose the point that makes the equations short;
- find the centre of gravity of a body by experiment, with a plumb line or two scales, and by computation;
- find the support forces of beams, levers, cantilevers and simple trusses, and the force in a muscle;
- say when a problem is statically indeterminate, and why the rigid model fails there;
- predict the angle at which a ladder slips from the measured coefficients of friction, to within $3^\circ$;
- decide whether an equilibrium is stable from the height of the centre of gravity, and find the angle at which a body tips.

## Are you ready?

This chapter uses the torque of Chapter 8, the friction of Chapter 4, the centre of mass of Chapter 5 and the energy diagrams of Chapter 6. It also solves small systems of linear equations. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:statics-ready
1. You push on a spanner with a force of $\qty{20}{N}$ at a right angle to the handle, $\qty{0.25}{m}$ from the centre of the bolt. What is the size of the torque about the bolt? (Chapter 8, torque)
2. A box of $\qty{12}{kg}$ stands on a floor with $\mu_s = 0.50$. What is the largest horizontal push that does not make it slide? (Chapter 4, static friction)
3. A body of $\qty{2.0}{kg}$ is at $x = 0$ and a body of $\qty{3.0}{kg}$ is at $x = \qty{1.0}{m}$. Where is their centre of mass? (@sec:centre-of-mass)
4. A body moves along a line with the potential energy $U(x) = U_0\cos(x/b)$, where $U_0 > 0$. Is the equilibrium at $x = 0$ stable or unstable? (@sec:energy-diagrams)
5. Solve $2a + b = 7$ and $a - b = -1$ for $a$ and $b$. (math3:A1, Chapter 2)
:::

## Predict

A person climbs a ladder that stands on a rough floor and leans on a smooth wall, as @fig:predict-ladder-climber shows. The angle of the ladder does not change.

::: figure fig:predict-ladder-climber {fig=m1-10-predict-ladder-climber width=1}
The same ladder against a smooth wall, with a person on the bottom rung (left) and near the top (right). Which picture is closer to a slip?
:::

Before you read on, write down your answer. Is the ladder more likely to slip when the person stands near the bottom or near the top? Does the answer depend on the mass of the person? @sec:ladder answers both questions with one equation.
