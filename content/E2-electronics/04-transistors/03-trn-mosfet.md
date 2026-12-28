---
title: The MOSFET
---

The switch of @sec:trn-switch takes $\qty{6.7}{mA}$ from the pin for as long as the relay is on. A board with eight such outputs would need more current than its pins may give. The pins of an ESP32 board are weaker still: they give $\qty{3.3}{V}$, not $\qty{5}{V}$. A second kind of transistor needs no steady current at all. A voltage on an insulated plate controls it, as the charge on a capacitor controls the field between its plates. This section describes it from the data sheet of the 2N7000 [@onsemi2025mosfet], and asks whether a pin of $\qty{3.3}{V}$ can turn it on.

## A gate on an insulator

::: figure fig:trn-mosfet-structure {fig=e2-04-mosfet-structure width=1}
(a) A cut through an n-channel MOSFET, much enlarged. Two islands of n type, the source and the drain, sit in a body of p type. Between them a thin layer of oxide separates the gate from the silicon. A positive gate draws electrons into a thin channel under the oxide, which joins the source to the drain. (b) The symbol, with the diode that the body and the drain form. Beside it, the case of the 2N7000 seen from the flat face, with the legs S, G and D from left to right [@onsemi2025mosfet].
:::

@fig:trn-mosfet-structure (a) shows the inside. A body of p-type silicon has two islands of n type in its top, the source and the drain. With no voltage on the gate, the path from the source to the drain crosses two pn junctions back to back, and no current flows. Over the gap between the islands lies a layer of silicon dioxide, a few tens of nanometres thick. On top of it sits a conducting plate, the gate. The oxide is a good insulator, so no steady current flows into the gate.

Make the gate positive with respect to the source and the body. The gate and the silicon under it form a capacitor, with the oxide between. The positive charge on the gate draws electrons up to the surface of the silicon. When there are enough of them, a thin layer of the p body turns n type. This channel of electrons joins the source to the drain, and current can flow between them. The larger the gate voltage, the more electrons in the channel, and the smaller its resistance.

::: definition def:trn-mosfet (MOSFET)
A **field-effect transistor** is a transistor whose current flows along a channel that the electric field of a third terminal, the gate, opens and closes. A **MOSFET** (metal–oxide–semiconductor field-effect transistor) is a field-effect transistor whose gate is insulated from the channel by a thin layer of oxide. Its terminals are the source, the gate and the drain. In an n-channel MOSFET the drain current $I_\mathrm{D}$ flows into the drain, and the voltages $V_\mathrm{GS}$ and $V_\mathrm{DS}$ are taken from the source.
:::

The bipolar transistor and the MOSFET differ in what controls them. A bipolar transistor needs a current into its base, because its base current is part of how it works. A MOSFET needs only a voltage on its gate, and a current flows into the gate only while its charge changes. The data sheet of the 2N7000 allows at most $\qty{10}{nA}$ into the gate at $V_\mathrm{GS} = \qty{15}{V}$ [@onsemi2025mosfet]. That is a million times less than the base current of @ex:trn-lamp.

## The threshold and the curves

A few electrons at the surface do not make a channel. The gate voltage must first pass a certain value.

::: definition def:trn-threshold (Threshold voltage)
The **threshold voltage** $V_\mathrm{th}$ of a MOSFET is the gate voltage at which its channel starts to conduct. Data sheets give it as the $V_\mathrm{GS}$ at which the drain current reaches a small stated value. For the 2N7000 that value is $\qty{1}{mA}$, with the drain joined to the gate.
:::

The data sheet of the 2N7000 gives a threshold of at least $\qty{0.8}{V}$, typically $\qty{2.1}{V}$, and at most $\qty{3.0}{V}$ [@onsemi2025mosfet]. The spread is as large as the spread of $\beta$ in a bipolar transistor. It comes from the charges trapped in the oxide and at its surface, which vary from batch to batch. The threshold also falls by a few millivolts for each kelvin.

::: figure fig:trn-mosfet-curves {fig=e2-04-mosfet-curves width=1}
The curves of a model of the 2N7000, fitted to the typical output curves of the data sheet [@onsemi2025mosfet]. (a) The drain current against $V_\mathrm{GS}$ at $V_\mathrm{DS} = \qty{10}{V}$. The solid line is the typical part, whose threshold is $\qty{2.5}{V}$; the dots are read from the data sheet. The dashed line is a part with the largest threshold of the data sheet, $\qty{3.0}{V}$. At $\qty{3.3}{V}$ the two parts carry at most $\qty{152}{mA}$ and $\qty{36}{mA}$. (b) The drain current of the typical part against $V_\mathrm{DS}$ for four gate voltages. Each curve starts as a straight line, a resistance, and turns flat. The dashed line marks the $\qty{200}{mA}$ of a small fan.
:::

