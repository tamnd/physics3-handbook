---
title: Solutions
---

## Check yourself

::: answer chk:dio-ready
1. $I = (\qty{5.0}{V} - V)/\qty{1.0}{kΩ}$. It meets the current axis at $\qty{5.0}{mA}$, where $V = 0$, and the voltage axis at $\qty{5.0}{V}$, where $I = 0$.
2. $RC = 10^{-3} \times 120 = \qty{0.12}{s}$. After $\qty{10}{ms}$ the voltage is $12\,\mathrm{e}^{-0.010/0.12} = \qty{11.04}{V}$, a drop of $\qty{0.96}{V}$. A steady $\qty{100}{mA}$ gives $I\,\Delta t/C = 0.100 \times 0.010/10^{-3} = \qty{1.0}{V}$. The two are close, because $\qty{10}{ms}$ is short next to $RC$, and the current through $\qty{120}{Ω}$ starts at $\qty{100}{mA}$.
3. $\sqrt{2} \times \qty{9.0}{V} = \qty{12.7}{V}$.
4. $230 \times 80/2000 = \qty{9.2}{V}$ rms.
5. $\ln 10 = 2.303$. $\mathrm{e}^{4.6} = 99.5$, close to 100, because $4.6$ is close to $2\ln 10$. $x = \ln 1000 = 6.91$.
:::

::: answer chk:dio-one-way
1. $\qty{4.5}{V} - \qty{0.7}{V} = \qty{3.8}{V}$, just the rating of the lamp.
2. $\qty{0.73}{V}/\qty{10}{mA} = \qty{73}{Ω}$. At $\qty{1}{mA}$ it is $\qty{0.62}{V}/\qty{1}{mA} = \qty{620}{Ω}$, more than eight times as large. The ratio is not a fixed property of the diode.
3. Almost all of the $\qty{9.0}{V}$ lies across the diode. The current is at most $\qty{25}{nA}$, which drops only $\qty{25}{nA} \times \qty{470}{Ω} = \qty{12}{\mu V}$ across the resistor.
4. On $\qty{24}{V}$ through $\qty{2.2}{kΩ}$ the ideal model is good: it gives $\qty{10.9}{mA}$ against $\qty{10.6}{mA}$ with the drop, 3 percent high. On a cell of $\qty{1.5}{V}$ the drop is half of the source, and the answer depends on its exact value. So use the curve, or at least the model with the resistance.
:::

::: answer chk:dio-shockley
1. $V_\mathrm{T} = k_\mathrm{B}T/e$ gives $\qty{23.5}{mV}$ at $\qty{273.15}{K}$ and $\qty{32.2}{mV}$ at $\qty{373.15}{K}$.
2. With $n = 1.0$, each factor of ten in the current is $\qty{59.2}{mV}$. So the voltage is $\qty{0.659}{V}$ at $\qty{20}{mA}$ and $\qty{0.541}{V}$ at $\qty{0.20}{mA}$.
3. $r_\mathrm{d} = nV_\mathrm{T}/I_\mathrm{D} = 1.5 \times \qty{25.7}{mV}/I_\mathrm{D}$: $\qty{385}{Ω}$ at $\qty{0.10}{mA}$ and $\qty{7.7}{Ω}$ at $\qty{5.0}{mA}$.
4. Over $\qty{20}{K}$ at $\qty{1.8}{mV/K}$ the voltage falls by $\qty{36}{mV}$, to $\qty{0.579}{V}$.
:::

::: answer chk:dio-rectifiers
1. The peak is $\sqrt{2} \times \qty{6.0}{V} = \qty{8.49}{V}$, and the mean is $\qty{8.49}{V}/\pi = \qty{2.70}{V}$.
2. The peaks come at $\qty{120}{Hz}$, so $C \ge \qty{0.050}{A}/(\qty{120}{Hz} \times \qty{0.5}{V}) = \qty{833}{\mu F}$. In practice you take $\qty{1000}{\mu F}$.
3. The half-wave rectifier gives one peak in each cycle, the bridge two. So between peaks the capacitor feeds the load twice as long, and loses twice the charge.
4. The ripple falls to about half. The pulses grow shorter, because the source meets the capacitor nearer to its peak. The same charge flows in less time, so the peak current grows.
:::

