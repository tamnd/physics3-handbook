---
title: Vectors and complex numbers
---

::: figure fig:vec-opening {fig=f3-01-opening width=1}
(a) A ring at rest, held by three ropes. Two ropes pull with \qty{40}{N} and \qty{30}{N}, at $120^\circ$ to each other. (b) The three pulls drawn as arrows, the tail of each at the tip of the one before. The arrows close a triangle, because the ring does not move.
:::

Tie three ropes to a small steel ring and pull on them, as in @fig:vec-opening. Two friends pull with spring scales, and you pull the third rope until the ring stays still. One scale reads \qty{40}{N}, the other reads \qty{30}{N}, and the two ropes make an angle of $120^\circ$. How hard must you pull, and in which direction? The answer is not $\qty{40}{N} + \qty{30}{N} = \qty{70}{N}$, and it is not $\qty{40}{N} - \qty{30}{N} = \qty{10}{N}$. It is about \qty{36}{N}, at an angle that depends on all three ropes.

A force has a size and a direction, and two forces add in a way that uses both. Draw each pull as an arrow, with its length in proportion to the size of the pull, and put the arrows tail to tip. When the ring is at rest, the three arrows close a triangle (@fig:vec-opening b). This one picture holds the rule of the chapter. The chapter turns the picture into numbers that you can compute: the components of a vector, the dot product, which gives the work of a force, and the cross product, which gives the torque.

The second half of the chapter adds a second kind of arrow, the complex number. A complex number is an arrow in a plane, and the product of two complex numbers turns one arrow by the angle of the other. So a turn in the plane becomes a multiplication. An oscillation is the shadow of a turning arrow, so it becomes the real part of a complex number that turns. Physicists use this idea for every oscillation and every wave, and the rest of this book uses it in Chapters 11, 13 and 14.

The methods of this chapter are the mathematics of vectors and of complex numbers. Math 3.0 gives their proofs, in math3:S23 (vectors in Chapters 1 to 5, complex numbers in Chapters 6 to 9) and in math3:A1, Chapter 1. Here each method starts from a physical question and ends with a number that you can check. In the lab, you use the accelerometer of your phone as a meter of the vector $\mathbf{g}$, and you find the angle between two positions of the phone from the dot product.

## Goals

After this chapter you can:

- add forces and velocities as vectors, with a drawing and with components, in two and in three dimensions;
- find the work of a force with the dot product and the torque of a force with the cross product, and draw each one;
- find the angle between two directions and the component of a vector along a line;
- write a turn in the plane as a multiplication by $e^{i\varphi}$, and an oscillation as the real part of a complex number that turns;
- add two oscillations of one frequency as two arrows;
- measure the vector $\mathbf{g}$ with the accelerometer of a phone in five positions, and check that its length stays at $g$ to 1 percent.

## Are you ready?

This chapter uses the trigonometry of a right triangle, Pythagoras' theorem, and the ideas of force, work and torque from school physics (S15). Try the questions. If an answer is wrong, read the part of S15 or of school mathematics that the question names.

::: check chk:vec-ready
1. A right triangle has the sides 6 and 8 at its right angle. Find the third side and the smaller angle of the triangle. (school trigonometry)
2. Without a calculator, give $\sin 30^\circ$, $\cos 60^\circ$, $\cos 90^\circ$ and $\cos 180^\circ$. (school trigonometry)
3. A force of \qty{20}{N} pushes a box \qty{3.0}{m} along a floor, in the direction of the motion. Find the work done on the box. (S15, work)
4. You push at the end of a door, \qty{0.80}{m} from the hinges, with \qty{15}{N} at a right angle to the door. Find the torque about the hinges. (S15, rotation)
5. Solve $x^2 = -4$. Which numbers that you know can be $x$? (school algebra)
:::

## Predict

::: figure fig:vec-predict {fig=f3-01-predict width=1}
Two people pull a ring with \qty{30}{N} each. The angle between the two ropes is $0^\circ$, $90^\circ$, $120^\circ$ or $180^\circ$.
:::

Before you read on, write down your answers to these questions about @fig:vec-predict. For each of the four angles, estimate the size of the total pull on the ring. At which angle is the total pull \qty{30}{N}, the same as each single pull? Is there an angle at which the total pull is larger than \qty{60}{N}? @sec:vec-adding gives the answers, and @exr:vec-predict-check asks you to compute them.
