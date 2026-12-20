---
title: Angular momentum
---

::: figure fig:opening-chair-gyro {fig=m1-09-opening-chair-gyro width=1}
A person sits on a swivel chair with a bottle of water in each hand and turns slowly with the arms out (a). At $t = \qty{4}{s}$ the person pulls the bottles in to the chest (b). The phone on the chest records the spin rate $\omega_z$ with its gyroscope (c). In less than half a second the spin rate goes from $1.9$ to $\qty{4.4}{rad/s}$. Before and after the pull, friction in the bearing slows the chair a little. The record is simulated: it is computed from a model of such a run with the numbers of @lab:swivel-chair. It is not a measurement, and the lab gives you a record of your own.
:::

Sit on a swivel chair with a full bottle of water in each hand. Hold the bottles out at arm's length, and let a friend turn the chair slowly. Then pull the bottles in to your chest. The chair spins faster at once, with no push from the friend and no push from the floor. Push the bottles out again, and the chair slows down. Figure skaters use the same trick at the end of a spin, and divers and gymnasts use it in the air.

@fig:opening-chair-gyro shows what the gyroscope of a phone on your chest records. The spin rate more than doubles when the bottles come in. No outside force acts along the direction of the turn, and nothing pushes on the chair from outside. So what makes it go faster? And the kinetic energy of the chair and the rider goes up by a factor of more than two. Where does that energy come from?

This chapter answers both questions with one new quantity, the angular momentum. For a particle it is the cross product of the position and the momentum, $\mathbf{L} = \mathbf{r}\times\mathbf{p}$, about a chosen point. A torque changes it, as a force changes the momentum. Forces inside a system cannot change its total angular momentum, so a body that pulls its mass closer to the axis must turn faster. The same law explains why a fast top does not fall over and why the axis of the Earth turns on a cone in 26 000 years. It also explains why the day grows longer as the Moon moves away.

## Goals

After this chapter you can:

- compute the angular momentum of a particle and of a rigid body about a point, and see that it depends on the point;
- derive $\mathrm{d}\mathbf{L}/\mathrm{d}t = \boldsymbol{\tau}$ from Newton's second law, and say when the angular momentum of a system is conserved;
- predict the spin rate of a swivel chair and its rider after a change of shape to 10 percent, and measure it with a phone;
- find the kinetic energy that a change of shape gives or takes, and the work that does it;
- derive the precession rate of a gyroscope, $\Omega = Mgd/(I\omega)$, and test it with a bicycle wheel (@sec:precession);
- read the changes of the length of the day from the data of the IERS, and explain them by the exchange of angular momentum.

This chapter has two labs. In @lab:swivel-chair you spin on a swivel chair with two bottles and measure the change of your spin with a phone. In @lab:length-of-day you read the record of the length of the day and find where the angular momentum of the Earth goes.

## Are you ready?

This chapter uses the cross product and its derivative from Math 3.0, the torque and the moment of inertia of Chapter 8, and the conservation of momentum of Chapter 5. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:ready-angular-momentum
1. Compute the cross product $\mathbf{a}\times\mathbf{b}$ of $\mathbf{a} = (2, 0, 0)$ and $\mathbf{b} = (1, 3, 0)$. What is the area of the parallelogram of $\mathbf{a}$ and $\mathbf{b}$? (math3:A1, Chapter 1)
2. The vectors $\mathbf{a}(t)$ and $\mathbf{b}(t)$ change with time. Write the derivative of $\mathbf{a}\times\mathbf{b}$. Does the order of the factors matter? (math3:N2, Chapter 3)
3. A force of $\qty{20}{N}$ pushes at right angles on the handle of a door, $\qty{0.80}{m}$ from the hinge. What is the size of its torque about the hinge? (Chapter 8, torque)
4. A uniform disc has a mass of $\qty{2.0}{kg}$ and a radius of $\qty{0.30}{m}$. What is its moment of inertia about its axis? (Chapter 8, the moment of inertia)
5. A skater of $\qty{60}{kg}$ at rest on ice throws a ball of $\qty{2.0}{kg}$ forward at $\qty{5.0}{m/s}$. How fast does the skater move back? (@sec:conservation-of-momentum)
:::

## Predict

A bicycle wheel spins fast on its axle. A string holds one end of the axle, and the axle is level, as @fig:predict-wheel shows. Your hand holds the other end of the axle. Now you take your hand away.

::: figure fig:predict-wheel {fig=m1-09-predict-wheel width=0.8}
A bicycle wheel that spins fast hangs from a string tied to one end of its axle. A hand holds the other end of the axle level. What does the wheel do when the hand lets go?
:::

Before you read on, write down your answer. Does the wheel fall, does it swing down on the string as a pendulum, or does it do something else? @sec:precession answers the question, and shows how fast the axle moves.
