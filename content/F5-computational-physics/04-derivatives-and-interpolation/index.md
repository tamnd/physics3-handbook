---
title: Derivatives and interpolation
---

::: figure fig:drv-opening {fig=f5-04-opening width=1}
Usain Bolt in the 100 m final of the World Championships in Berlin, 16 August 2009 [@graubner2011]. (a) The times from the gun at which he passed the 10 m marks. The dot at 0 m is his reaction time of 0.146 s, when he left the blocks. (b) The mean speed over each 10 m, drawn at the middle of its stretch. The bars give the standard uncertainty that follows from the 0.02 s of each time. The hollow dot is his top speed, 12.34 m/s at 67.9 m, from the laser record of the same race.
:::

On 16 August 2009 Usain Bolt ran the 100 m in 9.58 s, a world record that still stands. A team of biomechanists followed the race with laser instruments. They published the time at which each finalist passed every 10 m mark [@graubner2011]. @fig:drv-opening (a) shows the times for Bolt. They are positions and times, with no speed among them. Yet a coach asks about speed. How fast was Bolt at 50 m? Where did he reach his top speed, and did he slow down before the line?

Speed is a derivative, $v = \mathrm{d}x/\mathrm{d}t$. The record gives no formula for $x(t)$, only eleven pairs of numbers. What it gives at once is a mean speed. Bolt passed 40 m at 4.64 s and 50 m at 5.47 s. He covered those 10 m in 0.83 s, at a mean speed of 12.05 m/s. Between 50 m and 60 m he took 0.82 s, a mean of 12.20 m/s. @fig:drv-opening (b) shows all ten mean speeds. They rise fast for 30 m, flatten near 12.2 m/s, and fall a little over the last 20 m.

Which number is the speed at 50 m? The first is a mean over the 10 m before the mark, and the second over the 10 m after it. Both are *difference quotients*, a change in $x$ over a change in $t$, and neither is the derivative. A shorter stretch would bring the quotient closer to the derivative. But each time is uncertain by 0.02 s. Over 10 m, that makes the mean speed uncertain by 0.4 m/s. Over 1 m it would make it uncertain by about 4 m/s, a third of the speed itself.

The same conflict appears with no measurement at all. Take a function that the computer evaluates to 16 digits, and shrink the step of a difference quotient. At first the quotient gets better, and then it gets worse, because the computed values are rounded. So the chapter asks two questions. How do you get a velocity from positions sampled 100 times a second? And why does the answer get worse with a smaller step?

The chapter builds the tools in order. @sec:drv-differences forms the forward, backward and central differences and finds their errors from Taylor's theorem. @sec:drv-best-step adds round-off and finds the step that makes the total error smallest. @sec:drv-richardson combines several steps to cancel the leading error, and estimates the order of a method from its results. @sec:drv-interpolation puts polynomials and splines through tabulated points, and asks where Bolt was fastest. @sec:drv-noisy-data takes derivatives of noisy data and chooses the step from the noise. The lab of @sec:drv-phone-lab finds a velocity from the accelerometer of a phone.

## Goals

After this chapter you can:

- estimate a first derivative by the forward, backward and central differences, and a second derivative by the central second difference;
- give the error of each difference from Taylor's theorem, with its order in the step and the conditions under which it holds;
- bound the round-off error of a difference, and choose the step that balances it against the truncation error;
- improve a difference by Richardson extrapolation, and estimate the order of a method from its results at three steps;
- find the speed of a sprinter from split times, with an uncertainty that treats the covariance of shared times;
- build a polynomial or a spline through tabulated points, and say when a polynomial through many points goes wrong;
- take a derivative of noisy data, and choose a step for it from the noise;
- measure a velocity with the sensors of a phone, and give its uncertainty.

## Are you ready?

This chapter uses the Taylor series and the machine epsilon $\epsilon_\mathrm{m} = 2^{-52}$ (@sec:flt-floats). It also uses the loss of digits in a subtraction (@sec:flt-cancellation) and the propagation of uncertainty through a formula. Try the questions.

::: check chk:drv-ready
1. Write the Taylor series of $f(x + h)$ about $x$ to the term in $h^3$.
2. A correctly rounded `float64` value of $\sin 1 = 0.8415$ has a relative error of at most $\epsilon_\mathrm{m}/2$. How large can its absolute error be?
3. Two numbers near 0.84, each with an absolute error up to $10^{-16}$, differ by $10^{-8}$. How large can the relative error of their difference be?
4. Two times have independent standard uncertainties of 0.02 s. What is the standard uncertainty of their difference?
:::

## Predict

Before you read on, write down your answers. (1) The forward difference $(\sin(1 + h) - \sin 1)/h$ estimates $\cos 1$. With $h = 0.1$ its error is about $-0.04$. What is its error with $h = 0.01$: about $-0.04$, $-0.004$ or $-0.0004$? (2) Is there a step $h$ for which the computed quotient equals $\cos 1$ to all 16 digits? (3) Two mean speeds share the time at 50 m. If you average them, is the uncertainty of the average larger or smaller than if the two speeds were independent? @sec:drv-differences and @sec:drv-best-step give the answers, and @exr:drv-predict-check asks you to check yours.
