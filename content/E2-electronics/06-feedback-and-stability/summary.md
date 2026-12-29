---
title: Summary
---

- A feedback loop has a forward block of gain $A$, a node that subtracts, and a feedback block that returns the fraction $\beta_\mathrm{f}$ of the output. The closed-loop gain is $G = A/(1 + L)$, with the loop gain $L = A\beta_\mathrm{f}$. As $L$ grows, $G$ tends to $1/\beta_\mathrm{f}$.
- The feedback is negative when the signal that comes back opposes the change that caused it. The error is then the input divided by $1 + L$. A change of $A$, or an error that the forward block adds to its output, is divided by $1 + L$ as well. A change of the feedback block comes through in full.
- With the loop closed round a push-pull pair, the dead time at each crossing shrinks from $\qty{0.2}{ms}$ to a few microseconds, the time the op-amp needs to jump across the gap.
- Feedback trades gain for band: the corner of the forward block moves up by the factor $1 + L$, and the gain falls by the same factor.
- A sine that comes back with a phase of $-180^\circ$ adds to the input, and the feedback is positive. In a loop whose size only falls with the frequency, it grows on every trip if $\lvert L\rvert > 1$ there.
- The phase margin $\varphi_\mathrm{m}$ is $180^\circ$ plus the phase of $L$ at the crossing frequency $f_\mathrm{x}$, where $\lvert L\rvert = 1$. A loop is stable when the margin is positive, and calm when it is about $60^\circ$ or more.
- One pole turns the phase by at most $90^\circ$, so a loop of one op-amp and resistors cannot oscillate. A second pole at $f_2$ makes a second-order loop with $f_\mathrm{n} = \sqrt{f_\mathrm{u}f_2}$ and $Q = \sqrt{f_\mathrm{u}/f_2}$. At $f_\mathrm{x}$ the closed-loop gain has the size $(1/\beta_\mathrm{f})/[2\sin(\varphi_\mathrm{m}/2)]$.
- The capacitance of a photodiode is a second pole in its amplifier, and without a capacitor across $R_\mathrm{f}$ the loop rings. A capacitor $C_\mathrm{f} \approx \sqrt{C_\mathrm{d}/(2\pi R_\mathrm{f}f_\mathrm{GBW})}$ puts a zero in the feedback block and mends the loop.
- By the Barkhausen criterion, a loop keeps a sine of frequency $f_0$ going with no input if its gain once round is 1 at $f_0$. The phase picks the frequency, and the size decides whether the sine grows or dies.
- The Wien bridge oscillator feeds a non-inverting amplifier of gain $K = 3$ through a network that returns $1/3$ with no phase at $f_0 = 1/(2\pi RC)$. Above $K = 3$ the sine grows as $\mathrm{e}^{\sigma t}$ with $\sigma = (K - 3)/(2RC)$ until it clips, unless a lamp or two diodes hold $K$ at 3.
- The phase-shift oscillator turns the phase by $180^\circ$ with three sections of $C$ and $R$ at $f_0 = 1/(2\pi\sqrt{6}\,RC)$, where the ladder passes $1/29$; an inverting amplifier of gain 29 closes the loop.
- A microphone and a speaker make a loop with the delay $\tau = d/c$. The allowed pitches lie near the multiples of $1/\tau$, and the howl takes the one with the largest loop gain above 1, near the peak of the band. Less gain or more distance stops it; turning the sign only moves it.

