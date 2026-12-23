---
title: Modes of a rod
---

Some profiles keep their shape while they cool. A rod whose temperature follows one smooth arch, from a cold end to a cold end, cools into a lower copy of the same arch. Such shapes are the modes of the rod, and the heat equation finds them for us. This section looks for them on a rod with both ends in ice water, and finds how fast each one dies.

## The product guess

Take a thin rod of length $L$, wrapped so that heat flows only along it, with both ends in ice water at \qty{0}{°C}. Its temperature $T(x, t)$ in degrees Celsius obeys the heat equation @eq:pde-heat,
$$ \frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2} , \qquad T(0, t) = T(L, t) = 0 . $$
A profile that keeps its shape is a fixed shape $X(x)$ times a factor $G(t)$ that changes only its height:
$$ T(x, t) = X(x)\,G(t) . $$ {#eq:sep-product}
Put this into the heat equation. The time derivative falls on $G$ and the space derivative on $X$, so $X G' = D X'' G$. Divide by $D X G$:
$$ \frac{G'(t)}{D\,G(t)} = \frac{X''(x)}{X(x)} . $$ {#eq:sep-split}
The left side depends only on $t$ and the right side only on $x$. Change $x$ with $t$ fixed, and the left side stays, so the right side cannot change either. Both sides therefore equal one constant, the separation constant. One partial differential equation has split into two ordinary ones, one for each variable. This is the method of separation of variables.

## The sign of the constant

The ends decide the constant. Call it $-k^2$, so that $X'' = -k^2 X$. If the constant were positive instead, $X$ would be a sum of $e^{kx}$ and $e^{-kx}$. Such a curve can cross zero at most once, so it cannot vanish at both ends unless it vanishes everywhere. A zero constant gives a straight line, and the only line through zero at both ends is $X = 0$ (@fig:sep-sign). A negative constant gives $X = A\sin kx + B\cos kx$. The end $x = 0$ needs $B = 0$, and the end $x = L$ needs $\sin kL = 0$, so
$$ k = \frac{n\pi}{L} , \qquad X_n(x) = \sin\frac{n\pi x}{L} , \qquad n = 1, 2, 3, \dots $$ {#eq:sep-modes}
Mode $n$ has $n$ half-waves on the rod, like the modes of a string in M2, Chapter 8.

::: figure fig:sep-sign {fig=f4-07-sign width=1}
Which shapes can vanish at both ends of the rod? (a) A positive separation constant gives sums of $e^{kx}$ and $e^{-kx}$; each of the curves shown crosses zero at most once. (b) A zero constant gives straight lines, and only the line $X = 0$ passes through both ends. (c) A negative constant gives sines, and $\sin(n\pi x/L)$ fits for $n = 1$ (accent), $2$ and $3$.
:::

## Modes and their rates

The time equation is now $G' = -D k^2 G$, so $G = e^{-\lambda t}$ with $\lambda = Dk^2$. Each mode is thus a shape that fades as an exponential:
$$ T_n(x, t) = \sin\frac{n\pi x}{L}\;e^{-\lambda_n t} , \qquad \lambda_n = D\left(\frac{n\pi}{L}\right)^2 . $$ {#eq:sep-rates}
The number $\lambda_n$ is the **decay rate of a mode**. Its inverse $\tau_n = 1/\lambda_n = L^2/(n^2\pi^2 D)$ is the time in which the mode falls by the factor $e$. You can check by differentiation that each $T_n$ solves the heat equation and is zero at both ends.

Why does the second mode die four times as fast as the first? Chapter 6 showed that each point warms or cools at a rate in proportion to the curvature there. For a sine, the curvature at each point is $-k^2$ times its height. So each point falls at a rate in proportion to its own height, and the shape stays. Mode 2 has half the wavelength of mode 1, so for the same height its curvature is four times larger. The decay rates grow as $n^2$, as in @fig:sep-modes.

::: figure fig:sep-modes {fig=f4-07-modes width=1}
The first four modes of a rod \qty{30}{cm} long with both ends at \qty{0}{°C}. (a) The shapes $\sin(n\pi x/L)$ for $n = 1$ (accent), $2$, $3$ and $4$. (b) The height $e^{-t/\tau_n}$ of each mode on a log scale against the time, for aluminium. The lines fall with the slopes $1/\tau_n$, in the ratios $1 : 4 : 9 : 16$, and the first mode takes \qty{93.1}{s} to fall by $e$.
:::

::: example ex:sep-aluminium (The slowest mode of an aluminium rod)
An aluminium rod \qty{30}{cm} long has both ends in ice water. Aluminium has $k = \qty{237}{W/(m.K)}$, $\rho = \qty{2700}{kg/m^3}$ and $c_p = \qty{897}{J/(kg.K)}$. How long does its first mode take to fall by the factor $e$, and how long do the second and third modes take?

*Estimate.* By the scaling of Chapter 6 the time is near $L^2/D$. The diffusivity is $D = k/(\rho c_p)$, so this is about \qty{1000}{s}.

*Solution.* The diffusivity is $D = \qty{237}{W/(m.K)}/(\qty{2700}{kg/m^3}\times\qty{897}{J/(kg.K)}) = \qty{9.79e-5}{m^2/s}$. By @eq:sep-rates,
$$ \tau_1 = \frac{L^2}{\pi^2 D} = \frac{(\qty{0.30}{m})^2}{\pi^2\times\qty{9.79e-5}{m^2/s}} = \qty{93.145}{s} . $$
The second mode takes $\tau_1/4 = \qty{23.286}{s}$ and the third $\tau_1/9 = \qty{10.349}{s}$.

*Check.* The unit of $\unit{m^2}/(\unit{m^2/s})$ is the second. The estimate $L^2/D = \qty{919}{s}$ is ten times too long, because the first mode has the wavelength $2L$, not $L$, and its curvature carries the factor $\pi^2$. A copper rod, with $D = \qty{1.16e-4}{m^2/s}$, would take \qty{78.6}{s}.
:::

## Sums of modes

The heat equation is linear, and the ends are at zero. So a sum of solutions that vanish at the ends is again such a solution, and every sum of modes solves the problem:
$$ T(x, t) = \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L}\;e^{-\lambda_n t} . $$ {#eq:sep-general}
The weights $b_n$ are set by the start, since at $t = 0$ the sum is $\sum b_n \sin(n\pi x/L)$. @sec:sep-series shows how to find them for any starting profile.

Each term fades at its own rate, so the shape of the sum changes even though no single mode does. @fig:sep-mix starts the aluminium rod with three modes, with the weights \qty{20}{K}, \qty{8}{K} and \qty{5}{K} for the modes 1, 3 and 5. After \qty{5}{s} the fifth mode has fallen to a quarter, and after \qty{20}{s} it has gone. After a minute the third mode keeps less than half a per cent of its weight, while the first still keeps more than half. A sum of modes thus ends as its first mode, whatever the start, unless the start has no first mode at all.

::: figure fig:sep-mix {fig=f4-07-mix width=1 interactive=sep-modes}
A profile as a sum of modes on the aluminium rod of @ex:sep-aluminium. (a) The start, with the weights \qty{20}{K}, \qty{8}{K} and \qty{5}{K} for the modes 1, 3 and 5 (dashed). The profile after \qty{5}{s} (accent), \qty{20}{s} and \qty{60}{s}. (b) The height of each mode after \qty{5}{s}: \qty{18.95}{K}, \qty{4.93}{K} and \qty{1.31}{K}. The short modes fade first. In the moving figure, five sliders set the weights of the first five modes, and one sets the time from \qty{0}{s} to \qty{120}{s}.
:::

::: check chk:sep-modes
1. Show that $T = e^{-\lambda t}\sin(2\pi x/L)$ solves the heat equation for $\lambda = 4\pi^2 D/L^2$. Where is it zero at every time?
2. A rod has $\tau_1 = \qty{60}{s}$. How long does its fourth mode take to fall by the factor $e$?
3. A rod twice as long, of the same metal, has both ends in ice water. By what factor is its slowest mode slower?
:::
