---
title: The modes are sines
---

The computer gives us the modes of any chain as lists of numbers. It does not tell us why mode 1 is an arch, or why each mode has one more change of sign than the one before. For the uniform chain with fixed ends we can see why, and we can find all the modes by hand. We guess the shapes from the small chains, and then we show that the guess is correct for every $N$.

## A guess from the small chains

Chapter 4 found the shapes $(1, 1)$ and $(1, -1)$ for two masses, and @ex:chn-three found $(1, \sqrt2, 1)$, $(1, 0, -1)$ and $(1, -\sqrt2, 1)$ for three. Compare the second set with the values of a sine. With $\theta = \pi/4$,
$$ \bigl(\sin\theta, \sin2\theta, \sin3\theta\bigr) = \bigl(0.707,\; 1,\; 0.707\bigr) = 0.707\,\bigl(1, \sqrt2, 1\bigr), $$
which is mode 1. With $\theta = 2\pi/4$ the same three sines are $(1, 0, -1)$, mode 2, and with $\theta = 3\pi/4$ they are $(0.707, -1, 0.707)$, mode 3. For two masses, $\theta = \pi/3$ and $2\pi/3$ give $(0.866, 0.866)$ and $(0.866, -0.866)$, the two modes of Chapter 4. So we guess that mode $n$ of a chain of $N$ masses has the shape
$$ u_{nj} = \sin\frac{jn\pi}{N + 1}, \qquad j = 1, 2, \dots, N. $$ {#eq:chn-sine-shape}

The guess has a picture. Draw the curve $\sin(n\pi x/L)$ over the length $L = (N + 1)a$ of the chain. It is zero at both walls, at $x = 0$ and $x = L$, and it has $n$ half waves between them. Block $j$ sits at $x = ja$, where the curve has the value $\sin(jn\pi/(N + 1))$. So each mode is a sine curve that fits the chain, read at the blocks. @fig:chn-shapes shows all the modes of the chains with one to five masses.

::: figure fig:chn-shapes {fig=m2-05-shapes width=1}
All the modes of the chains of $N = 1$ to 5 masses with fixed ends. Row $N$ has $N$ panels, for the modes $n = 1$ to $N$. In each panel the dots are the displacements of @eq:chn-sine-shape, and the thin curve is $\sin(n\pi x/L)$, which passes through them and through zero at both walls. Look along a column: mode $n$ always has $n$ half waves.
:::

## The proof

::: derivation der:chn-sine-modes (The sine vectors are the modes)
Put $\theta = n\pi/(N + 1)$ and $u_j = \sin j\theta$ for $j = 0, 1, \dots, N + 1$. First the ends. $u_0 = \sin 0 = 0$, and $u_{N+1} = \sin n\pi = 0$, so the shape obeys the boundary conditions @eq:chn-fixed-ends.

Now the blocks. The [sum of two sines]{.idx} (Math 3.0 S23) is
$$ \sin(\alpha + \beta) + \sin(\alpha - \beta) = 2\sin\alpha\cos\beta. $$
With $\alpha = j\theta$ and $\beta = \theta$ it gives $u_{j+1} + u_{j-1} = 2\cos\theta\;u_j$. So the right side of @eq:chn-chain is
$$ \kappa\,(u_{j+1} - 2u_j + u_{j-1}) = -2\kappa\,(1 - \cos\theta)\,u_j = -4\kappa\sin^2\frac{\theta}{2}\;u_j, $$
by $1 - \cos\theta = 2\sin^2(\theta/2)$. The same factor multiplies $u_j$ for every block. In the language of matrices, $\mathsf{K}\mathbf{u} = 4\kappa\sin^2(\theta/2)\,\mathbf{u}$. So $\mathbf{u}$ is an eigenvector of $\mathsf{K}/m$, with the eigenvalue
$$ \omega^2 = \frac{4\kappa}{m}\sin^2\frac{n\pi}{2(N + 1)}. $$
The ends fix the value of $\theta$: a sine vector with any other $\theta$ solves the equations of the blocks, but not $u_{N+1} = 0$.
:::

@fig:chn-sine-identity draws the step that does the work. The sum of the two neighbours $u_{j+1}$ and $u_{j-1}$ is always $2\cos\theta$ times the middle value $u_j$, whatever $j$ is.

::: figure fig:chn-sine-identity {fig=m2-05-sine-identity width=0.7}
The unit circle with three radii at the angles $(j - 1)\theta$, $j\theta$ and $(j + 1)\theta$. The heights of their tips are $u_{j-1}$, $u_j$ and $u_{j+1}$. The two outer radii add up to a vector along the middle radius, of length $2\cos\theta$, so $u_{j+1} + u_{j-1} = 2\cos\theta\,u_j$.
:::

So the [normal frequencies]{.idx key="normal frequency"} of a chain with fixed ends are
$$ \omega_n = 2\omega_0\sin\frac{n\pi}{2(N + 1)}, \qquad \omega_0 = \sqrt{\frac{\kappa}{m}}, \qquad n = 1, 2, \dots, N. $$ {#eq:chn-omega-n}
Check it against @ex:chn-three. For $N = 3$, $2\sin(\pi/8) = 0.765$, $2\sin(2\pi/8) = 1.414$ and $2\sin(3\pi/8) = 1.848$, the three values from the determinant.

## Only N modes

The formula seems to allow any whole number $n$, but the other numbers give no new modes. For $n = 0$ and $n = N + 1$ every $u_j$ is zero, which is no motion. For $n = 2(N + 1) - n'$,
$$ \sin\frac{j\,(2(N + 1) - n')\,\pi}{N + 1} = \sin\left(2j\pi - \frac{jn'\pi}{N + 1}\right) = -\sin\frac{jn'\pi}{N + 1}, $$
which is mode $n'$ with the sign changed, and $n + 2(N + 1)$ repeats mode $n$. So $n = 1$ to $N$ give all the modes, as the spectral theorem says. @sec:chn-dispersion shows what the repeats mean.

For five masses, @eq:chn-omega-n gives
$$ \frac{\omega_n}{\omega_0} = 2\sin 15^\circ,\; 2\sin 30^\circ,\; 2\sin 45^\circ,\; 2\sin 60^\circ,\; 2\sin 75^\circ = 0.518,\; 1,\; 1.414,\; 1.732,\; 1.932. $$
The program `chain` finds 0.517638, 1.000000, 1.414214, 1.732051 and 1.931852 from the matrix, the same to all the digits that it prints.

::: example ex:chn-five-nuts (Five nuts on a cord)
Five nuts of \qty{10}{g} are tied \qty{15}{cm} apart on a cord with the tension \qty{6.0}{N}. The ends of the cord are tied to two posts \qty{90}{cm} apart. Find the frequencies of the five modes.

*Estimate.* A smooth cord with the same mass per length, $\mu = \qty{10}{g}/\qty{15}{cm} = \qty{0.067}{kg/m}$, carries waves at $\sqrt{F_\mathrm{T}/\mu} = \qty{9.5}{m/s}$ (@eq:weq-speed). Its lowest mode has half a wavelength on \qty{0.90}{m}, so $f_1 \approx \qty{9.5}{m/s}/\qty{1.8}{m} = \qty{5.3}{Hz}$.

*Solution.* By @eq:chn-string-kappa, $\kappa = \qty{6.0}{N}/\qty{0.15}{m} = \qty{40}{N/m}$, and $\omega_0 = \sqrt{\qty{40}{N/m}/\qty{0.010}{kg}} = \qty{63.2}{rad/s}$. The ends are fixed, so @eq:chn-omega-n holds with $N = 5$. Then $f_n = \omega_n/(2\pi) = (\omega_0/\pi)\sin(n\pi/12)$, with $\omega_0/\pi = \qty{20.1}{Hz}$:
$$ f_1 = \qty{5.21}{Hz}, \quad f_2 = \qty{10.1}{Hz}, \quad f_3 = \qty{14.2}{Hz}, \quad f_4 = \qty{17.4}{Hz}, \quad f_5 = \qty{19.4}{Hz}. $$
The estimate of $f_1$ is \qty{1}{\%} high. The higher modes are further below the multiples $nf_1$ of the smooth cord: $f_5$ is \qty{25}{\%} below $5f_1$.
:::

## The shapes of the high modes

@fig:chn-modes-n10 shows four modes of a chain of ten masses. Mode 1 is half a sine wave, and mode 2 a full one. In mode $N$ each block moves opposite to its neighbours. The identity $\sin(j\pi - x) = (-1)^{j+1}\sin x$ gives
$$ u_{Nj} = \sin\left(j\pi - \frac{j\pi}{N + 1}\right) = (-1)^{j+1}\sin\frac{j\pi}{N + 1}, $$
so the highest mode is mode 1 with every second block turned over. The sizes of the swings follow the arch of mode 1. This is the fastest motion the chain can make, because each spring is stretched by the sum of two displacements, and not by their difference.

::: figure fig:chn-modes-n10 {fig=m2-05-modes-n10 width=1 interactive=chn-modes}
The modes 1, 2, 5 and 10 of a chain of ten masses, as dots at the blocks, with the curve $\sin(n\pi x/L)$ through them. In mode 10 the curve crosses the axis between each pair of blocks, and the dots lie on the dashed arch of mode 1, with the sign changing from block to block. On the site, sliders choose $N$ and $n$, and the masses move in the mode.
:::

@fig:chn-omega-n plots the frequencies of the chains of 5, 10 and 50 masses against $n/(N + 1)$. All the points lie on one curve, $2\sin(\pi x/2)$ with $x = n/(N + 1)$. The low modes lie near the straight line from the origin, so their frequencies are nearly $n$ times $\omega_1$, as for a string. The high modes crowd together below the top of the curve at $2\omega_0$. No mode of any chain lies above it.

::: figure fig:chn-omega-n {fig=m2-05-omega-n width=0.8}
The normal frequencies $\omega_n/\omega_0$ of the chains of $N = 5$ (large dots), 10 (open circles) and 50 (small dots), against $n/(N + 1)$. The solid curve is $2\sin(\pi x/2)$, and the dashed line is its slope at the origin, $\pi x$. The top of the curve, $2\omega_0$, is the same for all chains.
:::

::: check chk:chn-four
A chain of four masses has fixed ends. (a) Write the shape of mode 2 with @eq:chn-sine-shape, and say how many times it changes sign. (b) Find $\omega_2/\omega_0$, and check with the row of block 1 of @eq:chn-chain that the shape and the frequency fit.
:::
