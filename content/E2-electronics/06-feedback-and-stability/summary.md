---
title: Summary
---

- A feedback loop has a forward block of gain $A$ and a node that subtracts. Its feedback block returns the fraction $\beta_\mathrm{f}$ of the output. The closed-loop gain is $G = A/(1 + L)$, with the loop gain $L = A\beta_\mathrm{f}$, the gain once round the loop. As $L$ grows, $G$ tends to $1/\beta_\mathrm{f}$.
- The feedback is negative when the signal that comes back opposes the change that caused it. The error is then the input divided by $1 + L$.
- A small change of $A$ reaches $G$ divided by $1 + L$. With $A = 10^5$ and $\beta_\mathrm{f} = 0.01$, $L = 1000$, and a fall of 10 % in $A$ moves $G$ by 0.011 %. A change of the feedback block comes through in full, so the gain is as good as the feedback block.
- An error that the forward block adds to its output is also divided by $1 + L$. A push-pull pair leaves a sine at $\qty{1}{kHz}$ dead for $\qty{0.2}{ms}$ at each crossing. With the loop closed round the pair, an error above $\qty{2}{mV}$ lasts only about $\qty{8}{\mu s}$. The op-amp needs that time to jump its output across the gap of $\qty{1.2}{V}$.
- Feedback trades gain for band. A loop with $\beta_\mathrm{f} = 0.01$ moves the corner of the MCP6002 from $\qty{2.5}{Hz}$ to $\qty{10}{kHz}$, and the gain falls by the same factor.
- A sine that comes back with a phase of $-180^\circ$ adds to the input: the feedback is positive. If $\lvert L\rvert > 1$ there, the signal grows on every trip until something clips.
- The phase margin $\varphi_\mathrm{m}$ is $180^\circ$ plus the phase of $L$ at the crossing frequency $f_\mathrm{x}$, where $\lvert L\rvert = 1$. A loop is steady when the margin is positive, and calm when it is about $60^\circ$ or more.
- A factor $1/(1 + \mathrm{i}f/f_\mathrm{c})$ in a loop gain is a pole. One pole turns the phase by at most $90^\circ$. A loop of one op-amp and a feedback block of resistors keeps a margin of $90^\circ$ and cannot oscillate. A second pole at $f_2$ makes the loop a second-order circuit with $f_\mathrm{n} = \sqrt{f_\mathrm{u}f_2}$ and $Q = \sqrt{f_\mathrm{u}/f_2}$. With $f_2 = 0.71f_\mathrm{u}$ the margin is $45^\circ$, $Q = 1.19$ and a step overshoots by 23 %.
- At $f_\mathrm{x}$ the closed-loop gain has the size $(1/\beta_\mathrm{f})/[2\sin(\varphi_\mathrm{m}/2)]$: $1/\beta_\mathrm{f}$ at $60^\circ$, 1.31 times that at $45^\circ$, 21 times at $2.7^\circ$.
- The capacitance $C_\mathrm{d} = \qty{70}{pF}$ of the BPW34 makes a second pole at $\qty{2274}{Hz}$ in the photodiode amplifier with $R_\mathrm{f} = \qty{1}{MΩ}$. With no capacitor across $R_\mathrm{f}$ the margin is $2.7^\circ$, $Q = 21$, and a step of $\qty{1.5}{V}$ jumps to $\qty{2.89}{V}$ and rings at $\qty{47.7}{kHz}$.
- A capacitor $C_\mathrm{f}$ across $R_\mathrm{f}$ puts a zero in the feedback block and mends the loop. $C_\mathrm{f} \approx \sqrt{C_\mathrm{d}/(2\pi R_\mathrm{f}f_\mathrm{GBW})} = \qty{3.3}{pF}$ gives $53^\circ$. With $\qty{5}{pF}$ the overshoot is 2.9 % and the output settles in $\qty{23}{\mu s}$; with $\qty{10}{pF}$ there is none, and it settles in $\qty{42}{\mu s}$.
- By the Barkhausen criterion, a loop keeps a sine of frequency $f_0$ going with no input if its gain once round is exactly 1 at $f_0$. Its size is 1, and its phase a whole number of turns. The phase picks the frequency, and the size decides whether the sine grows or dies.
- The Wien bridge oscillator is a non-inverting amplifier of gain $K = 3$ fed through a Wien network. The network returns $1/3$ of the output with no phase at $f_0 = 1/(2\pi RC)$, $\qty{1.59}{kHz}$ with $\qty{10}{kΩ}$ and $\qty{10}{nF}$. With $K$ above 3 the sine grows as $\mathrm{e}^{\sigma t}$ with $\sigma = (K - 3)/(2RC)$; with $K = 3.2$ it reaches $\qty{1}{V}$ from $\qty{1}{\mu V}$ in $\qty{14}{ms}$ and then clips. A lamp or two diodes lower the gain as the output grows and hold $K$ at 3.
- The phase-shift oscillator turns the phase by $180^\circ$ with three sections of $C$ and $R$ at $f_0 = 1/(2\pi\sqrt{6}\,RC)$, where the ladder passes $1/29$. An inverting amplifier with $R_\mathrm{f} = 29R$ closes the loop: $\qty{650}{Hz}$ with $\qty{10}{nF}$ and $\qty{10}{kΩ}$.
- A microphone and a speaker make a loop with the delay $\tau = d/c$. The allowed pitches lie near the multiples of $1/\tau$, $\qty{343}{Hz}$ for $\qty{1}{m}$, and the phase of the band pulls them to about $\qty{320}{Hz}$ apart. The howl takes the allowed pitch with the largest loop gain above 1: $\qty{2407}{Hz}$ at $\qty{1}{m}$, and $\qty{2717}{Hz}$ at $\qty{0.50}{m}$. Less gain or more distance stops it; turning the sign only moves it.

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