- A comparator fed with a slow, noisy signal switches many times near its threshold. A Schmitt trigger feeds the fraction $\beta_\mathrm{f} = R_1/(R_1 + R_2)$ of its output back to the non-inverting input. A rising input switches it at $V_\mathrm{T+}$ and a falling one at $V_\mathrm{T-}$, with the gap $\beta_\mathrm{f}(V_\mathrm{OH} - V_\mathrm{OL})$ between them. In between, the output keeps its last state: a hysteresis of a circuit.
- Positive feedback with a loop gain above 1 and no delay does not oscillate: it takes the output to a supply and holds it there.
- A relaxation oscillator charges a capacitor through $R$ from its own output, between the two thresholds of a Schmitt trigger. For outputs that swing equally about the reference, $T = 2RC\ln[(1 + \beta_\mathrm{f})/(1 - \beta_\mathrm{f})]$. Its output is a square wave, set by $RC$ and the thresholds, not by a resonance.
- The thresholds of a 74HC14 may lie anywhere in wide windows, so an oscillator of one gate can vary between chips by a factor of nearly six.
- The 555 timer holds a divider of three equal resistors, two comparators at $\tfrac{2}{3}V_\mathrm{CC}$ and $\tfrac{1}{3}V_\mathrm{CC}$, a flip-flop, an output stage and a discharge switch. As an oscillator, $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln 2$, $t_\mathrm{L} = R_\mathrm{B}C\ln 2$ and $f \approx 1.44/[(R_\mathrm{A} + 2R_\mathrm{B})C]$. The supply drops out of the formula, so the frequency hardly depends on it. The output is always high for more than half of each period.
- The formula stops at the discharge switch, whose $\qty{0.15}{V}$ makes $t_\mathrm{L}$ 3.7 % longer on $\qty{9}{V}$, and at resistors above about $\qty{3.4}{MΩ}$ or frequencies above about $\qty{100}{kHz}$. The frequency drifts by 0.015 % for each degree and 0.3 % for each volt. On $\qty{5}{V}$ the high output is only $\qty{3.3}{V}$ at $\qty{100}{mA}$.
- In the lab, the meter reads the supply, the resistors, the capacitors out of the circuit and the frequency; the sound card reads the output through a divider. The time $t_\mathrm{H}$ gives the capacitor in the circuit, and $t_\mathrm{L}/t_\mathrm{H}$ the voltage of the switch. An electrolytic capacitor of $\pm 20$ % can move the frequency by 10 % with no fault.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | the loop gain, $A\beta_\mathrm{f}$, the gain once round a loop | @sec:fbk-loop |
| $A$ | the gain of the forward part of a loop, which may change with the frequency | @sec:fbk-loop |
| $\varphi_\mathrm{m}$ | the phase margin of a loop, 180° plus the phase of the loop gain where its size is 1 | @sec:fbk-stability |
| $f_\mathrm{x}$ | the crossing frequency, where the size of the loop gain is 1 | @sec:fbk-stability |
| $Q$ | the quality factor of a closed loop that rings | @sec:fbk-stability |
| $C_\mathrm{d}$ | the capacitance of a photodiode | @sec:fbk-stability |
| $f_0$ | the frequency of an oscillator | @sec:fbk-oscillators |
| $K$ | the gain of the amplifier of an oscillator; for the howl, the loop gain at the peak of the speaker with the microphone at 1 m | @sec:fbk-oscillators |
| $\tau$ | the delay once round a loop | @sec:fbk-oscillators |
| $V_\mathrm{T+}$ | the upper threshold of a Schmitt trigger | @sec:fbk-schmitt |
| $V_\mathrm{T-}$ | the lower threshold of a Schmitt trigger | @sec:fbk-schmitt |
| $V_\mathrm{OH}$ | the high level of an output | @sec:fbk-schmitt |
| $V_\mathrm{OL}$ | the low level of an output | @sec:fbk-schmitt |
| $R_\mathrm{A}$ | the upper timing resistor of a 555 oscillator, from the supply to pin 7 | @sec:fbk-555 |
| $R_\mathrm{B}$ | the lower timing resistor of a 555 oscillator, from pin 7 to the capacitor | @sec:fbk-555 |
| $t_\mathrm{H}$ | the time for which the output of a 555 is high in each period | @sec:fbk-555 |
| $t_\mathrm{L}$ | the time for which the output of a 555 is low in each period | @sec:fbk-555 |
| $V_\mathrm{d}$ | the voltage across the closed discharge switch of a 555 | @sec:fbk-555 |
