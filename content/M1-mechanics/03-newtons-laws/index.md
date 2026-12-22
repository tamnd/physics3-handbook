---
title: Newton's laws
---

::: figure fig:opening-cart-tracks {fig=m1-03-opening-cart-tracks width=1 alt="Three curves of speed against time for one toy cart after one push to 1 metre per second. On carpet the speed falls to zero in a little more than one second. On a smooth floor it falls to zero after about seven seconds. On an air track the curve is almost flat."}
One push, three floors. The same toy cart leaves the hand at \qty{1.0}{m/s}. On carpet it stops after \qty{1.25}{s}, and on a smooth floor after \qty{6.7}{s}. On an air track it loses about 1 percent of its speed while it crosses the \qty{2}{m} track. The curves are computed, not measured. Each has a constant deceleration (0.80, 0.15 and \qty{0.005}{m/s^2}) of the size that a phone video of such a cart shows. The smoother the floor, the slower the speed falls.
:::

Give a toy cart one push on a carpet and it stops after a little more than half a metre. Give it the same push on a smooth floor and it rolls across the room. Put a glider on an air track, where a thin layer of air holds it off the metal, and it reaches the far end at almost the speed it started with. @fig:opening-cart-tracks shows the speed against time in the three cases.

Everyday life says that a moving body stops by itself, and that you must push to keep it going. The three curves say something else. The cart slows down more where the floor rubs more, and it slows down less where the floor rubs less. So what does the cart do when nothing rubs at all? If the answer is "it goes on for ever at the same speed", then motion needs no cause. Only a change of motion needs a cause. That cause is a force.

Isaac Newton turned this idea into three laws, which he published in 1687, and this chapter follows him. The first law says what a body does when no force acts on it, and it picks out the frames of reference in which the laws hold. The second law says how a force changes the velocity of a body: $\mathbf{F}_\text{net} = m\mathbf{a}$. The third law says that forces come in pairs, one on each of two bodies. Such a pair of forces is an interaction pair. With the three laws and a free-body diagram, you can predict the motion of a body from the forces on it, and you test the prediction with a phone on a cart.

## Goals

After this chapter you can:

- state the three laws of Newton, and the frames of reference in which they hold, with the size of the error when you treat the ground as such a frame;
- draw a correct free-body diagram for each body of a system of connected bodies, and name the pair of each force;
- write $\mathbf{F}_\text{net} = m\mathbf{a}$ as a differential equation, and solve it for a force that depends on the time, on the velocity or on the position;
- solve the equation of motion with the Euler method, and say how its error depends on the step;
- test $F = ma$ with a phone on a cart to 2 percent, and fit the model of a sprinter to the split times of a real race.

## Are you ready?

Answer these questions before you start. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions of this chapter.

::: check chk:ready-newtons-laws
1. A book lies on a table. Draw the forces on the book as arrows, and say which body exerts each force. (S14, Chapter 8: free-body diagrams at school.)
2. Two forces of \qty{3}{N} and \qty{4}{N} act on one body at right angles to each other. What is the size of their sum? (Chapter 2 of this volume: the sum of vectors.)
3. A body moves with $x(t) = 2t^2 - t$, with $x$ in metres and $t$ in seconds. What are its velocity and its acceleration at $t = \qty{1}{s}$? (Chapter 1 of this volume.)
4. Solve $\mathrm{d}v/\mathrm{d}t = -v/\tau$ with $v(0) = v_0$, where $\tau$ is a constant. (math3:N1, Chapter 17: separable equations.)
:::

## Predict

Before you read on, write down your answer to this question, and keep it. A cart on a level track gets one short push and then moves on its own. Draw a graph of its speed against time after the push, for a track with no friction and no air. Use the empty axes of @fig:predict-cart. Then draw a second graph for a track with some friction.

::: figure fig:predict-cart {fig=m1-03-predict-cart width=0.8 alt="Two empty sets of axes, speed against time, each under a cart on a level track that gets one short push at time zero."}
Draw your prediction here: the speed of the cart against time after one push at $t = 0$, (a) on a track with no friction and (b) on a track with some friction. @sec:first-law comes back to your graphs.
:::
