---
title: The limits of one transistor
---

The model of @fig:trn-model is a straight line drawn on an exponential. It is good for small signals, and the gain of @eq:trn-gain follows from it. A real signal is not always small, and a real stage meets three limits. The exponential bends a large signal out of shape. The supply and saturation cut the swing off. The capacitance of the transistor, multiplied by the gain, takes away the high frequencies. This section puts numbers on each limit for the amplifier of @fig:trn-amp. Together they explain why a good amplifier needs more than one transistor.

## The exponential bends the signal

Put a sine $v_\mathrm{be} = V\cos\omega t$ on the base of the stage, with the emitter bypassed. With $x = V/V_\mathrm{T}$, the collector current is
$$ I_\mathrm{C}\,\mathrm{e}^{x\cos\omega t} = I_\mathrm{C}\left(1 + x\cos\omega t + \frac{x^2}{2}\cos^2\omega t + \dots\right) . $$
Since $\cos^2\omega t = \tfrac12(1 + \cos 2\omega t)$, the third term holds a part at twice the frequency, of amplitude $I_\mathrm{C}x^2/4$. Beside the part $I_\mathrm{C}x$ at the frequency of the signal, the second harmonic has the relative size
$$ \mathrm{HD}_2 \approx \frac{x}{4} = \frac{V}{4V_\mathrm{T}} . $$ {#eq:trn-hd2}

::: definition def:trn-distortion (Harmonic distortion)
**Harmonic distortion** is the change of shape of a sine by a part that is not linear, seen as harmonics of the signal that were not in the input. The *second-harmonic distortion* $\mathrm{HD}_2$ is the amplitude of the harmonic at twice the frequency divided by the amplitude at the frequency of the signal.
:::

A distortion of 1 % needs $V = 4 \times 0.01 \times \qty{25.7}{mV} = \qty{1.0}{mV}$. With the gain of 155 that is an output of only $\qty{0.16}{V}$. At $\qty{10}{mV}$ in, @eq:trn-hd2 gives nearly 10 %. The current then rises by 48 % on one half of the cycle and falls by only 32 % on the other, as in @fig:trn-distortion(a). The ear hears a few percent of distortion in a pure tone, and a good amplifier keeps it far below 0.1 %.

::: figure fig:trn-distortion {fig=e2-04-distortion width=1}
The distortion of the stage of @fig:trn-amp, from the exponential law of @eq:trn-ic. (a) The collector current for a sine of $\qty{10}{mV}$ at the base with the emitter bypassed (solid), against a sine of the same amplitude (dashed). The current rises by 48 % and falls by 32 %. (b) The second-harmonic distortion against the amplitude of the output, with the emitter bypassed (gain 155) and with $\qty{100}{Ω}$ of degeneration (gain 37). At the same output, degeneration lowers the distortion about five times.
:::

Degeneration helps here too. With $R_\mathrm{E}$ unbypassed, the junction sees only a part of the input, $v_\mathrm{be} = v_\mathrm{in}/(1 + g_\mathrm{m}R_\mathrm{E})$. The rest appears across $R_\mathrm{E}$, which is linear. The emitter resistor also works as a feedback loop that corrects the bend of the exponential. For the same output, the second harmonic falls by about the factor $1 + g_\mathrm{m}R_\mathrm{E}$. With an unbypassed $\qty{100}{Ω}$ at $\qty{0.95}{mA}$, that factor is $1 + \qty{36.9}{mS} \times \qty{100}{Ω} = 4.7$. @fig:trn-distortion(b) shows the gain traded for linearity: an output of $\qty{1}{V}$ has 6.2 % at full gain and 1.3 % with degeneration.

## The swing is cut off

How large can the output get? The steady collector voltage of @fig:trn-amp is $\qty{4.9}{V}$, and the signal swings about it. Downwards, the collector cannot pass the edge of saturation, about $\qty{0.2}{V}$ above the emitter at $\qty{0.9}{V}$. That leaves $\qty{3.8}{V}$. Upwards, the current cannot fall below zero. With no load, that lets the collector rise to the supply, $\qty{4.1}{V}$ higher. With a load of $\qty{10}{kΩ}$ through the output capacitor, the current of the load also comes from the transistor. The collector can then rise only by $I_\mathrm{C}(R_\mathrm{C} \parallel R_\mathrm{L}) = \qty{0.88}{mA} \times \qty{3.2}{kΩ} = \qty{2.8}{V}$. Beyond these limits, the output is cut flat, as at the full scale of the sound card in @sec:sig-sound-card. At full gain the stage distorts badly long before it clips. With degeneration it may clip first.

## The capacitance is multiplied by the gain

Inside the transistor, the two junctions have capacitances of a few picofarads. The data sheet of the 2N3904 gives at most $\qty{4}{pF}$ from the collector to the base [@onsemi2021bjt]. That small capacitor joins the output to the input, and the output moves the other way, 155 times as much. A change $v$ at the base puts $v(1 + 155)$ across the capacitor. So it draws the current of a capacitor $156 \times \qty{4}{pF} = \qty{620}{pF}$ to the ground. This multiplication of a capacitance by the gain is the *Miller effect*.

::: example ex:trn-miller (The top corner of the amplifier)
*Problem.* A microphone with a Thévenin resistance of $\qty{2.0}{kΩ}$ drives the amplifier of @fig:trn-amp. Estimate the high corner frequency that the Miller effect sets.

*Solution.* Seen from the capacitor, the source and the input resistance of $\qty{2.9}{kΩ}$ are in parallel: $\qty{2.0}{kΩ} \parallel \qty{2.9}{kΩ} = \qty{1.2}{kΩ}$. The low-pass of $\qty{1.2}{kΩ}$ and $\qty{620}{pF}$ has its corner at $1/(2\pi \times \qty{1.2}{kΩ} \times \qty{620}{pF}) = \qty{0.21}{MHz}$.

*Check.* The capacitance of the base and the emitter adds to the $\qty{620}{pF}$, and with it the corner falls further. It stays far above $\qty{20}{kHz}$, so the Miller effect does not limit an audio amplifier of this gain. With a source of $\qty{100}{kΩ}$, as a guitar pickup, the corner would fall to $\qty{90}{kHz}$, and for a larger gain proportionally lower.
:::

## What one transistor cannot do

The three limits all come from the transistor, and they all depend on $g_\mathrm{m}$ and so on the current. Degeneration, the first remedy, gives up gain to buy linearity and stability. Better amplifiers use several transistors: one to give gain, and others to raise the input resistance, lower the output resistance and fix the bias. Then they take a large gain and trade most of it back through feedback. The result is the operational amplifier of Chapter 5. Its gain is set by two resistors, as in @eq:trn-degen, but with far less distortion.

::: check chk:trn-limits
1. At what input amplitude does the bypassed stage reach 5 % of second harmonic? What is its output then?
2. In which direction is the output of @fig:trn-distortion(a) stretched, up or down? The collector current rises more than it falls.
3. Why does a stage with a gain of 10 suffer much less from the Miller effect than a stage with a gain of 155?
:::
