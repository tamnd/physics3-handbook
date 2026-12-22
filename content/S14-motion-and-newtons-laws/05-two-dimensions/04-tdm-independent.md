---
title: Two motions at once
---

The Predict box asked which of two balls reaches the floor first: one that drops from the edge of a table, or one pushed off sideways at the same instant. This section gives the answer.

## One click or two

Lay a ruler flat on a table, with one end out over the edge, and put a coin on that end. Put a second coin on the table beside the same end. Hold the ruler down at its middle with one finger, and hit its other end sideways. The outer end swings out from under the first coin, which drops from rest, and pushes the second coin off sideways. You hear one click, not two: the coins land together. Hit the ruler harder, and the second coin lands farther away, but you still hear one click.

## A strobe picture

@fig:tdm-two-balls shows the experiment with two balls and a strobe light that flashes every \qty{0.05}{s}. Both balls leave the edge of a table \qty{0.80}{m} high at the same instant. Ball A drops from rest, and ball B leaves the edge horizontally at \qty{1.5}{m/s}. The picture is computed with no air; it is not a photo.

::: figure fig:tdm-two-balls {fig=s14-05-two-balls width=0.9 interactive=tdm-two-balls}
Two balls that leave the edge of a table \qty{0.80}{m} high at the same instant, pictured every \qty{0.05}{s} (computed, not a photo). Ball A drops from rest, and ball B leaves horizontally at \qty{1.5}{m/s}. The dashed lines join the two balls at each flash.
:::

Across: ball B moves \qty{7.5}{cm} to the right from one flash to the next, the same distance each time, so its horizontal velocity stays \qty{1.5}{m/s}. Down: at each flash the two balls are at the same height, so the dashed lines are horizontal. After \qty{0.1}{s} both balls have fallen \qty{4.9}{cm}, after \qty{0.2}{s} both have fallen \qty{19.6}{cm}, and after \qty{0.4}{s} both have fallen \qty{78.5}{cm}. These are the distances of a fall from rest in Chapter 4. The sideways motion does not change the vertical motion, so the balls land together.

## Two motions on two axes

Let the axis $x$ point across, in the direction of the launch, and the axis $y$ up. Put the origin at the point where ball B leaves the table, and start the clock there. Then ball B has two motions on a line, one on each axis.

Across: in the air nothing pushes the ball sideways, if the air is left out. So its horizontal velocity $v_x$ stays the same, and its horizontal acceleration is zero. Chapter 6 shows that a body needs no force to keep moving. This is the motion at a constant velocity of Chapter 2:
$$ x = v_x t . $$ {#eq:tdm-x}

Down: the ball is in free fall, with $a_y = -g$, as in Chapter 4. It leaves the table horizontally, so its vertical velocity starts at zero, as for a ball dropped from rest. @eq:ffa-drop-v and @eq:ffa-drop-y give
$$ v_y = -g t , \qquad y = -\frac{1}{2} g t^2 . $$

The two motions share only the time $t$. In @fig:tdm-xy-time the graph of $x$ is a straight line with the slope $v_x$, and the graph of $y$ is the parabola of a fall from rest, the same as for ball A.

::: figure fig:tdm-xy-time {fig=s14-05-xy-time width=1}
The positions of ball B of @fig:tdm-two-balls against the time, with the origin at the edge of the table. (a) The horizontal position $x$, a straight line with the slope \qty{1.5}{m/s}. (b) The vertical position $y$, the parabola of a fall from rest; ball A has the same graph. The dots are the flashes of @fig:tdm-two-balls.
:::

The velocity $\mathbf{v}$ of ball B has the parts $v_x$, which stays the same, and $v_y$, which grows downward by \qty{9.81}{m/s} in each second. @sec:tdm-horizontal-launch adds them with @eq:tdm-pythagoras and finds where the ball lands.

A body that moves through the air after a launch, with gravity as the only force on it that matters, is a **projectile**. These rules hold for every projectile near the ground, if the air does not matter. They do not hold while a table or a hand still pushes on the body.

::: check chk:tdm-independent
1. Ball B of @fig:tdm-two-balls leaves at \qty{3.0}{m/s}. How far apart are its pictures across? Does it land before ball A, with it, or after it?
2. What is the horizontal acceleration of ball B in the air? What is its vertical acceleration?
3. The ruler gives the second coin a small push up as well as sideways. Which coin lands first now?
:::
