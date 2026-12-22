---
title: Kicks and throws
---

::: figure fig:kck-opening {fig=b1-01-opening width=1}
A free kick seen from above, computed with the model of this chapter. The ball starts $\qty{25}{m}$ in front of the goal at $\qty{25}{m/s}$, with spin about a vertical axis, and the drag and lift coefficients are both $0.25$. The dashed line is the direction of the kick, outside the right post. The ball passes beside the wall of players at $\qty{9.15}{m}$ and curves into the goal. A ball with no spin keeps to the dashed line and misses.
:::

A footballer stands over the ball $\qty{25}{m}$ from the goal. Between the ball and the goal, $\qty{9.15}{m}$ away, four players stand in a wall. The straight line to the goal is closed. The player kicks the ball outside the wall, toward a point beside the post, and the ball turns in the air and goes into the goal, as in @fig:kck-opening. A ball has no engine and no rudder. So what turns it?

The question of this chapter is: how does a free kick curve around a wall? In M1 a ball in flight follows a parabola, and it stays in the vertical plane of its first velocity. That model has no air in it. Here we add the air in two steps. First the air slows the ball: this is the drag. Then a spinning ball pushes the air to one side, and the air pushes the ball to the other side: this is the Magnus force. With the two forces we can say when the parabola is good enough and when it is not, and we can compute how far a kick curves. The same two forces explain the dimples of a golf ball and the topspin of a tennis ball.

## Goals

After this chapter you can:

- say when the path of a ball without air is good enough, from the ratio of the drag to the weight, and when the air changes the range by more than 10 percent;
- use the quadratic drag force with the drag coefficient, and explain the drag length $L_\mathrm{D} = 2m/(\rho C_\mathrm{D} A)$ as the distance over which the air takes away a large part of the speed;
- compute the Reynolds number of a ball, explain the drag crisis, and say why a golf ball has dimples;
- state the Magnus force on a spinning ball with its conditions, find its direction from $\vec\omega \times \vec v$, and find the radius of the curved path and the sideways shift of a kick;
- compute the path of a kicked ball with drag and spin by steps, and check the step;
- explain the curve of a free kick, the topspin of a tennis ball, the backspin of a golf ball and the best angle of the shot put.

## Are you ready?

This chapter uses the path of a projectile and the drag force of M1, the cross product of two vectors, and the exponential function. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:kck-ready
1. A ball leaves the ground at $\qty{20}{m/s}$ and $\qty{45}{°}$. With no air, how far away does it land? (M1, @der:projectile-range)
2. A ball of mass $\qty{0.43}{kg}$ falls at its terminal speed. How large is the drag on it? (M1, @eq:terminal-speed)
3. Find $\hat x \times \hat y$ and $\hat z \times \hat x$ for the unit vectors of a right-handed frame. (math3:S23)
4. Solve $\mathrm{d}v/\mathrm{d}x = -v/L$ with $v = v_0$ at $x = 0$, for a constant $L$. (math3:N4)
5. A car goes round a circle of radius $\qty{50}{m}$ at $\qty{10}{m/s}$. Find its acceleration and the direction of the acceleration. (M1)
:::

## Predict

@fig:kck-predict shows a ball seen from above. It moves up the page and spins against the turn of the hands of a clock, about a vertical axis. Three paths are drawn: A turns to the left, B goes straight on and C turns to the right.

::: figure fig:kck-predict {fig=b1-01-predict width=0.6}
A ball seen from above. It moves up the page and spins about a vertical axis, against the turn of the hands of a clock. Path A turns to the left, path B goes straight on and path C turns to the right.
:::

Before you read on, write down your answer. Which path does the ball follow? Does the answer change if the ball moves twice as fast with the same spin? @sec:kck-magnus answers both questions.
