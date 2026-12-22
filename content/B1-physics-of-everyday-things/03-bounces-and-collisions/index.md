---
title: Bounces and collisions
---

::: figure fig:bnc-opening {fig=b1-03-opening width=1}
A squash ball hits a hard floor at $\qty{5}{m/s}$, in five frames $\qty{0.5}{ms}$ apart. The drawing comes from the model of @sec:bnc-where-energy-goes, not from a photograph. The ball squashes, its flat contact with the floor grows and then shrinks, and it leaves at less than its speed of arrival. The bar under each frame is the width of the contact.
:::

Drop a squash ball from the shelf of a cupboard. It hits the floor with a dull sound and rises a few centimetres. Now hold the same ball in warm water for five minutes and drop it again. It rises about twice as high. The rules of the game ask a ball at $\qty{23}{°C}$ to bounce to at least $12$ percent of its drop height, and the same ball at $\qty{45}{°C}$ to $25$ to $30$ percent [@wsf2021squashball]. Players know this: before a game they hit the ball for a few minutes, and only then does it bounce well. A tennis ball, a ping-pong ball and a basketball do not change much with the temperature of a room, but each of them loses some energy at each bounce.

The question of this chapter is: why does a cold squash ball hardly bounce? To answer it we need to know where the energy of a bounce goes. A ball is not a hard point. It squashes for some milliseconds, and in that time the floor pushes on it with a force many times its weight (@fig:bnc-opening). Some of the work of the squash comes back as the ball springs out. The rest stays in the ball as internal energy.

The chapter goes in this order. First we measure the coefficient of restitution $e$ of M1 for the balls of several sports, with its uncertainty. Then we model a ball as a spring and a damper and find the contact time and the lost energy. Then we turn to a ball that hits the ground at an angle or with spin, to the sweet spot of a bat, and to a small ball that bounces from a large one. A lab measures $e$ of a squash ball cold and warm from the sound of its bounces.

## Goals

After this chapter you can:

- measure the coefficient of restitution of a ball from the heights and from the times between bounces, and find the uncertainty of each;
- model a bounce as a mass on a spring with a damper, and find the contact time and the energy lost from the model;
- explain where the lost energy of a bounce goes, and why the bounce of a squash ball depends on its temperature;
- explain the bounce of a ball that hits the ground at an angle, with spin or with no spin, and why a ball that starts to roll leaves at 5/7 of its speed along the ground;
- find the centre of percussion of a bat or a rod, and explain the sweet spot;
- find the speed of a small ball that bounces from a large one, and state the limits of the elastic model.

## Are you ready?

This chapter uses the coefficient of restitution and the impulse of M1, the moment of inertia and rolling of M1, and the damped oscillator of M2. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:bnc-ready
1. A ball dropped from $\qty{2.0}{m}$ bounces to $\qty{1.2}{m}$. Neglect the air. What is $e$, and what fraction of its kinetic energy does the ball keep at the bounce? (M1, @eq:e-from-heights)
2. A ball of mass $\qty{60}{g}$ hits a wall at $\qty{20}{m/s}$ and leaves it at $\qty{15}{m/s}$ in the opposite direction. What impulse does the wall give it? (M1, @eq:impulse-momentum)
3. What is the moment of inertia of a solid ball of mass $\qty{0.14}{kg}$ and radius $\qty{26}{mm}$ about an axis through its centre? (M1, @eq:i-ball)
4. A ball of radius $\qty{3.0}{cm}$ rolls without slipping at $\qty{1.5}{m/s}$. What is its angular speed? (M1, @eq:rolling-condition)
5. A mass on a spring with a damper has $\omega_0 = \qty{600}{rad/s}$ and $\gamma = \qty{200}{s^{-1}}$. What is the angular frequency $\omega_\mathrm{d}$ of its oscillation? (M2, @eq:dmp-omega-d)
:::

## Predict

@fig:bnc-predict shows two experiments. In the first, a squash ball is dropped from $\qty{1}{m}$, once at the temperature of a room and once after five minutes in warm water. In the second, a ping-pong ball sits on top of a basketball, and the two are dropped together from $\qty{1}{m}$.

::: figure fig:bnc-predict {fig=b1-03-predict width=0.8}
Left: a squash ball dropped from $\qty{1}{m}$, cold and warm. Right: a ping-pong ball on a basketball, dropped together from $\qty{1}{m}$. The question marks ask how high each ball rises. The drawing is not to scale.
:::

Before you read on, write down your answers. Does the warm squash ball bounce higher, as high, or less high than the cold one, and where does the difference in energy go? Does the ping-pong ball rise to $\qty{1}{m}$, to $\qty{2}{m}$ or higher? @sec:bnc-where-energy-goes answers the first question, and @sec:bnc-stacked-balls answers the second.
