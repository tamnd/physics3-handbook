---
title: Checking eigenvalues
---

You type the stiffness matrix of a tower into a program, and it prints three eigenvalues with ten digits each. If you typed one sign wrong, it still prints ten digits. The digits do not warn you, but a few checks do. They take a minute, and they work as well for a calculation by hand.

## Trace and determinant

For any $n$ by $n$ matrix,
$$ \lambda_1 + \lambda_2 + \dots + \lambda_n = \operatorname{tr}\mathsf{A} , \qquad \lambda_1\lambda_2\cdots\lambda_n = \det\mathsf{A} . $$ {#eq:eig-trace-det}
The reason is the characteristic polynomial. Its roots are the eigenvalues, so it is $(\lambda_1 - \lambda)(\lambda_2 - \lambda)\cdots(\lambda_n - \lambda)$. Put $\lambda = 0$ in this and in $\det(\mathsf{A} - \lambda\mathsf{I})$: both give the product of the eigenvalues and $\det\mathsf{A}$. Next look at the term in $\lambda^{n-1}$. In the determinant it comes only from the product of the diagonal entries, $(a_{11} - \lambda)\cdots(a_{nn} - \lambda)$, so its coefficient is $\pm$ the trace. In the product of the factors it is $\pm$ the sum of the eigenvalues, with the same sign. The tower of @sec:eig-tower passed both checks. A zero eigenvalue, as in the zero mode of @sec:eig-molecules, means $\det\mathsf{A} = 0$.

## An estimate from any shape

You can often guess how a tower sways in its slowest mode, and from the guess you get a good value of the frequency. Call the shape that you guess $\mathbf{x}$, and work out the [Rayleigh quotient]{.idx}
$$ R(\mathbf{x}) = \frac{\mathbf{x}^\mathsf{T}\mathsf{K}\,\mathbf{x}}{\mathbf{x}^\mathsf{T}\mathsf{M}\,\mathbf{x}} . $$ {#eq:eig-rayleigh}
By @eq:eig-energy, the top is twice the spring energy of the shape, and the bottom, times $\omega^2$, is twice its largest kinetic energy. When $\mathbf{x}$ is a mode, $R = \omega^2$ exactly. Any other shape is a sum of modes, as in @sec:eig-symmetric. Then $R$ is an average of the $\omega_i^2$, weighted by the squares of the parts. An average is never below the smallest value, so
$$ \omega_1^2 \le R(\mathbf{x}) \quad \text{for every } \mathbf{x} . $$
A shape that is a little wrong gives an $\omega_1$ that is far less wrong, because only the squares of the small parts enter. Rayleigh found the frequencies of strings and bars this way [@rayleigh1877].

::: example ex:eig-rayleigh (A quick check on the tower)
Estimate the lowest frequency of the tower of @ex:eig-tower from the guess that the floors move in proportion to their heights, $\mathbf{x} = (1, 2, 3)$.

*Estimate.* The true shape $(0.445, 0.802, 1)$ is close to $(1, 2, 3)/3 = (0.333, 0.667, 1)$, so $R$ should be a little above the true value.

*Quotient.* $(\mathsf{K}/k)\,\mathbf{x} = (2 - 2,\ -1 + 4 - 3,\ -2 + 3) = (0, 0, 1)$, so $\mathbf{x}^\mathsf{T}\mathsf{K}\mathbf{x} = 3k$. With $\mathsf{M} = m\mathsf{I}$, $\mathbf{x}^\mathsf{T}\mathsf{M}\mathbf{x} = 14m$. So $R = 3k/14m$, and
$$ \omega_1 \approx \sqrt{\frac{3}{14}}\times\qty{63.25}{rad/s} = \qty{29.3}{rad/s} , \qquad f_1 \approx \qty{4.66}{Hz} . $$

*Check.* The eigenvalue is \qty{4.48}{Hz}, and the estimate is \qty{4}{\%} above it, as the bound says it must be. A straight-line shape gives the lowest frequency well enough to catch a slip of a factor in $\mathsf{K}$.
:::

## A list of checks

@fig:eig-checks puts the checks for a set of modes in one place.

::: figure fig:eig-checks {fig=f3-11-checks width=1}
Checks for the modes of $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$, with the tower of @ex:eig-tower as the case. (a) Symmetry: $\mathsf{K}$ equals its transpose, and each row of a free system adds up to zero. (b) Trace and determinant, @eq:eig-trace-det: $0.198 + 1.555 + 3.247 = 5$ and $0.198 \times 1.555 \times 3.247 = 1$. (c) Shapes: $\mathbf{a}_i^\mathsf{T}\mathsf{M}\mathbf{a}_j = 0$, and mode $j$ changes sign $j - 1$ times. (d) The bound of @eq:eig-rayleigh: the straight shape gives \qty{4.66}{Hz}, above the lowest mode at \qty{4.48}{Hz}.
:::

Two more checks need no algebra. Units: $\omega^2$ is $\mathsf{K}$ over $\mathsf{M}$, in \unit{N/(m kg)}, that is \unit{s^-2}. Limits: let a coupling go to zero, and the frequencies must become those of the separate parts, as for the pendulums of @eq:eig-pendulums with $k_\mathrm{c} = 0$.

::: check chk:eig-checks
1. A 3 by 3 matrix has the eigenvalues 1, 2 and $\lambda_3$, and the trace 10. Find $\lambda_3$ and the determinant.
2. For the carts of @ex:eig-carts, find $R$ for the shape $(1, 0)$, and show that it lies between $\omega_1^2$ and $\omega_2^2$.
3. A program gives the tower eigenvalues 0.198, 1.555 and 3.427. Which check finds the slip?
:::
