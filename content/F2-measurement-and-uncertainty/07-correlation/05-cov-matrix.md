---
title: The uncertainty matrix
---

The pendulum of Chapter 5 has six inputs, and so fifteen pairs. Written out, @eq:cov-law then has twenty-one terms. How do we keep them in order? With a table. Put the variance of each input on the diagonal of a square array, and the covariance of each pair off it. This array of $u(x_i, x_j)$, $N$ rows by $N$ columns, is the **uncertainty matrix** $\mathsf{V}$ of the estimates [@jcgm2011gum2]. The GUM calls it the covariance matrix. Now put the sensitivity coefficients in a column $\mathbf{c}$. Then @eq:cov-law becomes one product of a row, a matrix and a column:
$$ u_\mathrm{c}^2(y) = \mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} = \sum_{i=1}^{N} \sum_{j=1}^{N} c_i\, u(x_i, x_j)\, c_j . $$ {#eq:cov-matrix-law}
The double sum takes each pair twice, once as $(i, j)$ and once as $(j, i)$. That is where the factor 2 of @eq:cov-law comes from. The law in this form needs the same conditions as @eq:cov-law.

Can any square array of numbers be an uncertainty matrix? No. Two properties follow from what a covariance is. $\mathsf{V}$ is symmetric, because $u(x_i, x_j) = u(x_j, x_i)$. And $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} \ge 0$ for every column $\mathbf{c}$, because it is the variance of $\sum_i c_i \delta_i$, and no variance is negative. A matrix with this property is positive semidefinite (math3:A1). An array of numbers that breaks it is not an uncertainty matrix. This happens when covariances are guessed one pair at a time, or rounded. Some sum of the inputs would then have a negative variance. So a check of $\lvert r \rvert \le 1$ for each pair is needed, but with three or more inputs it is not enough.

@fig:cov-matrix draws the uncertainty matrix of two inputs and the ellipse of their errors. Edit the matrix in the online figure, and $u_\mathrm{c}$ and the ellipse change with it.

::: figure fig:cov-matrix {fig=f2-07-matrix width=1 interactive=uncertainty-matrix}
The uncertainty matrix of the two lengths $\ell$ and $d$ of the pendulum of Chapter 5, both read with one tape, in mm². (a) The matrix as a grid of two by two cells, shaded by size: 0.250 and 1.583 on the diagonal and 0.083 off it. (b) The ellipse of the errors of $\ell$ and $d$ in mm, nearly upright, with dashed lines of constant $L = \ell + d$. The ellipse reaches across the lines from $L - u(L)$ to $L + u(L)$, with $u(L) = \qty{1.414}{mm}$.
:::

::: example ex:cov-pendulum (The pendulum of Chapter 5 with one tape)
In the pendulum of @sec:bdg-pendulum-lab, the length to the pivot $\ell$ has $u(\ell) = \qty{0.500}{mm}$ and the depth of the centre of mass $d$ has $u(d) = \qty{1.2583}{mm}$. Both were read with one tape of class $\pm\qty{0.5}{mm}$, and each budget holds that class as a term of $(0.5/\sqrt{3})^2\ \mathrm{mm^2}$. Suppose that the class error is one error, the same in both. Find the uncertainty matrix of $\ell$ and $d$ and the change it makes to $u_\mathrm{c}(g)$.

*Estimate.* The shared part is $\qty{0.289}{mm}$, small beside $u(d)$. So $r$ is small, and the cross term changes $u_\mathrm{c}$ by a few percent at most.

*Solve.* By @eq:cov-shared with $a = b = 1$, $u(\ell, d) = (0.5/\sqrt{3})^2\ \mathrm{mm^2} = \qty{0.083333}{mm^2}$, and
$$ \mathsf{V} = \begin{pmatrix} 0.25 & 0.083333 \\ 0.083333 & 1.583333 \end{pmatrix} \mathrm{mm^2} , \qquad r(\ell, d) = \frac{0.083333}{0.500 \times 1.2583} = 0.1325 . $$
$g$ depends on $\ell$ and $d$ through $L = \ell + d$, so both have the sensitivity coefficient $c_\ell = c_d = \qty{12.161}{s^{-2}}$. The matrix law adds the cross term $2 c_\ell c_d\, u(\ell, d) = 2 \times 12.1613^2 \times (0.5/\sqrt{3})^2 \times 10^{-6}\ \mathrm{m^2/s^4} = \qty{2.4650e-5}{m^2/s^4}$ to the sum of the squares of Chapter 5. That sum was $u_\mathrm{c}^2 = (\qty{0.0186514}{m/s^2})^2 = \qty{3.4787e-4}{m^2/s^4}$. So $u_\mathrm{c}(g)$ becomes $\qty{0.019301}{m/s^2}$, 3.5 percent more.

*Check.* For the sum $L = \ell + d$ by itself, $\mathbf{c} = (1, 1)$ and $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} = 0.25 + 1.583333 + 2 \times 0.083333 = \qty{2.0000}{mm^2}$, so $u(L) = \qty{1.414}{mm}$, the value Chapter 5 gave for a shared class. The result $g = \qty{9.808}{m/s^2}$ keeps $u_\mathrm{c} = \qty{0.019}{m/s^2}$ to two digits. @fig:cov-pendulum shows the budget with the new term.
:::

::: figure fig:cov-pendulum {fig=f2-07-pendulum width=1}
The budget of the pendulum of Chapter 5 with the covariance of its two lengths. Bars of the six terms $c_i^2 u^2(x_i)$ and of the cross term $2 c_\ell c_d\, u(\ell, d)$, in units of $10^{-5}\ \mathrm{m^2/s^4}$, from the largest down. The depth of the centre of mass $d$ is the largest term, and the cross term is about 7 percent of the total.
:::
