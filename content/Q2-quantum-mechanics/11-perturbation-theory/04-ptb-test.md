---
title: How good is it?
---

First order, second order: the idea is clear, and nothing stops you from going on. The third order brings a smaller correction, the fourth a smaller one again. With enough patience you should come as close to the truth as you like. Is this so? Let us test it on a problem where a computer knows the exact answer.

## A spring that gets stiffer

A real spring is a parabola only for small motions. Add a term that grows with the fourth power of the distance:
$$ \hat{H} = \frac{\hat{p}^2}{2m} + \tfrac12m\omega^2x^2 + b\,\hbar\omega\left(\frac{x}{x_0}\right)^4 . $$ {#eq:ptb-quartic}
Here $x_0$ is the natural length of the spring (@eq:qho-length), and $b$ is a number without a unit. For $b = 0$ the levels are $(n + \frac12)\hbar\omega$. How do they move?

::: example ex:ptb-quartic (Two orders for the lowest level)
*First order.* The mean of $x^4$ is known from Chapter 4. In the state $n$ it is $\frac34x_0^4(2n^2 + 2n + 1)$ (@eq:qho-x4). So
$$ E_n^{(1)} = \tfrac34\,b\,\hbar\omega\,(2n^2 + 2n + 1) . $$ {#eq:ptb-quartic-first}
The lowest level goes up by $\frac34b\hbar\omega$ and the next one by $\frac{15}{4}b\hbar\omega$. High levels move much more, because the particle swings out farther.

*Second order.* We need the states that $x^4$ connects with $n = 0$. Apply @eq:qho-neighbours four times to $\psi_0$. The result is
$$ x^4\psi_0 = x_0^4\left(\tfrac34\,\psi_0 + \tfrac{3}{\sqrt2}\,\psi_2 + \tfrac{\sqrt6}{2}\,\psi_4\right) . $$
The state 2 lies $2\hbar\omega$ higher, and the state 4 lies $4\hbar\omega$ higher. So
$$ E_0^{(2)} = -b^2\hbar\omega\left(\frac{9/2}{2} + \frac{3/2}{4}\right) = -\tfrac{21}{8}\,b^2\hbar\omega . $$

*Together.* The lowest level is $E_0 = \hbar\omega\left(\frac12 + \frac34b - \frac{21}{8}b^2 + \dots\right)$.
:::

The sum in the second order has only two terms, because $x^4$ reaches only four steps up. For the exact answer put the energy into a table, as in Chapter 2 (@eq:sst-grid), and let the computer find the lowest value.

::: figure fig:ptb-quartic {fig=q2-11-quartic width=1}
The lowest two levels of the spring of @eq:ptb-quartic against $b$. Black: exact. Dashed: first order. Red: second order. (a) The level $n = 0$. (b) The level $n = 1$.
:::

@fig:ptb-quartic shows the result. For $b$ below about 0.02 both orders do well. Then the first order runs too high. The second one bends down too much and in the end it falls, while the true level keeps rising. Note that the scale of $b$ is not the same for all levels. For $n = 1$ the trouble starts earlier.

## More terms

Now go on. The orders can be calculated one after the other by a rule that a computer repeats. The first ones are [@bender1969]
$$ \frac{E_0}{\hbar\omega} = \frac12 + \frac34b - \frac{21}{8}b^2 + \frac{333}{16}b^3 - \frac{30\,885}{128}b^4 + \frac{916\,731}{256}b^5 - \dots $$ {#eq:ptb-bender}

| Up to the order | $b = 0.01$ | $b = 0.1$ |
| --- | --- | --- |
| 0 | 0.500000 | 0.5000 |
| 1 | 0.507500 | 0.5750 |
| 2 | 0.507238 | 0.5488 |
| 3 | 0.507258 | 0.5696 |
| 4 | 0.507256 | 0.5454 |
| 5 | 0.507256 | 0.5812 |
| 6 | 0.507256 | 0.5173 |
| exact | 0.507256 | 0.5591 |

: The lowest level in units of $\hbar\omega$, with more and more orders. {#tbl:ptb-orders}

For $b = 0.01$ all is well. After four orders six digits are right. For $b = 0.1$ something strange happens. The sums jump up and down around the true value. The orders 2 and 3 come closest, and then the sums move away again. The sixth order is worse than the first one. After twelve orders the error is 22, and the level itself is 0.56.

The reason stands in the coefficients of @eq:ptb-bender. They are 0.75, 2.6, 21, 241 and 3581, and they grow faster and faster. The powers $b^k$ get smaller, but only by the same factor each time. At some order the coefficients win. For $b = 0.1$ this happens after three orders. For $b = 0.01$ it happens after about thirty orders, @fig:ptb-divergence.

::: figure fig:ptb-divergence {fig=q2-11-divergence width=1}
The size of the term of each order in @eq:ptb-bender, for four values of $b$. The scale is logarithmic. Every row of terms goes down first and comes up again later. Red: the case $b = 0.1$ of the table.
:::

So the series never converges, however small $b$ is. This sounds like a disaster, and yet there is a good reason for it. Imagine a negative $b$, no matter how small. The potential then bends down far outside, and the particle can tunnel out. There is no lowest level at all. A series that converged for a small positive $b$ would also converge for $-b$. It would give a level that does not exist. So it must fail. Freeman Dyson used this argument in 1952 for the theory of light and electrons [@dyson1952].

## How to use a series that fails

A series that diverges can still be good. Look at the row of the terms. As long as they get smaller, each one improves the result. When they begin to grow, stop. The error is then about as large as the last term that you used. For $b = 0.01$ this gives you more than ten digits, and nobody needs more.

In this book we take one or two orders. For this the rules are short:

- Compare $\langle m\rvert\hat{H}'\lvert n\rangle$ with the distance of the levels $m$ and $n$. If the fraction is well below 1, go ahead.
- Calculate the second order at least roughly. It tells you how large the error of the first order is.
- Do not trust the method for high levels only because it works for the lowest one.
- If two levels are close together, do not use it for them one by one. Treat them together, as in the next section.

There is one more kind of failure. Some changes have no trace in any order. The tunnelling between two wells is an example. The splitting of the two levels falls exponentially with the barrier (@eq:sst-splitting), and no sum of powers of a small term has this shape. For such cases Chapter 12 has another method.

::: check chk:ptb-test
1. By how much does the level $n = 3$ go up in first order, for $b = 0.001$?
2. The terms of a series are 1, 0.1, 0.02, 0.006, 0.0024, 0.0012, 0.0007, 0.0005, 0.0004, 0.0004, 0.0005. Where do you stop, and how large is the error about?
3. The second order for $n = 0$ is negative. Did you have to calculate it to know this?
:::
