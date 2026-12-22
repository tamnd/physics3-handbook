---
title: Resonance curves
---

The steady state of @eq:sod-steady-state depends on the drive frequency. Drive a swing much slower than its own rhythm and it follows the hand; drive it near its rhythm and it swings high; drive it much faster and it hardly moves. This section draws that dependence, the resonance curve, and reads from it the peak, the width and the lag, for a circuit, a bridge and a radio.

## Amplitude and phase against frequency

A plot of the amplitude $X$ and the lag $\varphi$ of @eq:sod-steady-state against the drive frequency $\omega$ is a **resonance curve** (@fig:sod-resonance). Three regions show in it, and each follows from one term of the denominator $\omega_0^2 - \omega^2 + 2i\gamma\omega$.

- *Slow drive*, $\omega \ll \omega_0$: the spring term $\omega_0^2$ wins, $X \approx F_0/(m\omega_0^2) = F_0/k$, the static stretch, and $\varphi \approx 0$: the body follows the force.
- *Fast drive*, $\omega \gg \omega_0$: the mass term $-\omega^2$ wins, $X \approx F_0/(m\omega^2)$, which falls as the drive gets faster, and $\varphi \approx \pi$: the body moves against the force.
- *At* $\omega = \omega_0$: the two first terms cancel, only the damper holds the motion back, $X = F_0/(2m\gamma\omega_0) = Q\,F_0/k$, and $\varphi = \pi/2$ exactly, for each damping.