::: answer chk:dio-charger
1. $\Delta V = \qty{0.080}{A}/(\qty{100}{Hz} \times \qty{22e-6}{F}) = \qty{36}{V}$.
2. The peak is $\sqrt{2} \times \qty{220}{V} = \qty{311}{V}$, and $\tfrac12 CV^2 = \tfrac12 \times 10^{-5} \times 311^2 = \qty{0.48}{J}$.
3. The voltage per turn is $\omega B_0 A/\sqrt2$. With fewer turns, each turn must take more voltage, so the field in the core must swing higher, past the $\qty{1.2}{T}$ where the iron saturates. A smaller core at $\qty{50}{Hz}$ needs more turns, not fewer.
4. The Schottky diode takes $\qty{0.45}{V} \times \qty{3.0}{A} = \qty{1.35}{W}$, 9 percent of the $\qty{15}{W}$ output. The transistor takes $(\qty{3.0}{A})^2 \times \qty{0.010}{Ω} = \qty{0.09}{W}$.
:::

::: answer chk:dio-zener-led
1. The resistor has $\qty{12}{V} - \qty{5.1}{V} = \qty{6.9}{V}$ across it and carries $\qty{6.9}{mA}$, all through the diode. The diode takes $\qty{6.9}{mA} \times \qty{5.1}{V} = \qty{35}{mW}$.
2. $R = (\qty{5.0}{V} - \qty{2.4}{V})/\qty{10}{mA} = \qty{260}{Ω}$. The common value $\qty{270}{Ω}$ gives $\qty{2.6}{V}/\qty{270}{Ω} = \qty{9.6}{mA}$.
3. $\qty{1240}{eV nm}/\qty{940}{nm} = \qty{1.32}{eV}$, so the forward voltage is about $\qty{1.3}{V}$.
4. The current is $0.2 \times \qty{75}{\mu A} = \qty{15}{\mu A}$. It gives $\qty{71}{mV}$ across $\qty{4.7}{kΩ}$ and $\qty{1.5}{V}$ across $\qty{100}{kΩ}$, which still leaves the diode $\qty{3.5}{V}$ in reverse.
:::

## Exercises

::: answer exr:dio-two-in-series
(a) $\qty{3.6}{mA}$. (b) About $\qty{0.68}{V}$ each, so $\qty{3.64}{mA}$. (c) The pair has the ideality factor $2n = 4.0$ and the same $I_\mathrm{S}$.
:::

::: solution exr:dio-two-in-series
(a) $I = (\qty{5.0}{V} - 2 \times \qty{0.7}{V})/\qty{1.0}{kΩ} = \qty{3.6}{mA}$.

(b) At $\qty{3.6}{mA}$ the curve gives about $\qty{0.68}{V}$ for one diode. Then $I = (\qty{5.0}{V} - \qty{1.36}{V})/\qty{1.0}{kΩ} = \qty{3.64}{mA}$, and the voltage at this current is still $\qty{0.68}{V}$, so the answer has settled.

(c) Each diode carries the same current $I$, so each has the voltage $nV_\mathrm{T}\ln(I/I_\mathrm{S} + 1)$. The pair has twice that, $2nV_\mathrm{T}\ln(I/I_\mathrm{S} + 1)$. This is @eq:dio-voltage with $n$ replaced by $2n = 4.0$ and the same $I_\mathrm{S}$. The pair drops $\qty{237}{mV}$ for each factor of ten in the current.
:::

::: answer exr:dio-backup
(a) The diode of the USB supply; $\qty{4.38}{V}$. (b) $\qty{1.38}{V}$ in reverse; at most $\qty{25}{nA}$. (c) $\qty{2.38}{V}$. (d) The supply would drive a current into the cell.
:::

