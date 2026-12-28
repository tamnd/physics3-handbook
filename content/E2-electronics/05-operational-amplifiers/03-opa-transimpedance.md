---
title: Current to voltage
---

Some sensors give a current, not a voltage. A photodiode is one, and so are the ionisation chamber of a smoke alarm and the electrodes of some gas sensors. Chapter 3 turned the current of a photodiode into a voltage with a resistor. This section does it with an op-amp and one resistor, and finds why that works so much better.

## A resistor by itself

Join a BPW34 straight to a resistor, with no supply, and read the voltage across the resistor. The current that the light frees must then pass through the resistor. But the voltage it makes there lies across the diode too, forward. The junction then conducts by @eq:dio-shockley and takes a share of the current for itself. At the open-circuit voltage of @eq:dio-voc it takes all of it.

::: figure fig:opa-tia-compare {fig=e2-05-tia-compare width=0.8}
The output against the light for a BPW34, on logarithmic scales. A resistor of $\qty{1}{MΩ}$ by itself across the diode (dashed) gives $\qty{0.24}{V}$ at $\qty{13}{lx}$ and only $\qty{0.36}{V}$ at $\qty{1}{klx}$. The junction takes most of the current. The transimpedance amplifier gives a straight line of slope 1, one volt for each microampere with $\qty{1}{MΩ}$, until its output stops near $\qty{5}{V}$ at $\qty{66}{lx}$. With $\qty{62}{kΩ}$ the line reaches $\qty{1}{klx}$. The dotted line is one step of the converter of the board, $\qty{4.9}{mV}$.
:::

The dashed line of @fig:opa-tia-compare shows the result for $\qty{1}{MΩ}$. In $\qty{13}{lx}$ the light frees $\qty{1.0}{\mu A}$, which would give $\qty{1.0}{V}$ across the resistor by itself. The voltage stops at $\qty{0.24}{V}$, so only a quarter of the current reaches the resistor. In $\qty{1}{klx}$, 75 times the light, the voltage is $\qty{0.36}{V}$. Above a few lux the reading grows with the logarithm of the light, and soon hardly grows at all.

Chapter 3 avoided this with a supply of $\qty{5}{V}$ that holds the diode in reverse (@fig:dio-photodiode). Each volt of signal then takes a volt from the reverse voltage of the diode, and the reading is fair up to about $\qty{4}{V}$. Two faults remain. The voltage across the diode changes with the light, so its capacitance of tens of picofarads charges and discharges through the resistor. With $\qty{1}{MΩ}$ that takes tens of microseconds for each change. And the output of the sensor has a Thévenin resistance of $\qty{1}{MΩ}$. The converter of an Arduino board wants a source of $\qty{10}{kΩ}$ or less [@atmel2015atmega328p].

## The transimpedance amplifier

::: figure fig:opa-tia {fig=e2-05-tia width=0.8}
The transimpedance amplifier with a BPW34. The anode of the diode is grounded, and its cathode goes to the inverting input, which feedback holds at $\qty{0}{V}$. The diode has no voltage across it, and all the current $I$ that the light frees flows through $R_\mathrm{f}$. The output is $IR_\mathrm{f}$: $\qty{1.5}{V}$ for $\qty{1.5}{\mu A}$ with $\qty{1}{MΩ}$. The capacitor $C_\mathrm{f}$ of $\qty{10}{pF}$ keeps the loop steady and sets the bandwidth to $\qty{16}{kHz}$.
:::

