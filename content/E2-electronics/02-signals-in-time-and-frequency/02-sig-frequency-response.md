---
title: The response at each frequency
---

A circuit of resistors, capacitors and coils driven by a sine has sines of the same frequency everywhere in it. So the whole effect of the circuit on a sine of one frequency is two numbers: how much larger or smaller the output is than the input, and how far it is shifted. This section finds the two numbers with the [[phasor|phasors]] and [[impedance|impedances]] of E1, for the two simplest filters, and gives them a name.

## Phasors and impedances again

E1 wrote a sine as the real part of a complex number that turns, $V_0\cos(\omega t + \varphi) = \mathrm{Re}[\hat{V}\mathrm{e}^{\mathrm{i}\omega t}]$, with the phasor $\hat{V} = V_0\mathrm{e}^{\mathrm{i}\varphi}$ (@eq:lac-phasor). The phasor holds the amplitude as its size and the phase as its angle. For each part, the voltage phasor is the current phasor times the impedance (@eq:lac-impedances):
$$ Z_R = R , \qquad Z_C = \frac{1}{\mathrm{i}\omega C} , \qquad Z_L = \mathrm{i}\omega L . $$
The rules of Kirchhoff are sums of currents and of voltages, and the real part of a sum is the sum of the real parts. So the rules hold for phasors, and each tool of Chapter 1 works with impedances in place of resistances: impedances in series add, the divider gives a ratio of impedances, the node equations have complex conductances $1/Z$, and a network seen from two terminals has a Thévenin equivalent with a complex voltage and a complex impedance. The only new thing is that every impedance with a capacitor or a coil in it depends on $\omega$.

## The ratio of output to input

