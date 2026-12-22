---
title: Other shapes
---

The rectangle is the shape for "somewhere in this interval, and I know nothing more". Often you know more. Three other shapes cover most of the cases that a reader of the GUM meets, and each comes with its own divisor.

## The triangular distribution

Read a length with a ruler laid anywhere along an object, and you read two marks: one at each end. Each reading rounds, and each has an error spread evenly over $\pm a$. The length is the difference of the two readings, and its error is the difference of the two errors. The two errors are independent if nothing links where one end falls between the marks to where the other end falls.

The difference can reach $\pm 2a$ only when both errors are at their extremes, which is rare, while many pairs give a difference near zero. The density of the difference is a triangle on $[-2a, 2a]$, highest at zero (@fig:ins-triangle). This is the **triangular distribution**. Its variance is the sum of the two variances, $a^2/3 + a^2/3 = 2a^2/3$, by the rule for independent errors (@eq:msr-u-difference). Written with the half-width of the triangle, $a_\mathrm{T} = 2a$, that is $a_\mathrm{T}^2/6$, so
$$ u = \frac{a_\mathrm{T}}{\sqrt{6}} \approx 0.408\, a_\mathrm{T} . $$ {#eq:ins-triangular}
The same divisor applies to any triangle that is symmetric about its centre, whatever its origin. Use it also when you know the bounds and have good reason to believe that values near the centre are more likely than values near the bounds [@jcgm2008gum].

::: figure fig:ins-triangle {fig=f2-02-triangular-sum width=1 interactive=reading-difference}
The difference of two readings. (a) The error of each end of a length read on a ruler, spread evenly over $\pm a$ with $a = 0.5$ mm. (b) A histogram of the difference of the two errors for 10 000 simulated pairs, and the triangle of half-width $2a = 1$ mm that it approaches. In the moving figure, the pairs build up one by one, and the standard deviation of the histogram approaches $2a/\sqrt{6} = 0.41$ mm.
:::

::: example ex:ins-two-ends (A length read at both ends)
A ruler with marks every millimetre lies along a strip of card. The left end lies near the mark for 12 mm and the right end near the mark for 35 mm, each read to the nearest mark. Find the length and its standard uncertainty.

*Estimate.* Each end has a standard uncertainty of 0.29 mm (@ex:ins-ruler). Two independent errors add in squares, so the length has about $\sqrt{2}$ times that, near 0.4 mm.

*The length.* $L = 35 - 12 = 23$ mm.

*The standard uncertainty.* The difference of the two rounding errors is triangular with half-width $a_\mathrm{T} = 2 \times 0.5 = 1$ mm. By @eq:ins-triangular,
$$ u(L) = \frac{\qty{1}{mm}}{\sqrt{6}} = \qty{0.408}{mm} , $$
and $L$ = 23.0(4) mm.

*Check.* The same value comes from @eq:msr-u-difference: $\sqrt{0.289^2 + 0.289^2} = 0.408$ mm, with 0.289 mm kept unrounded as $0.5/\sqrt{3}$. The condition is independence. With one end set on a mark, that end no longer rounds, as in @ex:ins-ruler.
:::

## The U-shaped distribution

Some quantities swing between two limits. The temperature of a room may run from 19 °C to 21 °C and back, slowly near the turning points and fast in between. Read at a moment unrelated to the cycle, it is more likely near a turning point than near the middle. For a swing of the form $x = r + a \sin\phi$, with the phase $\phi$ spread evenly, the density is
$$ p(x) = \frac{1}{\pi\sqrt{a^2 - (x - r)^2}} \quad \text{for } \lvert x - r \rvert < a , $$
high at both ends and lowest at the centre. This is the **U-shaped distribution**, also called the arcsine distribution (@fig:ins-u-shaped). The mean of $\sin^2\phi$ over a whole turn is $\tfrac12$, so the variance is $a^2/2$, and
$$ u = \frac{a}{\sqrt{2}} \approx 0.707\, a . $$ {#eq:ins-u-shaped}
For the room, $a = 1$ K and $u = 0.707$ K. The condition is the sine-like swing and a reading time unrelated to it.

::: figure fig:ins-u-shaped {fig=f2-02-u-shaped width=1}
A quantity that swings. (a) The temperature of a room against time, a sine between 19 °C and 21 °C, with dots at simulated readings taken at random times; most dots lie near the turning points. (b) The U-shaped density of the readings, high at 19 °C and 21 °C and lowest at 20 °C, with $u = a/\sqrt{2} = 0.71$ K marked.
:::

## The normal distribution, from a certificate

A calibration certificate (@sec:ins-calibration) often states an uncertainty $U$ with a coverage factor $k$, as "$U = 0.02$ mm, $k = 2$". Here $U$ is the expanded uncertainty of Chapter 13, an interval that is meant to hold about 95 percent of the probability, and $k$ is the number of standard uncertainties in it. Since $U$ is $k$ times a standard uncertainty,
$$ u = \frac{U}{k} . $$ {#eq:ins-normal}
The condition is that the certificate states $k$. If it gives only a probability, such as 95 percent, and says that the distribution is normal, take $k = 1.96$ [@jcgm2008gum]. For a bare "$\pm 0.02$ mm", a rectangle with $a = 0.02$ mm is the cautious choice.

## Which shape, and how much it matters

@fig:ins-shapes draws the four shapes with one half-width $a$. For the normal shape, $a$ is taken as the bound that holds 99.7 percent, so $u = a/3$. The divisors run from $\sqrt{2}$ to 3. Between the two shapes that you will use most, the rectangle and the triangle, $u$ changes by $\sqrt{2} = 1.4$. A wrong shape costs less than a wrong half-width, so spend your care on $a$ first.

::: figure fig:ins-shapes {fig=f2-02-shapes width=1 interactive=uncertainty-shapes}
Four densities with the same half-width $a$: rectangular ($u = a/\sqrt{3} = 0.577a$), triangular ($u = a/\sqrt{6} = 0.408a$), U-shaped ($u = a/\sqrt{2} = 0.707a$) and normal with 99.7 percent inside $\pm a$ ($u = a/3$). On each, the band of $\pm u$ is shaded. In the moving figure the reader picks a shape, and the band and the value of $u$ follow.
:::

::: check chk:ins-shapes
1. Two thermometers that round to 0.1 °C read 21.4 °C and 21.6 °C. Find the standard uncertainty of the difference when the resolution is the only term.
2. An alternating voltage swings as a sine between $-0.5$ V and $+0.5$ V, and you sample it at a random time. Find the standard deviation of the samples.
3. A certificate gives $U = 0.6$ g with $k = 2$. Find $u$. What would you take if it gave $\pm 0.6$ g and nothing more?
:::
