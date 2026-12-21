---
title: How good is a truncated series?
---

A series cut after a few terms is an approximation, and an approximation is useful only when you know its error. So far the chapter has used a rule of thumb: the first term left out is about the size of the error. This section makes the rule exact, says when it holds, and applies it to the small-angle rule $\sin\theta \approx \theta$.

## The remainder

Cut the Taylor series of @eq:ser-taylor about 0 after the term of order $n$. The rest is the remainder $R_n(x)$:
$$ f(x) = f(0) + f'(0)\,x + \dots + \frac{f^{(n)}(0)}{n!}\,x^n + R_n(x) . $$
Taylor's theorem with the remainder of Lagrange says that, for a function with $n + 1$ derivatives,
$$ R_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\,x^{n+1} $$ {#eq:ser-remainder}
for some number $\xi$ between 0 and $x$. The remainder has the form of the next term of the series, but with the derivative taken at an unknown point $\xi$ instead of at 0. For $n = 0$ this is the mean value theorem: $f(x) - f(0) = f'(\xi)\,x$. Math 3.0 gives the proofs of both, in math3:N1, Chapters 8 and 9.

You do not know $\xi$, but you often know how large the derivative can be. If $\lvert f^{(n+1)} \rvert \le M$ between 0 and $x$, then
$$ \lvert R_n(x) \rvert \le \frac{M\,\lvert x \rvert^{n+1}}{(n + 1)!} . $$ {#eq:ser-remainder-bound}
This is a bound, not an estimate: the error is never larger.

## The error of the small-angle rule

For $\sin\theta$, the Taylor polynomial of order 1 is $\theta$. The term of order 2 is zero, so $\theta$ is also the polynomial of order 2, and the remainder is $R_2$. The third derivative of $\sin$ is $-\cos$, which lies between $-1$ and 1, so $M = 1$ and
$$ \lvert \sin\theta - \theta \rvert \le \frac{\lvert \theta \rvert^3}{6} . $$ {#eq:ser-sin-bound}
The bound holds for every angle, small or large. For $\theta > 0$ the remainder $-\cos(\xi)\,\theta^3/6$ is negative as long as $\xi < \pi/2$, so $\sin\theta < \theta$: the line lies above the sine. @fig:ser-sin-error shows the error and its bound. For $\theta = 0.5$ the error is $0.0206$ and the bound is $0.0208$: for small angles the bound is nearly the error itself.

::: figure fig:ser-sin-error {fig=f3-02-sin-error width=0.85}
The error $\theta - \sin\theta$ of the small-angle rule (solid) against $\theta$ from 0 to 1.5 rad, with the bound $\theta^3/6$ of @eq:ser-sin-bound (dashed). For small angles the two curves agree; at larger angles the true error falls below the bound. The angle $14^\circ$ of @ex:ser-one-percent is marked (accent).
:::

In physics you care about the relative error, the error divided by the value. For a small angle, $(\theta - \sin\theta)/\sin\theta \approx (\theta^3/6)/\theta = \theta^2/6$. The relative error grows as the square of the angle.

::: example ex:ser-one-percent (How large an angle is small?)
For which angles does $\sin\theta \approx \theta$ hold to 1 percent?

*Leading order.* The relative error is about $\theta^2/6$. Set $\theta^2/6 = 0.01$: $\theta = \sqrt{0.06} = 0.245$ rad, which is $14.0^\circ$.

*Check with the exact values.* At $\theta = 14^\circ = 0.24435$ rad, $\sin\theta = 0.24192$, and the relative error is $(0.24435 - 0.24192)/0.24192 = 1.0$ percent. The exact limit, from a numerical solution, is $13.99^\circ$. The table gives the relative error at a few angles:

| $\theta$ | $\theta$ (rad) | $\sin\theta$ | relative error | $\theta^2/6$ |
| --- | --- | --- | --- | --- |
| $5^\circ$ | 0.0873 | 0.0872 | 0.13 % | 0.13 % |
| $10^\circ$ | 0.1745 | 0.1736 | 0.51 % | 0.51 % |
| $14^\circ$ | 0.2443 | 0.2419 | 1.00 % | 1.00 % |
| $20^\circ$ | 0.3491 | 0.3420 | 2.06 % | 2.03 % |
| $30^\circ$ | 0.5236 | 0.5000 | 4.72 % | 4.57 % |

*Answer.* Up to about $14^\circ$ the small-angle rule is good to 1 percent, and up to about $4.4^\circ$ to 0.1 percent. "Small" depends on the accuracy you need.
:::

## The first term left out

The rule of thumb says that the error is about the first term left out. @eq:ser-remainder shows why. The remainder has the form of that term, with the derivative at $\xi$ instead of at 0. When $x$ is small, $\xi$ is close to 0 and the two derivatives are close, so the remainder is close to the next term. For $\sin\theta \approx \theta$ the first term left out is $-\theta^3/6$, and at $\theta = 0.5$ it is $-0.0208$, against the true error $-0.0206$.

The rule fails when the next term happens to be zero or small, as the term $\theta^2$ of the sine. Then the error is the next term that is not zero. It also fails when the terms do not shrink fast, as for $e^3$ in @sec:ser-taylor. Then many terms are of the same size, and the first of them says little.

Each order of the series adds a power of the small parameter to the error. @fig:ser-error-orders plots the error of the Taylor polynomials of order 1, 3 and 5 of the sine on log-log axes. Each is a straight line of slope $n + 2$: the error of order $n$ shrinks as $\theta^{n+2}$, here as $\theta^3$, $\theta^5$ and $\theta^7$. Halve the angle, and the error of the order-1 rule falls by 8, and that of the order-5 polynomial falls by 128. That slope on a log-log plot is a test of a program or of a derivation: if it is wrong, a term is wrong.

::: figure fig:ser-error-orders {fig=f3-02-error-orders width=0.85}
The error of the Taylor polynomials of order 1, 3 and 5 of $\sin\theta$ against $\theta$ from 0.01 to 1 rad, on log-log axes. The errors are straight lines of slope 3, 5 and 7. At $\theta = 0.1$ they are $1.7 \times 10^{-4}$, $8.3 \times 10^{-8}$ and $2.0 \times 10^{-11}$.
:::

## Alternating series

The series of $\sin$, $\cos$ and $\ln(1 + x)$ for $x > 0$ alternate: their terms change sign from one to the next. For such a series there is a simpler bound. If the terms alternate in sign and shrink in size toward zero, the partial sums step over the true value and back, each step shorter than the one before (@fig:ser-alternating). The sum lies between any two partial sums in a row. So the error of a partial sum is less than the first term left out, and has its sign.

::: figure fig:ser-alternating {fig=f3-02-alternating width=0.85}
The partial sums of the series of $\ln(1 + x)$ at $x = 0.5$ against the number of terms, from 1 to 10. The sums step above and below the value $\ln 1.5 = 0.405465$ (accent line), and each step is shorter than the one before, so the error is less than the next term.
:::

For $\cos 0.5$, the series gives $1 - 0.125 = 0.875$, and the first term left out is $+0.5^4/24 = +0.0026$. So $\cos 0.5$ lies between $0.875$ and $0.8776$. It is $0.87758$. For $\ln 1.5$, the series $0.5 - 0.125 + 0.0417 - \dots$ needs 15 terms before the next term, $0.5^{16}/16 = 9.5 \times 10^{-7}$, falls below $10^{-6}$, and the bound tells you so before you compute.

A series with terms of one sign has no such guarantee. The first term left out of $e^x$ is smaller than the error, because all the later terms add to it. Then bound the rest by a geometric series. For $e^{0.1}$, the terms after $0.1^3/6$ are each less than a tenth of the one before, so their sum is less than $\tfrac{10}{9}$ times the first of them. @exr:ser-ln-terms uses this for $\ln 2$.

::: check chk:ser-error
1. Bound the error of $\cos\theta \approx 1 - \theta^2/2$ with @eq:ser-remainder-bound. For which angles is the error less than $10^{-4}$?
2. The series of $e^{-1}$ alternates. How many terms do you need for three digits after the point? Give the answer with its bound.
3. Use the first term left out to estimate the error of $\sqrt{1.1} \approx 1.05$. Then compute the error with a calculator.
:::
