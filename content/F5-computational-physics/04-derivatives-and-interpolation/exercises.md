---
title: Exercises
---

## Difference quotients

::: exercise exr:drv-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) What is the error of the forward difference of the sine at 1 with $h = 0.01$? Which law gives it? (b) Is there a step for which the computed forward or central difference can be relied on to give $\cos 1$ to all 16 digits? Use the bounds of @sec:drv-best-step. (c) Is the uncertainty of the mean of Bolt's forward and backward speeds at 50 m larger or smaller than it would be if the two speeds were independent? Give both values.
:::

::: exercise exr:drv-backward-error {level=1 kind=derivation}
(a) Let $f''$ be continuous on $[x - h, x]$. Show that $D_- f(x) - f'(x) = -h f''(\xi)/2$ for some $\xi$ in $[x - h, x]$. (b) Show that the central difference is exact for every polynomial of degree 2, and the second difference for every polynomial of degree 3. (c) For $f(x) = e^x$ at $x = 0$, the forward difference is $(e^h - 1)/h$. Below which step is its truncation error smaller than $10^{-3}$?
:::

::: exercise exr:drv-gay {level=2 kind=computation}
Tyson Gay ran second in the same race. The data set `berlin-2009-100m` gives his times at the eleven marks from 0 to 100 m as 0.144, 1.91, 2.93, 3.84, 4.70, 5.54, 6.36, 7.19, 8.02, 8.86 and 9.71 s. Take a standard uncertainty of 0.02 s for each time, independent between marks. (a) Find his mean speed over each 10 m. Over which stretch is it largest? (b) Find his speed at 50 m by the forward, backward and central differences, each with its uncertainty. (c) The laser record gives his top speed as 12.20 m/s at 55.23 m [@graubner2011]. Does it agree with (a)? (d) Bolt's largest mean speed over 10 m is 12.35 m/s, over 60 to 70 m. Without the laser record, can the splits show that Bolt's top speed was higher than Gay's?
:::

## The best step

::: exercise exr:drv-second-best {level=2 kind=derivation}
Assume that the values of $f$ carry the only round-off, each with a relative error of at most $\epsilon_\mathrm{m}/2$. (a) Show that the round-off error of the second difference @eq:drv-second is at most $2\epsilon_\mathrm{m}\lvert f \rvert/h^2$. (b) Add the truncation error and find the step that makes the bound smallest, and the bound there. (c) Evaluate both for the sine at 1, and compare with the errors printed by `ExampleSecond`. How many correct digits can the second difference give?
:::

::: exercise exr:drv-large-x {level=2 kind=computation}
Take $f(x) = \ln x$ at $x = 10^6$, where $f'(x) = 10^{-6}$. (a) Find the gap between `float64` numbers near $10^6$. Which step does the computer take for $h = 10^{-8}$? (b) How large a relative error would that give a quotient divided by $h$ rather than by `xp - x`? (c) `Forward` with $h = 10^{-8}$ gives $1.0646 \times 10^{-6}$. Compare its error with the round-off term of @eq:drv-forward-bound. (d) Find the best step from @eq:drv-forward-best, and compare it with the rule $\sqrt{\epsilon_\mathrm{m}}\max(\lvert x \rvert, 1)$ of @sec:drv-best-step.
:::

## Richardson extrapolation

::: exercise exr:drv-five-point {level=2 kind=derivation}
(a) Let $k = h/2$. Show that one step of @eq:drv-richardson-step gives the *five-point formula*
$$ \frac{f(x - 2k) - 8f(x - k) + 8f(x + k) - f(x + 2k)}{12k}. $$
(b) Use @eq:drv-even to show that its error is $-k^4 f^{(5)}(x)/30$ to leading order. (c) Check this against the error $-2.87 \times 10^{-5}$ in the second row of `ExampleRichardson`.
:::

::: exercise exr:drv-order-exp {level=2 kind=computation}
(a) The central difference of $e^x$ at 1 gives 2.722815, 2.719415 and 2.718565 at the steps 0.1, 0.05 and 0.025. Find the order from @eq:drv-order. (b) Estimate the error of the last value, and give the improved value. How far is it from $e$? (c) A program meant to compute the central difference gives 2.858842, 2.787386 and 2.752545 at the same steps. What is its order, and what is the likely bug?
:::