@fig:trn-mosfet-curves (a) shows the current against the gate voltage. Below the threshold there is no current. Above it the current grows about as the square of $V_\mathrm{GS} - V_\mathrm{th}$, and less steeply at large currents. The typical curves of the data sheet give $\qty{70}{mA}$ at $\qty{3}{V}$ and $\qty{400}{mA}$ at $\qty{4}{V}$. They belong to a part with a threshold of about $\qty{2.5}{V}$, a little above the typical value of the table. A part with the largest threshold, $\qty{3.0}{V}$, has the same curve moved half a volt to the right.

The output curves of @fig:trn-mosfet-curves (b) look like those of a bipolar transistor, with the gate voltage in place of the base current. Each curve is flat at large $V_\mathrm{DS}$: there the MOSFET is a current source set by its gate. At small $V_\mathrm{DS}$ each curve is a straight line through the origin, so the channel is a resistor. Its resistance is the *on resistance* $R_\mathrm{on}$, and a switch works there. The data sheet gives at most $\qty{5.3}{Ω}$ at $V_\mathrm{GS} = \qty{4.5}{V}$ and $\qty{5}{Ω}$ at $\qty{10}{V}$; typically $\qty{1.8}{Ω}$ and $\qty{1.2}{Ω}$ [@onsemi2025mosfet]. A switched-on MOSFET is thus a small resistor, while a saturated bipolar transistor has a fixed drop of about $\qty{0.2}{V}$.

## A switch from a pin of 3.3 V

::: figure fig:trn-esp32 {fig=e2-04-esp32 width=0.7}
A pin of an ESP32 switches a red LED from $\qty{5.0}{V}$ through a 2N7000. The resistor of $\qty{220}{Ω}$ in series with the gate limits the first rush of current into it. The resistor of $\qty{100}{kΩ}$ holds the gate at the ground while the pin floats. The LED of @fig:dio-led, with its $\qty{330}{Ω}$, takes $\qty{9.7}{mA}$.
:::

@fig:trn-esp32 shows the switch. It looks like @fig:trn-switch, with a MOSFET in place of the bipolar transistor. The gate draws no steady current, so the pin sits at its full $\qty{3.3}{V}$. The question is whether $\qty{3.3}{V}$ is enough. The table of the data sheet promises $R_\mathrm{on}$ only at $\qty{4.5}{V}$ and $\qty{10}{V}$. At $\qty{3.3}{V}$ it promises nothing, and the threshold may be as high as $\qty{3.0}{V}$.

::: example ex:trn-esp32 (A 2N7000 from a pin of an ESP32)
*Problem.* A pin of an ESP32 gives $\qty{3.3}{V}$ to the gate of a 2N7000. Can it switch the red LED of @fig:trn-esp32, at about $\qty{10}{mA}$? Can it switch a small fan of $\qty{5}{V}$ that takes $\qty{200}{mA}$?

*Solution.* For the typical part, the model of @fig:trn-mosfet-curves gives at most $\qty{152}{mA}$ at $V_\mathrm{GS} = \qty{3.3}{V}$ and $R_\mathrm{on} = \qty{2.66}{Ω}$ at small currents. The LED then takes $\qty{9.7}{mA}$, and the MOSFET drops only $\qty{9.7}{mA} \times \qty{2.66}{Ω} = \qty{26}{mV}$. A part with the largest threshold still gives up to $\qty{36}{mA}$, with $R_\mathrm{on} = \qty{4.85}{Ω}$, and the LED is still fully on. The fan is another matter. Even the typical part gives no more than $\qty{152}{mA}$, and the worst part $\qty{36}{mA}$. The fan would get part of its voltage, and the MOSFET would take the rest and get hot.

*Check.* The answers for the worst part come from the model, moved to a threshold of $\qty{3.0}{V}$, not from a promise of the data sheet. The margin for the LED is large, so the answer stands. For the fan, use a MOSFET whose data sheet gives $R_\mathrm{on}$ at $V_\mathrm{GS} = \qty{2.5}{V}$ or less, or drive the gate from $\qty{5}{V}$.
:::

