---
title: Delays and pulses
---

A switch that closes at $t = 0$ is easy to transform. What if it closes a millisecond later, or opens again soon after? Many real inputs are pulses, pushes that start late and stop. This section finds the transform of a delay, and with it the transform of any pulse. It then derives the convolution rule that @sec:lpl-transfer used.

## The shift in time

Delay a signal $f(t)$ by the time $d > 0$. The delayed signal is $f(t - d)\,\Theta(t - d)$: it is zero until $t = d$, and then it repeats $f$ from its start. Put $u = t - d$ in @eq:lpl-definition. The integral now starts at $u = 0$, and the weight $e^{-st}$ becomes $e^{-sd}\,e^{-su}$. So
$$ \mathcal{L}\{f(t - d)\,\Theta(t - d)\} = e^{-sd}\,F(s) , \qquad d \ge 0 . $$ {#eq:lpl-t-shift}
A delay in time is a factor in $s$. In @eq:lpl-s-shift it was the other way round: a factor $e^{-at}$ in time was a shift in $s$. The factor $e^{-sd}$ has no poles, so a delay keeps the poles and the modes of a signal. It moves only the moment at which the signal starts.

The simplest delayed signal is the step that switches on at $t = d$, with the transform $e^{-sd}/s$. A square pulse of the height $V_0$ from $t = d$ to $t = d + T$ is the difference of two steps. One switches on at $d$, and the other switches on at $d + T$ and cancels the first (@fig:lpl-delay). So
$$ \mathcal{L}\bigl\{V_0\bigl[\Theta(t - d) - \Theta(t - d - T)\bigr]\bigr\} = V_0\,\frac{e^{-sd} - e^{-s(d + T)}}{s} . $$ {#eq:lpl-pulse}
Let the pulse grow narrow with its area $V_0 T$ held fixed. Then $(1 - e^{-sT})/s \to T$, and the transform goes to $V_0 T\,e^{-sd}$. That is the transform of the kick $V_0 T\,\delta(t - d)$ of Chapter 4.

::: figure fig:lpl-delay {fig=f4-05-delay width=1}
Delays in time. (a) A signal $f(t)$ (ink) and the same signal delayed by $d = 2$ (accent). Its transform gains the factor $e^{-sd}$. (b) A square pulse of the height $1$ from $t = 1$ to $t = 3$ (accent). It is the step switched on at $t = 1$ (solid) minus the step switched on at $t = 3$ (dashed).
:::

## Convolution becomes a product

@sec:lpl-transfer used $Y = HX$ for a system at rest, and Chapter 4 wrote the same output as a convolution in time. Why do the two agree? For signals that start at $t = 0$, the convolution of @eq:dlt-convolution reads
$$ (h * x)(t) = \int_0^t h(t - u)\,x(u)\,\mathrm{d}u . $$
Read it as a sum of delayed kicks. The input during $\mathrm{d}u$ near the time $u$ is a kick of the size $x(u)\,\mathrm{d}u$ at $t = u$. The system answers it with $h(t - u)\,\Theta(t - u)$ times that size. By @eq:lpl-t-shift, the transform of this answer is $e^{-su}\,H(s)\,x(u)\,\mathrm{d}u$. Add the answers to all the kicks:
$$ \mathcal{L}\{h * x\} = H(s)\int_0^\infty x(u)\,e^{-su}\,\mathrm{d}u = H(s)\,X(s) . $$ {#eq:lpl-convolution}
This is the convolution rule, the bottom row of @fig:lpl-block. Written out in full, the step swaps the order of the integrals over $t$ and $u$. That is allowed where both transforms converge, to the right of the poles of $H$ and of $X$. @fig:lpl-convolution builds the response of an RC circuit to a pulse from five kicks.

For the RC circuit, $h = e^{-t/\tau}/\tau$ and $H = 1/(1 + \tau s)$. A unit step has $X = 1/s$, so $Y = 1/\bigl(s(1 + \tau s)\bigr) = 1/s - 1/(s + 1/\tau)$, and $y = 1 - e^{-t/\tau}$. The integral $\int_0^t e^{-(t - u)/\tau}\,\mathrm{d}u/\tau$ gives the same, with more work. The product is simpler, and that is why engineers work in $s$.

::: figure fig:lpl-convolution {fig=f4-05-convolution width=1}
Convolution as a sum of delayed kicks, for the RC circuit with $\tau = \qty{1.0}{ms}$. (a) A pulse of \qty{5.0}{V} from \qty{1}{ms} to \qty{2}{ms}, cut into five slices of \qty{0.2}{ms}. (b) Each slice acts as a kick at its centre, and the circuit answers each with a delayed decay (thin). The sum of the five decays (dashed) follows the exact response (accent).
:::

How does a real circuit answer a pulse? The shift rule and the product give the answer in a few lines.

::: example ex:lpl-rc-pulse (A pulse on an RC circuit)
A capacitor of \qty{1.0}{\mu F} sits behind a resistor of \qty{1.0}{k\Omega}, so $\tau = RC = \qty{1.0}{ms}$. It starts empty. A source gives a pulse of \qty{5.0}{V} that starts at $d = \qty{1.0}{ms}$ and lasts $T = \qty{1.0}{ms}$. Find the voltage on the capacitor, its peak, and its value \qty{1.0}{ms} after the pulse ends.

*Estimate.* In one time constant a capacitor charges to about two thirds of the source, near \qty{3}{V}. After the pulse it discharges through the resistor. In one more time constant it loses about two thirds again, so expect about \qty{1}{V} at $t = \qty{3}{ms}$.

*Solution.* The circuit at rest has $H = 1/(1 + \tau s)$, and the input is @eq:lpl-pulse with $V_0 = \qty{5.0}{V}$. So
$$ V_C(s) = V_0\,\frac{e^{-sd} - e^{-s(d + T)}}{s\,(1 + \tau s)} . $$
Without the factors $e^{-sd}$ and $e^{-s(d + T)}$, the fraction $V_0/\bigl(s(1 + \tau s)\bigr)$ is the charge of an empty capacitor, $V_0(1 - e^{-t/\tau})$, from @eq:lpl-rc with $v_0 = 0$. Each factor delays it, by @eq:lpl-t-shift:
$$ v_C = V_0\bigl(1 - e^{-(t - d)/\tau}\bigr)\Theta(t - d) - V_0\bigl(1 - e^{-(t - d - T)/\tau}\bigr)\Theta(t - d - T) . $$ {#eq:lpl-rc-pulse}
The voltage rises while the pulse lasts and falls after it, so it peaks when the pulse ends, at $t = \qty{2.0}{ms}$. There $v_C = 5(1 - e^{-1}) = \qty{3.1606}{V}$. After the pulse the two terms combine to $V_0(e^{T/\tau} - 1)\,e^{-(t - d)/\tau}$, a pure decay. So at $t = \qty{3.0}{ms}$, $v_C = 3.1606\,e^{-1} = \qty{1.1627}{V}$.

*Check.* The estimate of \qty{1}{V} was close. Before $t = d$ both terms vanish, so the capacitor stays empty until the pulse arrives. The decay at $t = d + T$ gives $5(e - 1)e^{-1} = 5(1 - e^{-1})$, the same peak, so $v_C$ has no jump. At $s = 0$, @eq:lpl-definition gives the area under a signal. So the area under $v_C$ is $V_C(0) = H(0)\,V_0 T$, the area of the pulse, as $H(0) = 1$.
:::

@fig:lpl-pulse draws the two shifted step responses and their difference. The same two lines serve any pulse. A pulse much longer than $\tau$ lets the capacitor fill to \qty{5}{V} before it empties. A pulse much shorter than $\tau$ acts as a kick, and the response is $V_0 T$ times the delayed impulse response.

::: figure fig:lpl-pulse {fig=f4-05-pulse width=1 interactive=pulse}
A pulse of \qty{5.0}{V} from \qty{1}{ms} to \qty{2}{ms} on the RC circuit of @ex:lpl-rc-pulse, with $\tau = \qty{1.0}{ms}$. (a) The input pulse. (b) The step response switched on at $d$ (dashed, above), the negative step response switched on at $d + T$ (dashed, below) and their sum $v_C$ (accent). It peaks at \qty{3.16}{V} when the pulse ends and falls to \qty{1.16}{V} a millisecond later. In the moving figure, the sliders set the delay $d$ and the length $T$ of the pulse, and the response is the difference of the two shifted steps.
:::

::: check chk:lpl-shifts
1. Find the transform of $e^{-2(t - 3)}\,\Theta(t - 3)$, and the signal whose transform is $e^{-2s}/s^2$.
2. A pulse of \qty{2}{V} lasts from $t = 0$ to $t = \qty{4}{s}$. Write its transform.
3. Use @eq:lpl-convolution to find $\Theta * \Theta$, the convolution of the unit step with itself.
:::
