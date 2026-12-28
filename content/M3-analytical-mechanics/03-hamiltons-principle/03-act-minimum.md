---
title: Stationary, not always least
---

Many books call Hamilton's principle the principle of least action. For the throw of @sec:act-action the name fits: every bend raised the action. Is the true path always the one of least action, or only a path where the action has no slope? This section finds the second-order change of the action, and meets a motion whose true path is a saddle.

## When the action is a minimum

Take one coordinate and the Lagrangian $\mathcal{L} = \tfrac12 m\dot q^2 - U(q)$. Bend the true path by $\eta$, with fixed ends. The first-order change is zero by @sec:act-principle. Expand $U$ to the second order in $\eta$, and the change of the action is

$$ S[q + \eta] - S[q] = \tfrac12\int_{t_1}^{t_2} \bigl(m\dot\eta^2 - U''(q)\,\eta^2\bigr)\,\mathrm{d}t , $$ {#eq:act-second-variation}

up to terms of the third order. The kinetic term is never negative. The potential term is negative wherever $U'' > 0$, at the bottom of a well.

A free particle has $U = 0$, and a ball in uniform gravity has $U = mgz$ with $U'' = 0$. For both, only the kinetic term is left, and @eq:act-second-variation is exact. Every bend raises the action, however long the path lasts. The straight line of a free particle and the parabola of a ball are true minima of the action.

## The oscillator past half a period

An oscillator has $U = \tfrac12 m\omega_0^2 x^2$, with $U'' = m\omega_0^2$ the same everywhere. Its Lagrangian is a quadratic, so @eq:act-second-variation is exact again, and it does not depend on which true path is bent. Take the bends $\eta = \varepsilon\sin(n\pi t/T)$, for $n = 1, 2, 3, \ldots$, over a path that lasts the time $T$. The integrals of $\sin^2$ and $\cos^2$ are both $T/2$, so

$$ \Delta S_n = \frac{m\varepsilon^2 T}{4}\Bigl(\frac{n^2\pi^2}{T^2} - \omega_0^2\Bigr) . $$ {#eq:act-osc-bend}

The bend $n$ raises the action if $T < n\pi/\omega_0$ and lowers it if $T > n\pi/\omega_0$. The bend $n = 1$ turns first, at $T = \pi/\omega_0$, which is half a period.

::: example ex:act-oscillator (An oscillator at a minimum and at a saddle)
*Problem.* A mass of \qty{1.0}{kg} on a spring has a period of \qty{2.0}{s}. Find $\Delta S_1$ and $\Delta S_2$ for bends of $\varepsilon = \qty{0.10}{m}$, over true paths that last \qty{0.8}{s} and \qty{1.2}{s}.

*Solution.* The angular frequency is $\omega_0 = 2\pi/\qty{2.0}{s} = \pi$ in $\mathrm{rad/s}$, and half a period is \qty{1.0}{s}. For $T = \qty{0.8}{s}$, @eq:act-osc-bend gives $\Delta S_1 = \qty{0.0111}{J.s}$ and $\Delta S_2 = \qty{0.104}{J.s}$. Both bends raise the action, and so do all the higher ones. For $T = \qty{1.2}{s}$ it gives $\Delta S_1 = \qty{-0.0090}{J.s}$ and $\Delta S_2 = \qty{0.053}{J.s}$.

*Check.* At \qty{0.8}{s} the path is shorter than half a period, and the action is a minimum. At \qty{1.2}{s} the first bend lowers it and the second raises it: the true path is a saddle. It is still stationary, since neither bend changes $S$ at the first order. The unit of $m\varepsilon^2/T$ is a joule second, as it should be.
:::

::: figure fig:act-second-variation {fig=m3-03-second-variation interactive=act-oscillator-focus width=0.8}
The change of the action of the oscillator of @ex:act-oscillator for the bends $n = 1$, $2$ and $3$, divided by $\varepsilon^2$. It is plotted against the time $T$ of the path, from @eq:act-osc-bend. The bend $n$ changes sign at $T = n\pi/\omega_0$, at 1, 2 and \qty{3}{s}. The dots mark the two paths of the example.
:::

Any bend with fixed ends is a sum of the sines $\sin(n\pi t/T)$, as in the Fourier series of M2, Chapter 8 (@sec:stw-fourier-series). The cross terms between two sines vanish in @eq:act-second-variation, so the change of the action is the sum of the $\Delta S_n$. A bend that mixes $n = 1$ and $n = 2$ at $T = \qty{1.2}{s}$ can raise $S$, lower it, or leave it the same, as in @fig:act-saddle. A saddle is stationary all the same, so the true path still obeys Lagrange's equations.

::: figure fig:act-saddle {fig=m3-03-saddle width=1}
The change of the action of the oscillator for the bend $\varepsilon_1\sin(\pi t/T) + \varepsilon_2\sin(2\pi t/T)$, as lines of equal change in the plane of $\varepsilon_1$ and $\varepsilon_2$. (a) For $T = \qty{0.8}{s}$ they are ellipses around a lowest point. (b) For $T = \qty{1.2}{s}$ they are hyperbolas around a saddle; the action falls along $\varepsilon_1$ and rises along $\varepsilon_2$.
:::

## The kinetic focus

Why does the minimum fail at half a period? Start the oscillator at $x = 0$ at $t = 0$ with any speed $v_0$. Its true path is $x = (v_0/\omega_0)\sin\omega_0 t$, and every one of these paths is back at $x = 0$ at $t = \pi/\omega_0$, whatever $v_0$ (@fig:act-focus). So the ends $x = 0$ at $t = 0$ and $x = 0$ at $t = \pi/\omega_0$ have a whole family of true paths between them. Along this family the action does not change at all, and $\Delta S_1 = 0$ there, as @eq:act-osc-bend says.

::: figure fig:act-focus {fig=m3-03-focus width=0.8}
True paths of the oscillator of @ex:act-oscillator, all leaving $x = 0$ at $t = 0$ with different speeds. They meet again at $x = 0$ after half a period, at $t = \qty{1.0}{s}$: this point is the kinetic focus of the start. A true path that ends before it is a minimum of the action; one that ends after it is a saddle.
:::

A point where true paths from the same start meet again is a **kinetic focus** of the start [@gray2007]. The rule is this. A true path is a minimum of the action if it ends before the first kinetic focus, and a saddle if it ends after it. In uniform gravity, two throws from one hand with different speeds never meet again at the same time. So the ball has no kinetic focus, and its paths are always minima. A pendulum of small swings has its first focus after half a period, as the oscillator does.

A globe shows the same thing with lengths. The shortest way between two cities runs along a great circle. All the great circles from London meet again at the point opposite London, in the ocean south-east of New Zealand. A great circle that runs past that point is still a straight line on the sphere, but a shorter way goes round the other side. The opposite point is the focus of the great circles.

So the principle is one of stationary action. The name least action is right for short paths, and for paths with no focus. It is wrong for an oscillator that runs longer than half a period, and for many other motions. The equations of motion do not care: they need only the first variation to be zero.

::: check chk:act-minimum
1. Use @eq:act-second-variation to show that a ball thrown straight up has a true path of least action for any time of flight.
2. A pendulum of length \qty{1.0}{m} makes small swings. After what time does its first kinetic focus come?
3. For the oscillator of @ex:act-oscillator with $T = \qty{1.5}{s}$, which bends $\sin(n\pi t/T)$ lower the action? Which do for $T = \qty{2.5}{s}$?
4. Two true paths of the oscillator leave $x = 0$ together at $t = 0$, one at \qty{0.2}{m/s} and one at \qty{0.5}{m/s}. When and where do they meet again?
:::
