---
title: Two thresholds
---

The oscillators of the last section make sines, and they need a gain set to exactly the right value. Many circuits want a square wave instead: a clock for a counter, a tone for a buzzer, a light that blinks. A square wave comes more easily from a loop that switches. This section starts from a comparator, gives it positive feedback and two thresholds, and then adds a capacitor to make it switch by itself.

## A comparator that chatters

An op-amp with no feedback is a comparator, as @fig:opa-open-loop showed. Feed a slow signal into its inverting input and a fixed voltage into the other. The output sits at one supply while the signal is below the fixed voltage, and at the other supply while it is above. Take a light sensor at dusk that should switch a lamp on, or a thermometer that should start a fan. Its voltage rises slowly through the threshold, by a few volts each second.

Every real signal carries noise. Near the threshold the noise moves the signal back and forth across it many times. The comparator follows each crossing, since its output moves at $\qty{0.6}{V/\mu s}$ and a full swing takes about $\qty{8}{\mu s}$. So the output jumps between its supplies a few dozen times before it settles. The lamp flickers, and a counter fed by the comparator counts every jump. This is called *chatter*.

::: figure fig:fbk-chatter {fig=e2-06-chatter width=1 interactive=fbk-schmitt}
A ramp that rises by $\qty{10}{V/s}$ from $\qty{2.1}{V}$ to $\qty{2.9}{V}$ in $\qty{80}{ms}$, with a noise of $\qty{20}{mV}$ rms, at the inverting input of an MCP6002 on $\qty{5.0}{V}$. (a) A comparator with its threshold at $\qty{2.50}{V}$: its output changes 27 times, first at $\qty{36.5}{ms}$. (b) The Schmitt trigger of @fig:fbk-schmitt, with its thresholds at $\qty{2.725}{V}$ and $\qty{2.275}{V}$: its output falls once, at $\qty{60.6}{ms}$, and stays low. In the moving figure you set the noise and the gap between the thresholds.
:::

@fig:fbk-chatter (a) shows it for a ramp of $\qty{10}{V/s}$ with a noise of $\qty{20}{mV}$ rms. The noise takes the signal across the threshold while the ramp is within some tens of millivolts of it. The output changes 27 times, from $\qty{36.5}{ms}$ to $\qty{42.5}{ms}$. A cleaner signal would chatter less, but no signal is free of noise. A slower one would chatter for longer.

The cure is to move the threshold once the output has switched. After the output falls, the threshold should drop below the signal, out of reach of the noise. After it rises again, the threshold should go back up. The output itself can move the threshold, through a fraction of it fed back to the other input. The feedback is then positive.

## The Schmitt trigger

::: figure fig:fbk-schmitt {fig=e2-06-schmitt width=1}
(a) The Schmitt trigger. The input goes to the inverting input of one half of an MCP6002 on $\qty{5.0}{V}$. The resistors $R_1 = \qty{10}{kΩ}$ to the reference $V_\mathrm{ref} = \qty{2.5}{V}$ and $R_2 = \qty{100}{kΩ}$ to the output feed the fraction $\beta_\mathrm{f} = R_1/(R_1 + R_2) = 1/11$ back to the non-inverting input. (b) The output against the input. A rising input switches the output low at $V_\mathrm{T+} = \qty{2.725}{V}$, and a falling input switches it high at $V_\mathrm{T-} = \qty{2.275}{V}$. Between them the output depends on where the input came from.
:::

@fig:fbk-schmitt (a) shows the circuit. The input goes to the inverting input, as before. The two resistors make a divider between the output and the reference, and its middle feeds the non-inverting input. This feedback runs to the wrong input for an amplifier.

