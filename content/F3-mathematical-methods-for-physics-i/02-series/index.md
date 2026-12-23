---
title: Derivatives and series
---

::: figure fig:ser-opening {fig=f3-02-opening width=1}
(a) A playground swing, a pendulum of length $L$ released at the amplitude $\theta_0$. (b) The period $T$ divided by the small-swing period $T_0 = 2\pi\sqrt{L/g}$, against the amplitude from $0^\circ$ to $90^\circ$. The solid curve is the exact period, and the dashed line is the small-angle rule, $T = T_0$. At $90^\circ$ the exact period is 18 percent longer.
:::

A pendulum clock keeps time because, as Galileo wrote [@galilei1638, First Day], a pendulum takes the same time for a large swing and for a small one. Push a child on a swing a little or push hard, and the swing seems to come back at the same beat. If that were exact, a clock would not care how far its pendulum swings. It is not exact. @fig:ser-opening shows the period of a pendulum against its amplitude. For a small swing the curve is flat. At $30^\circ$ the period is 1.7 percent longer than for a small swing, and at $90^\circ$ it is 18 percent longer. A clock with a swing that grows from $3^\circ$ to $4^\circ$ loses about \qty{12}{s} a day.

So the period depends on the amplitude, but only a little at small amplitudes. How little, and how large an angle is still small? To answer, you need two tools. The first is the derivative: the rate at which one quantity changes with another, and the slope of a curve. The second is the Taylor series, which writes a function near a point as a sum of powers, $f(x) = f(0) + f'(0)\,x + \tfrac12 f''(0)\,x^2 + \dots$. For a small $x$ the first terms give most of the value, and the next term tells you the size of the error. The small-angle rule $\sin\theta \approx \theta$ is the first term of the series of the sine. The period of a pendulum with the amplitude $\theta_0$ is a series too:
$$ T = T_0 \left( 1 + \frac{\theta_0^2}{16} + \frac{11\,\theta_0^4}{3072} + \dots \right) , $$
with $\theta_0$ in radians. The first term is the clock of Galileo, and the second term is the correction that clockmakers fought.

Physicists use series in almost every calculation. A formula has a small number in it, as a height divided by the radius of the Earth, a speed divided by the speed of light, or an angle. Expand in that small number, keep the first terms, and the formula becomes simple enough to understand. The size of the next term says how good the simple formula is. This chapter teaches that method: find the small number, expand, and check the error.

The mathematics behind the chapter is in Math 3.0. The derivative is in math3:N1, Chapter 7, the mean value theorem in Chapter 8, and Taylor's theorem and its remainder in Chapter 9. Series and power series are in Chapters 4 and 15, and the elementary functions in Chapter 16. Here each tool starts from a measurement or a formula of physics. In the lab, you hang a nut on a thread and time its swing at five amplitudes, from $10^\circ$ to $80^\circ$. You then compare the periods with the series and with the exact period.

## Goals

After this chapter you can:

- use the derivative as a rate and as the slope of a measured curve, and compute it from data by a finite difference, with its error;
- write the Taylor series of the functions of physics, $\sin x$, $\cos x$, $e^x$, $(1+x)^n$ and $\ln(1+x)$, to the order that a problem needs;
- make a formula dimensionless, find its small parameter, expand it, and find the first correction;
- bound the error of a truncated series, and check the bound against the exact value;
- replace a potential near its minimum by a parabola, and find the frequency of small oscillations;
- measure the period of a pendulum at five amplitudes and compare it with $T = T_0\left(1 + \theta_0^2/16 + \dots\right)$.

## Are you ready?

This chapter uses the derivatives of school calculus, the sine and the cosine of a small angle, and the period of a pendulum from school physics (S15). Try the questions. If an answer is wrong, read the part of S15 or of school mathematics that the question names.

::: check chk:ser-ready
1. Find the derivatives of $x^3$, $\sin x$, $e^{2x}$ and $1/x$. (school calculus)
2. A car is at $x = 5t^2$, in metres, at the time $t$ in seconds. Find its speed at $t = \qty{2}{s}$. (school calculus)
3. Expand $(1 + x)^2$ and $(1 + x)^3$. For $x = 0.01$, which terms are smaller than $0.001$? (school algebra)
4. With a calculator in radians, compare $\sin 0.1$ with $0.1$, and $\sin 1$ with $1$. (school trigonometry)
5. A pendulum is \qty{1.0}{m} long. Find its period for small swings with $g = \qty{9.81}{m/s^2}$. (S15, oscillations)
:::

## Predict

::: figure fig:ser-predict {fig=f3-02-predict width=1}
Four pendulums of the same length, released at $10^\circ$, $30^\circ$, $60^\circ$ and $90^\circ$ from the vertical.
:::

Before you read on, write down your answers to these questions about @fig:ser-predict. The four pendulums are released together. Do they stay in step? If not, which one falls behind, and by how much in each swing: by less than 1 percent, by a few percent, or by more than 10 percent? Up to which of the four amplitudes does the rule $T = 2\pi\sqrt{L/g}$ give the period to 1 percent? @sec:ser-pendulum gives the answers, and @exr:ser-predict-check asks you to compute them.