::: solution exr:dio-backup
(a) The two diodes meet at the clock. If both conducted, the clock would be at $\qty{4.38}{V}$ and at $\qty{2.38}{V}$ at once, which cannot be. The diode of the USB supply conducts and holds the clock at $\qty{5.0}{V} - \qty{0.62}{V} = \qty{4.38}{V}$.

(b) The diode of the cell has $\qty{4.38}{V}$ on its cathode and $\qty{3.0}{V}$ on its anode: $\qty{1.38}{V}$ in reverse. It passes only the reverse current, at most the $\qty{25}{nA}$ that the data sheet gives at $\qty{20}{V}$, and less at this small voltage.

(c) Now only the diode of the cell can conduct, and the clock gets $\qty{3.0}{V} - \qty{0.62}{V} = \qty{2.38}{V}$.

(d) Joined straight, the cell would sit at $\qty{5.0}{V}$, and the supply would push a large current into it. A coin cell is not made to be charged, and it may leak or burst. The diode lets current flow only out of each source.
:::

::: answer exr:dio-model-error
(a) By $\qty{0.7}{V}/(V_\mathrm{s} - \qty{0.7}{V})$. (b) $V_\mathrm{s} = \qty{7.7}{V}$. (c) Above $\qty{10.7}{V}$.
:::

::: solution exr:dio-model-error
(a) The true current is about $(V_\mathrm{s} - \qty{0.7}{V})/R$. The ideal model gives $V_\mathrm{s}/R$, too high by $\qty{0.7}{V}/R$, which is the fraction $\qty{0.7}{V}/(V_\mathrm{s} - \qty{0.7}{V})$ of the true current.

(b) $\qty{0.7}{V}/(V_\mathrm{s} - \qty{0.7}{V}) \le 0.10$ gives $V_\mathrm{s} \ge \qty{7.7}{V}$, eleven times the drop.

(c) The fixed drop is wrong by at most $\qty{0.1}{V}$, so the current is wrong by at most the fraction $\qty{0.1}{V}/(V_\mathrm{s} - \qty{0.7}{V})$. This is at most 1 percent for $V_\mathrm{s} \ge \qty{10.7}{V}$.
:::

::: answer exr:dio-fit-sheet
(a) $n = 2.14$. (b) $I_\mathrm{S} = \qty{14}{nA}$. (c) $n = 2.03$, with $I_\mathrm{S} = \qty{8.3}{nA}$; this is closer to the fit.
:::

::: solution exr:dio-fit-sheet
(a) Three factors of ten add $\qty{0.38}{V}$, so each factor adds $\qty{0.127}{V}$. By @eq:dio-decade, $n = \qty{0.127}{V}/(V_\mathrm{T}\ln 10) = \qty{0.127}{V}/\qty{59.2}{mV} = 2.14$.

(b) Far above $I_\mathrm{S}$, the law gives $I_\mathrm{S} = I_\mathrm{D}\,\mathrm{e}^{-V_\mathrm{D}/(nV_\mathrm{T})}$. With $nV_\mathrm{T} = 2.14 \times \qty{25.7}{mV} = \qty{55.0}{mV}$, this is $\qty{0.1}{mA} \times \mathrm{e}^{-0.49/0.0550} = \qty{14}{nA}$.

(c) At $\qty{100}{mA}$ the resistance takes $\qty{0.100}{A} \times \qty{0.2}{Ω} = \qty{0.02}{V}$, so the junction has $\qty{0.85}{V}$. Now each factor of ten adds $\qty{0.36}{V}/3 = \qty{0.120}{V}$, so $n = 2.03$, and $I_\mathrm{S} = \qty{8.3}{nA}$. This is close to the fit of @fig:dio-log-curve, $n = 2.0$ and $I_\mathrm{S} = \qty{6.8}{nA}$, which has the same resistance in it. Without it, the drop in the resistance at large currents looks like a steeper slope, and $n$ comes out too large.
:::

::: answer exr:dio-thermometer
(a) $\qty{77}{°C}$. (b) $\qty{0.2}{K}$, which hardly matters. (c) $\qty{2.6}{K}$.
:::

