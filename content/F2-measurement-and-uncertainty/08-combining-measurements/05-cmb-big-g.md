---
title: The constant of gravitation
---

Chapter 6 found $G$ from the density of the Earth to about 0.7 percent. The best laboratory measurements claim about a thousand times better. Yet @fig:cmb-opening shows that they do not agree with each other as well as they claim. What is the best value of $G$, and how well is it known? CODATA had to answer both questions in 2018 and again in 2022 [@tiesinga2021; @mohr2025]. It used the same sixteen values in both adjustments, and the data set `codata-g` holds them.

## Sixteen values

The values run from 1982 to 2018, and they come from seven kinds of experiment (@fig:cmb-g-methods). Most hang a torsion balance from a fibre or a strip and let large masses twist it. Others weigh a test mass as large masses move around it, or measure how far large masses pull a hanging body aside. One drops clouds of atoms past a source mass. In units of $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, they spread from 6.67191 to 6.67559. That spread is 5.5 parts in $10^4$, 48 times the smallest relative standard uncertainty in the set, $1.15 \times 10^{-5}$.

Three pairs of values share apparatus or methods, so CODATA gives their correlation coefficients. They are 0.351 for NIST-82 and LANL-97, 0.134 for HUST-05 and HUST-09, and 0.068 for HUST-09 and HUST_T-18. So the mean needs the matrix form of @sec:cmb-correlated. With it, the weighted mean is 6.674300 with $u = 0.000038$, and $\chi^2 = 195.7$ with 15 degrees of freedom. The Birge ratio is $R_\mathrm{B} = \sqrt{195.7/15} = 3.61$. Without the correlations the numbers barely move: 6.674290 and $R_\mathrm{B} = 3.63$.

How unusual is 3.61? For sixteen consistent results, 95 percent of sets give $R_\mathrm{B}$ below 1.29 (@fig:cmb-birge-n). So 3.61 is not chance. Nine of the sixteen values lie more than two of their own $u$ from the mean. The farthest are BIPM-14, 7.75 of its $u$ above, and JILA-18, 6.80 below.

::: figure fig:cmb-g-methods {fig=f2-08-g-methods width=1 interactive=birge-ratio}
The sixteen values of $G$ from `codata-g`, in units of $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, grouped by method, each with a bar of one standard uncertainty. At the top come fibre torsion balances, in the dynamic mode (6 values) and with dynamic compensation (2). Then come strip torsion balances (3) and a cryogenic torsion balance (1). Below them are suspended bodies (2), a stationary body weighed as masses move (1), and atom interferometry (1). The vertical line is the weighted mean, 6.674300, and the grey band is the CODATA value with $\pm 0.00015$. The two strip balances of the BIPM give the largest values. The suspended body of JILA lies farthest below the mean, in units of its own uncertainty. In the online figure you turn each value on or off; the weighted mean and $R_\mathrm{B}$ follow, starting from 3.61 with all sixteen on.
:::

## What CODATA did

Each laboratory has searched its own experiments and found no cause of the spread, so each budget still stands. CODATA therefore followed the second and third rules of @sec:cmb-consistency: it kept all sixteen values and expanded their uncertainties. It multiplied every $u$ by 3.9. That is close to the smallest factor that brings every residual to 2 or less: $7.748/2 = 3.87$ for BIPM-14. The covariances grow by $3.9^2$, so the mean does not move, and its uncertainty grows 3.9 times, to 0.000148. After the expansion, $\chi^2 = 12.9$, $R_\mathrm{B} = 0.93$, and the chance of so large a $\chi^2$ is 0.61. The recommended value of CODATA 2022 is
$$ G = 6.674\,30(15) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}} , $$
with the relative standard uncertainty $2.2 \times 10^{-5}$ [@mohr2025].

Birge's own rule would have multiplied $u$ by 3.61, which gives 0.000137. CODATA's choice is a little more cautious, and it says what it did and why. Both choices assume that every experiment is wrong by the same factor, and no data support that. If one hidden effect afflicts a few experiments, the true $G$ could lie outside the band.

::: example ex:cmb-g-pair (The two farthest values of G)
BIPM-14 gives $6.67554$ with $u = 0.00016$, and JILA-18 gives $6.67260$ with $u = 0.00025$, in units of $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. The two are independent. Test their compatibility, first with the stated uncertainties and then with both expanded by 3.9.

*Estimate.* They differ by about 0.003, and their uncertainties are near 0.0002 and 0.0003. The difference is about ten times its uncertainty.

*Solve.* $d = 6.67260 - 6.67554 = -0.00294$. With the stated values, $u(d) = \sqrt{0.00016^2 + 0.00025^2} = 0.00029682$, so $\zeta = -9.9$. With both expanded, $u(d) = 3.9 \times 0.00029682 = 0.0011576$, and $\zeta = -2.54$.

*Check.* Expanding both $u$ by one factor divides $\zeta$ by that factor: $9.9/3.9 = 2.5$.

*Meaning.* Even after the expansion, the two values fail the test of @eq:cmb-compatible. The factor 3.9 makes the sixteen values consistent with their mean, one at a time. It does not make every pair compatible. At least one of the two has an error that nobody has found.
:::

## What the community does

Dropping the two farthest values would not cure the set. The other fourteen still give $R_\mathrm{B} = 2.61$, against the limit 1.31 for fourteen consistent values (@exr:cmb-g-subset). The values from torsion balances and those from other methods each scatter with $R_\mathrm{B}$ near 3.6, so the method is not the whole cause either. So the community builds new experiments with different methods and repeats old ones with changed parts. The sixteen values are a record of that search. When a cause is found, the result it affects will be corrected, and the factor 3.9 will shrink. Chapter 12 returns to the search for systematic errors.

::: check chk:cmb-big-g
1. The weighted mean of the sixteen values has $u = 0.000038$. Find its relative standard uncertainty, and compare it with that of CODATA.
2. Why does expanding every $u$ by one factor leave the weighted mean where it was?
3. Which number in this section tells you that the spread of the values is not chance?
:::
