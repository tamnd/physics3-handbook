---
title: Finding modes by shooting
---

What if the chain carries a nut at its lower end, or is made of two kinds of chain? The series $S$ no longer fits, and no table lists the modes. A computer can still find them, with a method that uses only the count of zeros of @sec:stl-eigen. Start at one end, step the equation along to the other end, and change $\lambda$ until the far condition holds. The method is called shooting, after the gunner who adjusts the aim until the shell lands on the target.

## Two equations of first order

Write @eq:stl-form as two equations of first order. Let $Z = p\,X'$. For the chain, $Z$ is the sideways pull of the tension divided by $\mu g$. Then
$$ X' = \frac{Z}{p} , \qquad Z' = \bigl(q - \lambda w\bigr)\,X . $$ {#eq:stl-shoot}
Use $u = x/L$ and $\Lambda = \lambda L$, so that the chain runs from $u = 0$ at the lower end to $u = 1$ at the hook. For the plain chain $p = u$ and $w = 1$. At the lower end $p = 0$, and the first equation reads $0/0$. The equation itself gives the limit: at $u = 0$ it says $Z' = -\Lambda X$, and $Z = p X'$ starts from zero, so $X' = Z/u \to -\Lambda X$. A start with $X(0) = 1$ and $Z(0) = 0$ is all the lower end asks.

For a given $\Lambda$, step from $u = 0$ to $u = 1$ with the classical Runge-Kutta method of order four, in $N$ equal steps. The value $X(1)$ at the hook is the miss. A mode is a value of $\Lambda$ with a zero miss. The miss at $\Lambda = 1.2$ is $+0.115$, and at $\Lambda = 1.7$ it is $-0.100$ (@fig:stl-shoot). So a mode lies between them. The shot at $1.2$ has no zero on the chain and the shot at $1.7$ has one, which shows that the mode in between is mode 1.

::: figure fig:stl-shoot {fig=f4-08-shoot width=1 interactive=stl-shoot}
Shooting for the modes of the hanging chain, with the height $u = x/L$ up the page. (a) Shots from the lower end with $X(0) = 1$, for $\Lambda = 1.2$ (dashed), $1.4458$ (accent) and $1.7$ (dotted). The first misses the hook on the right, the last on the left, and the middle one lands on it. (b) The miss as a share of the widest swing of the shot, $X(1)/X_{\max}$, against $\Lambda$ from $0$ to $12$. For the plain chain (accent) the widest swing is $X(0) = 1$, so the share is $X(1)$ itself. The dashed curve is a chain with a bead of its own mass at the lower end. The zeros are the eigenvalues: $1.4458$ and $7.6178$ for the plain chain, $1.1160$ for the chain with the bead. In the moving figure, the sliders set $\Lambda$ from $0.5$ to $12$ and the mass of the bead from $0$ to $2$ times the mass of the chain, and the readout gives the miss, its share of the widest swing and the count of zeros.
:::

## Bisection

Halve the bracket again and again. Shoot at the middle $\Lambda = 1.5$, which misses by $-0.023$. That has the sign of the miss at $1.7$, so the mode lies in $[1.2, 1.5]$. Each shot halves the bracket. Starting from $[1, 2]$, ten shots narrow it to $[1.4453, 1.4463]$, and twenty to a width below $10^{-6}$:

| Shot | $\Lambda$ | Miss $X(1)$ | Bracket after |
| --- | --- | --- | --- |
| 1 | 1.5 | $-0.0230$ | $[1, 1.5]$ |
| 2 | 1.25 | $+0.0904$ | $[1.25, 1.5]$ |
| 3 | 1.375 | $+0.0313$ | $[1.375, 1.5]$ |
| 4 | 1.4375 | $+0.0036$ | $[1.4375, 1.5]$ |
| 5 | 1.46875 | $-0.0098$ | $[1.4375, 1.46875]$ |
| 10 | 1.44629 | $-0.0002$ | $[1.44531, 1.44629]$ |

Bisection is slow, but it cannot fail once the bracket holds one sign change. The count of zeros tells which mode the bracket holds. A shot with $k$ zeros inside lies above $\lambda_k$ and below $\lambda_{k + 1}$. So to find mode 3, look for the $\Lambda$ where the count steps from $2$ to $3$.

::: example ex:stl-shoot-bead (A chain with a bead)
A bead of the same mass as the chain hangs at the lower end of a chain \qty{80}{cm} long. Find the frequency of the first mode by shooting.

*Estimate.* With all of its mass at the lower end the chain would be a pendulum with $\lambda_1 L = 1$. Half the mass in the bead should bring $\lambda_1 L$ from $1.4458$ well down toward $1$.

*Solution.* With $m = 1$, @exr:stl-bead gives the tension $p = u + m$ and the lower end condition $X'(0) = -\Lambda X(0)$. So start with $X(0) = 1$ and $Z(0) = p(0)X'(0) = -m\Lambda$. Bisection from $[0.5, 2]$ with $N = 200$ steps gives
$$ \lambda_1 L = 1.11603 , \qquad f_1 = \frac{1}{2\pi}\sqrt{\frac{g\,\lambda_1 L}{L}} = \frac{1}{2\pi}\sqrt{\frac{\qty{9.81}{m/s^2}\times1.11603}{\qty{0.80}{m}}} = \qty{0.5888}{Hz} . $$
The bead lowers the frequency from \qty{0.6701}{Hz} to \qty{0.5888}{Hz}.

*Check.* The straight trial of @exr:stl-bead gives $(1/2 + 1)/(1/3 + 1) = 1.125$, which is \qty{0.80}{\%} above $1.11603$, on the high side as a Rayleigh bound must be. The second eigenvalue jumps from $7.6178$ to $16.660$, because the heavy bead nearly stands still in mode 2.
:::

## How many steps

How many steps does a shot need? A result from a program needs a check, and the plain chain has one: its $\lambda_1 L = 1.44580$ from the series of @sec:stl-form. Shoot it with different numbers of steps, and compare (@fig:stl-shoot-error). With Runge-Kutta the error is $5.7 \times 10^{-5}$ for $N = 10$ and $4.3 \times 10^{-6}$ for $N = 20$. Each doubling of $N$ divides it by about 14, near the $2^4 = 16$ of a method of order four. The plain Euler step, $X \to X + hX'$, has the error $0.17$ for $N = 10$ and only halves it with each doubling. With $N = 160$ it is still $0.012$, a frequency \qty{0.4}{\%} off.

::: figure fig:stl-shoot-error {fig=f4-08-shoot-error width=0.8}
The error of $\lambda_1 L$ for the plain chain found by shooting, against the number of steps $N$ from $10$ to $160$, on logarithmic scales. Runge-Kutta of order four (accent) falls by about 14 per doubling, and the Euler step (dashed) only by 2.
:::

The same program shoots any chain, any rod and any string, since only $p$, $q$ and $w$ change. A held end gives $X = 0$, a free end gives $Z = 0$, and an end where $p = 0$ needs only a finite start. Where $p$ or $w$ jumps, as at the knot of the string of two densities, let a step end at the jump, so that no step straddles it.

::: check chk:stl-shooting
1. A shot for the plain chain at $\Lambda = 10$ has two zeros on the chain. Between which two eigenvalues does $10$ lie?
2. How many halvings take a bracket of width $1$ down to $10^{-6}$?
3. Why does a free end give the start $Z = 0$?
:::
