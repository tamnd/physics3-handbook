---
title: The states and the spring
---

We have all levels and all wave functions. What do they say about a thing that swings? A ball on a spring moves to and fro, it has turning points, and it is fast in the middle. This section looks for each of these in the states. Some you find, one is broken, and the motion itself seems to be missing.

## The first states

With the norm in front, the states are
$$ \psi_n(x) = \frac{1}{\sqrt{2^n\,n!\,\sqrt\pi\,x_0}}\;H_n\!\left(\frac{x}{x_0}\right)e^{-x^2/(2x_0^2)} . $$ {#eq:qho-states}
For $n = 0$ this is @eq:qho-psi0. The factor for all $n$ takes a longer calculation, and later in the chapter it comes out in one line. For $n = 1$ you can do it now.

::: example ex:qho-norm (The norm of the first step)
Let $\psi_1 = N\xi\,e^{-\xi^2/2}$ with $\xi = x/x_0$. Then
$$ 1 = \int_{-\infty}^{\infty}\psi_1^2\,\mathrm{d}x = N^2x_0\int_{-\infty}^{\infty}\xi^2e^{-\xi^2}\,\mathrm{d}\xi . $$
We know this integral from the lowest state. Its density is $e^{-\xi^2}/\sqrt\pi$, and the mean of $\xi^2$ in it is $\frac12$, by @eq:qho-psi0. So the integral is $\frac12\sqrt\pi$, and
$$ N = \sqrt{\frac{2}{\sqrt\pi\,x_0}} . $$
In @eq:qho-states you get for $n = 1$ the factor $1/\sqrt{2\sqrt\pi\,x_0}$ times $H_1 = 2\xi$. This is the same.
:::

Now look at the five lowest states in @fig:qho-states.

::: figure fig:qho-states {fig=q2-04-states width=1}
The five lowest states of a spring, each on a line at the height of its energy. (a) The wave functions. (b) The densities. The parabola is the potential energy, and where a line crosses it a ball of this energy would turn back.
:::

All the rules of @sec:sst-shape are there. The state $n$ has $n$ nodes, and even and odd states alternate. In the middle the potential energy is low and the waves are short. Near the ends the waves get longer, and the last bumps are the highest.

## Farther out than a ball

A ball with the energy $E_n$ turns back at the distance $A_n$ where all of its energy is in the spring, $\frac12m\omega^2A_n^2 = E_n$. So
$$ A_n = \sqrt{2n + 1}\;x_0 . $$ {#eq:qho-turning}
In the lowest state this is $x_0$ itself. In @fig:qho-states every wave runs on a little beyond the parabola. How often do you find the particle out there, in the shaded parts of @fig:qho-tails?

::: example ex:qho-outside (One time in six)
In the lowest state the chance to find the particle beyond its turning points is
$$ P_\mathrm{out} = 2\int_{x_0}^{\infty}\psi_0^2\,\mathrm{d}x = \frac{2}{\sqrt\pi}\int_1^{\infty}e^{-\xi^2}\,\mathrm{d}\xi = 1 - \operatorname{erf}(1) = 0.157 . $$
The function $\operatorname{erf}$, the error function, is the name for this integral of a Gaussian. Every table and every program has it. So in one measurement out of six the particle is in a place where a ball with the same energy cannot be.
:::

::: figure fig:qho-tails {fig=q2-04-tails width=1}
(a) The density $x_0\psi_0^2$ of the lowest state. The shaded parts lie beyond the turning points and hold 0.157 of the whole. (b) The chance to find the particle beyond the turning points, for the states from 0 to 20.
:::

Does such a particle have a negative kinetic energy? The question looks for a ball inside the wave. The energy $E_0$ belongs to the whole wave. A measurement that finds the particle at one sharp place gives it a new wave function, and with it a new energy.

In higher states the tails count for less, as panel (b) shows. For $n = 1$ the chance is 0.112, and for $n = 20$ it is 0.048. It falls slowly, by one half when $n$ grows by a factor of 8. For a swing that you can see it is far too small to notice.

## A high state looks like the spring

Take a photograph of a swinging ball at a random moment. Where is the ball? You will mostly find it near the ends, where it is slow.

::: derivation der:qho-classical (A photograph of a ball)
The ball moves as $x = A\sin\omega t$. Its speed at the place $x$ is $v = \omega\sqrt{A^2 - x^2}$. It spends the time $\mathrm{d}x/v$ in a short piece $\mathrm{d}x$. In one period $2\pi/\omega$ it passes twice. The chance to find it in the piece is the part of the time that it spends there:
$$ \frac{2\,\mathrm{d}x/v}{2\pi/\omega} = \frac{\mathrm{d}x}{\pi\sqrt{A^2 - x^2}} . $$
:::

So the ball has the density
$$ P(x) = \frac{1}{\pi\sqrt{A^2 - x^2}} . $$ {#eq:qho-classical}
The lowest state looks like the opposite of this. It is highest in the middle, where the ball is found least. Now look at the state $n = 20$ in @fig:qho-high. Its 21 bumps swing about the curve of the ball. Blur the picture a little, and the bumps melt into this curve.

::: figure fig:qho-high {fig=q2-04-high width=1}
The density of the state $n = 20$, in units of $1/x_0$ (solid), and the density of a ball with the same energy, @eq:qho-classical (dashed). The dotted lines are the turning points of the ball, at $\pm6.4\,x_0$.
:::

We can test it with a number. Find the chance for the middle half of the swing, $|x| < A/2$. For the ball it is $\frac13$. For $n = 20$ it is 0.344. In the lowest state it is 0.52.

What about a real spring? A gram that swings with $\qty{1}{Hz}$ and $\qty{1}{cm}$ to each side has the energy $\qty{2.0e-6}{J}$. This is $n \approx 3 \times 10^{27}$. In the middle its bumps would be $\pi x_0^2/A \approx \qty{5e-30}{m}$ apart. No photograph will ever show them, and the gram is found where @eq:qho-classical says.

## Nothing moves, until you add

One thing is still missing. The ball swings, and none of these states does. Each $\psi_n$ is stationary. Its phase turns, its density stands still for ever, even for $n = 20$. A particle with a sharp energy does not swing.

To see motion you must add states with different energies, as in @sec:sst-motion. Start with any sum $\Psi(x,0) = \sum c_n\psi_n(x)$. Each part gets its own phase factor $e^{-iE_nt/\hbar} = e^{-i(n + 1/2)\omega t}$. Now wait for one period of the ball, $T = 2\pi/\omega$. The factor is then
$$ e^{-2\pi in}\,e^{-i\pi} = -1 . $$
It is the same for all $n$. So
$$ \Psi(x, t + T) = -\Psi(x, t) . $$ {#eq:qho-return}
The sign does not show in the density. After one period every wave on a spring is back, whatever shape it had at the start. This explains the last part of @exr:sst-spring-steps. It also says something about the ball. A spring has the same period for small and for large swings, and here we see the reason in the levels: all steps are equal.

At half the period there is another surprise. There the factor is $-i$ for even $n$ and $+i$ for odd $n$. The even parts and the odd parts have changed their sign relative to each other, and that is a mirror. So $|\Psi|^2$ is the mirror image of the start. A packet that you let go on the right is on the left after half a period, as a ball would be.

This is the swing of the ball, and it lives in the sums. Is there a sum that swings and keeps its shape all the time? There is one, and later in the chapter you build it.

::: check chk:qho-states
1. The density of a state on a spring has six bumps. Find $n$, the energy and the turning points.
2. A friend says that in the state $n = 3$ the particle runs to and fro, and faster than in the state $n = 1$. What is wrong?
3. A packet starts on the right side of a spring, at rest. Where is it after a quarter, a half and a whole period? Which of the three answers hold for a packet of any shape?
:::
