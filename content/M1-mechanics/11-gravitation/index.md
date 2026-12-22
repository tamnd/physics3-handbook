---
title: Universal gravitation
---

::: figure fig:moon-falls {fig=m1-11-opening-moon-falls width=1}
One minute of the path of the Moon, not to scale. Without a force the Moon would go on along the straight line. In one minute it falls \qty{4.9}{m} below that line toward the Earth. An apple near the ground falls the same \qty{4.9}{m} in its first second. The Moon is 60 times as far from the centre of the Earth, and it needs 60 times as long to fall the same distance.
:::

Why does the Moon not fall down? It does fall. A body that moves on a circle has an acceleration toward the centre, so the Moon falls toward the Earth all the time. It moves sideways fast enough that it never comes closer. @fig:moon-falls shows one minute of its path. In that minute the Moon falls \qty{4.9}{m} below the straight line that it would follow with no force on it.

An apple near the ground falls \qty{4.9}{m} in its first second. The Moon falls the same distance in one minute, 60 seconds. A distance of fall grows as the square of the time, so the acceleration of the Moon is $60^2 = 3600$ times smaller than that of the apple. The Moon is also about 60 times farther from the centre of the Earth than the apple is. Newton saw that the two numbers agree if the pull of the Earth falls as the inverse square of the distance. Then the force that pulls the apple down and the force that holds the Moon on its orbit are one force.

This chapter starts from that test, and it leads to Newton's law of gravitation for two point masses. A planet is not a point, so we then add up the pulls of all its parts. A round body turns out to pull as if all its mass were at its centre. The same sum gives the field inside the Earth. From the work of the force come the potential energy $-GMm/r$ and the least speed that a body needs to escape from a planet. At the end we come back to the ground, and you see why $g$ changes with the place on the Earth. You also see how Cavendish weighed the Earth in 1798 with four lead balls and a thin wire.

## Goals

After this chapter you can:

- do the Moon test with real data, and show from the moons of Jupiter that the pull falls as the inverse square of the distance;
- use the law of gravitation and the sum of forces to find the gravitational field of a few point masses, and the point where it is zero;
- derive the field of a thin spherical shell, inside and outside, by an integral over rings, and use it for a solid ball and for the real Earth;
- derive the potential energy $-GMm/r$ from the work of the force, and the escape speed from a planet;
- measure the local $g$ with a phone pendulum to about 0.2 percent, and compare it with the formula for your latitude;
- find the density of the Earth from the 29 measurements of Cavendish, with its uncertainty.

## Are you ready?

This chapter uses the circular motion of Chapter 2, the potential energy of Chapter 6 and the integrals over a sphere of Math 3.0. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:gravitation-ready
1. A body moves on a circle of radius \qty{2.0}{m} once every \qty{4.0}{s}. What is its acceleration toward the centre? (Chapter 2, uniform circular motion)
2. A force on a line is $F_x = -k x$. What is a potential energy of this force? (Chapter 6, potential energy)
3. A thin spherical shell has the radius $R$. Write the area of the band between the polar angles $\theta$ and $\theta + \mathrm{d}\theta$. (math3:N2, Chapter 11)
4. A simple pendulum has the length \qty{1.00}{m}. What is its period for small swings, with $g = \qty{9.8}{m/s^2}$? (S17, Chapter 10)
:::

## Predict

A straight tunnel goes from one side of the Earth to the other through the centre, as @fig:predict-tunnel shows. There is no air in it. You drop a ball into it.

::: figure fig:predict-tunnel {fig=m1-11-predict-tunnel width=0.5}
A straight tunnel through the centre of the Earth. A ball falls in at the top.
:::

Before you read on, write down your answers. Is the pull of the Earth on the ball larger at the centre or halfway down? What does the ball do at the centre? @sec:shell-theorem answers both questions, and finds how long the ball needs to reach the other side.
