---
title: The calculus of variations
---

Lay two tracks from the same point on a shelf to the same point on a box, \qty{1.0}{m} lower and \qty{2.0}{m} farther along. One is a straight ramp \qty{2.24}{m} long. The other is a curve \qty{2.45}{m} long that drops steeply at first, dips \qty{3.4}{cm} below the end and climbs back to it (@fig:var-opening). Let go of a marble at the top of each at the same moment. The marble on the straight ramp takes \qty{1.19}{s}, and the one on the curve \qty{0.95}{s}. The longer track wins by a quarter of a second. Why does it win, and is there a track that is faster still?

::: figure fig:var-opening {fig=f4-13-opening width=1}
Two tracks from a shelf to a point \qty{1.0}{m} lower and \qty{2.0}{m} along: a straight ramp and a curve that dips \qty{3.4}{cm} below the end. Two marbles let go together are drawn at \qty{0.3}{s}, \qty{0.6}{s} and \qty{0.9}{s}. The marble on the curve arrives at \qty{0.95}{s}, and the one on the ramp at \qty{1.19}{s}.
:::

The speed of a marble depends only on how far it has dropped. On the curve it drops \qty{28}{cm} in the first \qty{0.3}{s}, and on the ramp only \qty{6}{cm}. So the marble on the curve is faster at every moment of the race, and that makes up for the longer way. A track that drops straight down gets its speed at once, but then has the longest way to go. The straight ramp has the shortest way, but gets its speed late. Somewhere between them lies the best track. Each track gives one number, its time, and the question asks for the track with the smallest number. The unknown is no longer a number but a whole curve. The mathematics that answers such questions is the calculus of variations, and the curve of the picture is its most famous answer.

A marble also turns as it rolls, and the turning takes a fixed share of its energy on every track. That makes all its times longer by the same factor, $\sqrt{7/5} = 1.18$, so it does not change which track wins. A bead that slides without friction takes \qty{1.01}{s} on the ramp and \qty{0.81}{s} on the curve, and the chapter works with the bead.

The chapter first turns a path into a number, such as a travel time, a length or the energy of a chain, and asks which path makes the number stationary (@sec:var-functionals). A small change of the path gives the Euler-Lagrange equation for the best path, and the second change tells a minimum from a saddle (@sec:var-euler-lagrange). For the bead the equation gives the cycloid, the curve of the opening, and the time down it from any start (@sec:var-brachistochrone). A condition such as a fixed length enters with a multiplier, and gives the hanging chain and the circle (@sec:var-constraints). Light takes the quickest path, which gives the law of refraction and the mirage over a hot road (@sec:var-fermat). The pendulum moves so as to make its action stationary (@sec:var-action). A race of two marbles on cardboard tracks tests the cycloid with a phone (@sec:var-race-lab).

Math 3.0 gives the proofs. The calculus of variations is in math3:N17, and the multipliers of a constrained minimum are in math3:N2. Here each functional ends in a time, a length or a shape that you can measure.

## Goals

After this chapter you can:

- write a quantity that depends on a whole path as a functional: a travel time, a length, the energy of a chain;
- derive the Euler-Lagrange equation from a small change of the path, use its first integrals, and tell from the second change whether a stationary path is a minimum;
- find the curve of fastest descent, the cycloid, and the time down it from any start;
- add a condition such as a fixed length with a multiplier, and find the hanging chain and the loop of largest area;
- get the law of refraction from the quickest path of light, and trace a ray where the index changes;
- read Hamilton's principle as a stationary path, and time a race of two marbles against the computed times.

## Are you ready?

This chapter uses five tools of F3 and M1. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:var-ready
1. Expand $\sqrt{1 + (m + u)^2}$ in powers of $u$ up to $u^2$. Give the three numbers for $m = 0.5$. (F3, Chapter 2, Taylor series)
2. Let $\eta(x) = \sin\pi x$, which is zero at $x = 0$ and $x = 1$. Show by parts that $\int_0^1 x^2\,\eta'\,\mathrm{d}x = -\int_0^1 2x\,\eta\,\mathrm{d}x$, and find the value. (F3, Chapter 3, Substitution and parts)
3. Let $F(y, p) = y\sqrt{1 + p^2}$. Find $\partial F/\partial y$ and $\partial F/\partial p$ at $y = 2$ and $p = 0.75$. (F3, Chapter 5, Partial derivatives)
4. Separate the variables in $\mathrm{d}y/\mathrm{d}x = \sqrt{y^2 - 1}$, and check that $y = \cosh x$ is a solution. (F3, Chapter 12, Separable equations)
5. A bead slides without friction from rest down a track of any shape. Find its speed when it is \qty{1.0}{m} lower. (M1, Chapter 6, @eq:energy-conservation)
:::

## Predict

Before you read on, write down your answer to this question about @fig:var-predict. A bead slides without friction from the shelf of the opening to the same end, \qty{1.0}{m} lower and \qty{2.0}{m} along, on one of three tracks. The first is the straight ramp. The second drops straight down by \qty{1.0}{m}, turns a smooth corner without losing speed and runs level for \qty{2.0}{m}. The third is an arc of a circle that starts straight down. Put the three in order of their times. @exr:var-predict-check answers it with numbers.

::: figure fig:var-predict {fig=f4-13-predict width=0.8}
Three tracks from the same start to the same end, \qty{1.0}{m} lower and \qty{2.0}{m} along. (a) The straight ramp. (b) A drop of \qty{1.0}{m} straight down, a smooth corner, and a level run of \qty{2.0}{m}. (c) An arc of a circle of radius \qty{1.25}{m} that starts straight down and dips \qty{25}{cm} below the end.
:::
