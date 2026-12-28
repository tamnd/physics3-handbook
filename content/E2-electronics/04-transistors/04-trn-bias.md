---
title: The operating point
---

A switch uses the two ends of the load line. An amplifier lives in the middle. The signal of a microphone is a few millivolts that swing above and below zero. The junction of the base and the emitter, though, passes almost nothing below about $\qty{0.5}{V}$. So the signal cannot drive the base by itself. The transistor must first sit at a steady operating point in its active region, with a steady current. The signal then moves the current a little up and down about that point. Choosing the point, and holding it there, is called *biasing*. This section biases a 2N3904 from a $\qty{9}{V}$ battery, so that it stays put for every part that the data sheet allows.

## The common-emitter stage

::: figure fig:trn-bias {fig=e2-04-bias width=0.6}
A 2N3904 biased from a $\qty{9.0}{V}$ battery. The divider of $\qty{47}{kΩ}$ and $\qty{10}{kΩ}$ holds the base near $\qty{1.5}{V}$. The emitter resistor of $\qty{1.0}{kΩ}$ then sets the emitter current, and the collector resistor of $\qty{4.7}{kΩ}$ turns the collector current into a voltage. The steady voltages are those of the model with $\beta = 150$.
:::

@fig:trn-bias shows the usual stage. The emitter is joined to the ground through a small resistor, the base gets a steady voltage from a divider, and the collector feeds the output. Because the emitter is common to the input and the output circuits, the stage is called a *common-emitter* stage. The collector resistor $R_\mathrm{C}$ does the work of the stage. A change of the collector current flows through it and becomes a change of the collector voltage. A change of $\qty{0.1}{mA}$ in $\qty{4.7}{kΩ}$ gives $\qty{0.47}{V}$.

Where on the load line should the point sit? The output swings both ways about the steady collector voltage. When the current rises, the collector falls towards saturation, a few tenths of a volt above the emitter. When the current falls, the collector rises towards the supply. A point near the middle leaves the same room both ways. For a supply of $\qty{9}{V}$ and an emitter near $\qty{1}{V}$, that is a collector near $\qty{5}{V}$. With $\qty{4.7}{kΩ}$ above it, the current must be about $(\qty{9}{V} - \qty{5}{V})/\qty{4.7}{kΩ} \approx \qty{0.85}{mA}$.

## One base resistor is not enough

The simplest bias is a single resistor from the supply to the base, and no emitter resistor. It sets the base current, $I_\mathrm{B} = (V_\mathrm{CC} - V_\mathrm{BE})/R_\mathrm{B}$, and the collector current follows as $\beta I_\mathrm{B}$. A resistor of $\qty{1.5}{MΩ}$ from $\qty{9.0}{V}$ gives $(\qty{9.0}{V} - \qty{0.65}{V})/\qty{1.5}{MΩ} = \qty{5.6}{\mu A}$. With $\beta = 150$ that is $\qty{0.84}{mA}$, close to what the stage needs.

The trouble is $\beta$. The data sheet of the 2N3904 allows any value from 100 to 300 at $\qty{10}{mA}$, and @exr:trn-gain-table shows the spread at other currents [@onsemi2021bjt]. With $\beta = 100$ the same resistor gives $\qty{0.56}{mA}$, and the collector sits at $\qty{6.4}{V}$. With $\beta = 300$ it gives $\qty{1.67}{mA}$, and the collector sits at $\qty{1.2}{V}$, almost in saturation. The gain also rises with temperature, by roughly half a percent per kelvin, so even a good part drifts. A design that depends on $\beta$ works only for the part on the bench.

## The divider and the emitter resistor

