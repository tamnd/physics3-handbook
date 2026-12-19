---
title: Motion in two and three dimensions
---

::: figure fig:opening-two-balls {fig=m1-02-opening-two-balls width=1}
Two balls leave a table $\qty{0.80}{m}$ high at the same instant, in frames $\qty{0.05}{s}$ apart. The ball on the right is thrown horizontally at $\qty{2.0}{m/s}$; the ball on the left is dropped. In every frame the two balls are at the same height, and they reach the floor together after $\qty{0.40}{s}$.
:::

Roll a ball off the edge of a table and it lands some distance from the foot of the table. Push it harder and it lands further away. Where exactly does it land? A video of the throw at 20 frames per second, with a grid behind the ball, gives the answer in @fig:opening-two-balls. Look at it row by row. The thrown ball moves the same distance to the right in each frame. It also falls, and it falls exactly as a ball that we drop at the same instant from the same height. The two motions do not affect each other.

That one fact turns a curved path into two straight motions that you already know from Chapter 1. To use it, we need a language for motion in a plane and in space: the position, the velocity and the acceleration as vectors. With that language this chapter predicts where a thrown ball lands, first when air does not matter and then when it does. It then turns to bodies that move on circles, such as a phone in a salad spinner or the Moon around the Earth. Last, it looks at one motion from two frames that move relative to each other.

## Goals

After this chapter you can:

- write the position, the velocity and the acceleration of a body as vectors, and compute the velocity and the acceleration from the position $\mathbf{r}(t)$;
- split an acceleration into a part along the path and a part across it, and find the radius of curvature of a path;
- predict the range, the height and the time of flight of a projectile to 1 percent when air does not matter, and say when it does;
- compute the acceleration of uniform circular motion, and measure it with a phone in a salad spinner;
- change from one frame to another frame that moves at constant velocity.

## Are you ready?

These questions test what this chapter uses. If one is hard, read the place that is named before you go on.

::: check chk:ready-motion-in-space
1. An arrow of length $\qty{5.0}{m}$ makes an angle of 37° with the $x$ axis. Find its two components to two significant figures (S15, Chapter 1).
2. The point $A$ is at $(1, 2, 2)\ \mathrm{m}$ and the point $B$ at $(4, 6, 2)\ \mathrm{m}$. Find the vector from $A$ to $B$ and its length (math3:S23, Chapter 2).
3. Find the derivative of $\cos(\omega t)$ with respect to $t$, where $\omega$ is a constant (math3:N1, Chapter 7).
4. A wheel of radius $\qty{0.30}{m}$ turns at $\qty{2.0}{rad/s}$. How fast does a point on its rim move (S17, Chapter 1)?
:::

## Predict

Look again at the thrown ball of @fig:opening-two-balls. Now throw it from the same table twice as fast, at $\qty{4.0}{m/s}$. Does it reach the floor sooner, later, or at the same time as before? How far from the foot of the table does it land: at about $\qty{0.8}{m}$, $\qty{1.6}{m}$ or $\qty{3.2}{m}$? Write your answers, each with one sentence that gives your reason, before you read on. @sec:projectiles comes back to them.