::: solution exr:dio-thermometer
(a) The voltage has fallen by $\qty{95}{mV}$, which at $\qty{1.84}{mV/K}$ is $\qty{52}{K}$. The tea is at $25 + 52 = \qty{77}{°C}$.

(b) The diode takes $\qty{1.0}{mA} \times \qty{0.615}{V} = \qty{0.62}{mW}$, which lifts it at most $\qty{0.62}{mW} \times \qty{350}{K/W} = \qty{0.2}{K}$ above the tea. That is less than the half kelvin that a meter of $\qty{1}{mV}$ resolves. In water the diode loses its heat better than in air, and the rise is smaller still.

(c) At $\qty{10}{mA}$ it takes $\qty{7.3}{mW}$ and warms itself by up to $\qty{2.6}{K}$. The thermometer would read the diode, not the tea. A small current is better.
:::

::: answer exr:dio-ptat
(b) $\qty{53.4}{mV}$, growing by $\qty{0.179}{mV/K}$. (c) About $\qty{3}{K}$.
:::

::: hint exr:dio-ptat
Write @eq:dio-voltage for each diode and subtract; the logarithm of a ratio is the difference of the logarithms. For (c), the difference is proportional to $nT$, so an error in $n$ reads as an error in $T$ of the same fraction.
:::

::: solution exr:dio-ptat
(a) Far above $I_\mathrm{S}$, @eq:dio-voltage gives $V_1 = nV_\mathrm{T}\ln(I/I_\mathrm{S})$ and $V_2 = nV_\mathrm{T}\ln(8I/I_\mathrm{S})$. Their difference is $nV_\mathrm{T}[\ln(8I/I_\mathrm{S}) - \ln(I/I_\mathrm{S})] = nV_\mathrm{T}\ln 8$. Both $I$ and $I_\mathrm{S}$ drop out, as long as the two diodes have the same $I_\mathrm{S}$ and the same temperature.

(b) $\qty{25.69}{mV} \times \ln 8 = \qty{53.4}{mV}$. It is proportional to the absolute temperature, so it grows by $\qty{53.4}{mV}/\qty{298.15}{K} = \qty{0.179}{mV/K}$.

(c) The chip reads $T$ as the difference divided by $(nk_\mathrm{B}/e)\ln 8$. An error of 1 percent in $n$ gives an error of 1 percent in $T$, $\qty{3}{K}$ at $\qty{300}{K}$. Diodes side by side on one chip are made in the same steps, so they share $I_\mathrm{S}$ and $n$, and they sit at the same temperature. Two separate diodes could differ in $I_\mathrm{S}$ by tens of percent, which would add a large offset.
:::

::: answer exr:dio-half-wave
(a) $\qty{7.79}{V}$. (b) $\qty{0.45}{V}$; $\qty{7.33}{V}$. (c) $\qty{16.3}{V}$.
:::

::: solution exr:dio-half-wave
(a) $\sqrt{2} \times \qty{6.0}{V} - \qty{0.7}{V} = \qty{8.49}{V} - \qty{0.7}{V} = \qty{7.79}{V}$.

(b) A half-wave rectifier gives one peak in each cycle, so $f_\mathrm{r} = \qty{50}{Hz}$ and $\Delta V = \qty{0.050}{A}/(\qty{50}{Hz} \times \qty{2200e-6}{F}) = \qty{0.45}{V}$. The lowest voltage is $\qty{7.33}{V}$.

(c) The cathode holds about $\qty{7.79}{V}$, and the anode is at $\qty{-8.49}{V}$. The diode has $\qty{16.3}{V}$ in reverse, nearly twice the peak of the source.
:::

::: answer exr:dio-supply
(a) $\qty{815}{\mu F}$. (b) $\qty{1000}{\mu F}$. (c) About $\qty{0.95}{W}$.
:::

::: hint exr:dio-supply
Design for the worst case: the peak at the low mains, less the two drops, must still be $\qty{7.0}{V}$ above the ripple. For (c), the mean input of the regulator is about the peak less half the ripple.
:::