The stage of @fig:trn-bias sets the voltage of the base instead of its current. The divider holds the base near $\qty{1.5}{V}$. The emitter sits one $V_\mathrm{BE}$ lower, and so the emitter resistor has a known voltage across it. Its current is then fixed by Ohm's law, whatever $\beta$ is:
$$ I_\mathrm{E} = \frac{V_\mathrm{B} - V_\mathrm{BE}}{R_\mathrm{E}} . $$
The base current still flows, and it pulls the divider down a little. Seen from the base, the divider is a Thévenin source of Chapter 1, with
$$ V_\mathrm{Th} = V_\mathrm{CC}\frac{R_2}{R_1 + R_2} , \qquad R_\mathrm{Th} = \frac{R_1 R_2}{R_1 + R_2} . $$
Round the loop of the base and the emitter, $V_\mathrm{Th} = I_\mathrm{B}R_\mathrm{Th} + V_\mathrm{BE} + I_\mathrm{E}R_\mathrm{E}$. With $I_\mathrm{B} = I_\mathrm{E}/(\beta + 1)$ this gives the emitter current:
$$ I_\mathrm{E} = \frac{V_\mathrm{Th} - V_\mathrm{BE}}{R_\mathrm{E} + R_\mathrm{Th}/(\beta + 1)} . $$ {#eq:trn-bias}
The gain enters only through $R_\mathrm{Th}/(\beta + 1)$. The bias is *stiff* when that term is small beside $R_\mathrm{E}$. A rule of thumb asks for $R_\mathrm{Th}$ less than about a tenth of $\beta R_\mathrm{E}$ for the smallest $\beta$. Then the divider carries ten times the base current or more.

::: example ex:trn-bias (The operating point of the stage)
*Problem.* Find the operating point of the stage of @fig:trn-bias for $\beta = 100$, 150 and 300. Take $V_\mathrm{BE} = \qty{0.65}{V}$. Find the power of the transistor at $\beta = 150$.

*Solution.* The divider gives $V_\mathrm{Th} = \qty{9.0}{V} \times 10/57 = \qty{1.58}{V}$ and $R_\mathrm{Th} = \qty{47}{kΩ} \parallel \qty{10}{kΩ} = \qty{8.25}{kΩ}$. For $\beta = 150$, @eq:trn-bias gives
$$ I_\mathrm{E} = \frac{\qty{1.58}{V} - \qty{0.65}{V}}{\qty{1.0}{kΩ} + \qty{8.25}{kΩ}/151} = \frac{\qty{0.93}{V}}{\qty{1.055}{kΩ}} = \qty{0.88}{mA} . $$
The collector current is $I_\mathrm{E} \times 150/151 = \qty{0.88}{mA}$ too. The emitter sits at $\qty{0.88}{V}$ and the collector at $\qty{9.0}{V} - \qty{0.88}{mA} \times \qty{4.7}{kΩ} = \qty{4.9}{V}$. For $\beta = 100$ the denominator is $\qty{1.082}{kΩ}$, and $I_\mathrm{C} = \qty{0.85}{mA}$. For $\beta = 300$ it is $\qty{1.027}{kΩ}$, and $I_\mathrm{C} = \qty{0.90}{mA}$. The collector stays between $\qty{4.8}{V}$ and $\qty{5.0}{V}$. The transistor has $V_\mathrm{CE} = \qty{4.9}{V} - \qty{0.88}{V} = \qty{4.0}{V}$ and takes $\qty{4.0}{V} \times \qty{0.88}{mA} = \qty{3.5}{mW}$.

*Check.* The divider carries $\qty{9.0}{V}/\qty{57}{kΩ} = \qty{0.16}{mA}$, twenty-seven times the base current of $\qty{5.9}{\mu A}$. A gain three times larger changes the current by 6 %, where the single base resistor changed it by a factor of three. The model of the 2N3904, with $V_\mathrm{BE}$ from @eq:trn-ic, gives $\qty{0.877}{mA}$ for $\beta = 150$.
:::

The emitter resistor does more than set the current. What if the current rises for any reason? The emitter then rises with it, and the voltage left for the junction of the base falls. That pulls the current back down. The stage corrects its own current, a first example of *negative feedback*, which Chapter 6 treats in full.

The same feedback holds the point against heat. $V_\mathrm{BE}$ falls by about $\qty{2}{mV}$ for each kelvin at a fixed current, as for the diode of @sec:dio-shockley. A transistor warmer by $\qty{30}{K}$ needs $\qty{60}{mV}$ less. With $\qty{1.0}{kΩ}$ in the emitter, the current rises by only about $\qty{60}{mV}/\qty{1.055}{kΩ} = \qty{0.06}{mA}$, or 6 %. Without the emitter resistor, the same $\qty{60}{mV}$ at a fixed base voltage would multiply the current by $\mathrm{e}^{\qty{60}{mV}/V_\mathrm{T}}$, ten times.

The battery sags as it runs down, from about $\qty{9.6}{V}$ when new to about $\qty{7.2}{V}$ at its end. $V_\mathrm{Th}$ falls in proportion, and the current falls from $\qty{0.97}{mA}$ to $\qty{0.59}{mA}$. The collector moves only from $\qty{5.0}{V}$ to $\qty{4.4}{V}$, because the supply and the drop across $R_\mathrm{C}$ fall together. The point stays near the middle for the whole life of the battery.

::: check chk:trn-bias
1. In @fig:trn-bias, $R_2$ is changed from $\qty{10}{kΩ}$ to $\qty{12}{kΩ}$. Estimate the new collector current and collector voltage.
2. The voltage across the emitter resistor should be large beside the changes of $V_\mathrm{BE}$, which are of the order of $\qty{0.1}{V}$. Why? What goes wrong with $R_\mathrm{E} = \qty{100}{Ω}$ at the same current?
3. A single base resistor biases a stage with $\beta = 150$ at $\qty{0.84}{mA}$. By what factor does the collector current change for a part with $\beta = 300$? And for the stage of @fig:trn-bias?
:::