The rule of the example is general. A MOSFET is a safe switch only if its data sheet gives $R_\mathrm{on}$ at the gate voltage that you have. A threshold below the voltage of the pin is not enough, because at the threshold the part carries only $\qty{1}{mA}$.

## The gate as a capacitor

The gate does take current while it charges. The data sheet gives an input capacitance of $\qty{20}{pF}$, at most $\qty{50}{pF}$ [@onsemi2025mosfet]. To turn the MOSFET on, the pin must charge it to $\qty{3.3}{V}$, and to turn it off, discharge it. The resistor of $\qty{220}{Ω}$ in @fig:trn-esp32 limits the peak current to $\qty{3.3}{V}/\qty{220}{Ω} = \qty{15}{mA}$. With $\qty{50}{pF}$ the time constant is $\qty{220}{Ω} \times \qty{50}{pF} = \qty{11}{ns}$, so the switch is still fast. The resistor also damps the ringing of the wires of the gate.

The resistor of $\qty{100}{kΩ}$ from the gate to the ground has a different job. While the board starts or resets, its pins float, joined to nothing. A floating gate keeps whatever charge it last had, or picks up charge from a hand or a nearby wire. It may sit near its threshold, and the MOSFET would be half on and hot. The resistor drains the charge in $\qty{100}{kΩ} \times \qty{50}{pF} = \qty{5}{\mu s}$, and holds the gate at the ground. It takes only $\qty{33}{\mu A}$ from the pin when the pin is high.

The thin oxide has two weak points. A gate voltage above $\qty{20}{V}$ breaks through it for good [@onsemi2025mosfet]. A spark of static electricity can do the same, and a person who walks on a carpet carries thousands of volts. Keep the parts in their bag until you use them, and touch a grounded metal object first.

The symbol of @fig:trn-mosfet-structure (b) has a diode in it. The body is joined to the source, and the body and the drain form a pn junction. It conducts when the drain goes below the source. It does not replace the flyback diode of a coil, because the spark of a coil drives the drain up, not down. A MOSFET that switches a relay needs its own flyback diode, as in @fig:trn-flyback.

## Which transistor for a switch

The two kinds of transistor do the same job in different ways. The table puts the 2N3904 and the 2N7000 side by side, as switches from a pin.

| | 2N3904 | 2N7000 |
| --- | --- | --- |
| Controlled by | a base current, about a tenth of the load current | a gate voltage, a few volts above the threshold |
| Steady current from the pin | $\qty{6.7}{mA}$ for a load of $\qty{60}{mA}$ | at most $\qty{10}{nA}$ |
| Turns on at | $V_\mathrm{BE} \approx \qty{0.65}{V}$, from any pin | $V_\mathrm{th}$ of $\qty{0.8}{V}$ to $\qty{3.0}{V}$ |
| When on | a drop of $\qty{0.2}{V}$ to $\qty{0.3}{V}$ | a resistance, at most $\qty{5.3}{Ω}$ at $\qty{4.5}{V}$ |
| Largest current and voltage | $\qty{200}{mA}$, $\qty{40}{V}$ | $\qty{200}{mA}$, $\qty{60}{V}$ |
| Weak points | the base current; slow to turn off | the threshold at low gate voltage; static electricity |

From a pin of $\qty{5}{V}$ either works for loads up to about $\qty{100}{mA}$. From a pin of $\qty{3.3}{V}$ the bipolar transistor is the safer choice, unless the MOSFET has a data sheet for that voltage. For larger loads the same rules hold, with larger parts. A power MOSFET with $R_\mathrm{on}$ of a few milliohms switches tens of amperes. It is the usual switch of motors and chargers today.

::: check chk:trn-mosfet
1. A 2N7000 has $R_\mathrm{on} = \qty{1.8}{Ω}$. What voltage does it drop, and what power does it take, at $\qty{150}{mA}$?
2. Why does a MOSFET need a resistor from its gate to the ground, while the bipolar switch of @fig:trn-switch does not?
3. A gate of $\qty{50}{pF}$ is driven through $\qty{1.0}{kΩ}$. How long does it take to charge to 63 % of the pin voltage?
4. The threshold of a part is $\qty{2.1}{V}$. Does that mean it carries a large current at $\qty{2.5}{V}$?
:::
