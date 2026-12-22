---
title: From the chain to the string
---

From close by, the bead chain of a window blind is a row of small balls. From across the room it is a smooth cord. A string is such a chain, with a spacing too small to see from any distance. In this section we take the equation of the chain from Chapter 5 and let the spacing go to zero. The equation of each bead becomes one equation for the whole string, and the [dispersion relation]{.idx} of the chain becomes a straight line.

## The chain with a small spacing

Chapter 5 studied a chain of beads of mass $m$, a distance $a$ apart, joined by links of spring constant $\kappa$. Bead $j$ sits at $x_j = ja$, and $y_j(t)$ is its displacement. Each link pulls on a bead in proportion to the difference of the displacements of its two ends, so Newton's second law for bead $j$ is
$$ m\,\frac{\mathrm{d}^2 y_j}{\mathrm{d}t^2} = \kappa\,(y_{j+1} - y_j) - \kappa\,(y_j - y_{j-1}) = \kappa\,(y_{j+1} - 2y_j + y_{j-1}) . $$ {#eq:weq-chain}
The same equation holds for beads tied on a light cord with the tension $F_\mathrm{T}$, for small sideways motions. The length of cord from bead $j$ to bead $j+1$ pulls on bead $j$ along its own direction. For a small slope, the sideways part of the pull is $F_\mathrm{T}$ times the slope $(y_{j+1} - y_j)/a$. So each length of cord acts as a link with $\kappa = F_\mathrm{T}/a$.

Now make the beads smaller and closer, as in @fig:weq-chain-limit. Keep the length $L$ of the string and its total mass $M$ the same. With $N$ beads, each bead has the mass $m = M/N$, and the spacing is about $a = L/N$. Two combinations stay the same as $N$ grows. One is the [mass per length]{.idx}
$$ \mu = \frac{m}{a} , $$
in kilograms per metre. The other is the product $\kappa a$. For the beaded cord, $\kappa a = F_\mathrm{T}$, the tension, which does not change when we add beads. For a spring cut into $N$ pieces, each piece is $N$ times as stiff as the whole spring, so again $\kappa a$ stays the same (@sec:weq-string returns to this). The beads get lighter, the links get stiffer, and the spacing goes to zero. The limit of a chain in which $m$ and $a$ go to zero with $m/a$ and $\kappa a$ fixed is the **continuum limit**.

::: figure fig:weq-chain-limit {fig=m2-06-chain-limit width=0.85 interactive=weq-chain-to-string}
Beaded strings with 8, 16 and 48 beads on the same length, with the same total mass and the same tension, and the string at the bottom. Each row has the same pulse shape. Look at the straight lengths of cord between the beads: as the beads get closer, the broken line becomes the smooth curve of the string.
:::

## The second difference becomes a second derivative

Let the displacements of the beads lie on a smooth curve $y(x)$ at one time, so that $y_j = y(ja)$. The right side of @eq:weq-chain contains the [second difference]{.idx} $y_{j+1} - 2y_j + y_{j-1}$ of three neighbouring beads. M1 Chapter 1 met the same combination in time: the second difference of three positions, divided by $\Delta t^2$, gives the acceleration (@eq:second-difference). Here the step is in space. The [Taylor series]{.idx} of $y$ about $x = ja$ gives
$$ y(x \pm a) = y(x) \pm a\,y'(x) + \frac{a^2}{2}\,y''(x) \pm \frac{a^3}{6}\,y'''(x) + \frac{a^4}{24}\,y''''(x) \pm \dots $$
Add the two series and subtract $2y(x)$. The odd terms cancel, and
$$ y_{j+1} - 2y_j + y_{j-1} = a^2\,y''(x) + \frac{a^4}{12}\,y''''(x) + \dots $$ {#eq:weq-second-difference}
For a small spacing the first term is far larger than the rest. So the second difference is $a^2$ times the second derivative, which measures how the curve bends.

@fig:weq-second-difference shows what this means for the force. The middle of the chord of the outer two beads is at the height $(y_{j+1} + y_{j-1})/2$. The middle bead is above it by
$$ y_j - \frac{y_{j+1} + y_{j-1}}{2} = -\frac{1}{2}\,(y_{j+1} - 2y_j + y_{j-1}) . $$
So the net pull $\kappa(y_{j+1} - 2y_j + y_{j-1})$ of the two links always points from the bead toward the chord. On a straight piece of the chain the bead lies on the chord and feels no net pull, whatever the slope. Where the chain bends down, the bead is above the chord and is pulled down. Where it bends up, it is pulled up. A tight string feels a sideways force only where it is curved.

::: figure fig:weq-second-difference {fig=m2-06-second-difference width=1}
(a) Three neighbouring beads on a curve that bends down, and the chord of the outer two. The gap between the middle bead and the chord is minus one half of the second difference. (b) The pulls of the two neighbours on the middle bead, on a straight piece and on a piece that bends up. See where the net pull points.
:::

## The wave equation

The displacement of a string depends on two variables: the place $x$ along the string and the time $t$. We write it $y(x, t)$. Its rate of change with $t$ at a fixed $x$ is the [partial derivative]{.idx} $\partial y/\partial t$ (math3:N2). It is the sideways velocity of the piece of string at $x$, and $\partial^2 y/\partial t^2$ is its acceleration. The rate of change with $x$ at a fixed $t$ is $\partial y/\partial x$, the slope of the string in a snapshot. Then $\partial^2 y/\partial x^2$ measures how it bends.

::: derivation der:weq-continuum (From the chain to the wave equation)
Write @eq:weq-chain for the bead at $x = ja$, with $y_j(t) = y(x, t)$. Its acceleration is $\partial^2 y/\partial t^2$, and by @eq:weq-second-difference the second difference is $a^2\,\partial^2 y/\partial x^2$ plus terms in $a^4$ and higher. Divide both sides by $a$:
$$ \frac{m}{a}\,\frac{\partial^2 y}{\partial t^2} = \kappa a\,\left(\frac{\partial^2 y}{\partial x^2} + \frac{a^2}{12}\,\frac{\partial^4 y}{\partial x^4} + \dots\right) . $$
In the continuum limit $m/a = \mu$ and $\kappa a$ stay fixed, and the terms in $a^2$ and higher go to zero. What is left is
$$ \mu\,\frac{\partial^2 y}{\partial t^2} = \kappa a\,\frac{\partial^2 y}{\partial x^2} . $$
Divide by $\mu$, and call $v^2 = \kappa a/\mu = \kappa a^2/m$.
:::

::: lean der:weq-continuum
Lean checks the limit in this derivation for a function $y$ of $x$ with a derivative $y'$ at each point, where $y'$ has the derivative $y''$ at $x$. It shows that $(y(x + a) - 2y(x) + y(x - a))/a^2$ tends to $y''(x)$ as $a$ tends to $0$. This is the limit that the derivation takes from @eq:weq-second-difference. Lean uses the rule of l'Hôpital from Mathlib, and it needs no fourth derivative. The chain of beads and the step to $\mu$ and $\kappa a$ are not in Lean.
:::

::: definition def:weq-wave-equation (The wave equation)
The **wave equation** in one dimension is
$$ \frac{\partial^2 y}{\partial t^2} = v^2\,\frac{\partial^2 y}{\partial x^2} . $$ {#eq:weq-wave}
The constant $v$ is a speed. For the chain in its continuum limit, $v = a\sqrt{\kappa/m} = \sqrt{\kappa a/\mu}$.
:::

Check the units: $\partial^2 y/\partial t^2$ is in $\mathrm{m/s^2}$ and $\partial^2 y/\partial x^2$ in $1/\mathrm{m}$, so $v^2$ is in $\mathrm{m^2/s^2}$. @sec:weq-dalembert shows that $v$ is the speed at which every shape moves along the string. Read the equation as Newton's second law, piece by piece: the acceleration of each piece is proportional to the bending of the string at that piece. E1 Chapter 13 found the same equation for the electric field of a light wave (@eq:emw-wave-1d), with $z$ in the place of $x$ and $c$ in the place of $v$. The physics there is different, but the solutions are the same.

## The long-wave limit of the dispersion relation

Chapter 5 found that a harmonic wave of wave number $k$ moves on the chain with the angular frequency
$$ \omega = 2\sqrt{\frac{\kappa}{m}}\,\left|\sin\frac{ka}{2}\right| , $$
for $|k| \le \pi/a$. For a wavelength $\lambda = 2\pi/k$ that is many spacings long, $ka$ is small and $\sin(ka/2) \approx ka/2$. Then $\omega \approx a\sqrt{\kappa/m}\;k = vk$: the dispersion relation becomes a straight line through the origin. @sec:weq-harmonic shows that $\omega = vk$ is the dispersion relation of the wave equation, for every $k$. So the chain and the string agree for long waves, and only for long waves.

@fig:weq-chain-dispersion (a) shows how the curves of finer chains follow the line further. The speed of the crests on the chain is
$$ \frac{\omega}{k} = v\,\frac{\sin(ka/2)}{ka/2} \approx v\left(1 - \frac{(ka)^2}{24}\right) , $$ {#eq:weq-chain-speed}
where the last step uses $\sin u \approx u - u^3/6$ for small $u$. Waves on a chain are slower than waves on a string. For $\lambda = 10a$, $ka = 2\pi/10 = 0.628$, and the shortfall is $(0.628)^2/24 = 0.0164$, or 1.6 percent. For $\lambda = 20a$ it is four times less, 0.41 percent. A wave that spans ten beads or more already moves almost as on a string.

::: figure fig:weq-chain-dispersion {fig=m2-06-chain-dispersion width=1}
(a) The dispersion relation of chains with the spacings $a$, $a/2$ and $a/4$ and the same $v$, each up to the end of its range, and the line $\omega = vk$ of the string (dashed). (b) The speed $\omega/k$ of a harmonic wave on a chain, as a fraction of $v$, against $a/\lambda$. Look at how slowly the curve leaves 1.
:::

A pulse is a sum of harmonic waves of many wavelengths (Chapter 9 shows how). On a chain the short waves in it move more slowly than the long waves, so the pulse changes its shape as it runs. @fig:weq-chain-pulse shows the result. On the coarse chain the pulse gets lower and leaves a train of short wiggles behind it. On the fine chain it is almost the same as on the string. Chapter 10 treats this spreading, which is called [dispersion]{.idx}.

::: figure fig:weq-chain-pulse {fig=m2-06-chain-pulse width=1}
A smooth pulse of half-width $w$ after it has run a distance $10w$, on a coarse chain with the spacing $a = w$ and on a fine chain with $a = w/4$, computed bead by bead from @eq:weq-chain. The dashed curve is the same pulse on a string. Compare the height of each pulse with the dashed curve, and look behind the coarse pulse.
:::

::: simulation sim:weq-chain (The modes of a chain of N beads) {sim=chain}
The program `sims/M2/chain` finds the normal modes of a chain of $N$ beads with fixed ends. It takes the eigenvalues of the matrix of the chain by [Jacobi rotations]{.idx key="Jacobi rotation"}, and it agrees with the exact formula of Chapter 5 to $3 \times 10^{-14}$ of $\sqrt{\kappa/m}$. A string of the same length $L = (N + 1)a$, mass and tension has the modes $\omega_n = n\pi v/L$ (Chapter 8 derives them). For mode 1 the ratio of the chain to the string is 0.97450 for $N = 3$, 0.99660 for $N = 10$ and 0.99984 for $N = 50$. For mode 3 it is 0.78421, 0.96969 and 0.99858. The mode shapes of the chain are the sine shapes of the string, taken at the beads.
:::

@fig:weq-chain-sim draws these numbers. Mode $n$ has $n$ half wavelengths on the string, so $ka = n\pi/(N + 1)$, and @eq:weq-chain-speed predicts the ratio $1 - (n\pi/(N + 1))^2/24$. For $N = 10$ and $n = 1$ this is $1 - (\pi/11)^2/24 = 0.99660$, the value of the program. Mode 3 has three times the wave number, so its shortfall is nine times as large. The chain is a string for its long modes. Its short modes never reach the string: the highest mode of a chain stays near $2\sqrt{\kappa/m}$, while a string has modes of every frequency.

::: figure fig:weq-chain-sim {fig=m2-06-chain-sim width=0.65}
The frequencies of modes 1 and 3 of a chain of $N$ beads, as fractions of the frequencies of the same modes of the string, from `sims/M2/chain`. The dashed curves are @eq:weq-chain-speed with $ka = n\pi/(N + 1)$. See how much sooner mode 1 reaches the string value than mode 3.
:::

::: example ex:weq-crystal (Is a steel rod a string of atoms?)
The atoms of a steel rod are about $a = \qty{0.25}{nm}$ apart, and sound moves along the rod at about \qty{5.0}{km/s} (@sec:weq-string finds this value). (a) Find the wavelength of a sound of \qty{1000}{Hz} in the rod, and the shortfall of @eq:weq-chain-speed. (b) Find the frequency at which the wavelength is ten spacings, so that the chain is 1.6 percent slow.

*Solution.* (a) The wavelength is $\lambda = v/f = (\qty{5.0e3}{m/s})/(\qty{1000}{Hz}) = \qty{5.0}{m}$. Then $ka = 2\pi a/\lambda = 2\pi \times (\qty{0.25e-9}{m})/(\qty{5.0}{m}) = 3.1 \times 10^{-10}$, and the shortfall is $(ka)^2/24 = 4 \times 10^{-21}$. No measurement can see it. (b) The wavelength $10a = \qty{2.5}{nm}$ needs $f = v/\lambda = (\qty{5.0e3}{m/s})/(\qty{2.5e-9}{m}) = \qty{2.0e12}{Hz}$.

*Check.* Frequencies of $10^{12}$ hertz are those of the heat vibrations of the atoms of a solid. So the atoms matter for heat in a solid, and the continuum is a good model for every sound that we can hear.
:::

::: check chk:weq-continuum
1. A beaded cord has a bead every \qty{2.0}{cm}. Find the shortest wavelength for which a wave on it is within 1.6 percent of the speed on a smooth string with the same $\mu$ and $F_\mathrm{T}$. Is the wave on the beads faster or slower?
2. The curve $y = x^3$ passes through three beads at $x = 1 - a$, $1$ and $1 + a$. Find the second difference exactly, and compare it with $a^2 y''(1)$.
3. In the continuum limit the beads get lighter and the links get stiffer. Why does the speed $v = a\sqrt{\kappa/m}$ not go to zero or to infinity?
:::
