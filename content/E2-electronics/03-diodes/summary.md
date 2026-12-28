---
title: Summary
---

- A diode passes current in one direction, from anode to cathode, and blocks it in the other. Its curve is far from a straight line. The 1N4148 passes $\qty{0.1}{mA}$ at $\qty{0.49}{V}$ and $\qty{100}{mA}$ at $\qty{0.87}{V}$, and less than $\qty{25}{nA}$ at $\qty{20}{V}$ in reverse. A diode has no resistance in the sense of a resistor.
- Three models replace the curve: an ideal switch, a fixed drop $V_\mathrm{F}$ of about $\qty{0.7}{V}$, and a drop with a resistance in series. The ideal model is good when the source is many times the drop. The knee of the curve is not a property of the diode: it moves with the scale of the plot.
- A diode is a pn junction, where silicon doped with two kinds of atoms meets. A barrier of charge stops the carriers; a forward voltage lowers it and a reverse voltage raises it. At a large reverse voltage the junction breaks down.
- The diode law is $I_\mathrm{D} = I_\mathrm{S}(\mathrm{e}^{V_\mathrm{D}/(nV_\mathrm{T})} - 1)$, with the thermal voltage $V_\mathrm{T} = k_\mathrm{B}T/e = \qty{25.7}{mV}$ at $\qty{25}{°C}$. The saturation current $I_\mathrm{S}$ is a few nanoamperes, and the ideality factor $n$ lies between 1 and 2. It is fitted to each kind of diode; the 1N4148 gives $n = 2.0$ and $I_\mathrm{S} = \qty{6.8}{nA}$, with $\qty{0.2}{Ω}$ in series.
- On a log scale of current the forward curve is a straight line. Each factor of ten in the current adds $n \times \qty{59.2}{mV}$ to the voltage, about $\qty{0.12}{V}$ for the 1N4148. So a diode holds its voltage nearly fixed over a large range of currents.
- For a small change about an operating point, a diode acts as its dynamic resistance $r_\mathrm{d} = nV_\mathrm{T}/I_\mathrm{D}$. For the 1N4148 that is about $\qty{51}{Ω}$ at $\qty{1}{mA}$, and ten times less at ten times the current.
- At a fixed current the voltage of a silicon diode falls by about $\qty{2}{mV}$ for each kelvin, because $I_\mathrm{S}$ grows fast with the temperature. A diode is a cheap thermometer, and a diode that warms itself drifts.
- A half-wave rectifier passes one half of each cycle, with the mean $V_\mathrm{p}/\pi$ for an ideal diode. When a capacitor follows it, its diode must stand nearly $2V_\mathrm{p}$ in reverse. A bridge of four diodes passes both halves, with two drops, and gives a peak every half cycle.
- A capacitor across the output charges at each peak and feeds the load between peaks. With a large capacitor the ripple is $\Delta V = I/(f_\mathrm{r}C)$, where $f_\mathrm{r}$ is the frequency of the peaks: $\qty{1.0}{V}$ for $\qty{100}{mA}$ and $\qty{1000}{\mu F}$ at $\qty{100}{Hz}$. The estimate errs a little on the high side.
- The diodes of a smoothed rectifier conduct in short pulses near each peak, several times the load current. The pulses heat the transformer and put harmonics on the mains.
- A phone charger rectifies the mains straight into a bulk capacitor at about $\qty{300}{V}$. It chops that at about $\qty{100}{kHz}$ through a small transformer of ferrite, and rectifies again with a fast diode. Feedback through an optocoupler holds the output at $\qty{5}{V}$.
- The charger is small because a transformer needs turns times area in proportion to $1/(fB_0)$, about 330 times less at $\qty{100}{kHz}$ than at $\qty{50}{Hz}$. It is never opened, because its bulk capacitor can hold half a joule at more than $\qty{300}{V}$ after it is unplugged.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I_\mathrm{D}$ | the current through a diode, from anode to cathode | @sec:dio-one-way |
| $V_\mathrm{D}$ | the voltage of a diode, anode minus cathode | @sec:dio-one-way |
| $V_\mathrm{F}$ | the fixed forward drop of a diode in a simple model | @sec:dio-one-way |
| $I_\mathrm{S}$ | the saturation current of a diode | @sec:dio-shockley |
| $n$ | the ideality factor of a diode | @sec:dio-shockley |
| $V_\mathrm{T}$ | the thermal voltage, $k_\mathrm{B}T/e$ | @sec:dio-shockley |
| $r_\mathrm{d}$ | the dynamic resistance of a diode, $nV_\mathrm{T}/I_\mathrm{D}$ | @sec:dio-shockley |
| $V_\mathrm{p}$ | the peak of the AC voltage that feeds a rectifier | @sec:dio-rectifiers |
| $f_\mathrm{r}$ | the frequency of the peaks at the output of a rectifier | @sec:dio-rectifiers |
