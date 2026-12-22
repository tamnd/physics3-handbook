---
title: Power and the width of a resonance
---

Turn the dial of an old radio, and one station comes in loud while its neighbours stay silent. How sharply can an oscillator pick its frequency? To give the sharpness a number, we follow the energy. A driven oscillator in its steady state neither gains nor loses energy over a cycle. Whatever the drive puts in, the drag takes out. In this section we find how much that is, and from it the width of the resonance.

## The mean power

::: derivation der:rsn-mean-power (The mean power of the drive)
The drive does work at the rate $P = Fv$. In the steady state $x = A\cos(\omega t - \delta)$, so $v = -\omega A\sin(\omega t - \delta)$. Expand the sine of the difference:
$$ P = -F_0\omega A\cos\omega t\left(\sin\omega t\cos\delta - \cos\omega t\sin\delta\right) . $$
Over a period the mean of $\cos\omega t\sin\omega t$ is 0 and the mean of $\cos^2\omega t$ is $\tfrac12$, so
$$ \langle P\rangle = \tfrac12F_0\omega A\sin\delta . $$ {#eq:rsn-power-lag}
Only the part of the motion that is a quarter cycle behind the force, in step with the velocity, takes energy from the drive. The part in step with the force takes energy in one half of the cycle and gives it back in the other. Below and above resonance $\sin\delta$ is small, and the drive mostly pushes the spring or the mass to and fro without doing net work.

In @fig:rsn-phasor the drag side of the triangle is $\gamma\omega A$ and the force side is $F_0/m$, so $\sin\delta = m\gamma\omega A/F_0$. Then @eq:rsn-power-lag becomes $\langle P\rangle = \tfrac12m\gamma\omega^2A^2 = \tfrac12b\omega^2A^2$. This is the mean of $bv^2$, the rate at which the drag turns energy into heat (@eq:dmp-energy-rate). The power in equals the power out, as it must. With $A$ from @eq:rsn-amplitude,
$$ \langle P\rangle = \frac{F_0^2}{2m}\,\frac{\gamma\omega^2}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} . $$ {#eq:rsn-power}
:::

::: lean der:rsn-mean-power
Lean checks this derivation for $\gamma \ne 0$, $\omega \ne 0$ and $m \ne 0$, and for any $F_0$ and $\omega_0$. It takes the steady state $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$, with $\tilde{x}$ from @eq:rsn-complex-amplitude, and the power $F_0\cos\omega t\,\dot x$. With the integral of Mathlib over one period from any start $t_0$, it shows that the mean power is @eq:rsn-power. Lean also checks @der:rsn-half-power for $\gamma > 0$ and $\omega_0 \ne 0$. It shows that the two $\omega_\pm$ of @eq:rsn-half-power are positive, that $\omega_+$ is a root of $\omega^2 - \gamma\omega - \omega_0^2 = 0$ and $\omega_-$ a root of $\omega^2 + \gamma\omega - \omega_0^2 = 0$, and that each root of the two quadratics has $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$. It also shows $\omega_+ - \omega_- = \gamma$ and $\omega_+\omega_- = \omega_0^2$.
:::

Divide the top and the bottom by $\omega^2$. The bottom becomes $(\omega_0^2/\omega - \omega)^2 + \gamma^2$, which is smallest, $\gamma^2$, at exactly $\omega = \omega_0$. So the power peaks at the natural frequency for every $Q$, with
$$ P_\mathrm{max} = \frac{F_0^2}{2m\gamma} = \frac{F_0^2}{2b} . $$ {#eq:rsn-power-max}
Less drag gives a taller peak. A drive at $\omega_0$ feeds the oscillator until its amplitude is large enough for the drag to take the power away, and with a small $b$ that needs a large amplitude.

## The half-power points

::: derivation der:rsn-half-power (The half-power frequencies)
@fig:rsn-power draws $\langle P\rangle/P_\mathrm{max}$ for $Q = 5$. By @eq:rsn-power the ratio is
$$ \frac{\langle P\rangle}{P_\mathrm{max}} = \frac{\gamma^2\omega^2}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} , $$
and it is $\tfrac12$ where $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$, that is where $\omega_0^2 - \omega^2 = \pm\gamma\omega$. Each sign gives the quadratic $\omega^2 \pm \gamma\omega - \omega_0^2 = 0$, with one positive root:
$$ \omega_\pm = \sqrt{\omega_0^2 + \frac{\gamma^2}{4}} \pm \frac{\gamma}{2} . $$ {#eq:rsn-half-power}
The square roots cancel in the difference, so the full width of the power curve at half its height is
$$ \Delta\omega = \omega_+ - \omega_- = \gamma = \frac{\omega_0}{Q} . $$ {#eq:rsn-width}
:::

The result is exact, for every $Q$. At the two points $\tan\delta = \gamma\omega/(\omega_0^2 - \omega^2) = \pm1$, so the lag is $45^\circ$ at $\omega_-$ and $135^\circ$ at $\omega_+$, the two dots of @fig:rsn-lag.

::: figure fig:rsn-power {fig=m2-03-power width=1}
The mean power that the drive gives, in units of its peak $P_\mathrm{max} = F_0^2/2b$, against $\omega/\omega_0$ for $Q = 5$. The peak is at exactly $\omega_0$. The power is half of the peak at $\omega_- = 0.905\,\omega_0$ and $\omega_+ = 1.105\,\omega_0$, where the lag is $45^\circ$ and $135^\circ$. The two points are $\gamma = \omega_0/Q$ apart.
:::

::: definition def:rsn-width (Width of a resonance)
The **width of a resonance** is the full width $\Delta\omega$ of the curve of the [mean power]{.idx key="power!mean, of a driven oscillator"} against the drive frequency, measured between the two points where the power is half of its peak. For an oscillator with linear drag it is $\Delta\omega = \gamma = \omega_0/Q$, so
$$ Q = \frac{\omega_0}{\Delta\omega} = \frac{f_0}{\Delta f} . $$ {#eq:rsn-q-width}
:::

This gives a second way to measure $Q$. Chapter 2 measured it from the free decay, by counting the swings. Here we drive the oscillator at a range of frequencies, find the peak of its power and the [two points where the power is half as large]{.idx key="half-power points"}, and divide. The two ways must agree, since both measure the same $\gamma$. The lab of this chapter does both on a wine glass.

E1, Chapter 11, found the same width for a series RLC circuit, $\Delta\omega = R/L = \omega_0/Q$. That chapter writes $\gamma$ for $R/2L$, the rate at which the amplitude falls, and its half-power points read $\sqrt{\omega_0^2 + \gamma^2} \pm \gamma$. Our $\gamma$ is the rate at which the energy falls, twice as large, so the two forms agree.

## The Lorentzian

Near a sharp resonance only frequencies close to $\omega_0$ matter. Write $\omega_0^2 - \omega^2 = (\omega_0 + \omega)(\omega_0 - \omega) \approx 2\omega_0(\omega_0 - \omega)$ and $\gamma\omega \approx \gamma\omega_0$. Then
$$ \frac{\langle P\rangle}{P_\mathrm{max}} \approx \frac{(\gamma/2)^2}{(\omega - \omega_0)^2 + (\gamma/2)^2} . $$ {#eq:rsn-lorentzian}
A curve of this shape is a **Lorentzian**. It is symmetric about $\omega_0$, it falls to half at $\omega_0 \pm \gamma/2$, and far from the peak it falls as $1/(\omega - \omega_0)^2$. The same shape describes a [spectral line]{.idx} of an atom and the response of a tuned circuit. @fig:rsn-lorentzian compares it with the exact curve. For $Q = 10$ the two are hard to tell apart; for $Q = 2$ the exact curve leans to the right, because the power falls to zero at $\omega = 0$ but only slowly at high frequency.

::: figure fig:rsn-lorentzian {fig=m2-03-lorentzian width=1}
The exact power curve of @eq:rsn-power (solid) and the Lorentzian of @eq:rsn-lorentzian (dashed). (a) For $Q = 2$ the two differ by a visible amount away from the peak. (b) For $Q = 10$ they nearly coincide. Note the different scales of the two frequency axes.
:::

## The width of the amplitude curve

The width of @eq:rsn-width is that of the power curve. One can also measure the width of the amplitude curve between the two points where $A$ is $1/\sqrt{2}$ of its peak, since the power goes as $A^2$ times $\omega^2$. For a sharp resonance the factor $\omega^2$ hardly changes across the peak, and the two widths agree. For a broad one they do not, as @fig:rsn-width shows. Below $Q = 1.31$ the amplitude never falls to $1/\sqrt{2}$ of its peak on the low side, because it starts at $F_0/k$, which is more than that, and this width is not defined. The power width is exact for every $Q$, so we use it to define $Q$.

::: figure fig:rsn-width {fig=m2-03-width width=0.8}
The full width of a resonance, in units of $\omega_0$, against $1/Q$. The width of the power curve at half its peak is exactly $\gamma = \omega_0/Q$ (solid line). The width of the amplitude curve at $1/\sqrt{2}$ of its peak (dashed) agrees with it for large $Q$ and grows faster for small $Q$. It ends at $Q = 1.31$, where the low side of the amplitude curve no longer falls that far.
:::

::: example ex:rsn-quartz (The quartz fork of a watch)
A [quartz watch]{.idx} keeps time with a small [tuning fork of quartz]{.idx key="quartz tuning fork"} with $f_0 = \qty{32768}{Hz}$, which is $2^{15}$ hertz, so 15 halvings of the frequency give one tick a second. [Blaauwgeers]{.idx key="Blaauwgeers, R."} and coworkers measured the resonance of such forks [@blaauwgeers2007]. In the vacuum of its sealed can, a fork at room temperature had a width of about $\Delta f = \qty{1.2}{Hz}$. With the can opened to room air, the width grew to about $\qty{4.3}{Hz}$. Find $Q$ in each case, and the time $1/\gamma$ in which the energy of the free fork falls by $e$.

By @eq:rsn-q-width, $Q = 32768/1.2 = 2.7\times10^4$ in vacuum and $32768/4.3 = 7600$ in air. The decay rate of the energy is $\gamma = \Delta\omega = 2\pi\Delta f$. So $1/\gamma = 1/(2\pi\times\qty{1.2}{Hz}) = \qty{0.13}{s}$ in vacuum, and $\qty{37}{ms}$ in air. A sharp resonance is what a clock needs: the fork answers only to a narrow band of frequencies around its own, and the circuit of the watch locks to it. The air takes most of the energy, which is why the fork is sealed in a can with the air pumped out.
:::

::: simulation sim:rsn-driven (A driven oscillator) {sim=driven}
The program integrates the equation of motion by the Runge-Kutta method of order 4, with 200 steps in each period, from rest. For each drive frequency it runs until the transient has died away, and then finds the amplitude, the lag and the mean power of the steady state. They agree with @eq:rsn-scaled and @eq:rsn-power to a few parts in $10^7$. The program finds the half-power points, and their distance is $\omega_0/Q$ for each $Q$. You set $Q$ and the drive frequency, and you see the response curves of this section and the start of the motion of @sec:rsn-transients.
:::

::: check chk:rsn-power
1. A drive at $\omega_0$ gives a mean power of $\qty{2.0}{W}$ to an oscillator. The drag constant is doubled with the drive unchanged. What is the new power at $\omega_0$?
2. An oscillator has $f_0 = \qty{440}{Hz}$ and $Q = 200$. Between which two frequencies does it take more than half of its peak power?
3. At the half-power point $\omega_-$, by what factor is the amplitude below its value at $\omega_0$, for large $Q$?
:::
