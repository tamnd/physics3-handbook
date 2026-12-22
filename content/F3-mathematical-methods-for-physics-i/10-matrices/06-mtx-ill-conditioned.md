---
title: When a system is fragile
---

A system with a determinant other than zero has one answer. But the data of physics are measured, and each value has an error. Some systems keep the answer close when the data change a little. Others move the answer far for a small change of the data. In this section we see why, and we find a number that tells the two kinds apart.

## Two lines that are nearly parallel

Take the system
$$ x + y = 2.00 , \qquad x + 1.01\,y = 2.01 . $$ {#eq:mtx-near-parallel}
Its answer is $x = 1$, $y = 1$. The two lines have the slopes $-1$ and $-0.990$, so they are nearly parallel, as in @fig:mtx-near-parallel a. The determinant is $1.01 - 1 = 0.01$, small but not zero.

::: figure fig:mtx-near-parallel {fig=f3-10-near-parallel width=1 interactive=two-lines}
Two lines that are nearly parallel. (a) The lines of @eq:mtx-near-parallel cross at $(1, 1)$ (open dot). A change of 1 percent in the right side of the second line moves it a little (dashed), and the crossing jumps to $(-1.01, 3.01)$ (dot). (b) The value $y$ at the crossing against the change of that right side, in percent: a change of 1 percent in the data gives a change of 201 percent in $y$.
:::

::: example ex:mtx-fragile (A change of 1 percent)
The right side 2.01 of @eq:mtx-near-parallel comes from a measurement, and it is 1 percent too low. The true value is $2.01 \times 1.01 = 2.0301$. Find the new answer.

*Estimate.* The lines are nearly parallel, so a small shift of one line moves the crossing a long way along the other line.

*Solution.* Subtract the first equation from the second: $0.01\,y = 2.0301 - 2.00 = 0.0301$, so $y = 3.01$ and $x = 2.00 - 3.01 = -1.01$.

*Check.* Put the answer back: $-1.01 + 1.01 \times 3.01 = 2.0301$. The data changed by 1 percent, and $y$ changed from 1 to 3.01, by 201 percent.
:::

The answer is not wrong: it is the exact answer of the new data. The trouble is in the system. Each line is fixed well, but the crossing point of two nearly parallel lines is fixed badly. A system of this kind is ill-conditioned.

## The condition number

A matrix stretches some vectors more than others. Let $\sigma_\mathrm{max}$ be the largest factor by which $\mathsf{A}$ stretches a vector, and $\sigma_\mathrm{min}$ the smallest. A change $\delta\mathbf{b}$ of the data changes the answer by $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$. The inverse stretches by $1/\sigma_\mathrm{min}$ at most. The ratio of the relative change of the answer to the relative change of the data is then at most
$$ \kappa = \frac{\sigma_\mathrm{max}}{\sigma_\mathrm{min}} , \qquad \frac{\lvert \delta\mathbf{x} \rvert}{\lvert \mathbf{x} \rvert} \le \kappa\, \frac{\lvert \delta\mathbf{b} \rvert}{\lvert \mathbf{b} \rvert} . $$ {#eq:mtx-condition}
The number $\kappa$ is the condition number of $\mathsf{A}$. It is 1 for a rotation, which stretches nothing. It does not change when you multiply the matrix by a number, so it measures the shape of the map and not its size. @fig:mtx-condition shows it in one picture. A circle of changes of the data goes to an ellipse of changes of the answer, and the ratio of the axes of the ellipse is $\kappa$.

::: figure fig:mtx-condition {fig=f3-10-condition width=1}
The condition number in one picture, for the symmetric matrix $\mathsf{A}$ with the rows $(1, 0.8)$ and $(0.8, 1)$. (a) A circle of changes $\delta\mathbf{b}$ of the size 1. (b) The changes $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$ of the answer make an ellipse with the half axes 5.0 and 0.56. Their ratio is the condition number, $\kappa = 9$.
:::

For a symmetric matrix the stretch factors are the sizes of its eigenvalues, the subject of Chapter 11. For @eq:mtx-near-parallel they are 2.005 and 0.00499, so $\kappa = 402$. A change of 1 percent in the data can then change the answer by up to 400 percent. The rule of thumb is this: with a condition number of $10^k$, you can lose up to $k$ digits of the data in the answer. Data good to three digits and $\kappa = 400$ leave an answer that is barely good to the first digit.

## What makes a system fragile

A circuit is well conditioned when its resistances are of similar sizes. A network that mixes \qty{10}{Ω} and \qty{1}{MΩ} gives a matrix with a large $\kappa$. A truss with two bars nearly along one line is ill-conditioned too. A small load across the two bars then needs large forces in them, as a rope pulled tight sags little under a weight but carries a large tension.

A fit can be ill-conditioned by the choice of the variable. In @ex:mtx-co2 we took $x$ as the years after 1990. The matrix of @eq:mtx-normal then has $\kappa = 1170$. Take $x$ as the years after 2005, the middle of the data, and $\sum x_i = 0$. The matrix is diagonal, with the entries 31 and 2480, and $\kappa = 80$. Each of the two normal equations then holds one unknown. With $x$ as the year itself, from 1990 to 2020, $\kappa$ is about $2 \times 10^{11}$. A program in double precision works with about 16 digits, and it can then lose 11 of them. So take the middle of the data as the zero of $x$ before you fit.

Two habits help. Check the answer by putting it back, and look at the residual of @eq:mtx-residual. A small residual says that the answer fits the data, but it does not say that the answer is good. For an ill-conditioned system a small residual and a large error can go together. So also change the data by their errors, solve again, and see how far the answer moves.

::: check chk:mtx-ill-conditioned
1. Find the condition number of the matrix with the rows $(2, 0)$ and $(0, 0.5)$.
2. A system has $\kappa = 10^6$, and its data are good to 0.1 percent. Can you trust the answer to 1 percent?
3. Does a small residual show that an answer is close to the true one?
:::
