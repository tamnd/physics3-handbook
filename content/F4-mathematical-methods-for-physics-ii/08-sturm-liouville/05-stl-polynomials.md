---
title: Polynomial modes
---

The sines of Chapter 7 and the series of the chain are not the only modes that physics meets again and again. Three families of polynomials come back in the potential near a sphere, in the quantum oscillator and in the hydrogen atom. Each family is the set of modes of one Sturm-Liouville problem, so each is orthogonal with its own weight. This section shows why the modes come out as polynomials, and how the weight by itself fixes them.

## The Legendre problem

Take @eq:stl-form on $-1 < x < 1$ with $p = 1 - x^2$, $q = 0$ and $w = 1$:
$$ \bigl((1 - x^2)\,X'\bigr)' + \lambda X = 0 . $$ {#eq:stl-legendre}
Chapter 9 meets this equation when it separates the Laplace equation in spherical coordinates, with $x = \cos\theta$. The two ends $x = \pm 1$ are the poles of the sphere, and there $p = 0$. So the ends are like the lower end of the chain in @sec:stl-form. The bracket of @eq:stl-green vanishes there for any two solutions that stay finite, and no other condition is needed. Most solutions of @eq:stl-legendre grow without bound at a pole, and finiteness throws them out.

Why should a mode be a polynomial? Let the operator act on the power $x^n$:
$$ \bigl((1 - x^2)\,n x^{n-1}\bigr)' = n(n - 1)\,x^{n-2} - n(n + 1)\,x^n . $$
The operator turns a polynomial of degree $n$ into another of degree $n$, and it multiplies the top coefficient by $-n(n + 1)$. So for each $n$ there is one polynomial of degree $n$ that the operator only rescales, with the eigenvalue
$$ \lambda_n = n(n + 1) = 0,\ 2,\ 6,\ 12,\ \dots $$ {#eq:stl-legendre-eigen}
These are the Legendre polynomials $P_n$, scaled so that $P_n(1) = 1$:
$$ P_0 = 1 , \quad P_1 = x , \quad P_2 = \tfrac{1}{2}\bigl(3x^2 - 1\bigr) , \quad P_3 = \tfrac{1}{2}\bigl(5x^3 - 3x\bigr) , \quad P_4 = \tfrac{1}{8}\bigl(35x^4 - 30x^2 + 3\bigr) . $$
Put $P_2$ into @eq:stl-legendre as a check. The first term gives $\bigl((1 - x^2)\,3x\bigr)' = 3 - 9x^2$, and $6P_2 = 9x^2 - 3$, so the sum is zero.

Everything of @sec:stl-eigen holds. The eigenvalues are real, and two different $P_n$ are orthogonal with the weight $1$. For example $\int_{-1}^{1} P_2\,\mathrm{d}x = \tfrac{1}{2}(2 - 2) = 0$, the overlap of $P_2$ with $P_0$. The norms are $N_n = \int_{-1}^{1} P_n^2\,\mathrm{d}x = 2/(2n + 1)$. Since the count starts at $n = 0$, the polynomial $P_n$ is mode $n + 1$, and it has $n$ zeros inside, as the count of zeros says (@fig:stl-polynomials). The zeros of $P_3$ lie between those of $P_4$.

::: figure fig:stl-polynomials {fig=f4-08-polynomials width=1}
Two families of polynomial modes. (a) The Legendre polynomials $P_1$ to $P_4$ on $-1 \le x \le 1$, with $P_2$ in accent and the zeros as dots. Each $P_n$ has $n$ zeros, and those of $P_3$ (dashed) lie between those of $P_4$. (b) The states $H_n(x)\,e^{-x^2/2}$ of the quantum oscillator for $n = 0$ to $3$, each drawn on its level $\lambda_n + 1 = 1$, $3$, $5$ and $7$ inside the well $x^2$ (thin line). Each state has $n$ zeros and fades beyond the walls.
:::

## Hermite and Laguerre

Change the weight and the interval, and other families appear. On the whole line take $p = w = e^{-x^2}$:
$$ \bigl(e^{-x^2} X'\bigr)' + \lambda\,e^{-x^2} X = 0 , \qquad \text{or} \qquad X'' - 2x\,X' + \lambda X = 0 . $$ {#eq:stl-hermite}
The operator acting on $x^n$ gives $-2n\,x^n$ plus lower powers, so the eigenvalues are $\lambda_n = 2n$. The modes are the Hermite polynomials $H_0 = 1$, $H_1 = 2x$, $H_2 = 4x^2 - 2$ and $H_3 = 8x^3 - 12x$. Their overlaps carry the weight: $\int_{-\infty}^{\infty} (4x^2 - 2)\,e^{-x^2}\,\mathrm{d}x = 4 \cdot \tfrac{1}{2}\sqrt{\pi} - 2\sqrt{\pi} = 0$.

Here the end condition is at infinity. Most solutions of @eq:stl-hermite grow like $e^{x^2}$. Only the polynomials grow slowly enough for $X\,e^{-x^2/2}$ to fade at large $|x|$. In Q2 this is the quantum oscillator. Its states are $H_n(x)\,e^{-x^2/2}$, with $x$ measured in units of $\sqrt{\hbar/(m\omega)}$, and the energies are $(n + \tfrac{1}{2})\hbar\omega$. The weight $e^{-x^2}$ is the product of the two Gaussian tails, so orthogonality with the weight is the orthogonality of two states. The condition at infinity picks out $\lambda = 2n$, as the hook picked out the eigenvalues of the chain. That is why the energies come in steps.

On $0 < x < \infty$ take $p = x\,e^{-x}$ and $w = e^{-x}$. The equation becomes $xX'' + (1 - x)X' + \lambda X = 0$, with $\lambda_n = n$. The modes are the Laguerre polynomials $L_0 = 1$, $L_1 = 1 - x$ and $L_2 = \tfrac{1}{2}(x^2 - 4x + 2)$. They are orthogonal with the weight $e^{-x}$: $\int_0^\infty (1 - x)\,e^{-x}\,\mathrm{d}x = 1 - 1 = 0$. Here $p = x\,e^{-x}$ vanishes at $x = 0$, as $p = x$ did at the lower end of the chain. Q2 meets their relatives in the radial states of hydrogen.

| Family | Interval | $p$ | $w$ | $\lambda_n$ | Where |
| --- | --- | --- | --- | --- | --- |
| Legendre $P_n$ | $-1 < x < 1$ | $1 - x^2$ | $1$ | $n(n + 1)$ | a sphere, Chapter 9 |
| Hermite $H_n$ | $-\infty < x < \infty$ | $e^{-x^2}$ | $e^{-x^2}$ | $2n$ | the oscillator, Q2 |
| Laguerre $L_n$ | $0 < x < \infty$ | $x\,e^{-x}$ | $e^{-x}$ | $n$ | hydrogen, Q2 |

## The weight fixes the family

What do the three families share? In all three problems the operator keeps the degree of a polynomial. So the mode of degree $n$ is orthogonal to every polynomial of lower degree, since those are sums of the earlier modes. That gives a second way to build the family, with no equation at all. Start from $1$, $x$, $x^2$, $x^3$, and from each power remove its overlaps with the ones already made, using the weight. Orthogonal polynomials and this construction are in math3:N23.

::: example ex:stl-gram (Hermite polynomials from the weight)
Make $x^2$ orthogonal to $1$ with the weight $e^{-x^2}$ on the whole line, and compare with $H_2$.

*Estimate.* The answer must be $x^2 - c$ for some number $c$ below $1$, because the weight keeps most of its mass where $|x| < 1$.

*Solution.* Subtract from $x^2$ its part along $1$:
$$ x^2 - \frac{\int x^2 e^{-x^2}\,\mathrm{d}x}{\int e^{-x^2}\,\mathrm{d}x} = x^2 - \frac{\sqrt{\pi}/2}{\sqrt{\pi}} = x^2 - \frac{1}{2} . $$
This is $H_2/4$. The overlap with $x$ is zero already, because $x^3 e^{-x^2}$ is odd.

*Check.* With the weight $1$ on $-1 < x < 1$ the same step gives $x^2 - (2/3)/2 = x^2 - 1/3$, which is $\tfrac{2}{3}P_2$. The weight is the only thing that changed, and it moved the constant from $1/3$ to $1/2$. The wider weight reaches out to larger $x^2$, so more has to be taken away.
:::

@fig:stl-gram shows what the step does. A polynomial orthogonal to $1$ has as much weighted area above the axis as below it. The weight decides how much each part of the line counts.

::: figure fig:stl-gram {fig=f4-08-gram width=1}
The step of @ex:stl-gram, which makes $x^2$ orthogonal to $1$. (a) With the weight $1$ on $-1 \le x \le 1$: $x^2 - 1/3$ (accent), whose shaded areas above and below the axis are equal. (b) With the weight $e^{-x^2}$ (dashed): $(x^2 - 1/2)\,e^{-x^2}$ (accent), whose shaded areas again cancel.
:::

::: check chk:stl-polynomials
1. What is the eigenvalue $\lambda$ of $P_3$ in @eq:stl-legendre? How many zeros does $P_3$ have inside $-1 < x < 1$?
2. Show that $H_1$ and $H_3$ are orthogonal with the weight $e^{-x^2}$. You may use $\int x^2 e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}/2$ and $\int x^4 e^{-x^2}\,\mathrm{d}x = 3\sqrt{\pi}/4$.
3. Why does the Legendre problem need no condition at $x = \pm 1$ beyond finiteness?
:::
