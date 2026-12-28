---
title: The gain for small signals
---

The biased stage of @fig:trn-bias carries $\qty{0.88}{mA}$ and has its collector at $\qty{4.9}{V}$. A signal of a few millivolts at the base moves the current a little about that point. The law of the transistor is an exponential, not a straight line. For small enough steps, though, any smooth curve looks straight, as for the diode of @sec:dio-shockley. This section replaces the transistor by that straight line, a small model with two parts. From it come the gain of the stage, its input and output resistances, and the capacitors that let the signal in and out.

## The transconductance

The collector current follows @eq:trn-ic, $I_\mathrm{C} = I_\mathrm{S}\,\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}}$. Its slope against $V_\mathrm{BE}$ is the current itself divided by $V_\mathrm{T}$:
$$ g_\mathrm{m} = \frac{\mathrm{d}I_\mathrm{C}}{\mathrm{d}V_\mathrm{BE}} = \frac{I_\mathrm{C}}{V_\mathrm{T}} . $$ {#eq:trn-gm}

::: definition def:trn-gm (Transconductance)
The **transconductance** $g_\mathrm{m}$ of a transistor at its operating point is the change of the output current for each unit change of the input voltage, for small changes. For a bipolar transistor in the active region, $g_\mathrm{m} = I_\mathrm{C}/V_\mathrm{T}$. Its unit is the siemens, the ampere per volt.
:::

At $\qty{0.88}{mA}$ and $\qty{25}{°C}$, $g_\mathrm{m} = \qty{0.88}{mA}/\qty{25.7}{mV} = \qty{34}{mS}$. One millivolt more at the base gives $\qty{34}{\mu A}$ more in the collector. The result holds for every bipolar transistor, large or small, from any maker. It depends only on the current and the temperature, not on $I_\mathrm{S}$ or $\beta$. A transistor at $\qty{1}{mA}$ always has $g_\mathrm{m} = \qty{39}{mS}$ at $\qty{25}{°C}$.

What does the base see? A change $i_\mathrm{c}$ of the collector current comes with a change $i_\mathrm{b} = i_\mathrm{c}/\beta$ of the base current. Seen from the base, the junction is then a resistance $r_\pi = v_\mathrm{be}/i_\mathrm{b} = \beta/g_\mathrm{m}$. For $\beta = 150$ that is $\qty{4.4}{kΩ}$. The collector side has a resistance too. The Early effect of @fig:trn-output tilts the curves, and the tilt is a resistance $r_\mathrm{o} \approx (V_\mathrm{A} + V_\mathrm{CE})/I_\mathrm{C}$. With an Early voltage of $\qty{120}{V}$ it is $\qty{140}{kΩ}$, large beside the other resistors of the stage.

::: figure fig:trn-model {fig=e2-04-model width=0.7}
The model of a bipolar transistor for small signals at its operating point. Between the base and the emitter, a resistance $r_\pi = \beta/g_\mathrm{m}$. From the collector to the emitter, a current source $g_\mathrm{m}v_\mathrm{be}$ that the voltage of the base controls, with the output resistance $r_\mathrm{o}$ across it. For the stage of @fig:trn-bias, $g_\mathrm{m} = \qty{34}{mS}$, $r_\pi = \qty{4.4}{kΩ}$ and $r_\mathrm{o} = \qty{140}{kΩ}$.
:::

@fig:trn-model puts the three parts together. Lower-case letters stand for the small changes about the operating point, as $v_\mathrm{be}$ and $i_\mathrm{c}$. The model is linear, so the tools of Chapter 1 apply to it: Kirchhoff's laws, Thévenin, superposition. It holds as long as $v_\mathrm{be}$ stays small beside $V_\mathrm{T}$. The next section finds what "small" means in numbers.

## The gain of the stage

::: figure fig:trn-amp {fig=e2-04-amp width=0.8}
The stage of @fig:trn-bias made into an amplifier. A capacitor of $\qty{10}{\mu F}$ couples the source into the base, and one of $\qty{10}{\mu F}$ couples the collector out to the load. A capacitor of $\qty{470}{\mu F}$ across the emitter resistor joins the emitter to the ground for signals. The steady voltages stay as in @fig:trn-bias.
:::

@fig:trn-amp adds three capacitors to the biased stage. The coupling capacitors pass the signal but block the steady voltages. So the source does not upset the bias, and the load does not see the $\qty{4.9}{V}$ of the collector. The bypass capacitor across $R_\mathrm{E}$ joins the emitter to the ground for signals, and leaves the steady current as it was.

For signals, each capacitor is a short, and so is the battery, whose voltage does not change. The base then sees $R_1$ and $R_2$ in parallel, both to the ground. The collector sees $R_\mathrm{C}$ to the ground. The model of @fig:trn-model gives $i_\mathrm{c} = g_\mathrm{m}v_\mathrm{in}$, and the transistor draws this current through $R_\mathrm{C}$ in parallel with $r_\mathrm{o}$. The collector voltage then falls by $i_\mathrm{c}(R_\mathrm{C} \parallel r_\mathrm{o})$, so the gain of the stage is
$$ A = \frac{v_\mathrm{out}}{v_\mathrm{in}} = -g_\mathrm{m}(R_\mathrm{C} \parallel r_\mathrm{o}) \approx -g_\mathrm{m}R_\mathrm{C} . $$ {#eq:trn-gain}
The minus sign says that the output is upside down: more current means a lower collector. For the stage of @fig:trn-amp, $A = -\qty{34.1}{mS} \times \qty{4.55}{kΩ} = -155$, or $\qty{43.8}{dB}$. A signal of $\qty{5}{mV}$ from a microphone becomes $\qty{0.78}{V}$.

Where does a gain of 155 come from? $g_\mathrm{m}R_\mathrm{C} = I_\mathrm{C}R_\mathrm{C}/V_\mathrm{T}$ is the steady drop across the collector resistor in units of $V_\mathrm{T}$. Here that is $\qty{4.1}{V}/\qty{25.7}{mV} = 160$. A larger gain needs a larger drop, and a supply of $\qty{9}{V}$ limits it to a few hundred.

The source and the load see two resistances. The input resistance is $R_1 \parallel R_2 \parallel r_\pi = \qty{2.9}{kΩ}$, and a source with a Thévenin resistance of its own loses part of its signal across it. The output is a Thévenin source with resistance $R_\mathrm{C} \parallel r_\mathrm{o} = \qty{4.5}{kΩ}$. A load of $\qty{10}{kΩ}$ in parallel lowers the gain to $-g_\mathrm{m}(R_\mathrm{C} \parallel r_\mathrm{o} \parallel R_\mathrm{L}) = -107$.

::: example ex:trn-corners (The low corners of the amplifier)
*Problem.* Each capacitor of @fig:trn-amp makes a high-pass. Find the three corner frequencies, with a source of negligible resistance and a load of $\qty{10}{kΩ}$.

*Solution.* The input capacitor works into the input resistance of $\qty{2.87}{kΩ}$, a corner of $1/(2\pi \times \qty{2.87}{kΩ} \times \qty{10}{\mu F}) = \qty{5.5}{Hz}$. The output capacitor works into $\qty{4.5}{kΩ}$ and $\qty{10}{kΩ}$ in series, a corner of $\qty{1.1}{Hz}$. The bypass capacitor sees the emitter, and that is a low resistance. A change $v_\mathrm{e}$ at the emitter, with the base held, changes the current by $g_\mathrm{m}v_\mathrm{e}$, so the emitter looks like $1/g_\mathrm{m} = \qty{29}{Ω}$. In parallel with $R_\mathrm{E}$ it is $\qty{28.5}{Ω}$, and the corner is $1/(2\pi \times \qty{28.5}{Ω} \times \qty{470}{\mu F}) = \qty{12}{Hz}$.

*Check.* The bypass sets the lowest note that the amplifier passes at full gain. With $\qty{100}{\mu F}$ in its place, the corner would be $\qty{56}{Hz}$, and the low notes of a voice would lose gain. That is why the bypass is the largest of the three capacitors.
:::

## Gain from two resistors

Take the bypass capacitor away. The emitter then follows the signal, and only part of the input reaches the junction. The current through $R_\mathrm{E}$ is about $i_\mathrm{c}$, so $v_\mathrm{in} = v_\mathrm{be} + i_\mathrm{c}R_\mathrm{E} = i_\mathrm{c}(1/g_\mathrm{m} + R_\mathrm{E})$. The gain becomes
$$ A = -\frac{R_\mathrm{C}}{R_\mathrm{E} + 1/g_\mathrm{m}} . $$ {#eq:trn-degen}
For the stage of @fig:trn-amp without its bypass, $A = -\qty{4.7}{kΩ}/(\qty{1.0}{kΩ} + \qty{29}{Ω}) = -4.6$.

::: definition def:trn-degeneration (Emitter degeneration)
**Emitter degeneration** is a resistor in the emitter of a transistor that the signal also sees. When it is large beside $1/g_\mathrm{m}$, the gain of the stage approaches $-R_\mathrm{C}/R_\mathrm{E}$, a ratio of two resistors that no longer depends on $\beta$, on the current or on the temperature.
:::

Why give up most of the gain? The gain of 4.6 is small, but it is reliable. When $R_\mathrm{E}$ is large beside $1/g_\mathrm{m}$, the gain hardly depends on $g_\mathrm{m}$, and so hardly on the current or the temperature. The input resistance also rises. The base now sees $r_\pi + (\beta + 1)R_\mathrm{E} = \qty{155}{kΩ}$, and with the divider in parallel the input is $\qty{7.8}{kΩ}$. A designer who needs more gain splits the emitter resistor. Only one part is bypassed, and the other sets the gain. An unbypassed $\qty{100}{Ω}$ above a bypassed $\qty{820}{Ω}$ gives about $-\qty{4.7}{kΩ}/\qty{127}{Ω} = -37$, and the lab of this chapter builds that stage. A gain set by resistors in place of the transistor is the idea of the operational amplifier of Chapter 5, carried out with feedback.

::: check chk:trn-small-signal
1. Find $g_\mathrm{m}$ and $r_\pi$ of a 2N3904 with $\beta = 200$ at $\qty{0.10}{mA}$ and at $\qty{10}{mA}$, at $\qty{25}{°C}$.
2. Double $R_\mathrm{C}$ in @fig:trn-amp and keep the current. What happens to the gain, and to the steady collector voltage? Why can this not go on?
3. In @fig:trn-amp the battery is a short for signals. Why? What does that say about a battery with a large internal resistance?
4. The bypass capacitor is removed. By what factor does the gain change when $\beta$ goes from 100 to 300?
:::
