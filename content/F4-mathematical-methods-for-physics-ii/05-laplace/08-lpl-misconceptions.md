---
title: Misconceptions
---

Why does the Laplace transform mislead so often? It looks like the Fourier transform, and it turns calculus into algebra so smoothly that the starts and the limits slip from view. Six common wrong ideas grow from this, and each one below comes with the section or the lab that answers it.

::: misconception mis:lpl-fourier-renamed (The Laplace transform is the Fourier transform with a new letter)
The weight $e^{-st}$ has a real part $\sigma$ that makes the signal decay, and the integral starts at $t = 0$ (@sec:lpl-transform). So the integral converges for $e^{t}$ and for the step, where the Fourier integral does not. The value $F(i\omega)$ on the imaginary axis is the Fourier transform only for a signal that starts at $0$ with its poles on the left.
:::

::: misconception mis:lpl-starts-ignored (The starting values do not matter)
Each derivative brings its starting value into the transform, as $sF - f(0)$ (@sec:lpl-derivatives). The capacitor that started at \qty{1.0}{V} in @ex:lpl-rc-charge charged along another curve than an empty one. In a circuit the start is a source, $v_0/s$ beside the capacitor (@sec:lpl-circuits). The transfer function assumes a system at rest, and the starts must be added on top.
:::

::: misconception mis:lpl-left-grows (A pole on the left side gives a growing response)
A pole at $p$ gives the mode $e^{pt}$, which grows only if $\operatorname{Re}p > 0$ (@sec:lpl-partial-fractions). A pole on the left, such as $-1000 \pm 3000i$, gives a ring that fades as $e^{-1000t}$. The negative sign in the pole is a decay rate, not a growth. The stick of @ex:lpl-unstable grows because its pole is at $+2$, on the right.
:::

::: misconception mis:lpl-zero-no-response (A system with a zero at $s = 0$ has no response)
A zero at $s = 0$ makes $H(0) = 0$, so the response to a steady input ends at zero (@sec:lpl-transfer). It says nothing about the response on the way. The resistor of the circuit of the opening has such a zero, and its voltage peaks at \qty{2.09}{V} before it returns to zero (@fig:lpl-step).
:::

::: misconception mis:lpl-final-always (The final value rule holds for every system)
The rule $\lim_{t \to \infty}y = \lim_{s \to 0}sY$ needs a limit to exist, so all the poles of $sY$ must lie on the left (@sec:lpl-transfer). For the stick of @ex:lpl-unstable it gives a steady tilt against the push, while the true tilt grows without end. For poles on the imaginary axis, as in the loop with $R = 0$ of @sec:lpl-circuits, the response rings for ever and has no final value.
:::

::: misconception mis:lpl-input-dependent (The transfer function depends on the input)
$H(s)$ is the ratio $Y/X$ for a system at rest, and it is fixed by the coefficients of the equation (@sec:lpl-transfer). A step, a pulse and a kick all give the same $H$; only $X$ changes. The lab reads the poles of $H$ from one step (@sec:lpl-rlc-lab), and @ex:lpl-rc-pulse uses them again for a pulse.
:::
