---
title: Collisions
---

::: figure fig:opening-bounce-sound {fig=m1-07-opening-bounce-sound width=1}
(a) The sound of a ball that bounces on a hard floor, as a phone records it. Each bounce makes a click. The clicks come closer and closer together and stop after about \qty{4}{s}. (b) The time between one click and the next, against the number of the bounce. Each time is the same fraction, 0.85, of the time before it, so the times make a geometric series. The vertical scale is logarithmic, so the points lie on a straight line. The record is computed from a model of a ball with $e = 0.85$ dropped from \qty{0.50}{m}; the lab of this chapter gives you a record of your own.
:::

Drop a ball on a hard floor and listen. The ball bounces with a click, rises, falls and clicks again. Each bounce is lower than the one before, and the clicks come faster and faster, like a drum roll that speeds up. After a few seconds the ball lies still. A phone with the app phyphox records the clicks and gives the time of each one, as in @fig:opening-bounce-sound.

The times between the clicks follow a simple rule. Each time is the same fraction of the time before it. For the ball of the figure the fraction is 0.85, at the first bounce and at the tenth. The ball does not lose the same amount of speed at each bounce. It keeps the same share of its speed. In the simplest model it even bounces an infinite number of times, and yet it lies still after a few seconds. We shall see how that can be. But where does the energy go that the ball loses at each bounce?

A bounce is a collision of the ball with the floor. In Chapter 5 you saw that the total momentum of two bodies is the same before and after a collision. That is one rule. It is not enough, because two bodies that collide on a line have two unknown speeds afterwards. The second rule is about energy. In some collisions the kinetic energy is the same before and after. In most it is not, and the kinetic energy that goes away becomes sound, vibration and internal energy of the bodies. This chapter measures that loss with one number, the coefficient of restitution, and finds the largest loss that momentum allows. A frame that moves with the centre of mass makes each collision look simple. The same ideas explain the gravity assist of a space probe, and the push that the DART spacecraft gave to an asteroid in 2022.

## Goals

After this chapter you can:

- solve elastic and inelastic collisions in one dimension, and in two dimensions with the help of a diagram;
- find the coefficient of restitution of a ball from the times between its bounces, to 1 percent;
- use the centre-of-mass frame and the reduced mass to find the energy that a collision can turn into other forms;
- find the angle between the paths of two equal balls after an elastic collision, and the scattering angle from the impact parameter;
- explain a gravity assist as an elastic collision with a planet, and find the push of the DART impact from measured data.

## Are you ready?

This chapter uses the momentum of Chapter 5, the kinetic energy of Chapter 6, the change of frame of Chapter 2 and the geometric series of Math 3.0. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:collisions-ready
1. A ball of \qty{0.50}{kg} moves at \qty{4.0}{m/s} to the right, and a ball of \qty{1.5}{kg} moves at \qty{1.0}{m/s} to the left. What is their total momentum? (Chapter 5, @sec:conservation-of-momentum)
2. What is the kinetic energy of the first ball? Write it with the momentum $p$ in place of the speed. (Chapter 6, @sec:kinetic-energy)
3. A train moves at \qty{20}{m/s}. A passenger walks toward the front of the train at \qty{1.5}{m/s} relative to the train. How fast does the passenger move relative to the ground? (Chapter 2, relative motion)
4. Find the sum $1 + 0.8 + 0.8^2 + 0.8^3 + \dots$ (math3:N1, Chapter 4, the geometric series)
5. A ball falls from rest through \qty{1.25}{m}. How fast does it hit the floor? Take $g = \const{g}$. (Chapter 1, free fall, or Chapter 6, @sec:conservation-of-energy)
:::

## Predict

A billiard ball rolls toward a second ball of the same mass at rest. It does not hit it head on, but a little to one side, as @fig:predict-billiards shows. After the collision both balls move off. Neglect the spin of the balls and the friction of the cloth during the short contact.

::: figure fig:predict-billiards {fig=m1-07-predict-billiards width=0.8}
A moving billiard ball hits a ball of the same mass at rest, a little off centre. The two balls leave along two paths. What is the angle between them?
:::

Before you read on, write down your answer. Is the angle between the two paths smaller than $90^\circ$, equal to it, or larger? Does it depend on how far off centre the first ball hits? @sec:collisions-in-2d answers both questions with a short argument about energy and momentum.
