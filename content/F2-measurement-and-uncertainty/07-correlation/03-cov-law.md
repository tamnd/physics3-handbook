---
title: The law with covariance
---

Two lengths on one tape share an error, and @sec:cov-covariance gave that sharing a number. Now we follow that number into a result. Chapter 6 found the variance of a linear sum of errors (@eq:prp-var-linear). Then it dropped the second sum, because it assumed independent inputs. Here we keep that sum.

## The cross terms

Near the estimates, the error of the output is $\sum_i c_i \delta_i$, with the sensitivity coefficients $c_i$ of @eq:prp-sensitivity. Now put the standard uncertainties and the estimated covariances of the inputs into @eq:prp-var-linear:
$$ u_\mathrm{c}^2(y) = \sum_{i=1}^{N} c_i^2\, u^2(x_i) + 2 \sum_{i=1}^{N-1} \sum_{j=i+1}^{N} c_i c_j\, u(x_i, x_j) . $$ {#eq:cov-law}
This is the law of propagation of uncertainty for correlated input quantities [@jcgm2008gum]. Its first sum is the law of Chapter 6. The second sum holds one cross term for each pair of inputs. With @eq:cov-r each cross term is $2 c_i c_j\, r(x_i, x_j)\, u(x_i)\, u(x_j)$. A model of $N$ inputs has $N(N-1)/2$ pairs, so three inputs have three cross terms and six inputs have fifteen.

Unlike a square, a cross term has a sign. It is positive when $c_i c_j$ and $u(x_i, x_j)$ have the same sign, and then it adds to the uncertainty. When their signs differ, it takes away. So a shared error can make a result worse or better. Which one happens depends on how the model uses the two inputs.

The law holds under the conditions of @sec:prp-law, less one. The model must stay close to its tangent plane across the uncertainties, and we take the derivatives at the estimates. The inputs need not be independent, but every pair must have its covariance. A covariance left out is a covariance set to zero.

## A sum and a difference

The simplest model of two inputs shows both signs at work. For $y = x_1 + x_2$ both coefficients are $+1$. For $y = x_1 - x_2$ they are $+1$ and $-1$. So
$$ u^2(x_1 \pm x_2) = u^2(x_1) + u^2(x_2) \pm 2\, u(x_1, x_2) . $$ {#eq:cov-sum-difference}
With the minus sign, this is @eq:msr-u-difference-shared of Chapter 1, now derived. Take a positive covariance. The sum then gets the shared error twice, and the difference loses it. At $r = 1$ and $u(x_1) = u(x_2)$ the difference has no uncertainty left. In general, the uncertainty of a sum or a difference lies between $\lvert u(x_1) - u(x_2) \rvert$ and $u(x_1) + u(x_2)$. It reaches these ends at $r = \mp 1$ and $r = \pm 1$. @fig:cov-sum-difference draws both against $r$.

::: figure fig:cov-sum-difference {fig=f2-07-sum-difference width=1 interactive=sum-difference}
The standard uncertainty of the sum and of the difference of the two lengths on one tape, $u(L_1) = \qty{1.418}{mm}$ and $u(L_2) = \qty{0.971}{mm}$, against their correlation coefficient $r$ from $-1$ to $1$. The sum rises from 0.446 mm to 2.389 mm and the difference falls the same way. The curves cross at $r = 0$, at 1.719 mm. Dots at $r = 0.930$ mark the tape: 2.348 mm for the sum and 0.627 mm for the difference.
:::

::: example ex:cov-tape (The sum and the difference of two lengths on one tape)
With the tape of @sec:cov-shared-error, the shelf reads $L_1 = \qty{1.200}{m}$ and the box $L_2 = \qty{0.800}{m}$, with $u(L_1) = \qty{1.41774}{mm}$, $u(L_2) = \qty{0.97125}{mm}$ and $u(L_1, L_2) = \qty{1.28}{mm^2}$. Find the standard uncertainty of the sum, the length of the two side by side, and of the difference, how far the shelf overhangs the box.

*Estimate.* Most of each uncertainty is the shared scale factor. The sum is 2 m, read on a tape known to 0.12 percent, which is near 2.3 mm. The difference is 0.4 m, with about 0.5 mm from the tape and 0.4 mm from the two readings, near 0.6 mm together.

*Solve.* By @eq:cov-sum-difference,
$$ u(L_1 + L_2) = \sqrt{1.41774^2 + 0.97125^2 + 2 \times 1.28}\ \mathrm{mm} = \qty{2.348}{mm} , $$
$$ u(L_1 - L_2) = \sqrt{1.41774^2 + 0.97125^2 - 2 \times 1.28}\ \mathrm{mm} = \qty{0.627}{mm} . $$
Without the covariance, both would be $\qty{1.719}{mm}$. The sum would be 27 percent too small and the difference 2.7 times too large.

*Check.* Write the errors of the sum and the difference from @eq:cov-tape-errors. The sum has $2.000\ \mathrm{m} \times \delta_k + \varepsilon_1 + \varepsilon_2$, so its uncertainty is the root of $(2000 \times 0.0011547)^2 + 2 \times 0.3^2$ in mm², that is 2.348 mm. The difference has $0.400\ \mathrm{m} \times \delta_k + \varepsilon_1 - \varepsilon_2$, and the same steps give 0.627 mm. The difference is read, in effect, as a length of 0.4 m on the tape. @fig:cov-histograms shows 10 000 simulated tapes.
:::

::: figure fig:cov-histograms {fig=f2-07-histograms width=1}
Histograms of the errors of the sum and of the difference of the two lengths for 10 000 simulated tapes of one make, in mm. (a) The sum: a wide histogram with the standard deviation 2.353 mm. (b) The difference, on the same axis: a narrow peak with the standard deviation 0.628 mm. The dashed curve in each panel is the normal curve with the standard deviation from @eq:cov-sum-difference, 2.348 mm and 0.627 mm.
:::

## A difference of readings on one instrument

The minus sign explains a habit of good laboratories. To compare two things, they read both on one instrument, close together in time. Why? The errors that the two readings share then cancel in the difference.

The thermometers of @ex:cov-thermometers show how much this gains. Their difference, the offset of B from A, is $\bar{A} - \bar{B} = \qty{0.17833}{K}$. With the covariance,
$$ u(\bar{A} - \bar{B}) = \sqrt{0.043179^2 + 0.045074^2 - 2 \times 0.00193}\ \mathrm{K} = \qty{0.0060}{K} . $$
Treated as independent, the means would give $\qty{0.0624}{K}$, ten times as large. The drift of the bath is in both columns of @fig:cov-thermometers, and the difference removes it. You can check the result another way. Take the six differences of the pairs, 0.20, 0.17, 0.17, 0.19, 0.18 and 0.16 °C, and find the standard error of their mean (@eq:rep-standard-error). It is the same $\qty{0.0060}{K}$. The two routes agree exactly for paired readings, because the covariance is what the column of differences keeps.

But a difference cancels only what the two readings share. Suppose that A was calibrated against the reference thermometer of the bath. The error of that reference is then in A and not in B, so it stays. The covariance tells you which part goes.

::: check chk:cov-law
1. Two estimates have $u(x_1) = u(x_2) = 1$ and $r = 0.8$. Find the standard uncertainty of their sum and of their difference.
2. For $y = 2x_1 - 3x_2$, write the cross term of @eq:cov-law.
3. For the tape, what length would the sum have to be read on, in one go, to have the same uncertainty from the scale factor as $L_1 + L_2$?
:::
