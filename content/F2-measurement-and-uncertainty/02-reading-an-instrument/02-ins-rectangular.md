---
title: The rectangular distribution
---

A reading with a half-width $a$ says that the value lies between $r - a$ and $r + a$. It does not yet say how large the error is likely to be. For that you need a model of how the possible values are spread over the interval, and a single number that sums up the spread.

The number is the **standard uncertainty**: the uncertainty of a result written as a standard deviation [@jcgm2008gum]. The standard deviation is the square root of the variance, the mean of the squared distance from the centre (math3:P1, Chapter 4). It is the common currency of the GUM, because the variances of independent errors add (Chapters 5 and 6), and the half-widths of their intervals do not.

## Every value equally likely

Suppose you know only that the value lies in the interval, and nothing that makes one part of it more likely than another. Then the GUM gives every value in the interval the same probability density [@jcgm2008gum]. This is the **rectangular distribution**, also called the uniform distribution. Its density is
$$ p(x) = \frac{1}{2a} \quad \text{for } r - a \le x \le r + a , $$
and zero outside, so that the area under it is 1 (@fig:ins-rectangular). The mean is the centre $r$, by symmetry. The variance is
$$ u^2 = \int_{r-a}^{r+a} (x - r)^2 \, \frac{1}{2a} \, \mathrm{d}x = \frac{1}{2a} \cdot \frac{2a^3}{3} = \frac{a^2}{3} , $$
so the standard uncertainty is
$$ u = \frac{a}{\sqrt{3}} \approx 0.577\, a . $$ {#eq:ins-rectangular}
For a display that rounds, with $a = \delta x/2$, this is $u = \delta x/\sqrt{12} \approx 0.29\, \delta x$.

::: figure fig:ins-rectangular {fig=f2-02-rectangular width=1}
The rectangular distribution of half-width $a$ about the reading $r$. Its height is $1/(2a)$, so its area is 1. The band from $r - u$ to $r + u$, with $u = a/\sqrt{3}$, is shaded and holds 57.7 percent of the area. The band from $r - 2u$ to $r + 2u$ is wider than the rectangle and holds all of it.
:::

## What the standard uncertainty covers

For the rectangular distribution the interval $r \pm u$ is a fraction $2u/(2a) = 1/\sqrt{3}$ of the whole width, so it holds 57.7 percent of the probability. The interval $r \pm 2u$ is wider than the rectangle, since $2/\sqrt{3} = 1.15$, and it holds all of it. For the normal distribution of Chapter 4 the same intervals hold 68 percent and 95 percent. So the probability within $\pm u$ depends on the shape. The standard uncertainty measures the spread in one way for every shape, and Chapter 13 turns it into an interval with a stated probability.

@eq:ins-rectangular rests on three conditions. The value must lie inside the interval for sure: the bounds are hard, as for a display that rounds. Nothing may favour one part of the interval over another. And the interval must be centred on the reading; if it is not, as for a truncating display, correct the reading to the centre first. When you know more than the bounds, a different shape fits better (@sec:ins-other-shapes). When you know less, and the bounds themselves are a guess, @sec:ins-type-b says what to do.

::: example ex:ins-ruler (A length on a ruler)
A strip of card lies along a ruler with marks every millimetre. One end is pressed against a stop at the zero of the ruler. The other end lies between the marks for 23 mm and 24 mm, nearer to 23. Find the standard uncertainty of the reading 23 mm.

*Estimate.* The value lies within half a millimetre of 23 mm, so the standard uncertainty is a few tenths of a millimetre.

*The half-width.* Read to the nearest mark, the half-width is $a = 0.5$ mm. The stop fixes the zero, so only one end is read.

*The standard uncertainty.* By @eq:ins-rectangular,
$$ u = \frac{\qty{0.5}{mm}}{\sqrt{3}} = \qty{0.289}{mm} , $$
and the result is 23.0(3) mm.

*Check.* The conditions hold if the marks are thin against a millimetre and you read from straight above. A ruler laid anywhere gives two readings, one at each end (@ex:ins-two-ends).
:::

Two common quick answers are wrong: the whole division overstates $u$ by $\sqrt{12} = 3.5$, and half a division by $\sqrt{3} = 1.7$ (@sec:ins-misconceptions).

::: check chk:ins-rectangular
1. A caliper that rounds shows 23.25 mm. Find the standard uncertainty of the reading from its resolution.
2. For a rectangular distribution of half-width $a$, what fraction of the probability lies within $\pm 1.5u$ of the centre?
3. A display shows 0.1 °C steps. Your friend takes $u = 0.1$ °C. By what factor is that too large, if the display rounds?
:::
