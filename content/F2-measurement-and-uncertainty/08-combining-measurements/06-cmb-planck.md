---
title: The Planck constant before 2019
---

In 2019 the value of the Planck constant became exact, and the kilogram was defined from it (@sec:msr-kilogram). The fixed number had to be the best measured value, so that no mass in the world would change on the day. Chapter 1 told how eight results of 2017, from Kibble balances and silicon spheres, led to that number. Did those results agree? The tools of this chapter can now say. The data set `planck-2017` holds the eight values, and @fig:cmb-planck draws them.

## The weighted mean of eight values

In units of $10^{-34}$ J s, the weighted mean of the eight values, treated as independent, is
$$ \bar{h}_\mathrm{w} = 6.626\,070\,157 , \qquad u(\bar{h}_\mathrm{w}) = 0.000\,000\,038 , $$
a relative standard uncertainty of $5.7 \times 10^{-9}$. The chi-square is 23.4 with 7 degrees of freedom, so $R_\mathrm{B} = 1.83$. For eight consistent results, 95 percent of sets give $R_\mathrm{B}$ below 1.42, and the chance of a chi-square of 23.4 or more is 0.0015. The eight values scatter more than their uncertainties allow, less badly than the values of $G$ but beyond chance.

The residuals show where the scatter lies. IAC-17 lies 3.26 of its $u$ above the mean, and NIST-17 lies 2.53 below. NIST-15 lies 2.10 below. The other five lie within 1.1.

::: figure fig:cmb-planck {fig=f2-08-planck width=1}
The eight values of the Planck constant of `planck-2017`, in units of $10^{-34}$ J s, each with a bar of one standard uncertainty. Filled dots: the four Kibble balances. Open dots: the four silicon spheres. The two shaded bands are the weighted means of each method, $6.626\,070\,064 \pm 0.000\,000\,049$ and $6.626\,070\,292 \pm 0.000\,000\,059$. The vertical line is the weighted mean of all eight, $6.626\,070\,157$, and the dashed line the value fixed in 2019, $6.626\,070\,15$. The two lines almost coincide. The silicon spheres lie to the right of the Kibble balances.
:::

## Two methods

Why compare the methods at all? Because they share almost nothing. A Kibble balance weighs a mass against an electromagnetic force and measures that force through quantum electrical standards. A silicon sphere counts atoms. So an error that afflicts one method should not afflict the other. That is why the Consultative Committee for Mass asked for results from both [@ccm2013]. So split the eight values by method.

::: example ex:cmb-planck-methods (Kibble balances against silicon spheres)
Combine the four Kibble balances, and then the four silicon spheres, each by the weighted mean. Are the two methods compatible?

*Estimate.* In @fig:cmb-planck the open dots lie about 0.0000002 to the right of the filled ones, and the best of them have uncertainties near 0.0000001. The difference should be two or three times its uncertainty.

*Solve.* In units of $10^{-34}$ J s, the Kibble balances give $6.626\,070\,063\,6$ with $u = 0.000\,000\,048\,8$ and $R_\mathrm{B} = 1.60$. The silicon spheres give $6.626\,070\,292\,5$ with $u = 0.000\,000\,058\,9$ and $R_\mathrm{B} = 1.50$. The difference is $d = -0.000\,000\,228\,9$, and since the two means share no input,
$$ u(d) = \sqrt{0.000\,000\,048\,8^2 + 0.000\,000\,058\,9^2} = 0.000\,000\,076\,5 , $$
so $\zeta = -2.99$.

*Check.* For four consistent results, 95 percent of sets give $R_\mathrm{B}$ below 1.61. Each method on its own passes that test, barely. The difference of 3 standard uncertainties fails the test of @eq:cmb-compatible.

*Meaning.* Within each method the values roughly agree, but the methods disagree with each other by 35 parts in $10^9$. So at least one method had a shared error that its own results could not show. That is what a second method is for. Repeating one method would have agreed with itself.
:::

The example treats the four spheres as independent. Not all of them are: IAC-11 and IAC-15 measured the same sphere of silicon, and they share parts of their budgets. The adjustment of CODATA took that covariance in, as @sec:cmb-correlated says it must [@newell2018]. Positive covariance between two results makes their mean less certain, so the $u$ of this section is probably a little small.

## What CODATA did

As for $G$, the task group of CODATA kept every value and expanded every uncertainty, by the factor 1.7 [@newell2018]. With that factor, every residual of the eight values here falls below 2: IAC-17, the largest, falls to 1.92. The factor 1.7 on our $u(\bar{h}_\mathrm{w})$, unrounded $0.000\,000\,037\,6$, gives $0.000\,000\,064$, near the CODATA uncertainty $0.000\,000\,069$. The CODATA value was
$$ h = 6.626\,070\,150(69) \times 10^{-34}\ \mathrm{J\,s} , $$
and our mean lies 0.18 of our $u$ above it. The adjustment treated the covariances in full, so its numbers differ a little from ours.

The CCM asked for three consistent results, from both methods, with relative standard uncertainties of $5 \times 10^{-8}$ or less. One of them had to reach $2 \times 10^{-8}$ or less [@ccm2013]. Six of the eight values met the first bound, and four met the second. With the factor 1.7, the eight values were consistent in the sense of @sec:cmb-consistency. In November 2018 the General Conference on Weights and Measures fixed $h = 6.626\,070\,15 \times 10^{-34}$ J s exactly, from 20 May 2019 [@bipm2019]. The value fixed is the CODATA value with its last zero dropped.

Since then $h$ has no uncertainty, and the same machines measure masses instead. A Kibble balance that disagrees with a silicon sphere now shows a disagreement between two realizations of the kilogram. The tests of this chapter still apply to them.

::: check chk:cmb-planck
1. The weighted mean of all eight values has $u = 0.000\,000\,037\,6$ in units of $10^{-34}$ J s. By the factor 1.7, what does it become?
2. Each method passes the test of $R_\mathrm{B}$, but the methods are not compatible. How can both be true?
3. Why did the CCM ask for results from two methods and not from three balances of one kind?
:::
