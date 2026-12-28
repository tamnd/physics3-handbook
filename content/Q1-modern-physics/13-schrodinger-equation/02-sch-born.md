---
title: The meaning of the wave function
---

Schrödinger first took $|\Psi|^2$ for the density of the charge of the electron, smeared out in space like a cloud. That reading fails for a single electron, which always arrives whole at one place. A few months later Max Born gave the reading that stands today [@born1926]. This section states it for $\Psi(x, t)$ and draws three results from it.

## Born's rule for the wave function

Chapter 11 found that electrons arrive one at a time, at random places, and that the pattern of many arrivals follows $|\psi|^2$ (@law:dbw-born-rule). For a particle on a line the rule reads
$$
\mathrm{d}P = |\Psi(x, t)|^2\,\mathrm{d}x,
$$ {#eq:sch-born}
the probability of finding the particle between $x$ and $x + \mathrm{d}x$ at the time $t$. The square $|\Psi|^2 = \Psi^*\Psi$ uses the complex conjugate $\Psi^*$, so it is real and never negative. In one dimension $|\Psi|^2$ is a probability per unit length, and $\Psi$ has the unit $\mathrm{m^{-1/2}}$.

The probability is a statement about many particles prepared in the same state, or about many repeats with one particle. One measurement gives one place. The wave function predicts how the places of many measurements are spread.

## Normalization

The particle is somewhere on the line, so the probabilities over the whole line add up to 1:
$$
\int_{-\infty}^{\infty}|\Psi(x, t)|^2\,\mathrm{d}x = 1.
$$ {#eq:sch-norm}
This condition is the **normalization** of the wave function. The Schrödinger equation does not fix the size of $\Psi$. It is linear, so $N\Psi$ is a solution whenever $\Psi$ is, for any constant $N$. We choose $N$ so that @eq:sch-norm holds. A factor $e^{i\alpha}$ of size 1 changes no probability, so $N$ can be taken real and positive.

A wave function that is normalized at one time stays normalized. The Schrödinger equation keeps the integral of @eq:sch-norm fixed while $\Psi$ moves and spreads, as long as $U$ is real. Q2 shows this from the flow of probability (@sec:wfn-current). The particle is never lost and never created.

Not every solution can be normalized. A plane wave has $|\Psi|^2 = |A|^2$ everywhere, and the integral over the whole line is infinite. It describes no single particle. It stands for the middle of a long packet, as in Chapter 12, and it is used in that sense. A function that grows without limit at large $|x|$ cannot be normalized either. This condition picks out the energies of a held particle in Section 3.

## The probability in an interval

Add up @eq:sch-born over an interval. The probability of finding the particle between $a$ and $b$ is
$$
P(a < x < b) = \int_a^b|\Psi(x, t)|^2\,\mathrm{d}x,
$$ {#eq:sch-interval}
the area under the curve $|\Psi|^2$ between $a$ and $b$, @fig:sch-born. When the interval is narrow, of width $\delta x$, and $|\Psi|^2$ hardly changes across it, the area is $|\Psi|^2\,\delta x$.

::: figure fig:sch-born {fig=q1-13-born width=0.8 alt="A graph of L times the absolute square of Psi against x over L, from 0 to 1. A smooth hump starts at zero at 0, peaks at 1.875 at one half and falls back to zero at 1. The area under the hump from 0 to 0.25 is shaded and labelled 0.104. A dashed vertical line at one half is labelled mean of x."}
The density $|\Psi|^2$ of the state of @ex:sch-parabola, $\Psi = \sqrt{30/L^5}\,x(L - x)$ between two walls at $x = 0$ and $x = L$. The shaded area is the probability $0.104$ of finding the particle in the left quarter. The mean position $\langle x\rangle = L/2$ is dashed.
:::

## The mean position

Measure the place on many particles in the same state. The mean of the results is
$$
\langle x\rangle = \int_{-\infty}^{\infty}x\,|\Psi(x, t)|^2\,\mathrm{d}x,
$$ {#eq:sch-mean}
the weighted mean of statistics with the weight $|\Psi|^2$ (math3:P1, Chapter 6). Chapter 12 used the same mean for a packet at one time, together with the spread $\Delta x$ about it (@eq:wpk-width-x). Here $\Psi$ may change in time, and $\langle x\rangle$ with it.

A mean need not be a likely place. If $|\Psi|^2$ has two humps, one on each side of $x = 0$, its mean may lie between them, where the particle is seldom found. A mean says where the results balance, not where any one result falls.

::: example ex:sch-parabola (A parabola between two walls)
A particle between walls at $x = 0$ and $x = L$ has, at one time, the wave function $\Psi = N\,x(L - x)$, and $\Psi = 0$ outside. Find $N$, the probability of finding the particle in the left quarter, and the mean position.

The normalization @eq:sch-norm asks for $N^2\int_0^Lx^2(L - x)^2\,\mathrm{d}x = 1$. With $x = Lu$, the integral is $L^5\int_0^1(u^2 - 2u^3 + u^4)\,\mathrm{d}u = L^5(1/3 - 1/2 + 1/5) = L^5/30$. So $N = \sqrt{30/L^5}$.

The probability of the left quarter is, by @eq:sch-interval,
$$
P = 30\int_0^{1/4}(u^2 - 2u^3 + u^4)\,\mathrm{d}u = 30\left(\frac{1}{192} - \frac{1}{512} + \frac{1}{5120}\right) = \frac{53}{512} = 0.104.
$$
A particle spread evenly over the box would be found there with the probability $0.25$. This state keeps the particle away from the walls. The density is symmetric about $L/2$, so the mean position is $\langle x\rangle = L/2$.
:::

::: check chk:sch-born
1. A wave function $\Psi$ is multiplied by $e^{i\pi/3}$. Which probabilities change?
2. A normalized $\Psi$ is multiplied by 2. What does $\int|\Psi|^2\,\mathrm{d}x$ become?
3. What is the probability of finding the particle of @ex:sch-parabola in the right quarter of the box?
:::
