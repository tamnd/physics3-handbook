---
title: Do the results agree?
---

The weighted mean of the last section promised $u = \qty{0.0091}{m/s^2}$. That promise rests on the stated uncertainties, and the formula never checks them. The values themselves can. If each $u(x_i)$ is right, the results should scatter about their mean by about their own uncertainties, no more and no less. This section turns that idea into a number.

## The chi-square of a weighted mean

Measure each deviation from the weighted mean in units of its own uncertainty, and add the squares:
$$ \chi^2 = \sum_{i=1}^{n} \frac{(x_i - \bar{x}_\mathrm{w})^2}{u^2(x_i)} = \sum_{i=1}^{n} w_i (x_i - \bar{x}_\mathrm{w})^2 . $$ {#eq:cmb-chi2}
This is the weighted sum of squares that $\bar{x}_\mathrm{w}$ makes smallest. Suppose the conditions of @sec:cmb-weighted-mean hold and the errors are normal. Then $\chi^2$ follows the chi-square distribution with $n - 1$ degrees of freedom (@fig:cmb-chi-square). Its expected value is $n - 1$, and its standard deviation is $\sqrt{2(n - 1)}$.

Why $n - 1$ and not $n$? Each term would have the expected value 1 if the deviations were taken from the true value. They are taken from $\bar{x}_\mathrm{w}$, which the data themselves pulled toward the values. That costs one degree of freedom, as the mean did for $s$ in @sec:rep-standard-deviation.

A ratio of observed to expected is easier to read than $\chi^2$ itself. The **Birge ratio** is
$$ R_\mathrm{B} = \sqrt{\frac{\chi^2}{n - 1}} . $$ {#eq:cmb-birge}
For consistent results with right uncertainties it lies near 1. It is the factor by which the scatter of the values exceeds what their uncertainties predict. For two independent results, $\chi^2 = \zeta^2$, so $R_\mathrm{B} = \lvert \zeta \rvert$, and the test of @sec:cmb-two-results returns.

::: figure fig:cmb-chi-square {fig=f2-08-chi-square width=1}
The chi-square distribution and two observed values. (a) Two degrees of freedom, for three results. The curve falls from its peak at zero, and the value 1.06 of the three values of $g$ sits in its bulk. The area beyond it, shaded, is 0.59. (b) Three degrees of freedom, for four results. The value 17.05 of the four values of $g$ lies far in the tail, where the area beyond it is 0.0007.
:::

How far from 1 can $R_\mathrm{B}$ stray by chance? That depends on $n$. With few results, it scatters widely; with many, it settles near 1 (@fig:cmb-birge-n). For consistent data, 95 percent of sets give $R_\mathrm{B}$ below 1.96 when $n = 2$, below 1.61 when $n = 4$, and below 1.29 when $n = 16$. So an $R_\mathrm{B}$ of 1.5 means little for four results and a great deal for sixteen.

::: figure fig:cmb-birge-n {fig=f2-08-birge-n width=0.9}
The Birge ratio of simulated sets of consistent results against the number of results $n$, from 2 to 20. For each $n$, 2000 sets of results are drawn from normal distributions whose standard deviations equal the stated uncertainties. The grey dots are a sample of their $R_\mathrm{B}$. The solid line is the median and the dashed line the 95th percentile of the chi-square distribution, 1.96 at $n = 2$, 1.61 at $n = 4$ and 1.29 at $n = 16$. Both lines approach 1 as $n$ grows.
:::

::: example ex:cmb-chi2 (Do the three values of g agree?)
Find $\chi^2$ and $R_\mathrm{B}$ for the three values of $g$ of @ex:cmb-three, whose weighted mean is $\qty{9.811830}{m/s^2}$.

*Estimate.* Each value lies within about one of its own $u$ of the mean. So each term is near 1 or less, and $\chi^2$ should be near 2 or below.

*Solve.* The deviations in units of $u$ are $(9.808494 - 9.811830)/0.019300867 = -0.173$, $(9.8160 - 9.811830)/0.0108 = 0.386$ and $(9.7790 - 9.811830)/0.0350 = -0.938$. Their squares add to $\chi^2 = 1.06$, with $n - 1 = 2$ degrees of freedom. So $R_\mathrm{B} = \sqrt{1.06/2} = 0.73$.

*Check.* The chance of a $\chi^2$ of 1.06 or more with 2 degrees of freedom is 0.59 (@fig:cmb-chi-square, panel a). Nothing is unusual.

*Meaning.* The three values agree within their uncertainties, and $u(\bar{g}_\mathrm{w}) = \qty{0.0091}{m/s^2}$ stands. A value of $R_\mathrm{B}$ below 1 does not show that the uncertainties are too large. With three results, half of all consistent sets give $R_\mathrm{B}$ below 0.83.
:::

## When the Birge ratio is large

A large $R_\mathrm{B}$ says that some condition fails. The results may not measure one measurand, or some uncertainties may be too small, or both. Three rules follow.

- *Look for a cause first.* It may be a slip in a calculation, an effect that one experiment missed, or a measurand that differs between experiments. A cause that is found can be corrected, and the corrected result joins the mean.
- *If no cause is found, expand the uncertainties.* Birge multiplied every $u(x_i)$ by $R_\mathrm{B}$ [@birge1932]. That leaves $\bar{x}_\mathrm{w}$ where it was, brings $\chi^2$ to $n - 1$, and multiplies $u(\bar{x}_\mathrm{w})$ by $R_\mathrm{B}$. It assumes that every result is wrong by the same factor, which is a judgement, so say that you made it.
- *Never drop a result because of its value.* A result far from the others may be the one that is right. Dropping the outliers makes the rest look consistent and the uncertainty small, whatever the truth. Drop a result only for a cause that you can name without looking at its value.

::: example ex:cmb-far-off (A weighted mean with one result far off)
Add the falling ball of @ex:cmb-difference, $\qty{9.690463}{m/s^2}$ with the standard uncertainty $\qty{0.02895252}{m/s^2}$ (simulated), to the three values of $g$. Find the weighted mean, its $u$, $\chi^2$ and $R_\mathrm{B}$. Is the mean a good value of $g$?

*Estimate.* The ball lies about 0.12 m/s² below the others, about four of its own $u$. Its term in $\chi^2$ should be near 15, far above the expected value 3 for all four.

*Solve.* The new weight is $1/0.02895252^2 = 1192.9638$ in $\mathrm{s^4/m^2}$, so $W = 12074.1093 + 1192.9638 = 13267.0731$. The weighted sum grows to $118469.104 + 1192.9638 \times 9.690463 = 130029.48$, in $\mathrm{s^2/m}$. So
$$ \bar{g}_\mathrm{w} = \frac{130029.48}{13267.0731}\ \mathrm{m/s^2} = \qty{9.80092}{m/s^2} , \qquad u(\bar{g}_\mathrm{w}) = \frac{1}{\sqrt{13267.0731}}\ \mathrm{m/s^2} = \qty{0.008682}{m/s^2} . $$
The deviations in units of $u$ are 0.393, 1.397, $-0.626$ and $-3.815$, for the phone pendulum, the classmate's pendulum, the phone at rest and the ball. Their squares add to $\chi^2 = 17.05$ with 3 degrees of freedom, so $R_\mathrm{B} = \sqrt{17.05/3} = 2.38$.

*Check.* For four consistent results, $R_\mathrm{B}$ stays below 1.61 in 95 percent of sets. A $\chi^2$ of 17.05 or more turns up with the probability 0.0007 (@fig:cmb-chi-square, panel b). The ball gives 14.55 of the 17.05.

*Meaning.* Here a condition of the weighted mean fails: the four results are not compatible. So 9.8009 m/s² with the standard uncertainty $\qty{0.0087}{m/s^2}$ is not a value of $g$ known to 0.0087 m/s². The ball has pulled the mean down by 0.0109 m/s², 1.2 times the $u$ of the three. Expanding every $u$ by 2.38 gives $u(\bar{g}_\mathrm{w}) = \qty{0.0207}{m/s^2}$ (@fig:cmb-expanded). That is honest about the scatter, but the mean still carries the error of the ball. The better step is the first rule: find the cause. @sec:cmb-free-fall-lab finds it, and @exr:cmb-lab-result corrects the ball, which then joins the mean.
:::

::: figure fig:cmb-expanded {fig=f2-08-expanded width=1}
Four values of $g$ in m/s², each with a bar of one standard uncertainty. The phone pendulum, the classmate's pendulum and the phone at rest lie near 9.81, and the falling ball lies at 9.6905. All but the first are simulated. (a) As stated: the weighted mean of all four, 9.8009, with its band $\pm 0.0087$, and the weighted mean of the first three, 9.8118, as a dashed line. (b) Every bar expanded by the Birge ratio 2.38: the mean stays at 9.8009, and its band widens to $\pm 0.0207$.
:::

Dropping the ball because it lies far from the others would have given the right answer here, but for the wrong reason. In @sec:cmb-big-g the farthest result is not known to be wrong, and the same habit would decide the value of a constant by a vote.

::: check chk:cmb-consistency
1. Five results give $\chi^2 = 12$. Find $R_\mathrm{B}$.
2. A set of results has $R_\mathrm{B} = 2$. By what factor does Birge's rule multiply $u(\bar{x}_\mathrm{w})$, and what happens to $\bar{x}_\mathrm{w}$?
3. Why is $R_\mathrm{B} = 1.5$ a stronger signal for 16 results than for 4?
:::
