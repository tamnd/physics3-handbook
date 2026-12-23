---
title: The weighted mean
---

Three values of $g$ lie on a desk. The phone pendulum gives $\qty{9.8085}{m/s^2}$ with $u = \qty{0.0193}{m/s^2}$. A classmate timed a steel ball on a thread of 2 m and found $\qty{9.8160}{m/s^2}$ with $u = \qty{0.0108}{m/s^2}$. A second phone, lying flat on a table, read its accelerometer and gave $\qty{9.7790}{m/s^2}$ with $u = \qty{0.0350}{m/s^2}$. The last two values are simulated. The three share no instrument, so their errors are independent. Their plain mean is 9.8012 m/s². But the phone at rest is the worst of the three, and in the plain mean it has as much say as the best. Some results deserve more say than others. How much more?

## The best weights for two results

Start with two results $x_1$ and $x_2$ of one measurand, and combine them as
$$ \bar{x} = a\,x_1 + (1 - a)\,x_2 , $$
with a fixed number $a$. The two weights add to 1, so if both results are centred on the true value, so is $\bar{x}$. Which $a$ gives the smallest uncertainty? For independent results the law of propagation gives
$$ u^2(\bar{x}) = a^2 u^2(x_1) + (1 - a)^2 u^2(x_2) . $$
This is a parabola in $a$ (@fig:cmb-variance-weight). Its slope $2a\,u^2(x_1) - 2(1 - a)\,u^2(x_2)$ is zero at
$$ a = \frac{u^2(x_2)}{u^2(x_1) + u^2(x_2)} = \frac{1/u^2(x_1)}{1/u^2(x_1) + 1/u^2(x_2)} . $$
So each result counts in proportion to $1/u^2$. A result with half the uncertainty gets four times the weight. For the phone pendulum and the classmate's pendulum, $a = 0.238$: the better pendulum gets 76 percent of the say. The combination then has $u = \qty{0.00942}{m/s^2}$, smaller than either input.

::: figure fig:cmb-variance-weight {fig=f2-08-variance-weight width=0.9}
The standard uncertainty of $a\,x_1 + (1 - a)\,x_2$ against the weight $a$ of the phone pendulum, for the phone pendulum, $u = \qty{0.0193}{m/s^2}$, and the classmate's pendulum (simulated), $u = \qty{0.0108}{m/s^2}$. At $a = 0$ the curve gives the classmate's value, and at $a = 1$ the phone's. Its minimum, 0.00942 m/s², lies at $a = 0.238$, marked with a dot. The plain mean, $a = 0.5$, gives 0.0111 m/s², worse than the classmate's result by itself.
:::

## Many results

