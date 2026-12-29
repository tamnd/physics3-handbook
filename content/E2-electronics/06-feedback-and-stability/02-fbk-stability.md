---
title: Stability
---

The last section treated the loop gain $L$ as a large positive number. It is that only at low frequencies. Every real block delays the signal a little, and the delay turns into a phase that grows with the frequency. At some frequency the signal fed back arrives half a period late. Then the node, which takes it away from the input, in fact adds it. This section finds when such a loop stays calm, when it rings, and when it breaks into oscillation. It ends with the photodiode amplifier of Chapter 5, which rang until a small capacitor was added.

## Feedback that adds

A sine that comes back half a period late has turned upside down. Its phase is $-180^\circ$, and the node subtracts it, so it adds to the input. In @eq:fbk-loop this is a loop gain that is a negative real number. The denominator $1 + L$ shrinks, and near $L = -1$ the closed loop has far more gain than the forward block.

::: definition def:fbk-positive (Positive feedback)
A loop has **positive feedback** at a frequency when the signal that comes back adds to the change that caused it. In @fig:fbk-block this happens where the phase of the loop gain $L$ is $\pm 180^\circ$.
:::

What happens to a small signal that goes round such a loop? If $\lvert L\rvert < 1$, each trip makes it smaller, and it dies away. If $\lvert L\rvert = 1$ exactly, $1 + L = 0$, and the signal comes back the same after every trip. The loop then gives an output with no input at all. In the loops of this book, if $\lvert L\rvert > 1$, the signal grows on every trip until something in the loop clips. That is an oscillator, and @sec:fbk-oscillators builds some on purpose. In an amplifier it is a fault.

Positive feedback is not always a fault. A loop with $\lvert L\rvert > 1$ at zero frequency jumps to one end of its range and stays there. A circuit that remembers one bit works in this way. This chapter needs the other case: a loop meant to be negative that turns positive at high frequencies.

## The phase margin

Harry Nyquist found the test for such a loop in 1932 [@nyquist1932]. For the loops of this book, whose size only falls as the frequency rises, it takes a plain form in a Bode plot. Some loops have a size that rises again at higher frequencies. They can be stable with $\lvert L\rvert > 1$ where the phase is $-180^\circ$, and they need the full test. Find the frequency where the size of the loop gain falls through 1. If the phase there is still above $-180^\circ$, the loop is stable. The distance from $-180^\circ$ says how calm it is.

::: definition def:fbk-phase-margin (Phase margin)
The **phase margin** $\varphi_\mathrm{m}$ of a loop is $180^\circ$ plus the phase of the loop gain at the crossing frequency $f_\mathrm{x}$, where $\lvert L\rvert = 1$. A loop with $\varphi_\mathrm{m} > 0$ is stable; the smaller the margin, the more its closed loop rings.
:::

A factor $1/(1 + \mathrm{i}f/f_\mathrm{c})$, the low-pass of @eq:sig-lowpass, is called a *pole* at $f_\mathrm{c}$. Above $f_\mathrm{c}$ its size falls as $1/f$, and its phase tends to $-90^\circ$ but never goes further. The MCP6002 has one pole, at $\qty{2.5}{Hz}$, so above it $A = f_\mathrm{GBW}/(\mathrm{i}f)$, by @eq:opa-bandwidth. With resistors in the feedback block, $\beta_\mathrm{f}$ has no phase, so the margin is $90^\circ$. A loop with one pole can never oscillate. That is why makers of op-amps give them one slow pole on purpose. All the circuits of Chapter 5 were safe for this reason.

A second pole is enough for trouble. Each pole adds up to $-90^\circ$, so two of them bring the phase close to $-180^\circ$ at high frequencies. Take the loop $L = (f_\mathrm{u}/\mathrm{i}f)/(1 + \mathrm{i}f/f_2)$. The first factor is the op-amp above its pole, and by itself its size would cross 1 at $f_\mathrm{u}$. The second is a pole at $f_2$. @fig:fbk-margin draws this loop.

::: figure fig:fbk-margin {fig=e2-06-margin width=1 interactive=fbk-margin}
A loop of two poles, $L = (f_\mathrm{u}/\mathrm{i}f)/(1 + \mathrm{i}f/f_2)$, with $f_2 = 0.71f_\mathrm{u}$; the frequency is in units of $f_\mathrm{u}$. (a) The size of $L$ falls as $1/f$, then as $1/f^2$ above $f_2$ (dashed), and crosses 1 at $f_\mathrm{x} = 0.71f_\mathrm{u}$. (b) The phase falls from $-90^\circ$ towards $-180^\circ$. At $f_\mathrm{x}$ it is $-135^\circ$, which leaves the phase margin $\varphi_\mathrm{m} = 45^\circ$. In the moving figure you move the second pole and reads the margin, the quality factor of the closed loop and its overshoot.
:::

