---
title: Active filters
---

The filters of Chapter 2 were made only of resistors, capacitors and coils. Away from a resonance, none of them has a gain above 1, and each loads the stage before it. A coil for low frequencies is also large and heavy. An op-amp removes all three troubles at once. This section builds a first-order filter with gain in one stage, and then a second-order low-pass with no coil at all.

As in @sec:opa-integrator, the op-amp runs on one supply of $\qty{5}{V}$, with the reference $V_\mathrm{ref} = \qty{2.5}{V}$, and every voltage is measured from the reference.

::: figure fig:opa-active-filters {fig=e2-05-active-filters width=1}
Two active filters. (a) A band-pass of the first order with gain: the inverting amplifier with $C_\mathrm{in}$ in series with $R_\mathrm{in}$ and $C_\mathrm{f}$ across $R_\mathrm{f}$. (b) The Sallen-Key low-pass with a gain of 1. Two resistors $R$ are in series, $C_1$ runs from their middle to the output, and $C_2$ from the non-inverting input to the ground. The op-amp in (b) is a voltage follower.
:::

## Filters of the first order with gain

Start from the inverting amplifier of @eq:opa-inverting, and allow both of its resistors to be impedances. The derivation of @sec:opa-amplifiers used only the virtual ground and the rule that the inputs take no current. It holds for phasors as well, so the gain is $H = -Z_\mathrm{f}/Z_\mathrm{in}$.

Put a capacitor $C_\mathrm{f}$ across $R_\mathrm{f}$, as in @fig:opa-active-filters(a). At low frequency the capacitor carries almost nothing, and the gain is $-R_\mathrm{f}/R_\mathrm{in}$. At high frequency the capacitor shorts the feedback, and the gain falls. Put a capacitor $C_\mathrm{in}$ in series with $R_\mathrm{in}$, and the low frequencies are cut too.