In @fig:opa-tia the diode feeds the inverting input of an op-amp with a resistor $R_\mathrm{f}$ for feedback. The non-inverting input is grounded, so the inverting input is a virtual ground. The diode has its anode at the ground and its cathode at zero volts. With no voltage across the junction, no forward current flows. All the current that the light frees goes on through $R_\mathrm{f}$. Inside the diode it flows from cathode to anode, so it is drawn out of the inverting input. The output must rise to supply it:
$$ v_\mathrm{out} = I R_\mathrm{f} . $$ {#eq:opa-tia}

::: definition def:opa-tia (Transimpedance amplifier)
A **transimpedance amplifier** turns a current into a voltage. The current source drives the inverting input of an op-amp, whose non-inverting input sits at a fixed voltage. A resistor $R_\mathrm{f}$ joins the output to the inverting input. A current $I$ taken out of the inverting input gives the output $IR_\mathrm{f}$ above the fixed voltage. The ratio $R_\mathrm{f}$, in volts per ampere, is its transimpedance.
:::

Compare this with the bare resistor. The diode now sees zero volts at every light, so it keeps no charge to change, and its capacitance no longer slows the sensor. The current goes to $R_\mathrm{f}$ in full, so the output is a straight line in the light, as the solid lines of @fig:opa-tia-compare show. The source that the converter sees is the output of the op-amp, a small fraction of an ohm. Only the range is left to choose.

The op-amp runs on $\qty{5}{V}$ from USB, with its non-inverting input at the ground. Here the ground is the right zero: the light gives a current of one sign only, and the output only rises. It can rise from $\qty{0.025}{V}$ to $\qty{4.975}{V}$. With $R_\mathrm{f} = \qty{1}{MΩ}$ it gives one volt for each microampere and stops at $\qty{4.975}{\mu A}$, which is $\qty{66}{lx}$ of lamplight. That suits a room at night, not an office. To reach $\qty{1}{klx}$ and its $\qty{75}{\mu A}$, $R_\mathrm{f}$ must be at most $\qty{4.975}{V}/\qty{75}{\mu A} = \qty{66}{kΩ}$. The value $\qty{62}{kΩ}$ of the E24 series, which has 24 values in each decade, gives $\qty{4.65}{V}$ at $\qty{1}{klx}$.

Range costs resolution. One step of the converter, $\qty{4.9}{mV}$, is $\qty{4.9}{nA}$ or $\qty{0.065}{lx}$ with $\qty{1}{MΩ}$. With $\qty{62}{kΩ}$ it is $\qty{79}{nA}$, about $\qty{1}{lx}$. A logger for both the night and the day can use both halves of the MCP6002, each with its own diode and resistor.

The $\qty{75}{\mu A}$ for each klx holds for the light of a filament lamp, which is rich in infrared [@vishay2011bpw34]. White LEDs give almost no infrared, and the BPW34 is most sensitive near $\qty{900}{nm}$. Under LED light it gives much less current for each lux. A light meter for such light must be calibrated against a lux meter.

## Errors and speed

What limits the smallest current that the amplifier can read? Two currents enter the inverting input besides the light. The bias current of the MCP6002, about $\qty{1}{pA}$, flows through $R_\mathrm{f}$ and adds $\qty{1}{\mu V}$ with $\qty{1}{MΩ}$. The offset $V_\mathrm{OS}$ puts up to $\qty{4.5}{mV}$ across the diode. The junction near zero volts acts as a resistance $V_\mathrm{T}/I_\mathrm{S}$, about $\qty{450}{MΩ}$ for the BPW34, so the offset drives $\qty{10}{pA}$ through it. That current also flows through $R_\mathrm{f}$. The non-inverting input sits $V_\mathrm{OS}$ from the inverting input, so the output takes $V_\mathrm{OS}$ as well. In all, the output is
$$ v_\mathrm{out} = IR_\mathrm{f} + V_\mathrm{OS}\left(1 + \frac{R_\mathrm{f}}{r_\mathrm{sh}}\right) , $$ {#eq:opa-tia-offset}
where $r_\mathrm{sh}$ is the resistance of the junction. With $\qty{1}{MΩ}$ the bracket is $1.002$, so the error is the offset itself, up to $\qty{4.5}{mV}$, about one step of the converter.

On one supply the offset cannot just be read in the dark and taken off. In the dark the output should sit at $V_\mathrm{OS}$, but it cannot go below about $\qty{25}{mV}$. Any offset under that, positive or negative, leaves it at the limit. The light then gives no reading until its current lifts the output past $\qty{25}{mV}$. That takes about $\qty{0.3}{lx}$ with $\qty{1}{MΩ}$, and up to $\qty{0.4}{lx}$ with the worst offset. A dark reading taken there is the limit, not the offset. Taking it off the others would remove $\qty{25}{mV}$ that is not in them.

The cure is a small reference. Hold the non-inverting input and the anode of the diode at about $\qty{0.10}{V}$. A divider of low resistance gives it, with a capacitor across its lower resistor. A resistor of $\qty{100}{Ω}$ under one of $\qty{4.7}{kΩ}$ gives $\qty{0.104}{V}$. The diode still has no voltage across it, since feedback holds its cathode at the same voltage, to within the offset. The output is $\qty{0.10}{V} + V_\mathrm{OS} + IR_\mathrm{f}$, inside its range even in the dark. Read it in the dark and take that reading off the others: it holds both the reference and the offset. The price is $\qty{0.10}{V}$ of range.

The capacitor $C_\mathrm{f}$ across $R_\mathrm{f}$ is there for the loop. The diode puts $\qty{70}{pF}$ at zero volts on the inverting input. With $R_\mathrm{f}$ it delays the part of the output that is fed back. Without $C_\mathrm{f}$, the output can ring after a step of light, or even oscillate. Chapter 6 explains why. Here a few picofarads are enough, and $\qty{10}{pF}$ leaves a margin. With $C_\mathrm{f}$, the transimpedance falls above the corner $1/(2\pi R_\mathrm{f}C_\mathrm{f})$, as in the low-pass of @eq:sig-corner. With $\qty{1}{MΩ}$ and $\qty{10}{pF}$ the corner is $\qty{15.9}{kHz}$. The flicker of a lamp at $\qty{100}{Hz}$ or $\qty{120}{Hz}$ passes in full, and so does a light signal coded at a few kilohertz.

::: example ex:opa-tia (The photodiode amplifier of 1 MΩ)
*Problem.* The light meter of @fig:opa-opening uses the circuit of @fig:opa-tia with $R_\mathrm{f} = \qty{1.0}{MΩ}$ and $C_\mathrm{f} = \qty{10}{pF}$, on $\qty{5.0}{V}$. Find the output in $\qty{20}{lx}$ of lamplight. Find the most light it can read, and the smallest change of light that one step of the converter shows. How large can the error from the offset be, in lux? Compare the signal with that of @fig:dio-photodiode with $\qty{4.7}{kΩ}$.

*Solution.* In $\qty{20}{lx}$ the BPW34 gives $0.020 \times \qty{75}{\mu A} = \qty{1.5}{\mu A}$. By @eq:opa-tia the output is $\qty{1.5}{\mu A} \times \qty{1.0}{MΩ} = \qty{1.50}{V}$. The output stops at $\qty{4.975}{V}$, which needs $\qty{4.975}{\mu A}$, or $\qty{66}{lx}$. One step of $\qty{4.9}{mV}$ is $\qty{4.9}{nA}$, or $\qty{0.065}{lx}$. An offset of up to $\qty{4.5}{mV}$ is up to $\qty{0.060}{lx}$. With $\qty{4.7}{kΩ}$ the same light gave $\qty{7}{mV}$, so the signal is $\qty{1.0}{MΩ}/\qty{4.7}{kΩ} = 213$ times larger.

*Check.* The gain in signal is the ratio of the resistors, as it should be, since the same current flows through each. In Chapter 3 that current pushed $\qty{7}{mV}$ back on the diode; here the diode stays at zero volts, within the offset. The step of $\qty{0.065}{lx}$ is the light of a candle four metres away. With the ground as the reference, light under about $\qty{0.3}{lx}$ gives no reading at all. A room lit only through its window by a street lamp, about $\qty{1}{lx}$, gives $\qty{75}{mV}$, or 15 steps.
:::

::: check chk:opa-tia
1. A BPW34 with $R_\mathrm{f} = \qty{220}{kΩ}$ sees $\qty{100}{lx}$ of lamplight. Find the output, and the most light before it stops on $\qty{5.0}{V}$.
2. Choose $R_\mathrm{f}$ from the E12 values so that $\qty{300}{lx}$ gives at most $\qty{4.5}{V}$. What step in lux does the converter then resolve?
3. Why does the capacitance of the diode not slow the transimpedance amplifier as it slows a bare resistor?
4. With $R_\mathrm{f} = \qty{1.0}{MΩ}$, which $C_\mathrm{f}$ puts the corner at $\qty{1.0}{kHz}$? Would that still pass the flicker of a lamp?
:::
