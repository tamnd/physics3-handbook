---
title: Misconceptions
---

Five wrong ideas about diodes are common. Each one below comes with the evidence against it.

::: misconception mis:dio-fixed-drop (A diode drops exactly 0.7 V)
The voltage of a diode depends on its current, its temperature and its kind. The 1N4148 has $\qty{0.49}{V}$ at $\qty{0.1}{mA}$, $\qty{0.62}{V}$ at $\qty{1}{mA}$ and $\qty{0.87}{V}$ at $\qty{100}{mA}$ (@sec:dio-one-way). Each factor of ten in the current adds $n \times \qty{59}{mV}$, about $\qty{0.12}{V}$ for this diode (@eq:dio-decade). At a fixed current the voltage falls by about $\qty{2}{mV}$ for each kelvin (@fig:dio-temperature). A Schottky diode drops about $\qty{0.4}{V}$ (@sec:dio-charger), and a red LED $\qty{1.8}{V}$ (@sec:dio-zener-led). The $\qty{0.7}{V}$ is the second of three models (@fig:dio-models). It is good enough when the source is many times larger than the drop, and wrong by a tenth of a volt or more at small currents.
:::

::: misconception mis:dio-turn-on (A diode conducts only above its "turn-on voltage")
The curve of a diode has no corner. On a scale of $\qty{100}{mA}$ the current seems to start near $\qty{0.65}{V}$, but on a scale of $\qty{1}{mA}$ the same curve leaves the axis near $\qty{0.45}{V}$ (@fig:dio-curve). The knee moves with the scale of the plot. By the law of @sec:dio-shockley the current grows by the same factor for each step of voltage, all the way down. The sample record of the lab has $\qty{3.3}{\mu A}$ through a 1N4148 at only $\qty{0.31}{V}$ (@lab:dio-iv). That is small for a lamp, but large for a sensor of light or a clock that runs for years on a cell.
:::

::: misconception mis:dio-charger-transformer (A phone charger has a large transformer for 50 Hz inside)
A charger has no transformer for the mains frequency at all. It rectifies the mains first, into a bulk capacitor at about $\qty{300}{V}$. Then it chops that voltage at about $\qty{100}{kHz}$ across a small transformer of ferrite (@fig:dio-charger). A transformer needs turns times area in proportion to $1/(fB_0)$, and at $\qty{100}{kHz}$ that is about 330 times less than at $\qty{50}{Hz}$ (@est:dio-core). So the transformer of a charger is the size of a fingertip (@fig:dio-core). Its parts are still joined to the mains while it is plugged in, which is why it is never opened (@sec:dio-charger).
:::

::: misconception mis:dio-led-battery (An LED can go straight on a battery)
An LED needs a current, not a voltage. Its curve is so steep that $\qty{0.1}{V}$ more multiplies its current by about 8. The spread of $\qty{0.4}{V}$ between two red LEDs of the same type is a factor of 3600 (@sec:dio-zener-led). A battery that lights one LED well may leave another dark or burn it out. A resistor in series sets the current: $\qty{330}{Ω}$ on $\qty{5.0}{V}$ gives a red LED $\qty{9.8}{mA}$, and the spread of the LED changes that by only an eighth (@ex:dio-led-resistor). A toy that has an LED on a small coin cell works only because the cell has a large internal resistance, which does the job of the resistor.
:::

::: misconception mis:dio-photodiode-voltage (A photodiode gives a voltage in proportion to the light)
The current of a photodiode is in proportion to the light, not its voltage. The BPW34 gives $\qty{75}{\mu A}$ for each klx, from $\qty{10}{lx}$ to $\qty{10}{klx}$ (@sec:dio-zener-led). A voltmeter across a bare photodiode reads the open-circuit voltage, which grows only with the logarithm of the light (@eq:dio-voc). It reads $\qty{0.34}{V}$ at $\qty{500}{lx}$ and $\qty{0.42}{V}$ at $\qty{10}{klx}$, twenty times brighter. To measure light, hold the diode in reverse and pass its current through a resistor: then $\qty{4.7}{kΩ}$ gives $\qty{0.18}{V}$ at $\qty{500}{lx}$ and $\qty{3.5}{V}$ at $\qty{10}{klx}$ (@ex:dio-bpw34).
:::
