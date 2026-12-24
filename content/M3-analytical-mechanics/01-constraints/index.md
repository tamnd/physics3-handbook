---
title: Constraints and generalized coordinates
---

::: figure fig:cns-opening {fig=m3-01-opening width=1}
A bead on a smooth wire hoop that stands upright, let go near the top. The dots are the bead at equal steps of time: it speeds up on the way down and slows on the way up the other side. The arrows are the force of the wire on the bead. It points outward near the top, falls to zero, and then points inward and grows to five times the weight at the bottom.
:::

Bend a piece of stiff wire into a circle, thread a bead on it, and hold the circle upright. Let the bead go near the top. It runs down one side, through the bottom, and up the other side almost to the top again (@fig:cns-opening). You can say where the bead is with one number, the angle round the hoop. You can guess its speed at the bottom from its height.

Now try Newton's second law, @eq:second-law, on the bead. Two forces act on it: its weight, and the push of the wire. The weight you know. The push of the wire you do not know in advance. It changes size and direction along the way, and it is whatever it must be to keep the bead on the circle. To use $\mathbf{F} = m\mathbf{a}$ you must carry this unknown force through every step. How do you describe a bead on a hoop without the force of the hoop?

This chapter answers that question, and the answer opens the volume. The wire does one thing: it removes ways that the bead could move. A free bead needs three numbers to fix its place; the bead on the hoop needs one. Such a limit on the motion is a [[constraint]], as M1 named it in @sec:free-body-diagrams. If you choose coordinates that fit the constraints, the forces of the constraints drop out of the equations that matter. You then work with as few numbers as the system needs.

The first half of the chapter learns to count those numbers and to choose them. It counts the ways a system can move, and writes positions, velocities and energies in coordinates that fit. It sorts constraints into two kinds: those that are equations between the positions, as for the hoop, and those that limit only the velocities, as for a rolling coin. The second half finds the rule that removes the forces of constraint in general, the principle of virtual work and d'Alembert's principle. Each worked example is solved first by Newton's laws, as in M1, and then by the new way, so that you can see what the new way saves.

The chapter uses the free-body diagrams and the Atwood machine of M1, Chapter 3, the work and energy of M1, Chapter 6, rolling from M1, Chapter 8, and polar coordinates from M1, Chapter 12. It also uses the simple pendulum of M2, Chapter 1.

## Goals

After this chapter you can:

- count the degrees of freedom of a system of particles and bodies, given the constraints between them;
- choose generalized coordinates that fit the constraints, and write positions, velocities and the kinetic energy in them;
- tell holonomic constraints from nonholonomic ones, and constraints that are fixed from constraints that move;
- say why a rolling coin or a parked car can reach every position, though it cannot move sideways;
- define a virtual displacement, and show that the forces of ideal constraints do no virtual work;
- use the principle of virtual work for a balance and d'Alembert's principle for a motion, with no forces of constraint, and compare each with the solution by Newton's laws;
- measure the pull that lifts a bottle with a pulley block, and compare it with the prediction of virtual work.

## Are you ready?

This chapter uses polar coordinates, the Atwood machine, the chain rule and rolling. Try the questions. If an answer is wrong, read M1, Chapter 12 (@eq:polar-acceleration), M1, Chapter 3 (@eq:atwood-a) or M1, Chapter 8 (@eq:rolling-condition) again, or the part of math3:N2 on the chain rule.

::: check chk:cns-ready
1. A bead sits at $x = \qty{0.12}{m}$, $y = \qty{-0.16}{m}$, measured from the centre of a hoop with $y$ up. Find its distance from the centre and its angle from the downward vertical.
2. The bead moves round the hoop of radius \qty{0.20}{m} at a steady \qty{3.0}{rad/s}. Use @eq:polar-acceleration to find the size and the direction of its acceleration.
3. An Atwood machine carries \qty{1.0}{kg} on one side and \qty{1.5}{kg} on the other. Find the acceleration and the tension of the string, with $g = \const{g}$.
4. A point moves on a circle with $x = R\sin\theta$. Find $\dot x$ by the chain rule. Give its value for $R = \qty{0.20}{m}$, $\theta = 30^\circ$ and $\dot\theta = \qty{2.0}{rad/s}$.
5. A wheel of radius \qty{0.30}{m} rolls without slipping at \qty{2.0}{rad/s}. How fast does its centre move, and how far does it go in ten turns?
:::

## Predict

::: figure fig:cns-predict {fig=m3-01-predict width=0.7}
A bead on a smooth upright hoop, let go from rest at the top with a tiny push. Only the weight $mg$ is drawn; the force of the wire is the question.
:::

Before you read on, look at @fig:cns-predict. The bead starts from rest at the top of a smooth hoop and slides down. How hard does the wire push on the bead at the bottom, in units of its weight, and which way? Somewhere on the way down the push of the wire changes from outward to inward. Mark where you think that happens, and write down a reason. @sec:cns-generalized-coordinates answers both questions.