::: solution exr:dio-supply
(a) At the low mains the peak of the source is $0.9 \times \sqrt{2} \times \qty{9.0}{V} = \qty{11.46}{V}$, and the capacitor charges to $\qty{11.46}{V} - \qty{2.0}{V} = \qty{9.46}{V}$. The ripple may then be at most $\qty{9.46}{V} - \qty{7.0}{V} = \qty{2.46}{V}$. By @eq:dio-ripple with $f_\mathrm{r} = \qty{100}{Hz}$, $C \ge \qty{0.200}{A}/(\qty{100}{Hz} \times \qty{2.46}{V}) = \qty{815}{\mu F}$.

(b) $\qty{680}{\mu F}$ is too small, so take $\qty{1000}{\mu F}$. It gives a ripple of $\qty{2.0}{V}$ and a lowest input of $\qty{7.46}{V}$ at the low mains, with a little margin.

(c) At the normal mains the peak is $\qty{12.73}{V} - \qty{2.0}{V} = \qty{10.73}{V}$, and the mean input is about $\qty{10.73}{V} - \qty{1.0}{V} = \qty{9.7}{V}$. The regulator turns $(\qty{9.7}{V} - \qty{5.0}{V}) \times \qty{0.200}{A} = \qty{0.95}{W}$ into heat, nearly as much as the $\qty{1.0}{W}$ that the load gets.
:::

::: answer exr:dio-pulse-rms
(a) $\qty{0.83}{A}$; $\qty{0.29}{A}$ rms. (b) About 8 times. (c) About $\qty{0.40}{ms}$, $\qty{2.5}{A}$, and about 25 times the heat of a steady $\qty{0.10}{A}$.
:::

::: solution exr:dio-pulse-rms
(a) $\qty{1.0}{mC}/\qty{1.2}{ms} = \qty{0.83}{A}$. The square of the current is $(\qty{0.83}{A})^2$ for 12 percent of the time and zero for the rest. So the mean square is $0.12 \times 0.83^2$, and the rms value is $\qty{0.83}{A} \times \sqrt{0.12} = \qty{0.29}{A}$.

(b) The heat goes as the mean square: $(0.29/0.10)^2 = 8.3$ times that of a steady $\qty{0.10}{A}$.

(c) The diodes start to conduct when the source has come within the ripple of its peak: $V_\mathrm{p}(\omega t)^2/2 = \qty{0.10}{V}$. With $\omega = 2\pi \times \qty{50}{Hz} = \qty{314}{s^{-1}}$, $t = \sqrt{2 \times 0.10/12.7}/314 = \qty{0.40}{ms}$. The same $\qty{1.0}{mC}$ in $\qty{0.40}{ms}$ is $\qty{2.5}{A}$. The rms value is $\qty{2.5}{A} \times \sqrt{0.040} = \qty{0.50}{A}$, and the heat is $(0.50/0.10)^2 = 25$ times that of a steady current. With $\Delta V = \qty{0.88}{V}$ the same estimate gives $\qty{1.2}{ms}$, the length of the pulses in @fig:dio-ripple. A smaller ripple costs heat in the transformer.
:::

::: answer exr:dio-holdup
(a) About $\qty{30}{ms}$. (b) One and a half periods. (c) The stage draws power, and the feedback holds the output.
:::

::: solution exr:dio-holdup
(a) The capacitor gives up $\tfrac12 C(V_1^2 - V_2^2) = \tfrac12 \times 10^{-5} \times (285^2 - 100^2) = \qty{0.36}{J}$. At $\qty{12}{W}$ that lasts $\qty{0.36}{J}/\qty{12}{W} = \qty{30}{ms}$.

(b) The mains has the period $\qty{20}{ms}$, so the charger rides through a gap of one and a half periods.

(c) The switching stage takes a power, not a current. As the capacitor falls, the feedback keeps the switch closed longer, and the stage draws more current at the lower voltage. The output stays at $\qty{5.0}{V}$ until the capacitor is too low for the stage to work. Only the energy of the capacitor and the power of the load count.
:::

