---
title: Integrators and differentiators
---

Put a capacitor in the place of the feedback resistor, and the op-amp starts to compute. The current into a capacitor adds up its charge, so the output keeps a running sum of the input. This section builds that integrator, finds why a real one drifts away, and stops the drift with one more resistor. Then it turns the circuit round to take a derivative, and finds why that is harder.

In this section, as in @fig:opa-single-supply, the op-amp runs on one supply of $\qty{5}{V}$. Its non-inverting input sits at the reference $V_\mathrm{ref} = \qty{2.5}{V}$, and every voltage is measured from that reference. On two supplies the reference would be the ground, and nothing else would change.

## The capacitor in the feedback

::: figure fig:opa-integrator {fig=e2-05-integrator width=0.8}
The inverting integrator. The input current $v_\mathrm{in}/R$ flows on into the capacitor $C$, since the inverting input takes none. The non-inverting input sits at $V_\mathrm{ref}$. The resistor $R_\mathrm{p}$ across the capacitor, drawn in grey, stops the drift of a real op-amp. With $R = \qty{10}{kΩ}$, $C = \qty{100}{nF}$ and $R_\mathrm{p} = \qty{1}{MΩ}$ the circuit integrates above about $\qty{16}{Hz}$.
:::

Leave out $R_\mathrm{p}$ in @fig:opa-integrator for now. Feedback holds the inverting input at $V_\mathrm{ref}$, as in the inverting amplifier. The input voltage then lies across $R$, and the current $v_\mathrm{in}/R$ flows towards the inverting input. The input takes no current, so all of it flows on into the capacitor.