::: derivation der:fbk-schmitt (The two thresholds of a Schmitt trigger) {lean="none: physics3-lean does not state the Schmitt trigger yet; it is asked for, with its two thresholds and their gap"}
The non-inverting input sits on the divider of $R_1$ and $R_2$, so its voltage is
$$ v_+ = V_\mathrm{ref} + \beta_\mathrm{f}\,(v_\mathrm{out} - V_\mathrm{ref}) , \qquad \beta_\mathrm{f} = \frac{R_1}{R_1 + R_2} . $$
The output is high, at $V_\mathrm{OH}$, while the input stays below $v_+$. It falls when the input passes $v_+$, and the threshold for a rising input is $V_\mathrm{T+} = V_\mathrm{ref} + \beta_\mathrm{f}\,(V_\mathrm{OH} - V_\mathrm{ref})$. Once the output is low, at $V_\mathrm{OL}$, the threshold has moved down, and it rises again only when the input falls below $V_\mathrm{T-} = V_\mathrm{ref} - \beta_\mathrm{f}\,(V_\mathrm{ref} - V_\mathrm{OL})$. The gap between the two thresholds is
$$ V_\mathrm{T+} - V_\mathrm{T-} = \beta_\mathrm{f}\,(V_\mathrm{OH} - V_\mathrm{OL}) . $$ {#eq:fbk-schmitt}
:::

With $R_1 = \qty{10}{kΩ}$ and $R_2 = \qty{100}{kΩ}$, $\beta_\mathrm{f} = 1/11 = 0.0909$. The MCP6002 on $\qty{5.0}{V}$ swings from $\qty{0.025}{V}$ to $\qty{4.975}{V}$, so the thresholds sit at $\qty{2.725}{V}$ and $\qty{2.275}{V}$. The gap is $\qty{0.450}{V}$, far more than the noise of $\qty{20}{mV}$ rms can span. In @fig:fbk-chatter (b) the output falls once, when the ramp passes $\qty{2.725}{V}$, and stays low. The reference must not move when $R_1$ draws current from it. A divider of two resistors followed by the second half of the MCP6002 as a follower gives such a reference.

Why does the output switch so firmly? While it is high and the input creeps up to $v_+$, the op-amp starts to lower its output. That lowers $v_+$, which makes the difference of the inputs larger, which lowers the output faster. The loop gain is $A\beta_\mathrm{f}$, about $36\,000$ for the MCP6002, far above 1. A change that is fed back with the same sign grows until the output reaches the other supply. Positive feedback with a loop gain above 1 and no delay does not oscillate. It takes the output to a supply and holds it there.

::: definition def:fbk-schmitt (Schmitt trigger)
A **Schmitt trigger** is a comparator with positive feedback that has two thresholds. A rising input switches its output at the upper threshold $V_\mathrm{T+}$, and a falling input switches it back at the lower threshold $V_\mathrm{T-}$. Between them the output keeps its last state.
:::

The output thus depends on the past of the input, not only on its present value. That is the [[hysteresis]] of the iron in E1 (@sec:mmt-ferro), here in a circuit, and @fig:fbk-schmitt (b) is its loop. In the iron the loop costs energy on every turn. In the circuit it is wanted: it is the memory that ignores the noise.

The trigger is common enough to come in logic chips. The 74HC14 holds six inverters, each with two thresholds, in one case of fourteen pins. Its data sheet gives them at $\qty{4.5}{V}$ and $\qty{25}{°C}$ [@ti2025sn74hc14]. The upper threshold lies between $\qty{1.55}{V}$ and $\qty{3.13}{V}$, typically $\qty{2.5}{V}$. The lower one lies between $\qty{0.9}{V}$ and $\qty{2.45}{V}$, typically $\qty{1.6}{V}$. The gap is at least $\qty{0.4}{V}$ and at most $\qty{2.1}{V}$. So the chip promises a gap, but leaves the place of each threshold wide open.

## Relaxation oscillators

::: figure fig:fbk-relaxation {fig=e2-06-relaxation width=1}
(a) A relaxation oscillator: the Schmitt trigger of @fig:fbk-schmitt with $R_1 = R_2 = \qty{100}{kΩ}$, so $\beta_\mathrm{f} = 1/2$, and with $R = \qty{10}{kΩ}$ from the output to a capacitor $C = \qty{100}{nF}$ at the inverting input. (b) The voltage on the capacitor (accent) runs between the thresholds $\qty{3.74}{V}$ and $\qty{1.26}{V}$ along arcs of charge and discharge. The output (ink) is a square wave. Each half lasts $RC\ln 3 = \qty{1.10}{ms}$, and the frequency is $\qty{455}{Hz}$.
:::

Now take the input away, and feed the inverting input from the output through a resistor $R$, with a capacitor $C$ to the ground, as in @fig:fbk-relaxation (a). Say the output is high. The capacitor charges through $R$ towards the high output. When its voltage reaches $V_\mathrm{T+}$, the output falls. Now the capacitor discharges towards the low output, and the threshold has moved down to $V_\mathrm{T-}$. When the capacitor reaches it, the output rises, and the cycle starts again. The circuit has two loops: a fast positive one that switches, and a slow negative one through $R$ and $C$ that brings the switch back.

::: example ex:fbk-relaxation (A relaxation oscillator at 455 Hz)
*Problem.* The oscillator of @fig:fbk-relaxation has $\beta_\mathrm{f} = 1/2$, $R = \qty{10}{kΩ}$ and $C = \qty{100}{nF}$. The MCP6002 runs on $\qty{5.0}{V}$ with $V_\mathrm{ref} = \qty{2.5}{V}$, and its output swings from $\qty{0.025}{V}$ to $\qty{4.975}{V}$. Find the thresholds, the time of each half of the cycle and the frequency.

*Solution.* The output is $\qty{2.475}{V}$ above or below the reference, so the thresholds are $V_\mathrm{ref} \pm \qty{2.475}{V}/2$, which is $\qty{3.7375}{V}$ and $\qty{1.2625}{V}$. A capacitor charging through $R$ towards $V_\mathrm{OH}$ goes from $V_\mathrm{T-}$ to $V_\mathrm{T+}$ in
$$ t_1 = RC\ln\frac{V_\mathrm{OH} - V_\mathrm{T-}}{V_\mathrm{OH} - V_\mathrm{T+}} = RC\ln\frac{\qty{3.7125}{V}}{\qty{1.2375}{V}} = RC\ln 3 = \qty{1.10}{ms} . $$
The discharge is the same picture upside down, and it takes as long. The period is $2RC\ln 3 = \qty{2.197}{ms}$, and the frequency is $\qty{455}{Hz}$.

*Check.* For outputs that swing equally about the reference, the same steps give
$$ T = 2RC\ln\frac{1 + \beta_\mathrm{f}}{1 - \beta_\mathrm{f}} , $$ {#eq:fbk-relaxation}
and $\beta_\mathrm{f} = 1/2$ gives $2RC\ln 3$ again. The supply drops out. Each edge of the square wave takes $\qty{4.95}{V}/(\qty{0.6}{V/\mu s}) = \qty{8.25}{\mu s}$, which is 0.75 % of a half period, so the slew rate hardly moves the frequency.
:::

::: definition def:fbk-relaxation (Relaxation oscillator)
A **relaxation oscillator** charges a capacitor until its voltage reaches a threshold. Then the circuit switches, and the capacitor charges back towards a second threshold. The period is set by a time constant $RC$ and by the two thresholds.
:::

A relaxation oscillator does not obey the Barkhausen criterion at one frequency. There is no sine and no resonance. The capacitor follows arcs of exponentials, and the output is a square wave full of harmonics. The period depends on where the thresholds sit, not on a filter. A smaller $\beta_\mathrm{f}$ brings the thresholds closer and the period down. @eq:fbk-relaxation gives $T = 0.365RC$ for $\beta_\mathrm{f} = 1/11$ and $3.22RC$ for $\beta_\mathrm{f} = 2/3$.

One gate of a 74HC14 makes the cheapest relaxation oscillator. A resistor runs from its output to its input, and a capacitor from its input to the ground. The input of the 74HC14 draws almost no current, less than $\qty{1}{\mu A}$ by its data sheet, so $R$ and $C$ by themselves set the arcs. While the output is high, the capacitor charges towards the supply $V$ until it reaches the upper threshold. Then the output falls, and the capacitor discharges towards the ground until it reaches the lower one. The two halves of the cycle add to
$$ \frac{T}{RC} = \ln\frac{V - V_\mathrm{T-}}{V - V_\mathrm{T+}} + \ln\frac{V_\mathrm{T+}}{V_\mathrm{T-}} . $$
With the typical thresholds at $\qty{4.5}{V}$, $T = 0.818RC$, and $\qty{10}{kΩ}$ with $\qty{100}{nF}$ gives $\qty{1.22}{kHz}$. But the thresholds of the data sheet allow much more. A gap of $\qty{0.4}{V}$ about the middle, at $\qty{2.5}{V}$ and $\qty{2.1}{V}$, gives $0.357RC$. A gap of $\qty{2.1}{V}$, from $\qty{3.13}{V}$ down to $\qty{1.03}{V}$, gives $2.04RC$. With the same $R$ and $C$, two chips can differ in frequency by a factor of nearly six. For a frequency set by the resistors and the capacitor, the thresholds must be fixed fractions of the supply. The 555 timer of the next section makes them so.

::: check chk:fbk-schmitt
1. A Schmitt trigger like that of @fig:fbk-schmitt has $R_1 = \qty{10}{kΩ}$ and $R_2 = \qty{47}{kΩ}$. Find its thresholds and their gap on $\qty{5.0}{V}$.
2. Which $\beta_\mathrm{f}$ makes the period of @eq:fbk-relaxation equal to $2RC$?
3. In @fig:fbk-chatter, a noise of $\qty{0.10}{V}$ rms makes even the Schmitt trigger switch more than once if the gap is $\qty{0.20}{V}$. Explain why, and suggest a gap.
:::