::: answer exr:dio-charger-losses
(a) $\qty{11.4}{W}$ in; $\qty{1.36}{W}$ lost. (b) 94 percent. (c) As heat inside the box.
:::

::: solution exr:dio-charger-losses
(a) The input is $\qty{10}{W}/0.88 = \qty{11.4}{W}$, and the loss is $\qty{11.4}{W} - \qty{10}{W} = \qty{1.36}{W}$.

(b) The loss falls by $\qty{0.80}{W} - \qty{0.04}{W} = \qty{0.76}{W}$, to $\qty{0.60}{W}$. The efficiency becomes $\qty{10}{W}/\qty{10.6}{W} = 0.94$, or 94 percent.

(c) All the lost power turns into heat in the parts, and the heat must leave through the plastic, which conducts it poorly. Each watt of loss warms the inside by many kelvin. Less loss means a cooler charger, which lasts longer, or a smaller box for the same temperature.
:::

::: answer exr:dio-led-battery
(a) $\qty{120}{Ω}$. (b) About $\qty{5}{mA}$. (c) $\qty{6.7}{mA}$, a third less; on $\qty{5.0}{V}$ only an eighth less.
:::

::: solution exr:dio-led-battery
(a) $R = (\qty{3.0}{V} - \qty{1.8}{V})/\qty{10}{mA} = \qty{120}{Ω}$, a common value.

(b) $(\qty{2.4}{V} - \qty{1.8}{V})/\qty{120}{Ω} = \qty{5.0}{mA}$, half the current. At half the current the LED needs a little less voltage, about $\qty{1.73}{V}$ by its model, so the current is nearer $\qty{5.6}{mA}$.

(c) $(\qty{3.0}{V} - \qty{2.2}{V})/\qty{120}{Ω} = \qty{6.7}{mA}$, a third less than $\qty{10}{mA}$. On $\qty{5.0}{V}$ the same LED lost only an eighth. A change $\Delta V_\mathrm{F}$ changes the current by $\Delta V_\mathrm{F}/R$, and the current itself is $(V_\mathrm{s} - V_\mathrm{F})/R$. Their ratio is $\Delta V_\mathrm{F}/(V_\mathrm{s} - V_\mathrm{F})$: the larger the part of the supply across the resistor, the smaller the change. The price is the power in the resistor.
:::

::: answer exr:dio-zener-design
(a) $\qty{380}{Ω}$; take $\qty{330}{Ω}$. (b) $\qty{69}{mW}$; between $\qty{5.8}{mA}$ and $\qty{13.6}{mA}$. (c) $\qty{63}{mV}$. (d) About $\qty{60}{h}$.
:::

::: solution exr:dio-zener-design
(a) At $\qty{7.0}{V}$ the resistor must pass $\qty{2.0}{mA} + \qty{3.0}{mA} = \qty{5.0}{mA}$ with $\qty{1.9}{V}$ across it, so $R \le \qty{1.9}{V}/\qty{5.0}{mA} = \qty{380}{Ω}$. The common value below is $\qty{330}{Ω}$, which gives $\qty{5.8}{mA}$ at $\qty{7.0}{V}$ and leaves $\qty{3.8}{mA}$ for the diode.

(b) The diode takes the most with a fresh battery and no load: $(\qty{9.6}{V} - \qty{5.1}{V})/\qty{330}{Ω} = \qty{13.6}{mA}$, and $\qty{13.6}{mA} \times \qty{5.1}{V} = \qty{69}{mW}$, well below $\qty{500}{mW}$. The battery gives the current of the resistor, from $\qty{13.6}{mA}$ when fresh to $\qty{5.8}{mA}$ when nearly flat, whatever the load takes.

(c) The output sees $\qty{330}{Ω}$ in parallel with $\qty{35}{Ω}$, $\qty{31.6}{Ω}$. A change of $\qty{2.0}{mA}$ in the load moves it by $\qty{2.0}{mA} \times \qty{31.6}{Ω} = \qty{63}{mV}$.