The peak of $X$ lies a little below $\omega_0$. Setting the derivative of $(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2$ with respect to $\omega^2$ to zero puts it at $\omega_\mathrm{r} = \sqrt{\omega_0^2 - 2\gamma^2}$, provided that $\gamma < \omega_0/\sqrt 2$; with more damping $X$ falls from its static value with no peak at all. For $Q = 3$ the peak is at $0.972\,\omega_0$ and is 3.04 times the static stretch; for $Q = 10$ it is at $0.9975\,\omega_0$ and is 10.01 times. For a sharp peak the lag at the peak is close to $\pi/2$, not zero: at resonance the body is a quarter of a swing behind the force, so that the force pushes along the velocity.

::: figure fig:sod-resonance {fig=f3-13-resonance width=1 interactive=resonance-curve}
(a) The amplitude $X$ of @eq:sod-steady-state in units of the static stretch $F_0/k$, against $\omega/\omega_0$, for $Q = 1$ (dotted), $Q = 3$ (dashed) and $Q = 10$ (solid). The dots mark the peaks at $\omega_\mathrm{r} = \sqrt{\omega_0^2 - 2\gamma^2}$. (b) The lag $\varphi$ for the same three values of $Q$. All three curves pass through $\varphi = \pi/2$ at $\omega = \omega_0$.
:::

## The width and Q

The drive feeds energy into the body at the mean rate $P = \tfrac{1}{2}F_0 X\omega\sin\varphi$, the rate at which the damper turns it into heat in the steady state, as in @ex:sod-steady. With @eq:sod-steady-state, $\sin\varphi = 2\gamma\omega X m/F_0$, and
$$ P(\omega) = \frac{F_0^2}{m}\,\frac{\gamma\,\omega^2}{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2} . $$ {#eq:sod-power}
This curve peaks exactly at $\omega_0$, where $P = F_0^2/(4m\gamma)$. It falls to half of its peak where $(\omega_0^2 - \omega^2)^2 = 4\gamma^2\omega^2$, that is where $\omega^2 \pm 2\gamma\omega - \omega_0^2 = 0$, with the positive roots $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2} \pm \gamma$. Their difference is the *width at half power*, and it is exact for each damping:
$$ \Delta\omega = \omega_+ - \omega_- = 2\gamma = \frac{\omega_0}{Q} . $$ {#eq:sod-width}
A system with a high $Q$ answers to a narrow band of frequencies (@fig:sod-width). The same $Q$ that counts the swings of a free decay in @eq:sod-quality sets the width of the peak, because both are set by $\gamma$: a system that rings for a long time when struck is choosy when driven.

::: figure fig:sod-width {fig=f3-13-width width=0.8}
The mean power of @eq:sod-power absorbed by an oscillator with $Q = 10$, in units of its peak, against $\omega/\omega_0$. The power is half of its peak (dashed) at $\omega_-/\omega_0 = 0.9512$ and $\omega_+/\omega_0 = 1.0512$ (dots), a width of $\Delta\omega = \omega_0/10$.
:::

The Millennium Footbridge in London opened on 10 June 2000 and swayed from side to side under the crowd, with lateral modes near \qty{0.5}{Hz} and \qty{1.0}{Hz}; it was closed two days later [@dallard2001]. The engineers measured a damping of 0.6 to 0.8 percent of critical, that is $\gamma/\omega_0$ from 0.006 to 0.008, so by @eq:sod-quality $Q = \omega_0/(2\gamma)$ was between 62 and 83. A walker sways at half the rate of the steps, near \qty{1}{Hz}, inside the narrow band of such a mode. The cure was to add dampers, which lowered $Q$ and widened and flattened the peak. A phone left on a washing machine walks across it for the same reason, when the drum turns at a rate near a mode of the machine on its feet.

::: example ex:sod-width (The width of a tuned circuit)
A radio receives with a coil, a resistor and a capacitor in series, tuned to \qty{1.000}{MHz} with $Q = 50$. Find the width of its peak, the frequencies at half power, and the fraction of the power that it takes from a station \qty{10}{kHz} away, compared with the station it is tuned to.

*Estimate.* The width is the frequency over $Q$, \qty{20}{kHz}, so the half-power points are near \qty{10}{kHz} on each side, and a station \qty{10}{kHz} away comes in at about half power.

*Width.* By @eq:sod-width, $\Delta f = f_0/Q = \qty{1.000}{MHz}/50 = \qty{20.00}{kHz}$.

*Half-power points.* With $\gamma/\omega_0 = 1/(2Q) = 0.01$, $\omega_\pm/\omega_0 = \sqrt{1 + 0.0001} \pm 0.01$, so $f_- = \qty{990.05}{kHz}$ and $f_+ = \qty{1010.05}{kHz}$.

*The neighbour.* For a series circuit driven by a voltage, the power in the resistor is $RI^2/2$, and the current plays the velocity $\dot q$ of the charge. Its ratio to the peak is the ratio of @eq:sod-power to its peak, $1/(1 + Q^2(\omega/\omega_0 - \omega_0/\omega)^2)$. At $\omega/\omega_0 = 1.01$, $\omega/\omega_0 - \omega_0/\omega = 1.01 - 0.990099 = 0.019901$, so the ratio is $1/(1 + 2500 \times 0.00039605) = 1/1.99012 = 0.5025$.

*Check.* The neighbour sits just inside the upper half-power point, so it must come in at a little more than half power, and 0.5025 does. One tuned circuit with $Q = 50$ cannot separate stations \qty{10}{kHz} apart; a radio needs a sharper filter after the first one.
:::

## Tuning

A radio picks a station by moving the peak, not by changing its shape. With a fixed coil, the peak $\omega_0 = 1/\sqrt{LC}$ is set by the capacitor, and turning the knob of a variable capacitor slides the peak along the band (@fig:sod-tuner). The peak frequency goes as $1/\sqrt C$, so a factor of 4 in the capacitance halves it.

::: figure fig:sod-tuner {fig=f3-13-tuner width=1 interactive=tuner}
The power taken by the circuit of @ex:sod-tuner from a drive of equal strength at each frequency, in units of its peak, with $L = \qty{0.25}{mH}$ and $Q = 50$, for $C = \qty{101.3}{pF}$ (solid, tuned to \qty{1000}{kHz}) and $C = \qty{99.3}{pF}$ (dashed, tuned to \qty{1010}{kHz}). The vertical lines are stations every \qty{10}{kHz}.
:::

::: example ex:sod-tuner (Tuning a coil to a station)
A coil of \qty{0.25}{mH} is to be tuned to \qty{1.000}{MHz}. Find the capacitance, the range of a variable capacitor that covers the band from \qty{540}{kHz} to \qty{1600}{kHz}, and the change of capacitance from one station to the next, \qty{10}{kHz} higher.

*Estimate.* $(2\pi \times 10^6)^2 \approx 4 \times 10^{13}$ per second squared, times $2.5 \times 10^{-4}$ henry is $10^{10}$, so $C \approx 10^{-10}$ farad, \qty{100}{pF}.

*Capacitance.* $C = 1/((2\pi f)^2 L) = 1/\big((\qty{6.28319e6}{s^{-1}})^2 \times \qty{2.5e-4}{H}\big) = \qty{101.321}{pF}$.

*The band.* $C$ goes as $1/f^2$: at \qty{540}{kHz}, $C = \qty{101.321}{pF} \times (1000/540)^2 = \qty{347.47}{pF}$; at \qty{1600}{kHz}, $C = \qty{101.321}{pF} \times (1000/1600)^2 = \qty{39.58}{pF}$.

*Next station.* At \qty{1010}{kHz}, $C = \qty{101.321}{pF}/1.01^2 = \qty{99.32}{pF}$, two picofarads less.

*Check.* A step of one percent in the frequency needs a step of two percent in the capacitance, since $C \propto f^{-2}$, and $2.00/101.32 = 0.0197$. The band spans a factor of $1600/540 = 2.96$ in frequency, so the capacitor must span $2.96^2 = 8.78$, and $347.47/39.58 = 8.78$.
:::

::: check chk:sod-resonance
1. At which drive frequency is the lag exactly $\pi/2$, and does it depend on the damping?
2. An oscillator has $f_0 = \qty{50}{Hz}$ and a width at half power of \qty{2.0}{Hz}. Find $Q$ and $\gamma$.
3. Why does a heavy damper remove the peak of $X$ altogether?
4. By what factor must the capacitance of a tuner change to double its frequency?
:::