::: definition def:sig-frequency-response (Frequency response)
A network has an input and an output. When the input is a sine of angular frequency $\omega$ with the phasor $\hat{V}_\mathrm{in}$, the output is a sine of the same frequency with the phasor $\hat{V}_\mathrm{out}$. The ratio
$$ H(\omega) = \frac{\hat{V}_\mathrm{out}}{\hat{V}_\mathrm{in}} $$ {#eq:sig-h}
is the **frequency response** of the network. Its size $\lvert H\rvert$ is the *gain*, the ratio of the amplitudes, and its angle $\arg H$ is the *phase* of the output relative to the input.
:::

If the input is $V_0\cos(\omega t)$, the output is $\lvert H(\omega)\rvert V_0\cos(\omega t + \arg H(\omega))$. Engineers call $H$ the transfer function of the network, a name that F4 gives to a wider idea; here it is no more than the ratio of two phasors at each frequency. A gain below 1 is still called a gain. $H$ can also be a ratio of a voltage to a current, or the reverse, but in this chapter it is a ratio of two voltages, with no unit.

## The RC low-pass filter

::: figure fig:sig-rc-filters {fig=e2-02-rc-filters width=0.9}
The two filters of one resistor and one capacitor, each driven by a source $\hat{V}_\mathrm{in}$ and read at $\hat{V}_\mathrm{out}$ with nothing joined. (a) The low-pass filter: the output is across the capacitor. (b) The high-pass filter: the same two parts swapped, with the output across the resistor.
:::

E1 met the [[low-pass-filter|low-pass filter]] in @sec:cur-rc as an RC circuit that passes slow changes and smooths out fast ones. Now find its frequency response. The circuit is a divider (@fig:sig-rc-filters (a)): a resistor on top, a capacitor below, the output across the capacitor, and no load.

::: derivation der:sig-rc-lowpass (The frequency response of the RC low-pass)
The same current flows through $R$ and $C$, so the divider gives the output as the input times the ratio of the impedance below to the impedance of the whole:
$$ H = \frac{Z_C}{R + Z_C} = \frac{1/(\mathrm{i}\omega C)}{R + 1/(\mathrm{i}\omega C)} = \frac{1}{1 + \mathrm{i}\omega RC} . $$
Put $\omega_\mathrm{c} = 1/(RC)$. Then
$$ H(\omega) = \frac{1}{1 + \mathrm{i}\omega/\omega_\mathrm{c}} . $$ {#eq:sig-lowpass}
The size of $1 + \mathrm{i}x$ is $\sqrt{1 + x^2}$ and its angle is $\arctan x$, so dividing by it gives
$$ \lvert H\rvert = \frac{1}{\sqrt{1 + (\omega/\omega_\mathrm{c})^2}} , \qquad \arg H = -\arctan\frac{\omega}{\omega_\mathrm{c}} . $$ {#eq:sig-lowpass-gain}
:::

At low frequency the capacitor has a large impedance, takes almost no current, and the output equals the input: $\lvert H\rvert \to 1$ and the phase goes to zero. At high frequency the capacitor is nearly a wire, and the output falls: for $\omega \gg \omega_\mathrm{c}$ the gain is $\lvert H\rvert \approx \omega_\mathrm{c}/\omega$, a tenth for each factor of ten in frequency, and the phase goes to $-90^\circ$. Between the two lies the frequency
$$ \omega_\mathrm{c} = \frac{1}{RC} , \qquad f_\mathrm{c} = \frac{1}{2\pi RC} , $$ {#eq:sig-corner}
the **corner frequency** of the filter. There the reactance of the capacitor equals the resistance, the gain is $1/\sqrt{2} = 0.707$, and the phase is $-45^\circ$. A gain of $1/\sqrt{2}$ halves the power that the output gives to a load, so the corner is also called the half-power point. The corner is where the filter begins to cut, not a wall: at the corner it still passes 71 percent of the amplitude, and at twice the corner 45 percent.

::: figure fig:sig-rc-gain-phase {fig=e2-02-rc-gain-phase width=1}
The gain (a) and the phase (b) of the RC low-pass, solid, and of the high-pass, dashed, against the frequency in units of the corner frequency $f_\mathrm{c}$, on ordinary linear axes. At $f = f_\mathrm{c}$ both gains are $0.707$, and the phases are $-45^\circ$ and $+45^\circ$. On these axes the tail of each curve is squeezed against an axis, and the next section draws them on logarithmic axes.
:::

::: example ex:sig-corner (A filter of 10 kΩ and 10 nF)
*Problem.* An RC low-pass has $R = \qty{10}{kΩ}$ and $C = \qty{10}{nF}$. Find its corner frequency, and its gain and phase at a tenth of the corner and at ten times the corner.

*Solution.* The time constant is $RC = \qty{10e3}{Ω} \times \qty{10e-9}{F} = \qty{1.0e-4}{s}$, so
$$ f_\mathrm{c} = \frac{1}{2\pi \times \qty{1.0e-4}{s}} = \qty{1.59}{kHz} . $$
At $f = f_\mathrm{c}/10$, $\omega/\omega_\mathrm{c} = 0.1$, the gain is $1/\sqrt{1.01} = 0.995$ and the phase is $-\arctan 0.1 = -5.7^\circ$. At $f = 10f_\mathrm{c} = \qty{15.9}{kHz}$, the gain is $1/\sqrt{101} = 0.0995$ and the phase is $-\arctan 10 = -84.3^\circ$.

*Check.* The two frequencies are a factor of 100 apart, and the gain falls from nearly 1 to nearly $1/10$: below the corner the filter passes, above it the gain is close to $\omega_\mathrm{c}/\omega = 0.1$. The phases of $-5.7^\circ$ and $-84.3^\circ$ add to $-90^\circ$, as they must, because $\arctan x + \arctan(1/x) = 90^\circ$.
:::

## The phasors of the divider

::: figure fig:sig-phasor-divider {fig=e2-02-phasor-divider width=0.8}
The phasors of the RC low-pass at its corner frequency. The current $\hat{I}$ is drawn along the real axis. The voltage of the resistor $\hat{V}_R$ is along $\hat{I}$, the voltage of the capacitor $\hat{V}_C$ lags it by $90^\circ$, and the two add to $\hat{V}_\mathrm{in}$. At the corner $\hat{V}_R$ and $\hat{V}_C$ have the same size, $0.707$ of the input, and the output $\hat{V}_C$ is $45^\circ$ behind the input.
:::

A phasor drawing shows why the size of the output is not the size of the input less the size of the voltage of the resistor. The current is the same in both parts. The voltage of the resistor is in step with it, and the voltage of the capacitor is a quarter of a cycle behind it. So the two voltages are at right angles, and they add like the sides of a right triangle to the input (@fig:sig-phasor-divider). At the corner the two sides are equal, each $1/\sqrt{2}$ of the input. A meter on AC volts reads $\qty{0.71}{V}$ across the resistor and $\qty{0.71}{V}$ across the capacitor with $\qty{1.0}{V}$ across both, and the readings do not add to the whole. Below the corner the side of the capacitor is the long one, and the output is close to the input; above it the side of the resistor is the long one, and the output is small and nearly $90^\circ$ behind.

A phase is not always a delay. For $\omega \ll \omega_\mathrm{c}$ the phase of @eq:sig-lowpass-gain is close to $-\omega/\omega_\mathrm{c} = -\omega RC$, and by @fig:sig-sine-terms that is a delay of $RC$ for every slow sine: a slow signal comes out late by one time constant, and keeps its shape. At high frequency the phase stops at $-90^\circ$ and does not grow with $\omega$, so the sines of a fast signal are shifted by different delays, and its shape changes.

## The RC high-pass filter

Swap the two parts, and take the output across the resistor (@fig:sig-rc-filters (b)). The same divider gives
$$ H(\omega) = \frac{R}{R + 1/(\mathrm{i}\omega C)} = \frac{\mathrm{i}\omega/\omega_\mathrm{c}}{1 + \mathrm{i}\omega/\omega_\mathrm{c}} , \qquad \lvert H\rvert = \frac{\omega/\omega_\mathrm{c}}{\sqrt{1 + (\omega/\omega_\mathrm{c})^2}} , \qquad \arg H = 90^\circ - \arctan\frac{\omega}{\omega_\mathrm{c}} , $$ {#eq:sig-highpass}
with the same corner $\omega_\mathrm{c} = 1/(RC)$. This is a **high-pass filter**: at low frequency the capacitor blocks the current, and the output is small; at high frequency the capacitor is nearly a wire, and the output equals the input. The gain is again $0.707$ at the corner, where the phase is $+45^\circ$: the output of a high-pass is ahead of its input (@fig:sig-rc-gain-phase).

At zero frequency the high-pass has no output at all: it removes the steady part of a signal and keeps the changing part. That is how a capacitor in series with the input of an amplifier lets the music in and keeps a steady voltage out. The capacitor and the input resistance of the amplifier make the high-pass, and the corner must lie below the lowest frequency of the signal.

::: example ex:sig-coupling (A capacitor at the input of an amplifier)
*Problem.* An amplifier has an input resistance of $\qty{10}{kΩ}$, and its input has a capacitor of $\qty{1.0}{\mu F}$ in series, to keep a steady voltage out. Find the corner frequency of the high-pass that they make, and the gain and phase at $\qty{20}{Hz}$, the lowest note of music, and at $\qty{50}{Hz}$.

*Solution.* The capacitor is in series and the input resistance takes the output, so this is the circuit of @fig:sig-rc-filters (b) with $R = R_\mathrm{in}$. The corner is
$$ f_\mathrm{c} = \frac{1}{2\pi \times \qty{10e3}{Ω} \times \qty{1.0e-6}{F}} = \qty{15.9}{Hz} . $$
At $\qty{20}{Hz}$, $\omega/\omega_\mathrm{c} = \omega RC = 2\pi \times 20 \times 0.010 = 1.2566$, and by @eq:sig-highpass the gain is $1.2566/\sqrt{1 + 1.5791} = 0.782$ and the phase is $90^\circ - \arctan 1.2566 = 38.5^\circ$. At $\qty{50}{Hz}$, $\omega/\omega_\mathrm{c} = 3.1416$, the gain is $3.1416/\sqrt{1 + 9.8696} = 0.953$ and the phase is $17.7^\circ$.

*Check.* The lowest notes lose a fifth of their amplitude, and a note at three times the corner only 5 percent. A designer who wants the full bass takes a larger capacitor, which moves the corner down; @exr:sig-coupling asks how large.
:::

One more warning comes from Chapter 1. All these results hold with nothing joined to the output. A load across the output is in parallel with the part below, and it changes both the gain and the corner, as the voltmeter changed the divider in @sec:ckt-multimeter. The output of a filter is a Thévenin source with an impedance of its own, and the next stage must have an input impedance much larger than it. @exr:sig-loaded-filter works out what happens when it does not.

::: check chk:sig-response
1. A low-pass has $R = \qty{4.7}{kΩ}$ and $C = \qty{22}{nF}$. Find its corner frequency.
2. Give the gain and the phase of an RC low-pass at twice its corner frequency, and of an RC high-pass at half its corner frequency.
3. A signal of $\qty{1.0}{V}$ amplitude at the corner frequency goes into an RC low-pass. What amplitudes do a meter and an oscilloscope show across the resistor and across the capacitor? Why do they not add to $\qty{1.0}{V}$?
4. An RC low-pass has the corner $\qty{1.0}{kHz}$. By how much is a slow sine of $\qty{10}{Hz}$ delayed on its way through?
:::
