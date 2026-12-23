---
title: Self-similar solutions
---

::: figure fig:ssm-opening {fig=f1-10-opening width=1}
A cloud of ink in still water at three times, and the fireball of the Trinity test in three frames of Taylor's table. The upper row draws each picture at one scale, with a bar for the length. In the lower row each picture is scaled to the same width. The three clouds are then the same, and so are the three fireballs.
:::

Put a drop of ink into a glass of still water and watch it for a quarter of an hour. The ink spreads into a soft cloud, which grows slowly. @fig:ssm-opening draws it at one minute, at four minutes and at sixteen minutes. The cloud gets wider, but its shape does not change. Scale each picture to one width, and the three pictures are the same.

The fireball of the first atomic explosion did the same, in thousandths of a second. Its front ran out through the air, and each frame of the film looks like the one before it, only larger. A shape that stays the same as it grows is called self-similar. Both growths follow a power of the time. The ink cloud grows as $t^{1/2}$ and the fireball as $t^{2/5}$. Where do these exponents come from?

They come from a problem that has no size of its own. A glass of water much wider than the cloud gives no length to compare it with, and still water gives no time. Then the dimensions of the problem fix how the cloud grows, and its shape must stay the same. This chapter finds such solutions. You start with the similarity variable, a group of the place and the time that holds all the change. With it you find the Gaussian solution of the diffusion equation and the spread as the square root of the time. Then you find the flow behind the front of a blast. It gives the constant that Chapter 5 could not find, and with it the energy of the Trinity test from Taylor's photographs. Water that climbs a tube or a paper towel follows the square root of the time again, and a drop of oil spreads as the tenth root. At the end you find where each of these solutions stops, and you measure the rise in a paper towel at home.

The chapter uses the pi theorem of Chapter 5 and the fit of a power law of Chapter 9. Chapter 5 found the law of the blast wave from the groups only, with a constant that it set to 1. This chapter finds that constant. Math 3.0 gives partial derivatives in math3:N2 and the Gaussian function and its integral in math3:N1. It changes the variables of a differential equation in math3:N4.

## Goals

After this chapter you can:

- say when a problem has no length scale or no time scale of its own, and find its similarity variable, such as $x/\sqrt{Dt}$;
- use the Gaussian solution of the diffusion equation, and the spread as the square root of the time;
- find the law of the blast wave, $R = \xi_0 (E t^{2}/\rho_0)^{1/5}$, fit it to the Trinity data, and find the energy with the constant of the flow;
- use the rise of a liquid in a strip of paper, $h \propto \sqrt{t}$, and measure its exponent;
- say when a self-similar solution stops, and what an exponent that dimensional analysis cannot give means.

## Are you ready?

This chapter uses partial derivatives and the groups of the pi theorem. Try the questions. If an answer is wrong, read @sec:bpi-trinity again, and the part of math3:N2 on partial derivatives.

::: check chk:ssm-ready
1. In the equation $\partial u/\partial t = D\,\partial^{2} u/\partial x^{2}$, $x$ is a length and $t$ a time. Find the unit of $D$.
2. $u = x^{2} t$. Find $\partial u/\partial t$ and $\partial^{2} u/\partial x^{2}$.
3. The radius of a front grows as $t^{2/5}$. By what factor does it grow when the time grows by the factor 32?
:::

## Predict

A cloud of ink is 2 mm wide one minute after the drop goes in. Guess its width after one hour: about 120 mm, about 15 mm or about 4 mm? @sec:ssm-diffusion gives the answer.
