---
title: Second-order circuits
---

An RC filter has one corner and one slope, and its gain never rises above 1. A coil and a capacitor together can do more. They resonate, as @sec:lac-ac showed, so a circuit of both can pick out a band of frequencies, or cut above a corner at twice the slope of an RC, or ring when a step hits it. This section takes the series RLC circuit of E1 and reads its voltages as the outputs of filters. Its equation has a second derivative, so these are filters of the *second order*.

::: figure fig:sig-rlc-circuits {fig=e2-02-rlc-circuits width=0.9}
One series RLC circuit, two filters. (a) The output across the resistor: a band-pass, which passes the frequencies near $f_0$. (b) The output across the capacitor: a low-pass, with a peak near $f_0$ when $Q$ is large. In both the source drives the same current through $R$, $L$ and $C$.
:::

## The band-pass

Drive the series circuit with a sine and take the output across the resistor, as in @fig:sig-rlc-circuits(a). The current is largest at the resonance $\omega_0 = 1/\sqrt{LC}$, so the output is too.

::: derivation der:sig-bandpass (The RLC band-pass)
The impedance of the loop is $Z = R + \mathrm{i}(\omega L - 1/(\omega C))$ (@eq:lac-z-series). As in @der:lac-width, write $x = \omega/\omega_0$ and use $\omega_0L = QR$ from @eq:lac-q; then $\omega L - 1/(\omega C) = QR(x - 1/x)$. The output is $R\hat{I}$ and the input is $Z\hat{I}$, so
$$ H(\omega) = \frac{R}{Z} = \frac{1}{1 + \mathrm{i}Q\left(x - 1/x\right)} . $$ {#eq:sig-bandpass}
Its size is the resonance curve of @eq:lac-resonance. At $x = 1$, $H = 1$. Where $Q(x - 1/x) = \pm1$ the gain is $1/\sqrt{2}$ and the phase is $\mp45^\circ$; these are the half-power points of @eq:lac-half-power, and their distance apart is the bandwidth $\Delta\omega = \omega_0/Q$ of @eq:lac-bandwidth. Far below $\omega_0$ the term $-\mathrm{i}Q/x$ wins and $\lvert H\rvert \approx x/Q$; far above, $\lvert H\rvert \approx 1/(Qx)$.
:::

The network of @eq:sig-bandpass is a **band-pass filter**: it passes a band of width $\Delta f = f_0/Q$ around $f_0$ and cuts on both sides, at $20$ dB per decade far from the centre. The band-pass of @sec:sig-bode, built from two RC stages, has a flat top between two corners far apart. The RLC band-pass has a rounded top, and its width is set by $Q$: a large $Q$ gives a narrow band. A radio picks one station out of many with a band-pass of large $Q$, as @ex:lac-radio of E1 did with its tuned circuit.

::: example ex:sig-bandpass (The band-pass of the lab)
*Problem.* A coil of $\qty{10}{mH}$, a capacitor of $\qty{100}{nF}$ and a resistor of $\qty{100}{Ω}$ are in series, with the output across the resistor. Find the centre, the quality factor, the bandwidth and the two half-power frequencies. What is the gain at twice the centre?

*Solution.* $LC = \qty{1.0e-9}{s^2}$, so $\omega_0 = \qty{31623}{rad/s}$ and $f_0 = \omega_0/(2\pi) = \qty{5033}{Hz}$. By @eq:lac-q, $Q = \omega_0L/R = \qty{316.2}{Ω}/\qty{100}{Ω} = 3.16$. The bandwidth is $\Delta f = f_0/Q = \qty{1592}{Hz}$. With $\gamma = R/(2L) = \qty{5000}{s^{-1}}$, @eq:lac-half-power gives $\omega_\pm = \qty{32016}{rad/s} \pm \qty{5000}{rad/s}$, so $f_- = \qty{4300}{Hz}$ and $f_+ = \qty{5891}{Hz}$. At $x = 2$, $Q(x - 1/x) = 3.162 \times 1.5 = 4.743$, and the gain is $1/\sqrt{1 + 22.5} = 0.206$, or $-13.7$ dB.

*Check.* $f_+ - f_- = \qty{1591}{Hz}$, the bandwidth within the rounding, and $\sqrt{f_+f_-} = \qty{5033}{Hz} = f_0$: the half-power points sit evenly on a log axis about the centre, as on @fig:sig-rlc-gain(a). The lab of this chapter measures this filter.
:::

## The low-pass of second order

Take the output across the capacitor instead, @fig:sig-rlc-circuits(b). At low frequency the capacitor takes nearly all the voltage, and at high frequency the coil does.

::: derivation der:sig-lowpass2 (The RLC low-pass)
The voltage of the capacitor is $\hat{I}/(\mathrm{i}\omega C)$, and $1/(\omega C) = QR/x$, so
$$ H(\omega) = \frac{1}{\mathrm{i}\omega C\,Z} = \frac{1}{1 - x^2 + \mathrm{i}x/Q} . $$ {#eq:sig-lowpass2}
At $x = 1$ the real part vanishes, $H = -\mathrm{i}Q$: the gain is $Q$ and the phase is $-90^\circ$, which is @eq:lac-vc-res. Far above, $x^2$ wins, $\lvert H\rvert \approx 1/x^2$, and the phase goes to $-180^\circ$. The gain squared is $1/\left((1 - x^2)^2 + x^2/Q^2\right)$; the denominator is smallest at $x^2 = 1 - 1/(2Q^2)$, so a peak exists only when $Q > 1/\sqrt{2}$, and there
$$ \lvert H\rvert_\text{max} = \frac{Q}{\sqrt{1 - 1/(4Q^2)}} . $$ {#eq:sig-peak}
:::

The factor $1/x^2$ is two factors of $\omega$, so far above its corner the gain of @eq:sig-lowpass2 falls at $40$ dB per decade, twice as fast as an RC. The straight-line sketch is flat at $0$ dB up to $f_0$ and falls at $40$ dB per decade above it. Near the corner the true curve departs from the sketch by $20\log_{10}Q$, up when $Q > 1$ and down when $Q < 1$. With $Q = 1/\sqrt{2}$ there is no peak at all and the gain is $-3.0$ dB at $f_0$, like a first-order corner: this is the flattest response, and it is named the *Butterworth* filter, after the British physicist Stephen Butterworth, who described it in 1930.

::: figure fig:sig-rlc-gain {fig=e2-02-rlc-gain width=1}
The Bode plots of gain of the two filters of @fig:sig-rlc-circuits with $L = \qty{10}{mH}$ and $C = \qty{100}{nF}$, so $f_0 = \qty{5.03}{kHz}$, for $R = \qty{100}{Ω}$ ($Q = 3.16$, solid), $\qty{316}{Ω}$ ($Q = 1.00$, colour) and $\qty{1000}{Ω}$ ($Q = 0.316$, dashed). (a) The band-pass: the peak is always $0$ dB, and it is narrower for larger $Q$. The bar marks the bandwidth $\qty{1592}{Hz}$ of $Q = 3.16$. (b) The low-pass: a peak of $+10.1$ dB near $f_0$ for $Q = 3.16$, and a fall of $40$ dB per decade far above, for every $R$.
:::

With the parts of @ex:sig-bandpass, the low-pass has $\lvert H\rvert = Q = 3.16$ at $f_0$, which is $+10.0$ dB. By @eq:sig-peak its peak is $3.20$, or $+10.1$ dB, at $x^2 = 0.95$, $\qty{4905}{Hz}$. A filter with a gain of three is not an amplifier: it cannot give out more power than it takes in. The voltage builds up across the capacitor because the energy swings between it and the coil, and the source tops it up in each cycle. A large $Q$ in a low-pass is usually a fault. A loudspeaker filter or the input of a measuring circuit with a peak boosts one band of frequencies and colours the signal.

## The step response: damped and ringing

::: figure fig:sig-rlc-step {fig=e2-02-rlc-step width=1}
The voltage of the capacitor in the circuit of @fig:sig-rlc-circuits(b) after the source steps from $\qty{0}{V}$ to $\qty{1}{V}$ at $t = 0$, with the parts and the three resistances of @fig:sig-rlc-gain. With $Q = 3.16$ (solid) it overshoots to $\qty{1.60}{V}$ and rings with the period $\qty{201}{\mu s}$; with $Q = 1.00$ (colour) it overshoots to $\qty{1.16}{V}$; with $Q = 0.316$ (dashed) it creeps up with no overshoot.
:::

Now let the source jump from $0$ to $V_0$ at $t = 0$, with the circuit at rest. The charge obeys @eq:lac-rlc-ode of E1 with $V_0$ on the right, and the voltage of the capacitor goes from $0$ to $V_0$ in one of the three ways that E1 found for the free circuit. With $\gamma = R/(2L)$ and $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, the under-damped case $\gamma < \omega_0$ gives
$$ V_C(t) = V_0\left[1 - \mathrm{e}^{-\gamma t}\left(\cos\omega_\mathrm{d}t + \frac{\gamma}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\right)\right] , $$ {#eq:sig-step2}
which starts at $0$ with no slope, because the coil stops the current from jumping. The voltage first reaches a top at $t = \pi/\omega_\mathrm{d}$, half a period, where it is $V_0\left(1 + \mathrm{e}^{-\pi\gamma/\omega_\mathrm{d}}\right)$.

For the three resistances of @fig:sig-rlc-step:

- $R = \qty{100}{Ω}$, $Q = 3.16$. Here $\gamma = \qty{5000}{s^{-1}}$ and $\omega_\mathrm{d} = \qty{31225}{rad/s}$, so the overshoot is $\mathrm{e}^{-0.503} = 0.605$ of the step, and the ringing has the period $2\pi/\omega_\mathrm{d} = \qty{201}{\mu s}$. Its size falls by the factor $\mathrm{e}$ in $1/\gamma = \qty{200}{\mu s}$, about one period.
- $R = \qty{316}{Ω}$, $Q = 1.00$. The overshoot is $0.163$ of the step, and the ringing is hard to see after the first swing.
- $R = \qty{1000}{Ω}$, $Q = 0.316$. Now $\gamma = \qty{50000}{s^{-1}}$ is larger than $\omega_0$, and @eq:lac-rlc-roots gives two real roots, $s = \qty{-11270}{s^{-1}}$ and $s = \qty{-88730}{s^{-1}}$. The fast one dies first, and the voltage creeps to $V_0$ with the slow time constant $\qty{88.7}{\mu s}$, with no overshoot.

The critical case is $R = 2\sqrt{L/C} = \qty{632}{Ω}$, $Q = 0.5$: the fastest rise with no overshoot.

The two pictures tell one story. A tall, narrow peak in the frequency response goes with a long ringing in the step response, and both are measured by $Q$. In $Q$ periods, a time $2\pi Q/\omega_0 = \pi/\gamma$, the ringing falls by the factor $\mathrm{e}^{-\pi}$, to about 4 percent, so a rough rule reads $Q$ off a scope: count the swings until the ringing is hard to see. A circuit with $Q = 3$ rings about three times, as on @fig:sig-rlc-step, and a quartz crystal with $Q = 10^5$ rings a hundred thousand times. A later section makes the link between the two pictures exact for the RC.

::: check chk:sig-second-order
1. A coil of $\qty{1.0}{mH}$, a capacitor of $\qty{10}{nF}$ and a resistor of $\qty{50}{Ω}$ make a series band-pass. Find $f_0$, $Q$ and the bandwidth $\Delta f$.
2. The same parts make a low-pass with the output across the capacitor. What is its gain in decibels at $f_0$, and at what slope does its gain fall far above $f_0$?
3. Which resistance makes the circuit of @ex:sig-bandpass critically damped, and what is its $Q$ then?
4. The step response of a filter rings with a period of $\qty{0.10}{ms}$ and has nearly died away after about ten swings. Estimate $f_0$ and $Q$.
:::
