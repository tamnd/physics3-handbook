---
title: The chi-square
---

The pendulum of Chapter 9 gave a line through six points, and its residuals looked small. Small compared with what? The only fair yardstick is the uncertainty of each point. So we measure each residual in units of its own $u$ and add the squares, as Chapter 8 did for a weighted mean.

## The sum of squared normalized residuals

A fit of $y = f(x)$ to $n$ points leaves the residuals $d_i = y_i - f(x_i)$. Divided by $u(y_i)$, each becomes a normalized residual $z_i = d_i/u(y_i)$, a pure number. Their sum of squares is the **chi-square** of the fit:
$$ \chi^2 = \sum_{i=1}^{n} z_i^2 = \sum_{i=1}^{n} \frac{(y_i - f(x_i))^2}{u^2(y_i)} . $$ {#eq:gof-chi2}
This is the same weighted sum that the fit made smallest (@eq:lsq-chi2), now read at its minimum. It is the usual measure of the **goodness of fit**: how well a model with its stated uncertainties accounts for the points. For the line, $f(x_i) = A + Bx_i$. When $x$ also has an uncertainty, $u_\mathrm{eff}$ of @eq:lsq-effective-variance takes the place of $u(y_i)$.

Each term says how far one point lies from the fit, in its own units. A term near 1 is ordinary, while a term near 9 marks a point three standard uncertainties away, which should be rare. The sum gathers all the terms into one number, and @fig:gof-squares shows how each point adds its share.

::: figure fig:gof-squares {fig=f2-10-squares width=0.9}
The squared normalized residuals $z_i^2$ of the six simulated pendulum points of Chapter 9, as bars against the length $L$ from 0.300 m to 1.500 m. The bars are 0.41, 0.92, 0.06, 0.03, 0.03 and 0.13. A dashed line at 1 marks the expected size of one term. The bars add up to $\chi^2 = 1.58$.
:::

::: example ex:gof-pendulum (The chi-square of the pendulum fit)
The weighted line of @sec:lsq-pendulum-lengths-lab fits six values of $T^2$ with the effective uncertainties $u_\mathrm{eff}$ from 0.0055 to 0.0105 s². Its normalized residuals are $-0.64$, $+0.96$, $+0.24$, $-0.17$, $+0.17$ and $-0.36$ (simulated readings). Find $\chi^2$.

*Estimate.* Every $z_i$ is below 1 in size, so every term is below 1. Six terms, most of them small, should give a sum near 2.

*Solve.* The squares are 0.409, 0.924, 0.057, 0.030, 0.030 and 0.132, from the unrounded residuals. Their sum is $\chi^2 = 1.58$.

*Check.* No single term exceeds 1, and the largest, at 0.540 m, gives more than half of the sum.

*Meaning.* The points lie about as close to the line as their uncertainties predict, or closer. Whether 1.58 is small, ordinary or suspicious needs a yardstick of its own: the distribution of $\chi^2$, which comes next.
:::

## The distribution of the chi-square

Suppose the model is right, each $u(y_i)$ is right, and the errors are independent and Gaussian. What value of $\chi^2$ should we expect then? Each $z_i$ before the fit would be a standard Gaussian variable, and its square has the mean 1 and the variance 2. So a sum of $\nu$ such squares has the mean $\nu$ and the variance $2\nu$. Its distribution is the chi-square distribution with $\nu$ degrees of freedom:
$$ \langle \chi^2 \rangle = \nu , \qquad \sigma(\chi^2) = \sqrt{2\nu} . $$ {#eq:gof-mean-spread}
A fit uses some of the information in the points, so $\nu$ is smaller than $n$. For a straight line, $\nu = n - 2$, and @sec:gof-degrees-of-freedom says why.

A simulation shows the distribution without any formula. Draw points from a true line with Gaussian scatter of the stated $u$, fit a line, and record $\chi^2$. Do it 4000 times, for three numbers of points (@fig:gof-histograms). For $\nu = 3$, 10 and 30 the means of the simulated values are 2.96, 10.00 and 29.96. Their standard deviations are 2.38, 4.44 and 7.72, against $\sqrt{2\nu} = 2.45$, 4.47 and 7.75.

::: figure fig:gof-histograms {fig=f2-10-histograms width=1 interactive=gof-chisq-hist}
Histograms of $\chi^2$ from 4000 simulated line fits each, drawn as densities, with the chi-square density of $\nu$ degrees of freedom as a curve. (a) Five points, $\nu = 3$: the histogram peaks near 1 and has a long tail to the right. (b) Twelve points, $\nu = 10$: the peak moves to 8. (c) Thirty-two points, $\nu = 30$: the shape is close to a bell centred near 30. A dashed line marks the mean $\nu$ in each panel. In the moving version, sliders set the number of points and the ratio of the true scatter to the stated $u$.
:::

The shape changes with $\nu$. For small $\nu$ the distribution is skewed, and values well below $\nu$ are common. For large $\nu$ it approaches a Gaussian of mean $\nu$ and standard deviation $\sqrt{2\nu}$. The central limit theorem of @sec:dis-clt predicts this for a sum of many terms. In the moving version of @fig:gof-histograms, make the true scatter larger than the stated $u$, and the histogram slides to the right of the curve.

The rule $\langle \chi^2 \rangle = \nu$ has conditions, and each one matters. The model must be right, or the residuals hold a part of the model as well as the scatter. The $u(y_i)$ must be the true standard deviations, since $\chi^2$ scales as $1/u^2$. The errors must be independent. The Gaussian shape matters only for the tail probabilities of @sec:gof-reading, not for the mean.

::: check chk:gof-chi-square
1. Four points have the normalized residuals $+1.5$, $-0.5$, $-1.0$ and $0$. Find $\chi^2$.
2. Every stated $u(y_i)$ of a fit is halved. By what factor does $\chi^2$ change?
3. For $\nu = 50$, between which two values does $\chi^2$ lie in about two cases of three?
:::