::: derivation der:opa-bandpass (The band-pass of one op-amp)
The feedback is $R_\mathrm{f}$ and $C_\mathrm{f}$ in parallel, $Z_\mathrm{f} = R_\mathrm{f}/(1 + \mathrm{i}\omega\tau_\mathrm{f})$ with $\tau_\mathrm{f} = R_\mathrm{f}C_\mathrm{f}$. The input is $R_\mathrm{in}$ and $C_\mathrm{in}$ in series, $Z_\mathrm{in} = (1 + \mathrm{i}\omega\tau_\mathrm{in})/(\mathrm{i}\omega C_\mathrm{in})$ with $\tau_\mathrm{in} = R_\mathrm{in}C_\mathrm{in}$. Divide, and multiply above and below by $R_\mathrm{in}$:
$$ H(\omega) = -\frac{R_\mathrm{f}}{R_\mathrm{in}}\cdot\frac{\mathrm{i}\omega\tau_\mathrm{in}}{1 + \mathrm{i}\omega\tau_\mathrm{in}}\cdot\frac{1}{1 + \mathrm{i}\omega\tau_\mathrm{f}} . $$ {#eq:opa-bandpass}
The middle factor is the RC high-pass of @sec:sig-frequency-response with the corner $f_\mathrm{in} = 1/(2\pi\tau_\mathrm{in})$, and the last is the RC low-pass with the corner $f_\mathrm{f} = 1/(2\pi\tau_\mathrm{f})$.
:::

The gain of @eq:opa-bandpass is the chain of @fig:sig-cascade times $-R_\mathrm{f}/R_\mathrm{in}$, built in one stage. The two RC factors do not load each other, because the virtual ground stands between them. The output comes straight from the op-amp, so the next stage cannot load it either.

::: definition def:opa-active-filter (Active filter)
An **active filter** is a filter built round an amplifier, here an op-amp, with resistors and capacitors in its feedback or at its input. Its gain in the pass band can be larger than 1, and its output can drive the next stage without a change of shape.
:::

::: example ex:opa-band (A band for speech)
*Problem.* The stage of @fig:opa-active-filters(a) has $R_\mathrm{in} = \qty{10}{kΩ}$, $C_\mathrm{in} = \qty{100}{nF}$, $R_\mathrm{f} = \qty{100}{kΩ}$ and $C_\mathrm{f} = \qty{470}{pF}$. Find its two corners, its gain in the middle of the band, and its gain at $\qty{1}{kHz}$.

*Solution.* $\tau_\mathrm{in} = \qty{1.0}{ms}$, so $f_\mathrm{in} = \qty{159}{Hz}$. $\tau_\mathrm{f} = \qty{47}{µs}$, so $f_\mathrm{f} = \qty{3.39}{kHz}$. Between them the gain is near $R_\mathrm{f}/R_\mathrm{in} = 10$, or $20$ dB, and the minus sign inverts the signal. At $\qty{1}{kHz}$ the two factors of @eq:opa-bandpass have the sizes $6.28/\sqrt{1 + 6.28^2} = 0.988$ and $1/\sqrt{1 + 0.295^2} = 0.959$, so $\lvert H\rvert = 9.47$, or $19.5$ dB.

*Check.* The corners are only a factor of $21$ apart, so neither factor reaches 1 in the band. The largest gain is $9.55$, at $\qty{734}{Hz}$, the geometric mean of the corners, as on @fig:opa-filter-gain(a).
:::

The capacitor $C_\mathrm{in}$ does one more job on one supply. It blocks the steady part of the input, so the input may sit at any level, at the ground or at $V_\mathrm{ref}$. At zero frequency the gain is 0, and the output rests at $V_\mathrm{ref}$, in the middle of its range.

The input resistance of the stage is at least $R_\mathrm{in}$, since the far end of $R_\mathrm{in}$ is the virtual ground. It is $\qty{10}{kΩ}$ in the band, and it rises at low frequency, where $C_\mathrm{in}$ takes over. A source of a few hundred ohms, like a sound card, drives it without trouble.

## The Sallen-Key low-pass

A second-order low-pass falls at $40$ dB per decade, twice as fast as an RC. @sec:sig-second-order built one from a coil and a capacitor. With $C = \qty{100}{nF}$, a corner at $\qty{100}{Hz}$ needs a coil of $L = 1/(\omega_0^2C) = \qty{25}{H}$. That is a heavy coil with a large resistance of its own. The circuit of @fig:opa-active-filters(b) gives the same response with two resistors, two capacitors and a voltage follower. It was published in 1955, as a way to make sharp filters at low frequencies without coils [@sallen1955].

At low frequency both capacitors carry almost nothing, and the follower passes the input with a gain of 1. At high frequency $C_2$ shorts the non-inverting input to the ground. Near the corner, $C_1$ feeds part of the output back to the middle node. This feedback sets the shape of the corner.

::: derivation der:opa-sallen-key (The gain of the Sallen-Key low-pass)
Call the resistors $R_1$, from the input, and $R_2$; call the voltage of their middle node $v_\mathrm{m}$. The follower makes $v_+ = v_\mathrm{out}$, and $v_+$ takes no current. So the current of $R_2$ all flows into $C_2$: $(v_\mathrm{m} - v_\mathrm{out})/R_2 = \mathrm{i}\omega C_2 v_\mathrm{out}$, and $v_\mathrm{m} - v_\mathrm{out} = \mathrm{i}\omega R_2C_2v_\mathrm{out}$. At the middle node, the current of $R_1$ splits between $R_2$ and $C_1$, which both end at $v_\mathrm{out}$:
$$ \frac{v_\mathrm{in} - v_\mathrm{m}}{R_1} = (v_\mathrm{m} - v_\mathrm{out})\left(\frac{1}{R_2} + \mathrm{i}\omega C_1\right) . $$
Put in $v_\mathrm{m} - v_\mathrm{out}$ and solve for the ratio:
$$ H(\omega) = \frac{1}{1 - \omega^2R_1R_2C_1C_2 + \mathrm{i}\omega C_2(R_1 + R_2)} . $$ {#eq:opa-sallen-key}
This is @eq:sig-lowpass2 with $x = \omega/\omega_0$, where
$$ \omega_0 = \frac{1}{\sqrt{R_1R_2C_1C_2}} , \qquad Q = \frac{\sqrt{R_1R_2C_1C_2}}{C_2(R_1 + R_2)} . $$ {#eq:opa-sallen-key-q}
With $R_1 = R_2 = R$, these become $\omega_0 = 1/(R\sqrt{C_1C_2})$ and $Q = \tfrac{1}{2}\sqrt{C_1/C_2}$.
:::

The quality factor depends only on the ratio of the capacitors. Equal capacitors give $Q = 0.5$, a soft corner. $C_1 = 2C_2$ gives $Q = 1/\sqrt{2}$, the flat Butterworth response of @sec:sig-second-order. A larger ratio gives a peak, as the RLC circuit with a small resistance did.

::: example ex:opa-sallen-key (A Sallen-Key low-pass at 1 kHz)
*Problem.* A Sallen-Key low-pass has $R_1 = R_2 = \qty{10}{kΩ}$, $C_1 = \qty{22}{nF}$ and $C_2 = \qty{10}{nF}$. Find its corner and its $Q$, and compare its gain at $\qty{10}{kHz}$ with that of an RC low-pass of the same corner.

*Solution.* $\sqrt{C_1C_2} = \qty{14.8}{nF}$, so $f_0 = 1/(2\pi R\sqrt{C_1C_2}) = \qty{1.07}{kHz}$. $Q = \tfrac{1}{2}\sqrt{2.2} = 0.742$, a little above the Butterworth value. At $\qty{10}{kHz}$, $x = 9.32$, and @eq:opa-sallen-key gives $\lvert H\rvert = 0.0115$, or $-38.8$ dB. The RC low-pass gives $1/\sqrt{1 + 9.32^2} = 0.107$, or $-19.4$ dB.

*Check.* A decade above the corner, the second order is about $20$ dB further down than the first, as the two slopes say. By @eq:sig-peak the peak is only $1.004$, or $+0.04$ dB: the pass band is flat to within the tolerance of the parts.
:::

::: figure fig:opa-filter-gain {fig=e2-05-filter-gain width=1}
The Bode plots of gain of the filters of @fig:opa-active-filters. (a) The band-pass of @ex:opa-band, with its straight-line sketch dashed. The sketch is flat at $20$ dB from $\qty{159}{Hz}$ to $\qty{3.39}{kHz}$ and slopes at $20$ dB per decade on each side. The true curve peaks at $19.6$ dB. (b) The Sallen-Key low-pass of @ex:opa-sallen-key (solid) and an RC low-pass with the same corner, $\qty{1.07}{kHz}$ (dashed). A decade above the corner the Sallen-Key filter is $19$ dB further down.
:::

The $\qty{22}{nF}$ is the nearest value of the E12 series to the $\qty{20}{nF}$ of the Butterworth response, and it is close enough. Parts of $5$ % move the corner and the $Q$ by a few per cent, which a plot in decibels hardly shows.

## Stages in a chain, and the limits

The output of an active filter comes from the op-amp, so a chain of active stages multiplies their responses, with no loading. Two Sallen-Key stages in a row make a filter of the fourth order, which falls at $80$ dB per decade. Put the band-pass of @ex:opa-band in front of the low-pass of @ex:opa-sallen-key. The chain passes a band from $\qty{159}{Hz}$ to about $\qty{1}{kHz}$, with a gain of 10 and a steep upper side. The Sallen-Key stage passes the steady level of its input, so it belongs after the band-pass, whose output rests at $V_\mathrm{ref}$.

The golden rules hold only while the op-amp has gain to spare, and its gain falls with frequency, as @sec:opa-real shows. A filter whose corner is near the gain-bandwidth product of the op-amp gets neither its corner nor its $Q$ right. Far above the corner, a real Sallen-Key filter also stops falling. The signal leaks through $C_1$ straight to the output, which the op-amp holds less firmly as its gain runs out. For the corners of this section, near $\qty{1}{kHz}$, the MCP6002 has gain to spare by a factor of about a thousand.

::: check chk:opa-filters
1. A band-pass stage as in @fig:opa-active-filters(a) has $R_\mathrm{in} = \qty{4.7}{kΩ}$, $C_\mathrm{in} = \qty{1.0}{\mu F}$, $R_\mathrm{f} = \qty{47}{kΩ}$ and $C_\mathrm{f} = \qty{1.0}{nF}$. Find its two corners and its gain in the middle of the band, in dB.
2. A Sallen-Key low-pass has $R_1 = R_2 = \qty{10}{kΩ}$ and $C_1 = C_2 = \qty{10}{nF}$. Find $f_0$ and $Q$. Is its corner sharper or softer than the Butterworth one?
3. With $C_2 = \qty{4.7}{nF}$, which $C_1$ gives the Butterworth response? Which E12 value would you take, and what $Q$ does it give?
4. Why can two active stages be put in a chain without changing each other's response, while two RC filters cannot?
:::