(d) The battery gives about $\qty{10}{mA}$ on average, so $\qty{600}{mA h}$ lasts about $\qty{60}{h}$, two or three days. The current flows all the time, even while the sensor sleeps and needs almost nothing. A reference for such a sensor must take microamperes, not milliamperes.
:::

::: answer exr:dio-led-colour
(a) $\qty{1.91}{eV}$, $\qty{2.00}{eV}$ and $\qty{2.19}{eV}$; differences $\qty{-0.11}{V}$, $\qty{0.00}{V}$ and $\qty{+0.21}{V}$. (b) Within about $\qty{0.2}{V}$. (c) About $\qty{2.1}{V}$.
:::

::: solution exr:dio-led-colour
(a) With $hc = \qty{1240}{eV nm}$: $1240/648 = 1.91$, $1240/620 = 2.00$ and $1240/565 = 2.19$, in electronvolts. The forward voltages less these are $\qty{1.8}{V} - \qty{1.91}{V} = \qty{-0.11}{V}$, $\qty{2.0}{V} - \qty{2.00}{V} = \qty{0.00}{V}$ and $\qty{2.4}{V} - \qty{2.19}{V} = \qty{+0.21}{V}$.

(b) The rule holds within about $\qty{0.2}{V}$, a tenth of the voltage. The first red LED gives photons with more energy than $eV_\mathrm{F}$; the heat of the crystal makes up the difference. The green one needs more than its photons carry, because a part of its voltage drops across the resistance of the crystal.

(c) $\qty{1240}{eV nm}/\qty{590}{nm} = \qty{2.10}{eV}$, so about $\qty{2.1}{V}$, between the red and the green.
:::

::: answer exr:dio-photodiode-voc
(b) $I_\mathrm{S} = \qty{5.7e-11}{A}$; $\qty{0.24}{V}$ at $\qty{10}{lx}$ and $\qty{0.42}{V}$ at $\qty{10}{klx}$. (c) $\qty{0.63}{A/W}$; 0.82 of the photons.
:::

::: hint exr:dio-photodiode-voc
With nothing joined, the net current through the diode is zero: the forward current of the junction must equal $I_\mathrm{ph}$. For (c), a current $I$ carries $I/e$ electrons each second, and a power $P$ of light carries $P\lambda/(hc)$ photons each second.
:::

::: solution exr:dio-photodiode-voc
(a) The current that leaves the diode is the forward current of the junction less the current of the light, $I_\mathrm{S}(\mathrm{e}^{V/V_\mathrm{T}} - 1) - I_\mathrm{ph}$. With nothing joined it is zero, so $\mathrm{e}^{V_\mathrm{oc}/V_\mathrm{T}} = I_\mathrm{ph}/I_\mathrm{S} + 1$ and $V_\mathrm{oc} = V_\mathrm{T}\ln(I_\mathrm{ph}/I_\mathrm{S} + 1)$. When $I_\mathrm{ph} \gg I_\mathrm{S}$ the $1$ drops out, and ten times the light adds $V_\mathrm{T}\ln 10 = \qty{59.2}{mV}$ at $\qty{25}{°C}$.

(b) $I_\mathrm{S} = \qty{47}{\mu A}/(\mathrm{e}^{0.350/0.02569} - 1) = \qty{47}{\mu A}/(8.25 \times 10^{5}) = \qty{5.7e-11}{A}$. At $\qty{10}{lx}$, $I_\mathrm{ph} = \qty{0.75}{\mu A}$ and $V_\mathrm{oc} = \qty{25.69}{mV} \times \ln(1.32 \times 10^{4}) = \qty{0.24}{V}$. At $\qty{10}{klx}$, $I_\mathrm{ph} = \qty{750}{\mu A}$ and $V_\mathrm{oc} = \qty{25.69}{mV} \times \ln(1.32 \times 10^{7}) = \qty{0.42}{V}$. A thousand times the light adds three times $\qty{59}{mV}$.