The same argument works for $n$ independent results. Give each the weight
$$ w_i = \frac{1}{u^2(x_i)} . $$ {#eq:cmb-weights}
The **weighted mean** is then
$$ \bar{x}_\mathrm{w} = \frac{\sum_{i=1}^{n} w_i x_i}{\sum_{i=1}^{n} w_i} , $$ {#eq:cmb-wmean}
and its standard uncertainty is
$$ u(\bar{x}_\mathrm{w}) = \Bigl( \sum_{i=1}^{n} w_i \Bigr)^{-1/2} . $$ {#eq:cmb-u-wmean}
Why these? Write any combination as $\sum_i a_i x_i$ with $\sum_i a_i = 1$. Its variance is $\sum_i a_i^2 u^2(x_i)$. This is smallest, with the sum of the $a_i$ held at 1, when every $a_i u^2(x_i)$ is the same number. So $a_i$ is proportional to $w_i$ (@exr:cmb-weights-derive). Then the variance is $\sum_i (w_i/W)^2/w_i = 1/W$, with $W = \sum_i w_i$, which is @eq:cmb-u-wmean.

There is a second way to see it. The plain mean minimizes the sum of squared deviations (@eq:rep-squares). The weighted mean minimizes the weighted sum $\sum_i w_i (x_i - c)^2$, in which a deviation counts more when its result is better. With equal uncertainties both reduce to the plain mean. Chapter 9 fits a line by the same rule.

@fig:cmb-balance gives a picture. Put a mass $w_i$ at the place $x_i$ on a light rod. The rod balances at $\bar{x}_\mathrm{w}$, the centre of mass of the weights.

::: figure fig:cmb-balance {fig=f2-08-balance width=0.9}
The weighted mean as a balance. A light rod is marked in m/s² from 9.76 to 9.83. Three blocks sit on it at the three values of $g$, each with an area in proportion to its weight. The phone at rest, at 9.7790 (simulated), has 6.8 percent of the total. The phone pendulum, at 9.8085, has 22.2 percent, and the classmate's pendulum, at 9.8160 (simulated), has 71.0 percent. The pivot under the rod sits at the weighted mean, 9.8118. A hollow triangle marks the plain mean, 9.8012.
:::

::: example ex:cmb-three (The weighted mean of three values of g)
Find the weighted mean of the three values of $g$ and its standard uncertainty. Use the unrounded uncertainty of the phone pendulum, $\qty{0.019300867}{m/s^2}$, and its value $\qty{9.808494}{m/s^2}$.

*Estimate.* The classmate's pendulum has the smallest uncertainty, so the weighted mean should lie near 9.816 m/s², a little below it. Its uncertainty should be a little below 0.0108 m/s².

*Solve.* The weights in $\mathrm{s^4/m^2}$ are $1/0.019300867^2 = 2684.3946$, $1/0.0108^2 = 8573.3882$ and $1/0.0350^2 = 816.3265$. They add to $W = 12074.1093$. The weighted sum is $2684.3946 \times 9.808494 + 8573.3882 \times 9.8160 + 816.3265 \times 9.7790 = 118469.104$, in $\mathrm{s^2/m}$. So
$$ \bar{g}_\mathrm{w} = \frac{118469.104}{12074.1093}\ \mathrm{m/s^2} = \qty{9.81183}{m/s^2} , \qquad u(\bar{g}_\mathrm{w}) = \frac{1}{\sqrt{12074.1093}}\ \mathrm{m/s^2} = \qty{0.009101}{m/s^2} . $$
The three results carry 22.2, 71.0 and 6.8 percent of the weight.

*Check.* The mean lies between the values, nearest the best one, and $u$ is below the smallest input. The weights need few digits: rounded to 2700, 8600 and 820, they give 9.81182 m/s². The values need all of theirs, because their differences carry the result.

*Meaning.* The result is $g = \qty{9.8118}{m/s^2}$ with the standard uncertainty $\qty{0.0091}{m/s^2}$. The plain mean, 9.8012 m/s², lies more than one $u$ lower. @fig:cmb-three-means draws both.
:::

::: figure fig:cmb-three-means {fig=f2-08-three-means width=1 interactive=weighted-mean}
Three values of $g$ with bars of one standard uncertainty, in m/s²: the phone pendulum, 9.8085; the classmate's pendulum, 9.8160 (simulated); and the phone at rest, 9.7790 (simulated). The shaded band is the weighted mean, 9.8118, with $\pm u = \pm 0.0091$. The dashed line is the plain mean, 9.8012. In the online figure you drag each value and its uncertainty; the weighted mean, its $u$ and the chi-square of @sec:cmb-consistency follow.
:::

## The conditions

The weighted mean is the best combination only when three conditions hold.

- *The results are independent.* If two share an error, the weights change and so does $u(\bar{x}_\mathrm{w})$. @sec:cmb-correlated gives the rule.
- *They measure one measurand and are compatible.* If one result has an error that its budget missed, the mean inherits it, weighted by $w_i/W$. @sec:cmb-consistency tests this.
- *The uncertainties are right.* The weights come from them. A result that claims too small a $u$ takes too much of the say, and @eq:cmb-u-wmean then promises too much.

The last point deserves a second look. @eq:cmb-u-wmean uses only the stated uncertainties. It does not look at how far the values lie from one another. Three results that agree to 0.001 m/s² and three that scatter over 0.2 m/s² give the same $u(\bar{x}_\mathrm{w})$, if their stated $u$ are the same. So the formula cannot tell you whether to trust it. The scatter can, and the next section reads it.

::: check chk:cmb-weighted-mean
1. Two independent results are 10.0 with $u = 1$ and 12.0 with $u = 2$. Find their weighted mean and its $u$.
2. A result has three times the standard uncertainty of another. How much weight does it get, compared with the other?
3. Four independent results have the same $u$. Show that the weighted mean is the plain mean, and find its $u$.
:::
