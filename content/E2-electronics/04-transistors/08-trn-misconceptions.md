---
title: Misconceptions
---

Five wrong ideas about transistors are common. Each one below comes with the evidence against it.

::: misconception mis:trn-two-diodes (A transistor is two diodes back to back)
The diode test of a multimeter does find two diodes in a 2N3904. They run from the base to the emitter and to the collector. But two diodes joined at their anodes make no transistor. A current into the shared middle goes out through the forward diode, and the reverse diode passes only its leakage. In a transistor the base is about a micrometre thick, so the electrons from the emitter reach the second junction before they vanish (@fig:trn-structure, @sec:trn-bjt). That is why a reverse-biased junction carries almost all the current of the emitter. The diodes are a good model for a quick test of a part, and a wrong one for how it works.
:::

::: misconception mis:trn-beta-gain (The gain of an amplifier is the $\beta$ of its transistor)
The voltage gain of the bypassed stage is $g_\mathrm{m}R_\mathrm{C} = I_\mathrm{C}R_\mathrm{C}/V_\mathrm{T} = 155$, and $\beta$ is not in it (@eq:trn-gain). Going from $\beta = 100$ to 300 changes the current of the stage of @fig:trn-bias by 6 %, and the gain as much (@ex:trn-bias). With degeneration the gain is a ratio of resistors, about 37 (@eq:trn-degen). The gain $\beta$ shows up only in the input resistance, through $r_\pi = \beta/g_\mathrm{m}$. A gain that depended on $\beta$ would change threefold from part to part, like the bias of the single base resistor of @sec:trn-bias.
:::

::: misconception mis:trn-saturation-beta (A saturated switch still has $I_\mathrm{C} = \beta I_\mathrm{B}$)
In saturation the outside circuit sets the collector current, not the base current. The relay switch of @fig:trn-saturation gives its base $\qty{6.7}{mA}$. With $\beta = 150$ that would be $\qty{1.0}{A}$. The coil allows only $(\qty{5.0}{V} - \qty{0.17}{V})/\qty{70}{Ω} = \qty{69}{mA}$, a ratio of 10. More base current would not raise the load current. It would only store more charge in the base, so the transistor would take longer to turn off (@sec:trn-switch). The rule $I_\mathrm{C} = \beta I_\mathrm{B}$ holds only in the active region.
:::

::: misconception mis:trn-threshold-on (A MOSFET is on once its gate passes the threshold)
At the threshold a 2N7000 carries only $\qty{1}{mA}$, the current that defines the threshold (@def:trn-threshold, @sec:trn-mosfet). It turns fully on a volt or two higher. The data sheet promises $R_\mathrm{on}$ only at $\qty{4.5}{V}$ and $\qty{10}{V}$. A part with the largest threshold, $\qty{3.0}{V}$, gives at most $\qty{36}{mA}$ from a pin of $\qty{3.3}{V}$ (@fig:trn-mosfet-curves). It lights an LED, but a fan of $\qty{200}{mA}$ would stall and the MOSFET would get hot (@ex:trn-esp32). A switch needs a gate voltage at which the data sheet gives $R_\mathrm{on}$.
:::

::: misconception mis:trn-more-gain (More gain makes a better amplifier)
The full gain of one transistor comes with its faults. At a gain of 155, an output of $\qty{1}{V}$ has 6.2 % of second harmonic. The same output at a gain of 37 has 1.3 % (@fig:trn-distortion, @lab:trn-amp). The full gain also follows the current and the temperature, and it multiplies the capacitance from the collector to the base 156 times (@ex:trn-miller). The degenerated stage gives up gain and gets a gain that stays put, less distortion and a wider band. Good amplifiers make the same trade on a larger scale. They have a gain of a hundred thousand and feed most of it back, as Chapter 5 and Chapter 6 show.
:::
