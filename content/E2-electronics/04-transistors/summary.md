---
title: Summary
---

- A bipolar transistor is a crystal of three layers, the emitter, the base and the collector. In normal use the junction of the emitter is forward biased and that of the collector reverse biased. The base is so thin that almost all the electrons that leave the emitter reach the collector. The currents obey $I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B}$.
- The collector current is an exponential of the voltage of the base, $I_\mathrm{C} = I_\mathrm{S}\,\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}}$, with no ideality factor. Each $\qty{59}{mV}$ multiplies it by ten. For the 2N3904, $I_\mathrm{S} = \qty{10}{fA}$ and $V_\mathrm{BE} = \qty{0.65}{V}$ at $\qty{1}{mA}$. A rise of 10 % in $V_\mathrm{BE}$, from $\qty{0.60}{V}$ to $\qty{0.66}{V}$, gives ten times the current.
- So a transistor is never driven by a fixed voltage at its base. Its current would double for $\qty{18}{mV}$ and change by a large factor with the temperature.
- The current gain is $\beta = I_\mathrm{C}/I_\mathrm{B}$, about 100 to 300 for the 2N3904 at $\qty{10}{mA}$, and less at large and small currents. A design must work for the smallest $\beta$ of the data sheet and not depend on the exact value.
- The output curves have three regions. In the active region the transistor is a current source, $I_\mathrm{C} \approx \beta I_\mathrm{B}$, with a small rise set by the Early voltage, about $\qty{120}{V}$. In saturation, below about $\qty{0.2}{V}$, it is a closed switch, and in cut-off an open one.
- The limits of the 2N3904 are $\qty{40}{V}$, $\qty{200}{mA}$ and $\qty{625}{mW}$ in air at $\qty{25}{°C}$. The power heats the junction by $\qty{200}{K}$ for each watt, and the junction may reach $\qty{150}{°C}$.
- A transistor switch sits between the load and the ground. A resistor from the pin gives a base current of about a tenth of the load current, so that the worst part saturates. From an Arduino pin, $\qty{470}{Ω}$ gives $\qty{6.7}{mA}$ to $\qty{9.3}{mA}$ and switches $\qty{60}{mA}$ with a drop of at most $\qty{0.3}{V}$.
- On the load line the switch should rest at the two ends, where its power is small, and cross the middle quickly. The relay coil of $\qty{70}{Ω}$ from $\qty{5}{V}$ costs the transistor $\qty{12}{mW}$ when fully on and $\qty{87}{mW}$ when half on.
- When a transistor turns off a coil, the current of the coil cannot stop at once. With nowhere to go it would raise the collector to thousands of volts and break the transistor down. A flyback diode across the coil gives the current a path and holds the collector one drop above the supply. The current of a relay of $\qty{0.10}{H}$ then dies away in about $\qty{3}{ms}$. A Zener in series makes it faster.
- A MOSFET has a gate on a thin layer of oxide. A gate voltage above the threshold draws electrons into a channel between the source and the drain. It takes no steady current: at most $\qty{10}{nA}$ for the 2N7000.
- The threshold of the 2N7000 lies between $\qty{0.8}{V}$ and $\qty{3.0}{V}$. At the threshold the part carries only $\qty{1}{mA}$. Well above it the channel is a resistance, $R_\mathrm{on}$, at most $\qty{5.3}{Ω}$ at $\qty{4.5}{V}$.
- A MOSFET is a safe switch only at a gate voltage for which its data sheet gives $R_\mathrm{on}$. From a pin of $\qty{3.3}{V}$ the 2N7000 can switch an LED of $\qty{10}{mA}$, but not a fan of $\qty{200}{mA}$.
- The gate is a capacitor of up to $\qty{50}{pF}$. A small resistor in series limits the rush of current, and a large one to the ground holds the gate off while the pin floats. The oxide breaks above $\qty{20}{V}$ or from a spark of static electricity.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I_\mathrm{B}$ | the base current of a bipolar transistor | @sec:trn-bjt |
| $I_\mathrm{C}$ | the collector current of a bipolar transistor | @sec:trn-bjt |
| $I_\mathrm{E}$ | the emitter current of a bipolar transistor | @sec:trn-bjt |
| $V_\mathrm{BE}$ | the voltage from the base to the emitter of a bipolar transistor | @sec:trn-bjt |
| $V_\mathrm{CE}$ | the voltage from the collector to the emitter of a bipolar transistor | @sec:trn-bjt |
| $I_\mathrm{S}$ | the saturation current of a transistor | @sec:trn-bjt |
| $\beta$ | the current gain of a bipolar transistor, $I_\mathrm{C}/I_\mathrm{B}$ | @sec:trn-bjt |
| $V_\mathrm{A}$ | the Early voltage of a bipolar transistor | @sec:trn-bjt |
| $I_\mathrm{D}$ | the drain current of a MOSFET | @sec:trn-mosfet |
| $V_\mathrm{GS}$ | the voltage from the gate to the source of a MOSFET | @sec:trn-mosfet |
| $V_\mathrm{DS}$ | the voltage from the drain to the source of a MOSFET | @sec:trn-mosfet |
| $V_\mathrm{th}$ | the threshold voltage of a MOSFET | @sec:trn-mosfet |
| $R_\mathrm{on}$ | the resistance of the channel of a MOSFET that is on | @sec:trn-mosfet |