(c) The window takes $\qty{1}{mW/cm^2} \times \qty{0.075}{cm^2} = \qty{75}{\mu W}$, so the diode gives $\qty{47}{\mu A}/\qty{75}{\mu W} = \qty{0.63}{A/W}$. A photon of $\qty{950}{nm}$ carries $\qty{1240}{eV nm}/\qty{950}{nm} = \qty{1.31}{eV}$. If each photon gave one electron, a watt would give $1/\qty{1.31}{V} = \qty{0.77}{A}$. The diode gives $0.63/0.77 = 0.82$ of that: four photons in five free an electron that reaches the leads.
:::

::: answer exr:dio-lab-resolution
(a) $\qty{3.3}{\mu A}$, $\pm 15$ percent. (b) About $\qty{7.7}{mV}$. (c) About 6 percent and $\qty{3}{mV}$. (d) Below $\qty{20}{mV}$ the error of the current passes 10 percent.
:::

::: solution exr:dio-lab-resolution
(a) $I = \qty{33}{mV}/\qty{10}{kΩ} = \qty{3.3}{\mu A}$. Each reading may be off by $\qty{2.4}{mV}$, so the difference may be off by up to $\qty{4.8}{mV}$, which is 15 percent of $\qty{33}{mV}$.

(b) An error of 15 percent in $I$ is an error of $0.15$ in $\ln I$. Along the curve that is $nV_\mathrm{T} \times 0.15 = 2.0 \times \qty{25.7}{mV} \times 0.15 = \qty{7.7}{mV}$ of voltage, a large error next to the other points.

(c) Two independent errors of $\qty{1.5}{mV}$ give $\sqrt2 \times \qty{1.5}{mV} = \qty{2.1}{mV}$ in the difference, 6 percent of $\qty{33}{mV}$. That stands for $2.0 \times \qty{25.7}{mV} \times 0.064 = \qty{3.3}{mV}$ along the curve.

(d) With $\qty{2.1}{mV}$ of error, a difference below $\qty{20}{mV}$ gives the current to worse than 10 percent. Such points would pull the fit more than they help it. The larger currents come from the run with $\qty{1.0}{kΩ}$, where the difference is large.
:::

::: answer exr:dio-lab-fit
(a) $n = 2.05$ from both pairs. (b) About $\qty{9}{nA}$. (c) $n = 2.01$ to $2.02$. (d) $n$ grows by 1 percent, to $2.07$; the currents grow by 1 percent too.
:::

::: solution exr:dio-lab-fit
(a) By @eq:dio-voltage, $n = \Delta V_\mathrm{D}/(V_\mathrm{T}\ln(I_2/I_1))$. The first and third lines give $\qty{0.237}{V}/(\qty{25.69}{mV} \times \ln 90.9) = 2.046$. The second and fourth give $\qty{0.221}{V}/(\qty{25.69}{mV} \times \ln 66.2) = 2.052$. Both round to $2.05$.

(b) With $n = 2.046$ from the first pair, $I_\mathrm{S} = I\,\mathrm{e}^{-V_\mathrm{D}/(nV_\mathrm{T})} = \qty{300}{\mu A} \times \mathrm{e}^{-0.548/(2.046 \times 0.02569)} = \qty{8.9}{nA}$, close to the $\qty{8.2}{nA}$ of the fit through all seven lines.

(c) At $\qty{30}{°C}$, $V_\mathrm{T} = \qty{25.69}{mV} \times 303.15/298.15 = \qty{26.12}{mV}$. The same slope then means $n = 2.046 \times 25.69/26.12 = 2.01$ from the first pair and $2.052 \times 25.69/26.12 = 2.02$ from the second.

(d) Every voltage was read 1 percent too low, by $4.95/5.00$. The differences of $V_\mathrm{D}$ grow by 1 percent, so $n$ grows by 1 percent, to $2.07$. The currents grow by 1 percent too, but their ratios do not change. An error of the supply is an error of the scale of $n$, and the lab measures the supply for that reason.
:::