::: derivation der:opa-integrator (The output of an integrator) {lean="none: physics3-lean does not state the circuits of an op-amp yet; the integrator is asked for with the algebra of the ideal op-amp configurations"}
The capacitor has the virtual ground on one side and the output on the other, so its voltage is $-v_\mathrm{out}$. Its charge grows at the rate of the current: $C\,\mathrm{d}(-v_\mathrm{out})/\mathrm{d}t = v_\mathrm{in}/R$. Integrate from the time $0$ to $t$:
$$ v_\mathrm{out}(t) = v_\mathrm{out}(0) - \frac{1}{RC}\int_0^t v_\mathrm{in}(t')\,\mathrm{d}t' . $$ {#eq:opa-integrator}
A constant input $V$ gives a straight ramp of slope $-V/(RC)$.
:::

::: definition def:opa-integrator (Integrator)
An **integrator** is an inverting amplifier with a capacitor $C$ in the place of its feedback resistor. Its output changes at the rate $-v_\mathrm{in}/(RC)$, where $R$ is the input resistor. So the output is minus the integral of the input over $RC$, plus the value it started from.
:::

The product $RC$ is a time, and it sets the scale. With $R = \qty{10}{kΩ}$ and $C = \qty{100}{nF}$, $RC = \qty{1.0}{ms}$. An input of $\qty{1}{V}$ then moves the output by $\qty{1}{V}$ each millisecond.

::: example ex:opa-slope (A square wave into an integrator)
*Problem.* The integrator of @fig:opa-integrator has $R = \qty{10}{kΩ}$ and $C = \qty{100}{nF}$. Its input is a square wave of $\pm\qty{0.20}{V}$ about $V_\mathrm{ref}$, at $\qty{100}{Hz}$. Find the slope of the output, and how far it moves in each half of the period.

*Solution.* By @eq:opa-integrator the slope is $\mp\qty{0.20}{V}/\qty{1.0}{ms} = \mp\qty{200}{V/s}$. A half period lasts $\qty{5.0}{ms}$, so the output moves $\qty{1.0}{V}$ down, then $\qty{1.0}{V}$ up. The output is a triangle of $\qty{1.0}{V}$ from peak to peak.

*Check.* The current is $\qty{0.20}{V}/\qty{10}{kΩ} = \qty{20}{\mu A}$. In $\qty{5.0}{ms}$ it brings $\qty{100}{nC}$, and $\qty{100}{nC}/\qty{100}{nF} = \qty{1.0}{V}$. On one supply the triangle runs from $\qty{2.0}{V}$ to $\qty{3.0}{V}$ when it is centred on $V_\mathrm{ref}$, well inside the range of the MCP6002.
:::

The same circuit reads differently for a sine. The capacitor has the impedance $1/(\mathrm{i}\omega C)$, which takes the place of $R_\mathrm{f}$ in @eq:opa-inverting. The gain is $-1/(\mathrm{i}\omega RC)$. Its size, $1/(\omega RC)$, falls by a factor of ten for each decade of frequency, as the low-pass filter of @sec:sig-bode does above its corner. It is 1 at $f = 1/(2\pi RC) = \qty{159}{Hz}$. A sine comes out shifted by a quarter of a period, since the integral of a sine is a cosine.

This explains the triangle of @ex:opa-slope too. A square wave holds the odd harmonics of @sec:sig-signals, with amplitudes falling as $1/n$. The integrator divides each by its frequency, so the triangle has amplitudes falling as $1/n^2$. Its corners are therefore much softer than those of the square.

## The drift

A real op-amp holds its inputs equal only to within its offset. The offset of @sec:opa-ideal acts like a small voltage in series with the non-inverting input, up to $\pm\qty{4.5}{mV}$ for the MCP6002. For the integrator this is a steady input, and @eq:opa-integrator adds up a steady input for ever.

With $RC = \qty{1.0}{ms}$, an offset of $\qty{4.5}{mV}$ ramps the output at $\qty{4.5}{V/s}$. Starting from $V_\mathrm{ref}$, the output reaches the limit $\qty{25}{mV}$ from the supply in $\qty{2.475}{V}/(\qty{4.5}{V/s}) = \qty{0.55}{s}$. There it stays, and the integrator is dead. The bias current of the inputs does the same, but it is tiny: $\qty{1}{pA}$ charges $\qty{100}{nF}$ at only $\qty{10}{\mu V/s}$. A source with a small steady part, such as a square wave a millivolt off centre, drifts the output as well.

::: figure fig:opa-integrator-wave {fig=e2-05-integrator-wave width=1 interactive=opa-integrator}
The integrator of @ex:opa-slope. (a) Two periods in the steady state, with no offset: the square wave in (above, $\pm\qty{0.20}{V}$) and the triangle out (below, $\qty{1.0}{V}$ from peak to peak about $V_\mathrm{ref}$). The output falls while the input is positive. (b) What the worst offset of the MCP6002, $\qty{4.5}{mV}$, adds to the output over $\qty{1}{s}$. Without $R_\mathrm{p}$ (dashed) it ramps at $\qty{4.5}{V/s}$, and the output stops at the supply after $\qty{0.55}{s}$. With $R_\mathrm{p} = \qty{1}{MΩ}$ (solid) it settles at $\qty{0.45}{V}$, with the time constant $R_\mathrm{p}C = \qty{0.10}{s}$.
:::

The cure is the resistor $R_\mathrm{p}$ across the capacitor. For a steady voltage the capacitor is an open circuit, so the circuit becomes an inverting amplifier of gain $-R_\mathrm{p}/R$. For the offset it is a non-inverting amplifier of gain $1 + R_\mathrm{p}/R$. With $R_\mathrm{p} = \qty{1}{MΩ}$ that is 101, and $\qty{4.5}{mV}$ moves the output by at most $\qty{0.45}{V}$. The triangle of @ex:opa-slope still fits, from $\qty{2.45}{V}$ to $\qty{3.45}{V}$ in the worst case.

The price is a small error in the integral. Above the corner $f_\mathrm{p} = 1/(2\pi R_\mathrm{p}C) = \qty{1.6}{Hz}$ the capacitor carries most of the current, and the circuit integrates. Below it the resistor wins, and the circuit is a plain amplifier of gain $-100$. In the time domain, part of the input current leaks away through $R_\mathrm{p}$ instead of charging $C$. At the tips of the triangle of @ex:opa-slope the output is $\qty{0.50}{V}$ from its middle, so $\qty{0.5}{\mu A}$ leaks. That bends the ramp by $\qty{0.5}{\mu A}/\qty{20}{\mu A} = 2.5$ % there.

A good choice puts $f_\mathrm{p}$ ten times or more below the lowest frequency to be integrated. A larger $R_\mathrm{p}$ integrates better but lets the offset move the output further. Sometimes the integral of a steady input is the point. Then a switch across the capacitor empties it at the start, and the measurement ends before the drift grows.

## Differentiators

Swap the resistor and the capacitor, and the circuit takes a derivative. The input current is now $C\,\mathrm{d}v_\mathrm{in}/\mathrm{d}t$, and it flows on through the feedback resistor $R$:
$$ v_\mathrm{out} = -RC\,\frac{\mathrm{d}v_\mathrm{in}}{\mathrm{d}t} . $$ {#eq:opa-differentiator}
Feed it the triangle of @ex:opa-slope, with slopes of $\pm\qty{200}{V/s}$, and $RC = \qty{1.0}{ms}$ gives back a square wave of $\mp\qty{0.20}{V}$.

::: definition def:opa-differentiator (Differentiator)
A **differentiator** is an inverting amplifier with a capacitor $C$ in the place of its input resistor. Its output is $-RC$ times the rate of change of the input, where $R$ is the feedback resistor.
:::

For a sine the gain is $-\mathrm{i}\omega RC$, and its size grows by ten for each decade. That is the trouble. Noise and hum at high frequencies come out larger than the signal. With an ideal op-amp, the hiss of a sound card at $\qty{20}{kHz}$ would get a gain of $2\pi \times \qty{20}{kHz} \times \qty{1.0}{ms} = 126$. Worse, the capacitor at the input makes the loop ring, or even oscillate, for reasons that Chapter 6 gives.

::: figure fig:opa-differentiator {fig=e2-05-differentiator width=1}
(a) The differentiator, with a resistor $R_\mathrm{s}$ in series with its capacitor to stop the gain growing. (b) The size of the gain against the frequency, on logarithmic scales, for $R = \qty{10}{kΩ}$, $C = \qty{100}{nF}$ and an ideal op-amp. The integrator with $R_\mathrm{p} = \qty{1}{MΩ}$ (falling line) is flat at 100 below $\qty{1.6}{Hz}$. The differentiator with $R_\mathrm{s} = \qty{100}{Ω}$ (rising line) is flat at 100 above $\qty{16}{kHz}$. Both pass a gain of 1 at $\qty{159}{Hz}$. A real MCP6002 runs out of gain first, near $\qty{12.6}{kHz}$ (@sec:opa-real).
:::

The cure is again one resistor. A resistor $R_\mathrm{s}$ in series with the capacitor, as in @fig:opa-differentiator, stops the gain at $R/R_\mathrm{s}$. With $R_\mathrm{s} = \qty{100}{Ω}$ that is 100, reached above $1/(2\pi R_\mathrm{s}C) = \qty{16}{kHz}$, for an ideal op-amp. A real MCP6002 runs out of gain first: its open-loop gain is only 50 at $\qty{20}{kHz}$, and the rising line meets it near $\qty{12.6}{kHz}$, at about 80 (@sec:opa-real). Below about $\qty{1.6}{kHz}$ the circuit still differentiates within 1 %. The two circuits are mirror images on the Bode plot of @fig:opa-differentiator. In practice integrators are far more common. An integral smooths noise away, while a derivative makes it larger.

::: check chk:opa-integrator
1. An integrator has $R = \qty{47}{kΩ}$ and $C = \qty{1.0}{\mu F}$, and no $R_\mathrm{p}$. A steady $\qty{0.50}{V}$ above $V_\mathrm{ref}$ arrives at its input. Find the slope of the output, and the time it takes to go from $V_\mathrm{ref}$ to $\qty{25}{mV}$ above the ground.
2. Find the size of the gain of the integrator of @ex:opa-slope for a sine of $\qty{1}{kHz}$. At what frequency is it 1?
3. The same integrator has $R_\mathrm{p} = \qty{1}{MΩ}$, and its chip an offset of $\qty{2.0}{mV}$. How far does the middle of the output move?
4. A differentiator has $R = \qty{10}{kΩ}$, $C = \qty{100}{nF}$ and $R_\mathrm{s} = \qty{1.0}{kΩ}$. What is its largest gain, and above what frequency is it reached?
:::
