---
title: Normal modes
---

Hold a drawing of the two blocks and their three springs in front of a mirror. The blocks change places, and you see the same system again. A system with such a symmetry, like @mod:cpl-two-masses, lets us guess its simplest motions. We look for motions that stay the same in the mirror, or that change only their sign. There are two of them, and every other motion of the system is built from these two.

## Two motions with one frequency

*Mode 1: the blocks move together.* Let both blocks start with the same displacement, and both at rest. Then $x_1 = x_2$ at the start, and the coupling spring keeps its length. Each block feels only the force $-kx$ of its outer spring, so each block moves as an oscillator of @eq:oscillator with the same start. The two motions stay equal for all time:
$$ x_1 = x_2 = A\cos(\omega_1 t - \varphi_1), \qquad \omega_1 = \sqrt{\frac{k}{m}}. $$ {#eq:cpl-mode-1}

*Mode 2: the blocks move in opposite directions.* Let the blocks start with $x_2 = -x_1$. The centre of the coupling spring then stays at rest, by symmetry, and each half of the spring acts as a spring with one end fixed. Two halves in series give the constant $k_\mathrm{c}$, so by @eq:springs-series each half has the constant $2k_\mathrm{c}$. Block 1 feels $-kx_1 - 2k_\mathrm{c}x_1$. Block 2 moves as the mirror image of block 1, so $x_2 = -x_1$ for all time:
$$ x_1 = -x_2 = A\cos(\omega_2 t - \varphi_2), \qquad \omega_2 = \sqrt{\frac{k + 2k_\mathrm{c}}{m}}. $$ {#eq:cpl-mode-2}

The same result comes from @eq:cpl-equations. Put $x_2 = -x_1$ in the first equation: $m\ddot x_1 = -kx_1 - 2k_\mathrm{c}x_1$. The second equation then gives the same thing with the opposite sign. Mode 2 has the higher frequency, because the coupling spring adds to the restoring force on each block. @fig:cpl-mode-arrows draws the two modes.

::: definition def:cpl-normal-mode (Normal mode)
A **normal mode** of a system of coupled oscillators is a motion in which every part oscillates with the same angular frequency and the same phase constant, up to a sign. The ratio of the displacements stays constant during the motion. The angular frequency $\omega_n$ of mode $n$ is the [normal frequency]{.idx} of that mode.
:::

::: figure fig:cpl-mode-arrows {fig=m2-04-mode-arrows width=1}
The two normal modes of two blocks and three springs. In mode 1 (top), the blocks move together, and the coupling spring keeps its length. In mode 2 (bottom), they move in opposite directions, and the centre of the coupling spring, marked by a dot, stays at rest. The arrows show the displacements at one instant; half a period later they point the other way.
:::

In a normal mode the system acts as one oscillator. Each block goes through equilibrium at the same instants as the other block, and reaches its largest displacement at the same instants. So nothing changes from one swing to the next. In mode 1 the ratio $x_2/x_1$ is $+1$, and in mode 2 it is $-1$.

::: example ex:cpl-modes (Two blocks of 0.5 kg)
Two blocks of $m = \qty{0.50}{kg}$ are joined by outer springs of $k = \qty{50}{N/m}$ and a coupling spring of $k_\mathrm{c} = \qty{10}{N/m}$. Find the normal frequencies and the periods of the two modes.

Mode 1 has $\omega_1 = \sqrt{k/m} = \qty{10.0}{rad/s}$, so $f_1 = \omega_1/(2\pi) = \qty{1.59}{Hz}$ and $T_1 = 2\pi/\omega_1 = \qty{0.628}{s}$. Mode 2 has $\omega_2 = \sqrt{(k + 2k_\mathrm{c})/m} = \sqrt{(\qty{70}{N/m})/(\qty{0.50}{kg})} = \qty{11.8}{rad/s}$, so $f_2 = \qty{1.88}{Hz}$ and $T_2 = \qty{0.531}{s}$. The coupling raises the frequency of mode 2 by \qty{18}{\%}, and it does not change mode 1.
:::

@fig:cpl-mode-traces shows $x_1$ and $x_2$ against time for the blocks of @ex:cpl-modes in each mode. In mode 1 the two traces are the same curve. In mode 2 one trace is the other one upside down, and the period is shorter.

::: figure fig:cpl-mode-traces {fig=m2-04-mode-traces width=1 interactive=cpl-modes}
The displacements $x_1$ (top) and $x_2$ (bottom) of the blocks of @ex:cpl-modes against time, for 3 s. (a) Mode 1, with the amplitude \qty{2}{cm}. (b) Mode 2, with the same amplitude. Count the swings of the two modes in the same time.
:::

::: check chk:cpl-mode-ratio
For the outer springs of @ex:cpl-modes, find the constant $k_\mathrm{c}$ of the coupling spring that makes $\omega_2 = 2\omega_1$.
:::

## Normal coordinates

The two modes suggest new variables. In mode 1 the difference $x_1 - x_2$ stays zero, and in mode 2 the sum $x_1 + x_2$ stays zero. So add and subtract the two equations of @eq:cpl-equations.

::: derivation der:cpl-normal-coordinates (The equations of the normal coordinates)
Add the two equations of @eq:cpl-equations. The coupling terms cancel:
$$ m(\ddot x_1 + \ddot x_2) = -k(x_1 + x_2). $$
Subtract the second equation from the first. The coupling terms add:
$$ m(\ddot x_1 - \ddot x_2) = -k(x_1 - x_2) + 2k_\mathrm{c}(x_2 - x_1) = -(k + 2k_\mathrm{c})(x_1 - x_2). $$
With $q_1 = x_1 + x_2$ and $q_2 = x_1 - x_2$, these are two equations that do not depend on each other:
$$ m\ddot q_1 = -kq_1, \qquad m\ddot q_2 = -(k + 2k_\mathrm{c})\,q_2. $$ {#eq:cpl-normal-equations}
:::

::: definition def:cpl-normal-coordinate (Normal coordinates)
The **normal coordinates** of a system of coupled oscillators are combinations of the displacements such that the equation of motion of each one contains only that one. For two equal blocks they are
$$ q_1 = x_1 + x_2, \qquad q_2 = x_1 - x_2 . $$ {#eq:cpl-normal-coordinates}
Each normal coordinate moves as a simple harmonic oscillator, with the frequency of its mode.
:::

Each equation of @eq:cpl-normal-equations is @eq:oscillator again, so Chapter 1 solves it:
$$ q_1 = C_1\cos(\omega_1 t - \varphi_1), \qquad q_2 = C_2\cos(\omega_2 t - \varphi_2). $$
Solve @eq:cpl-normal-coordinates for the displacements, and you get the general motion of the two blocks:
$$ x_1 = \tfrac12(q_1 + q_2), \qquad x_2 = \tfrac12(q_1 - q_2). $$ {#eq:cpl-general}
The four constants $C_1$, $C_2$, $\varphi_1$ and $\varphi_2$ come from the four values $x_1(0)$, $x_2(0)$, $\dot x_1(0)$ and $\dot x_2(0)$. Each motion of the system is a sum of the two normal modes. A pure mode 1 has $C_2 = 0$, and a pure mode 2 has $C_1 = 0$.

For example, let block 1 start at \qty{2}{cm} and block 2 at zero, both at rest. Then $q_1(0) = q_2(0) = \qty{2}{cm}$, and both velocities are zero, so $\varphi_1 = \varphi_2 = 0$. @eq:cpl-general gives
$$ x_1 = (\qty{1}{cm})(\cos\omega_1 t + \cos\omega_2 t), \qquad x_2 = (\qty{1}{cm})(\cos\omega_1 t - \cos\omega_2 t). $$
This start excites both modes with the same amplitude. @sec:cpl-beats follows the motion that this sum gives.

::: check chk:cpl-pure-start
Both blocks start at rest. Which of these starts gives a pure normal mode? For the others, find $q_1(0)$ and $q_2(0)$. (a) $x_1 = x_2 = \qty{1}{cm}$. (b) $x_1 = \qty{1}{cm}$, $x_2 = \qty{-1}{cm}$. (c) $x_1 = \qty{1.0}{cm}$, $x_2 = \qty{0.5}{cm}$.
:::

## The plane of the two displacements

A motion of the two blocks is a path of the point $(x_1, x_2)$ in a plane, the [configuration space]{.idx} of the system. In this plane, mode 1 moves the point on the line $x_2 = x_1$, and mode 2 moves it on the line $x_2 = -x_1$. These two lines are the axes of the normal coordinates. They are the axes $x_1$ and $x_2$ turned by $45^\circ$ (@fig:cpl-normal-axes). The distance of the point along the axis of mode 1 is $(x_1 + x_2)/\sqrt2 = q_1/\sqrt2$. So the normal coordinates are the coordinates along the turned axes, multiplied by $\sqrt2$.

::: figure fig:cpl-normal-axes {fig=m2-04-normal-axes width=0.8}
The plane of the displacements $x_1$ and $x_2$. The axes of the normal coordinates are the two diagonals. A point $P$ has the coordinates $(x_1, x_2)$ on the first axes, and $(q_1/\sqrt2, q_2/\sqrt2)$ on the turned axes.
:::

@fig:cpl-config-space draws the path of the point for the start of the last example. The point moves on a curve that fills a square with its sides along the diagonals. Along the axis of mode 1 it oscillates with $\omega_1$, and along the axis of mode 2 with $\omega_2$. The curve is a [Lissajous figure]{.idx}. It never closes on itself, unless $\omega_2/\omega_1$ is a ratio of whole numbers.

::: figure fig:cpl-config-space {fig=m2-04-config-space width=1 interactive=cpl-config-space}
The path of the point $(x_1, x_2)$ for the blocks of @ex:cpl-modes, when block 1 starts at \qty{2}{cm} and block 2 at zero, both at rest. (a) The first \qty{1.7}{s}: the point leaves the axis $x_1$ and turns toward the axis $x_2$. (b) The first \qty{20}{s}: the path fills the square $|q_1| \le \qty{2}{cm}$, $|q_2| \le \qty{2}{cm}$, with its corners on the axes.
:::

## The energy of the modes

The energy of the blocks is the kinetic energy of both blocks and the potential energy of the three springs. In the normal coordinates it splits into two parts, one for each mode.

::: derivation der:cpl-mode-energy (The energy is the sum of the mode energies)
The energy of the system is
$$ E = \tfrac12 m\dot x_1^2 + \tfrac12 m\dot x_2^2 + \tfrac12 kx_1^2 + \tfrac12 kx_2^2 + \tfrac12 k_\mathrm{c}(x_2 - x_1)^2 . $$
From @eq:cpl-general, $x_1^2 + x_2^2 = \tfrac12(q_1^2 + q_2^2)$, and in the same way $\dot x_1^2 + \dot x_2^2 = \tfrac12(\dot q_1^2 + \dot q_2^2)$. Also $(x_2 - x_1)^2 = q_2^2$. So
$$ E = \underbrace{\tfrac14 m\dot q_1^2 + \tfrac14 kq_1^2}_{E_{q_1}} + \underbrace{\tfrac14 m\dot q_2^2 + \tfrac14 (k + 2k_\mathrm{c})\,q_2^2}_{E_{q_2}} . $$ {#eq:cpl-mode-energy}
:::

::: lean der:cpl-mode-energy
Lean checks @eq:cpl-mode-energy for all real $m$, $k$ and $k_\mathrm{c}$, all positions $x_1$ and $x_2$ and all velocities $\dot x_1$ and $\dot x_2$, with $q_1 = x_1 + x_2$ and $q_2 = x_1 - x_2$. It needs no equation of motion, because the two sides are equal for all values.
:::

There is no term with the product $q_1 q_2$. Each part has the form of the energy of one oscillator, with the mass $m/2$ and the spring constant $k/2$ or $(k + 2k_\mathrm{c})/2$. By @eq:cpl-normal-equations each part is constant in time. So the energy of each mode stays constant, and no energy passes from one mode to the other. Energy can still pass from one block to the other, because the energy of each block is not constant. This difference is the core of @sec:cpl-beats.
