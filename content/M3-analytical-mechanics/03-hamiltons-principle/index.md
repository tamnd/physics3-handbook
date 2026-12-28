---
title: Hamilton's principle
---

::: figure fig:act-opening {fig=m3-03-opening width=1}
A ball thrown from one hand to another, computed. The ink arc is the true path, which covers \qty{4.0}{m} in \qty{1.0}{s}. The grey curves are other paths between the same two hands, at the same two times. Each path has its own action, and the true one makes it stationary.
:::

Throw a ball to a friend four metres away. It leaves your hand, rises a little over a metre, and lands in their hand a second later. Of all the curves through the air between the two hands, the ball takes one (@fig:act-opening). Chapter 2 found that curve from Lagrange's equations, which tell the ball what to do at each instant. This chapter asks a different question about the same throw.

Give each curve a number: the integral of $K - U$ along it, from the throw to the catch. A curve that rises higher has more potential energy, and it needs more speed to get there in time. A flatter curve keeps the ball low but slow. Does the true curve have a special number?

It does, and Hamilton said so in 1834 and 1835. The true path makes this integral, the action, stationary. Bend the path a little and keep its two ends, and the action does not change to first order in the bend. Lagrange's equations follow from this one statement, in any coordinates. The statement looks at the whole path at once, not at one instant.

The chapter computes the action of a throw and of the paths near it, and states the principle. It derives Lagrange's equations from it with the calculus of variations of F4, Chapter 13. Then it shows that the action is not always a minimum. The path of an oscillator that lasts longer than half a period sits at a saddle. It asks why nature follows a rule about whole paths, with the least time of light as the model and quantum mechanics as the reason. Later sections add constraints, find paths on a computer by making a sum stationary, and film a thrown ball.

The chapter uses the Lagrangian and Lagrange's equations of Chapter 2 (@sec:lag-from-dalembert) and the motion of a projectile of M1, Chapter 2 (@eq:projectile-position). It also uses the oscillator of M2, Chapter 1 (@eq:sho), and the principle of least time of E3, Chapter 2 (@sec:rfr-least-time).

## Goals

After this chapter you can:

- compute the action of a trial path, and see that the true path makes it stationary;
- state Hamilton's principle, and derive Lagrange's equations from it with the calculus of variations;
- say when the action is a minimum and when it is only stationary, with an oscillator past half a period;
- add constraints to Hamilton's principle with multipliers, and see that two Lagrangians that differ by a total derivative give the same motion;
- find a path on a computer by making a discrete action stationary;
- film a thrown ball, and compute the action of its path and of paths near it.

## Are you ready?

This chapter uses Lagrange's equations, the motion of a projectile, the oscillator and a few integrals. Try the questions. If an answer is wrong, reread @sec:lag-recipe, M1, Chapter 2 (@eq:projectile-position) or M2, Chapter 1 (@eq:sho), or the part of F3, Chapter 3 on integrals.

::: check chk:act-ready
1. Find $\int_0^T t(T - t)\,\mathrm{d}t$ and $\int_0^T (T - 2t)^2\,\mathrm{d}t$.
2. A ball is thrown straight up and caught at the same height \qty{1.0}{s} later. Use @eq:projectile-position to find its starting speed and its greatest height.
3. Find $\int_0^T \sin^2(\pi t/T)\,\mathrm{d}t$ and $\int_0^T \cos^2(\pi t/T)\,\mathrm{d}t$.
4. Write the Lagrangian of a mass $m$ on a spring of stiffness $k$, and get its equation of motion from @eq:lag-euler-lagrange.
5. An oscillator with a period of \qty{2.0}{s} starts at $x = 0$ with the speed $v_0$. When is it next at $x = 0$? Does the answer depend on $v_0$?
:::

## Predict

::: figure fig:act-predict {fig=m3-03-predict width=0.7}
Three paths of a ball between two hands \qty{4.0}{m} apart, each taking \qty{1.0}{s}. They are a straight line at a steady speed, a low arc that rises \qty{0.61}{m} and a high arc that rises \qty{2.45}{m}.
:::

Before you read on, look at @fig:act-predict. Each path takes the ball from one hand to the other in the same second. Add up $K - U$ along each path, from the throw to the catch. Which of the three has the smallest total: the straight line, which is the shortest, or one of the arcs? Write down your guess and a reason. @sec:act-action answers it.