::: derivation der:fbk-two-pole (The closed loop of a loop with two poles) {lean="none: physics3-lean does not state the closed loop of two poles yet; it is asked for, with its quality factor and the phase margin"}
For the loop of @fig:fbk-margin, the closed loop seen from the feedback block is
$$ \beta_\mathrm{f}G = \frac{L}{1 + L} = \frac{1}{1 + 1/L} = \frac{1}{1 + \mathrm{i}f/f_\mathrm{u} - f^2/(f_\mathrm{u}f_2)} . $$
This has the form of the low-pass of two poles of @eq:sig-lowpass2, $1/(1 - x^2 + \mathrm{i}x/Q)$ with $x = f/f_\mathrm{n}$. Matching the two terms gives
$$ f_\mathrm{n} = \sqrt{f_\mathrm{u}f_2} , \qquad Q = \sqrt{\frac{f_\mathrm{u}}{f_2}} . $$ {#eq:fbk-two-pole}
The crossing solves $\lvert L\rvert = 1$, and there the phase is $-90^\circ - \arctan(f_\mathrm{x}/f_2)$, so $\varphi_\mathrm{m} = 90^\circ - \arctan(f_\mathrm{x}/f_2)$.
:::

A low second pole gives a large $Q$. Chapter 2 showed what that means: a peak in the gain and a step that rings for about $Q$ periods. The table links the margin to the ringing, with the overshoot of a step from @eq:sig-step2.

| $f_2/f_\mathrm{u}$ | $f_\mathrm{x}/f_\mathrm{u}$ | $\varphi_\mathrm{m}$ | $Q$ | Overshoot |
| --- | --- | --- | --- | --- |
| 4 | 0.97 | $76^\circ$ | 0.50 | none |
| 2 | 0.91 | $66^\circ$ | 0.71 | 4.3 % |
| 1.5 | 0.87 | $60^\circ$ | 0.82 | 8.8 % |
| 1 | 0.79 | $52^\circ$ | 1.00 | 16 % |
| 0.71 | 0.71 | $45^\circ$ | 1.19 | 23 % |
| 0.125 | 0.34 | $20^\circ$ | 2.83 | 57 % |

Designers ask for a margin of $45^\circ$ at least, and $60^\circ$ where a clean step matters. Below $45^\circ$ the step overshoots by a quarter or more. A margin of a few degrees gives a loop that rings for many periods after every jolt.

The margin also says how much the closed loop peaks. At $f_\mathrm{x}$ the loop gain has size 1 and phase $\varphi_\mathrm{m} - 180^\circ$, so $L = -\mathrm{e}^{\mathrm{i}\varphi_\mathrm{m}}$ and $\lvert 1 + L\rvert = 2\sin(\varphi_\mathrm{m}/2)$. Since $G = (L/\beta_\mathrm{f})/(1 + L)$,
$$ \lvert G(f_\mathrm{x})\rvert = \frac{1/\beta_\mathrm{f}}{2\sin(\varphi_\mathrm{m}/2)} . $$ {#eq:fbk-peak}
With $60^\circ$ the gain at $f_\mathrm{x}$ is still the ideal $1/\beta_\mathrm{f}$. With $45^\circ$ it is 1.31 times that, and with $2.7^\circ$ it is 21 times.

## The photodiode amplifier that rings

Chapter 5 built a photodiode amplifier with $R_\mathrm{f} = \qty{1}{MΩ}$ and put $\qty{10}{pF}$ across the resistor. Why was that capacitor needed? Chapter 5 left the reason for later. The BPW34 has a capacitance $C_\mathrm{d} = \qty{70}{pF}$ at $\qty{0}{V}$ [@vishay2011bpw34], and that capacitance is the second pole.

::: example ex:fbk-tia (The photodiode amplifier without its capacitor)
*Problem.* An MCP6002 has $R_\mathrm{f} = \qty{1}{MΩ}$ from its output to its inverting input, and a BPW34 with $C_\mathrm{d} = \qty{70}{pF}$ from that input to the reference. Find the loop gain, its crossing frequency and its phase margin. How does the output answer a step of light?

*Solution.* The feedback block is the divider of $R_\mathrm{f}$ and $C_\mathrm{d}$:
$$ \beta_\mathrm{f} = \frac{1}{1 + \mathrm{i}f/f_\mathrm{p}} , \qquad f_\mathrm{p} = \frac{1}{2\pi R_\mathrm{f}C_\mathrm{d}} = \qty{2274}{Hz} . $$
Above $\qty{2.5}{Hz}$ the op-amp gives $A = f_\mathrm{GBW}/(\mathrm{i}f)$, so $L = A\beta_\mathrm{f}$ is the loop of two poles with $f_\mathrm{u} = \qty{1}{MHz}$ and $f_2 = \qty{2274}{Hz}$. Since $f_2 \ll f_\mathrm{u}$, the crossing is near $\sqrt{f_\mathrm{u}f_2} = \qty{47.7}{kHz}$. The phase there is $-90^\circ - \arctan(47.7/2.27) = -177.3^\circ$, so the margin is $2.7^\circ$. By @eq:fbk-two-pole, $Q = \sqrt{10^6/2274} = 21$. A step of light that should move the output by $\qty{1.5}{V}$ makes it jump to $\qty{2.89}{V}$, 93 % too far. It then rings at $\qty{47.7}{kHz}$, and the ringing falls by the factor $\mathrm{e}$ only in $2Q/(2\pi f_\mathrm{n}) = \qty{0.14}{ms}$.

*Check.* For a small margin, @eq:fbk-peak gives a peak of $1/(2\sin 1.35^\circ) = 21$, the same as $Q$. The ringing is at $f_\mathrm{n}$, close to $f_\mathrm{x}$, as in every loop with little margin. The amplifier is close to an oscillator.
:::

::: figure fig:fbk-tia-ring {fig=e2-06-tia-ring width=1}
The output of the photodiode amplifier after the light current steps by $\qty{1.5}{\mu A}$, from a model of the loop with the MCP6002 and $C_\mathrm{d} = \qty{70}{pF}$. (a) With no capacitor across $R_\mathrm{f}$ the output jumps to $\qty{2.89}{V}$ and rings at $\qty{47.7}{kHz}$, still visibly at the end of the $\qty{200}{\mu s}$ drawn. (b) With $C_\mathrm{f} = \qty{2}{pF}$ (dashed) it overshoots by 35 %. With $\qty{5}{pF}$ (colour) it overshoots by 2.9 % and settles within 1 % in $\qty{23}{\mu s}$. With $\qty{10}{pF}$ (ink) it rises with no overshoot and settles in $\qty{42}{\mu s}$.
:::

A capacitor $C_\mathrm{f}$ across $R_\mathrm{f}$ mends the loop. The feedback block becomes
$$ \beta_\mathrm{f} = \frac{1 + \mathrm{i}f/f_\mathrm{z}}{1 + \mathrm{i}f/f_\mathrm{p}'} , \qquad f_\mathrm{z} = \frac{1}{2\pi R_\mathrm{f}C_\mathrm{f}} , \quad f_\mathrm{p}' = \frac{1}{2\pi R_\mathrm{f}(C_\mathrm{f} + C_\mathrm{d})} . $$
Above $f_\mathrm{z}$ the feedback block is the divider of two capacitors, which has no phase, and the loop is back to one pole. Put $f_\mathrm{z}$ at the crossing, $\sqrt{f_\mathrm{GBW}f_\mathrm{p}'}$, and solve for the capacitor. With $C_\mathrm{f}$ small beside $C_\mathrm{d}$ this gives
$$ C_\mathrm{f} \approx \sqrt{\frac{C_\mathrm{d}}{2\pi R_\mathrm{f}f_\mathrm{GBW}}} = \qty{3.3}{pF} , $$ {#eq:fbk-cf}
and a margin of $53^\circ$. A larger capacitor gives more margin, at the cost of signal band. The table gives the numbers of the loop and of @fig:fbk-tia-ring.

| $C_\mathrm{f}$ | $f_\mathrm{x}$ | $\varphi_\mathrm{m}$ | Overshoot | Band of the signal |
| --- | --- | --- | --- | --- |
| 0 | $\qty{47.7}{kHz}$ | $2.7^\circ$ | 93 % | rings |
| $\qty{2}{pF}$ | $\qty{51.3}{kHz}$ | $35^\circ$ | 35 % | peaks |
| $\qty{3.3}{pF}$ | $\qty{58.4}{kHz}$ | $53^\circ$ | 16 % | $\qty{48}{kHz}$ |
| $\qty{5}{pF}$ | $\qty{72.7}{kHz}$ | $68^\circ$ | 2.9 % | $\qty{32}{kHz}$ |
| $\qty{10}{pF}$ | $\qty{126}{kHz}$ | $84^\circ$ | none | $\qty{15.9}{kHz}$ |

The band of the signal is $1/(2\pi R_\mathrm{f}C_\mathrm{f})$, the corner of @eq:sig-corner. Chapter 5 chose $\qty{10}{pF}$, a safe value with a wide margin, and a band of $\qty{15.9}{kHz}$ that is more than enough for a lamp. A designer who needs speed would take $\qty{5}{pF}$, which settles in half the time.

The same story repeats wherever a capacitance hangs on a loop. A long cable on the output of a follower adds a pole. So does the input of the next stage, or the slow part of a sensor. The test is always the same: find $f_\mathrm{x}$ and read the phase there.

::: check chk:fbk-stability
1. A loop has a phase margin of $60^\circ$. How large is its closed-loop gain at $f_\mathrm{x}$, compared with $1/\beta_\mathrm{f}$?
2. A follower built from the MCP6002 drives a cable that adds a pole at $\qty{500}{kHz}$ to its loop. Find $f_\mathrm{x}$, the phase margin and the overshoot of a step.
3. Why can a loop of one op-amp with one pole and a feedback block of resistors never oscillate?
4. The photodiode amplifier has $C_\mathrm{f} = \qty{5}{pF}$. What is the band of the signal, and why does it settle faster than with $\qty{10}{pF}$?
:::
