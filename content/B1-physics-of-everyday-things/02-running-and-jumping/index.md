---
title: Running and jumping
---

::: figure fig:jmp-opening {fig=b1-02-opening width=1}
A force plate record of one jump from a stand, for a person of $\qty{70}{kg}$. The curve is the vertical force of the floor on the feet, $F_\mathrm{N}$, divided by the weight $mg$, against the time. The record is a model that the figure program makes, not a measurement; its shape is that of the records of real jumps [@linthorne2001b]. The stick figures show the phases: the person stands still, dips, pushes, leaves the floor at $\qty{1.10}{s}$, flies for $\qty{0.572}{s}$ and lands. The dashed line is the weight.
:::

Stand on a bathroom scale and jump. The needle swings. First it falls below your weight, then it rises far above it, then it reads zero while you are in the air, and then it swings high again when you land. A force plate in a sports lab is a stiff scale of this kind that reads the force many hundreds of times a second. @fig:jmp-opening shows a record of one jump. All that the floor does to the jumper is in this curve. From the curve we can find how fast the jumper left the floor, how high the centre of mass rose and how much power the legs gave.

The question of this chapter is: how high can you jump, and why can a flea jump nearly as high? A person who jumps from a stand lifts the centre of mass about 0.3 to 0.5 m. A flea is a few millimetres long, but it jumps to a height that we can compare with ours. To explain this we need the force of the ground, its impulse and its work, and then a model of the leg and an argument from size.

The chapter goes in this order. First we find the height of a jump in three ways: from the take-off speed, from the time in the air and from the force on the ground. Then we find the power of the legs. Then we turn to running, where the foot pushes down for a short time at each step, and we model the leg as a spring. Last, we ask how the size of an animal changes its jump. A lab measures your own jump with a phone.

## Goals

After this chapter you can:

- get the height of a jump from the take-off speed, from the flight time and from the force on the ground over time, and state the conditions of each method;
- use the impulse of the ground reaction force (M1) to find the take-off speed of a jump;
- estimate the mean and the peak power of the legs in a jump, and use a measured relation of power, jump height and mass inside its range;
- explain top running speed by the force on the ground in a short contact, not by fast legs;
- model a running leg as a spring with a mass, and find the contact time and the leg stiffness;
- use scaling to explain why animals of different sizes jump to similar heights, and why the records of jumps grow less and less.

## Are you ready?

This chapter uses the projectile, the impulse, the power and the mass on a spring of M1, and the integral as an area. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:jmp-ready
1. A ball leaves your hand straight up at $\qty{3.0}{m/s}$. With no air, how high does it rise above your hand, and how long does it take to reach the top? (M1, @mod:projectile)
2. A net force of $\qty{140}{N}$ acts for $\qty{0.50}{s}$ on a body of $\qty{70}{kg}$ at rest. What is its speed at the end? (M1, @eq:impulse-momentum)
3. A force of $\qty{600}{N}$ pushes a body along its velocity of $\qty{2.0}{m/s}$. What power does the force give? (M1, @eq:power-force-velocity)
4. A mass of $\qty{70}{kg}$ hangs on a spring of stiffness $\qty{20}{kN/m}$. Find the angular frequency and the period of its oscillation. (M1, @eq:oscillator-omega)
5. A force rises at a constant rate from $0$ to $\qty{1000}{N}$ in $\qty{0.20}{s}$. What is the area under the graph of the force against the time, and what is its unit? (math3:N1, Chapter 10)
:::

## Predict

@fig:jmp-predict shows two people in the air above a floor. Both jump straight up from a stand, and both land in the same posture as they took off. Person A is in the air for $\qty{0.30}{s}$. Person B is in the air for $\qty{0.60}{s}$, twice as long.

::: figure fig:jmp-predict {fig=b1-02-predict width=0.6}
Two people in the air, A and B, above the floor. A was in the air for $\qty{0.30}{s}$ and B for $\qty{0.60}{s}$. The arrows ask how high each centre of mass rose. The drawing is not to scale.
:::

Before you read on, write down your answers. Does the centre of mass of B rise as high as that of A, twice as high or four times as high? And a second question: a flea has a mass that is less than a millionth of yours. Does it jump to a millionth of your height, to a thousandth, or to a height near yours? @sec:jmp-standing-jump answers the first question, and @sec:jmp-scaling answers the second.
