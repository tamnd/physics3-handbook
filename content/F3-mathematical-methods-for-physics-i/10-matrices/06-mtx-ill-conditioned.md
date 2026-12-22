---
title: When a system is fragile
---

Lay two rulers across each other at a right angle, and slide one of them sideways by a millimetre. The point where they cross moves by a millimetre. Now lay them so that they are nearly parallel, and do it again: the crossing runs along the ruler by centimetres. A linear system can behave in the same way. The data of physics are measured, and each value has an error. In some systems the answer hardly notices this error, and in others it runs away. In this section we see why, and we find a number that tells the two kinds apart.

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

You made no mistake in the arithmetic: each answer is exact for its data. The trouble is in the system. You know each line well, but you know the crossing point of two nearly parallel lines badly. A system of this kind is ill-conditioned.

## The condition number

How fragile is a system, as a number? A matrix stretches some vectors more than others. Let $\sigma_\mathrm{max}$ be the largest factor by which $\mathsf{A}$ stretches a vector, and $\sigma_\mathrm{min}$ the smallest. A change $\delta\mathbf{b}$ of the data changes the answer by $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$, and the inverse stretches by $1/\sigma_\mathrm{min}$ at most. So $\lvert \delta\mathbf{x} \rvert \le \lvert \delta\mathbf{b} \rvert/\sigma_\mathrm{min}$, while $\lvert \mathbf{b} \rvert \le \sigma_\mathrm{max}\lvert \mathbf{x} \rvert$. Multiply the two, and the relative change of the answer is at most $\kappa$ times the relative change of the data:
$$ \kappa = \frac{\sigma_\mathrm{max}}{\sigma_\mathrm{min}} , \qquad \frac{\lvert \delta\mathbf{x} \rvert}{\lvert \mathbf{x} \rvert} \le \kappa\, \frac{\lvert \delta\mathbf{b} \rvert}{\lvert \mathbf{b} \rvert} . $$ {#eq:mtx-condition}
The number $\kappa$ is the condition number of $\mathsf{A}$. It is 1 for a rotation, which stretches nothing. If you multiply the matrix by a number, both factors change alike and $\kappa$ stays the same. So it measures the shape of the map and not its size. In @fig:mtx-condition a circle of changes of the data goes to an ellipse of changes of the answer, and the ratio of the axes is $\kappa$.

::: figure fig:mtx-condition {fig=f3-10-condition width=1}
The condition number in one picture, for the symmetric matrix $\mathsf{A}$ with the rows $(1, 0.8)$ and $(0.8, 1)$. (a) A circle of changes $\delta\mathbf{b}$ of the size 1. (b) The changes $\delta\mathbf{x} = \mathsf{A}^{-1}\delta\mathbf{b}$ of the answer make an ellipse with the half axes 5.0 and 0.56. Their ratio is the condition number, $\kappa = 9$.
:::

For a symmetric matrix the stretch factors are the sizes of its eigenvalues, the subject of Chapter 11. For @eq:mtx-near-parallel they are 2.005 and 0.00499, so $\kappa = 402$. A change of 1 percent in the data can then change the answer by up to 400 percent. As a rule of thumb, a condition number of $10^k$ can cost you up to $k$ digits. With data good to three digits and $\kappa = 400$, the answer can be barely good to the first digit.

## What makes a system fragile

A circuit is well conditioned when its resistances are of similar sizes. A network that mixes \qty{10}{Ω} and \qty{1}{MΩ} gives a matrix with a large $\kappa$. A truss with two bars nearly along one line is ill-conditioned too. A small load across the two bars then needs large forces in them, as a rope pulled tight sags little under a weight but carries a large tension.

A fit can be ill-conditioned by the choice of the variable. In @ex:mtx-co2 we took $x$ as the years after 1990. The matrix of @eq:mtx-normal then has $\kappa = 1170$. Take $x$ as the years after 2005, the middle of the data, and $\sum x_i = 0$. The matrix is then diagonal, with the entries 31 and 2480, and $\kappa = 80$. Each of the two normal equations holds one unknown, and an error in one does not spill into the other. With $x$ as the year itself, from 1990 to 2020, $\kappa$ is about $2 \times 10^{11}$. A program in double precision works with about 16 digits, and it can then lose 11 of them. So before you fit, move the zero of $x$ to the middle of the data.

Two habits protect you. The first you know: put the answer back and look at the residual of @eq:mtx-residual. A small residual says that the answer fits the data, but in an ill-conditioned system an answer far from the truth can fit them too. So take up a second habit: change the data by as much as their errors, solve again, and see how far the answer moves.

::: check chk:mtx-ill-conditioned
1. Find the condition number of the matrix with the rows $(2, 0)$ and $(0, 0.5)$.
2. A system has $\kappa = 10^6$, and its data are good to 0.1 percent. Can you trust the answer to 1 percent?
3. Does a small residual show that an answer is close to the true one?
:::
