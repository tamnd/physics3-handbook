---
title: Solutions
---

## Check yourself

::: answer chk:trn-ready
1. It meets the voltage axis at $\qty{5.0}{V}$, where no current flows, and the current axis at $\qty{5.0}{V}/\qty{70}{Ω} = \qty{71}{mA}$. At the middle the load has $\qty{2.5}{V}$ and $\qty{35.7}{mA}$, so it takes $\qty{89}{mW}$.
2. Each factor of ten adds $V_\mathrm{T}\ln 10 = \qty{59}{mV}$. So it needs $\qty{0.709}{V}$ for $\qty{10}{mA}$ and $\qty{0.591}{V}$ for $\qty{0.1}{mA}$.
3. $\tau = L/R = \qty{0.10}{H}/\qty{70}{Ω} = \qty{1.43}{ms}$. After $\qty{3}{ms}$ the current is $\qty{69}{mA} \times \mathrm{e}^{-3/1.43} = \qty{8.5}{mA}$.
4. $\tfrac12 LI^2 = \tfrac12 \times \qty{0.10}{H} \times (\qty{0.069}{A})^2 = \qty{0.24}{mJ}$.
5. It rises by $\qty{0.50}{W} \times \qty{200}{K/W} = \qty{100}{K}$, to $\qty{125}{°C}$.
:::

::: answer chk:trn-bjt
1. A tenth of the current needs $\qty{59}{mV}$ less: $\qty{0.591}{V}$.
2. $I_\mathrm{C} = 200 \times \qty{25}{\mu A} = \qty{5.0}{mA}$, and $I_\mathrm{E} = \qty{5.0}{mA} + \qty{0.025}{mA} = \qty{5.025}{mA}$.
3. With $\qty{0.05}{V}$ it is saturated. With no base current it is cut off, whatever the voltage below $\qty{40}{V}$.
4. The power may be at most $\qty{625}{mW}$, so $I_\mathrm{C} \le \qty{0.625}{W}/\qty{12}{V} = \qty{52}{mA}$. That is well below the limit of $\qty{200}{mA}$, so the power sets the limit.
:::

::: answer chk:trn-switch
1. The base needs $\qty{100}{mA}/10 = \qty{10}{mA}$, so $R \le (\qty{5.0}{V} - \qty{0.95}{V})/\qty{10}{mA} = \qty{405}{Ω}$. The standard value below is $\qty{390}{Ω}$, which gives about $\qty{10.4}{mA}$. The pin may give $\qty{20}{mA}$ in normal use, so that is allowed.
2. The power $V_\mathrm{CE}(\qty{5.0}{V} - V_\mathrm{CE})/\qty{70}{Ω}$ is largest in the middle, at $\qty{2.5}{V}$. There it is $\qty{2.5}{V} \times \qty{35.7}{mA} = \qty{89}{mW}$.
3. The cathode goes on the supply, so that the diode blocks while the coil is on. The other way round, the diode joins the supply to the collector in the forward direction when the transistor turns on. The transistor then leaves saturation and carries $\beta I_\mathrm{B}$, several hundred milliamperes, with most of the supply across it. It burns out, and at the turn-off the coil still has no path.
4. $\tfrac12 \times \qty{0.20}{H} \times (\qty{0.050}{A})^2 = \qty{0.25}{mJ}$. The collector rises one diode drop above the supply, to about $\qty{5.8}{V}$.
:::

::: answer chk:trn-mosfet
1. $\qty{150}{mA} \times \qty{1.8}{Ω} = \qty{0.27}{V}$, and $(\qty{0.150}{A})^2 \times \qty{1.8}{Ω} = \qty{41}{mW}$.
2. The gate is insulated, so a floating gate keeps its charge and may sit near the threshold. A floating base has no current, so the bipolar transistor is cut off, and the junction of the emitter drains any charge.
3. $RC = \qty{1.0}{kΩ} \times \qty{50}{pF} = \qty{50}{ns}$.
4. No. At its threshold it carries only $\qty{1}{mA}$, by the definition. The model of @fig:trn-mosfet-curves, moved to a threshold of $\qty{2.1}{V}$, gives at most $\qty{57}{mA}$ at $\qty{2.5}{V}$, with $R_\mathrm{on}$ about $\qty{4}{Ω}$. The data sheet promises nothing there.
:::

## Exercises

::: answer exr:trn-law
(a) $\qty{0.669}{V}$. (b) $\qty{17.8}{mV}$. (c) By 21 %.
:::

::: solution exr:trn-law
(a) By @eq:trn-ic, $V_\mathrm{BE} = V_\mathrm{T}\ln(I_\mathrm{C}/I_\mathrm{S}) = \qty{25.69}{mV} \times \ln(2.0\times10^{11}) = \qty{0.669}{V}$.

(b) Doubling needs $\mathrm{e}^{\Delta V/V_\mathrm{T}} = 2$, so $\Delta V = V_\mathrm{T}\ln 2 = \qty{17.8}{mV}$.

(c) $\mathrm{e}^{\qty{5}{mV}/\qty{25.69}{mV}} = 1.21$, a rise of 21 %. Five millivolts is what the temperature does in less than three kelvin.
:::

::: answer exr:trn-early-data
(a) The slope is $I_\mathrm{C}/(V_\mathrm{A} + V_\mathrm{CE})$, and $V_\mathrm{A} = \qty{115}{V}$. (b) By 8.5 %. (c) $\qty{125}{kΩ}$.
:::

::: solution exr:trn-early-data
(a) The slope of @eq:trn-early is $\beta I_\mathrm{B}/V_\mathrm{A}$. With $\beta I_\mathrm{B} = I_\mathrm{C}/(1 + V_\mathrm{CE}/V_\mathrm{A})$ it is $I_\mathrm{C}/(V_\mathrm{A} + V_\mathrm{CE})$. Then $V_\mathrm{A} + V_\mathrm{CE} = \qty{1.0}{mA}/\qty{8}{\mu S} = \qty{125}{V}$, and $V_\mathrm{A} = \qty{115}{V}$. This is close to the $\qty{120}{V}$ of the text.

(b) The ratio of the currents is $(1 + 12/115)/(1 + 2/115) = 1.085$, a rise of 8.5 %.

(c) A source with a resistance $r$ in parallel has the slope $1/r$. So $r = 1/\qty{8}{\mu S} = \qty{125}{kΩ}$.
:::

::: answer exr:trn-gain-spread
(a) $\qty{42}{\mu A}$. (b) $\qty{4.2}{mA}$ and $\qty{4.8}{V}$. (c) About $\qty{8.8}{mA}$ and $\qty{0.2}{V}$, in saturation. (d) $\beta = 108$.
:::

::: solution exr:trn-gain-spread
(a) $I_\mathrm{B} = (\qty{9.0}{V} - \qty{0.65}{V})/\qty{200}{kΩ} = \qty{41.75}{\mu A}$.

(b) $I_\mathrm{C} = 100 \times \qty{41.75}{\mu A} = \qty{4.2}{mA}$, and $V_\mathrm{CE} = \qty{9.0}{V} - \qty{4.175}{mA} \times \qty{1.0}{kΩ} = \qty{4.8}{V}$.

(c) $\beta I_\mathrm{B}$ would be $\qty{12.5}{mA}$, which would need $V_\mathrm{CE} = \qty{-3.5}{V}$. That cannot be, so the transistor saturates. The resistor of the collector sets the current, $(\qty{9.0}{V} - \qty{0.2}{V})/\qty{1.0}{kΩ} = \qty{8.8}{mA}$.

(d) $V_\mathrm{CE} = \qty{4.5}{V}$ needs $I_\mathrm{C} = \qty{4.5}{mA}$, so $\beta = \qty{4.5}{mA}/\qty{41.75}{\mu A} = 108$. The working point depends on the gain of the part, which the data sheet gives only to a factor of three. One part works, the next is saturated. A good bias must not depend on $\beta$.
:::

::: answer exr:trn-crossing
(a) $\qty{0.12}{W}$. (b) $\qty{0.12}{\mu J}$. (c) About $\qty{40}{kHz}$.
:::

::: solution exr:trn-crossing
(a) At $V_\mathrm{CE} = V$ the power is $V(\qty{12}{V} - V)/\qty{200}{Ω}$. Its mean over $V$ from 0 to $V_\mathrm{s} = \qty{12}{V}$ is $V_\mathrm{s}^2/(6R) = 144/1200 = \qty{0.12}{W}$, two thirds of the peak of $\qty{0.18}{W}$ in the middle.

(b) $\qty{0.12}{W} \times \qty{1}{\mu s} = \qty{0.12}{\mu J}$.

(c) On half the time, the transistor takes at most $\qty{9}{mW}$ on average. Each cycle has two crossings, which give $2 \times \qty{0.12}{\mu J} \times f$. The two are equal at $f = \qty{9}{mW}/\qty{0.24}{\mu J} = \qty{37.5}{kHz}$. At a few hundred hertz, enough to stop the flicker, the crossings do not matter. Fast switches, such as those in chargers, must cross quickly.
:::

::: answer exr:trn-led-string
(a) $\qty{680}{Ω}$. (b) $\qty{4.6}{mA}$ to $\qty{6.4}{mA}$. (c) $\qty{12}{mW}$.
:::

::: solution exr:trn-led-string
(a) The base needs $\qty{40}{mA}/10 = \qty{4.0}{mA}$, so $R \le (\qty{4.1}{V} - \qty{0.95}{V})/\qty{4.0}{mA} = \qty{788}{Ω}$. The standard value below is $\qty{680}{Ω}$.

(b) At least $(\qty{4.1}{V} - \qty{0.95}{V})/\qty{680}{Ω} = \qty{4.6}{mA}$, and at most $(\qty{5.0}{V} - \qty{0.65}{V})/\qty{680}{Ω} = \qty{6.4}{mA}$. Both are well within the $\qty{20}{mA}$ of the pin.

(c) $\qty{0.3}{V} \times \qty{40}{mA} = \qty{12}{mW}$, 2 % of the $\qty{625}{mW}$ of the data sheet.
:::

::: answer exr:trn-gain-table
(a) $\qty{2.5}{\mu A}$, $\qty{14}{\mu A}$, $\qty{100}{\mu A}$, $\qty{0.83}{mA}$ and $\qty{3.3}{mA}$. (b) By a factor of 3. (c) A current a hundred times smaller makes the ratio ten times larger.
:::

::: solution exr:trn-gain-table
(a) The largest need is $I_\mathrm{C}/\beta_\mathrm{min}$: $\qty{0.1}{mA}/40 = \qty{2.5}{\mu A}$, $\qty{1}{mA}/70 = \qty{14}{\mu A}$, $\qty{10}{mA}/100 = \qty{100}{\mu A}$, $\qty{50}{mA}/60 = \qty{0.83}{mA}$ and $\qty{100}{mA}/30 = \qty{3.3}{mA}$.

(b) The switch gives $\qty{10}{mA}$, three times the $\qty{3.3}{mA}$ that the worst part needs. The rule of a forced gain of 10 has less margin at large currents than at $\qty{10}{mA}$, where it gives ten times the need.

(c) By @eq:trn-ic, $\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}} = I_\mathrm{C}/I_\mathrm{S}$. So $\mathrm{e}^{V_\mathrm{BE}/(2V_\mathrm{T})} = \sqrt{I_\mathrm{C}/I_\mathrm{S}}$, and the extra base current is in proportion to $\sqrt{I_\mathrm{C}}$. Its ratio to $I_\mathrm{C}$ goes as $1/\sqrt{I_\mathrm{C}}$. From $\qty{10}{mA}$ to $\qty{0.1}{mA}$ it grows ten times. At $\qty{10}{mA}$ this part of the base current is small next to the rest. At $\qty{0.1}{mA}$ it is a large part of it. The base current is then larger for each milliampere of the collector, and $\beta$ falls from 100 to 40.
:::

::: answer exr:trn-relay
(a) $\qty{45}{mA}$, $\qty{1.85}{V}$ and $\qty{3.15}{V}$; it is not sure to close; $\qty{83}{mW}$. (b) About $\qty{2.1}{ms}$.
:::

::: solution exr:trn-relay
(a) If the transistor is in its active region, $I_\mathrm{C} = 150 \times \qty{0.30}{mA} = \qty{45}{mA}$. The coil then drops $\qty{45}{mA} \times \qty{70}{Ω} = \qty{3.15}{V}$, so $V_\mathrm{CE} = \qty{1.85}{V}$, well above saturation, as assumed. The coil gets less than the $\qty{3.75}{V}$ that closes the relay for certain. One relay may close and the next may not. The transistor takes $\qty{1.85}{V} \times \qty{45}{mA} = \qty{83}{mW}$.

(b) The relay opens for certain when the current is below $\qty{0.5}{V}/\qty{70}{Ω} = \qty{7.1}{mA}$. Set the current of @ex:trn-flyback equal to $I_\mathrm{r}$ and solve for the time:
$$ t = \tau\ln\frac{I_0 + V_\mathrm{D}/R}{I_\mathrm{r} + V_\mathrm{D}/R} = \qty{1.43}{ms} \times \ln\frac{\qty{69}{mA} + \qty{11.4}{mA}}{\qty{7.1}{mA} + \qty{11.4}{mA}} = \qty{2.1}{ms} . $$
:::

::: answer exr:trn-zener-release
(b) $\qty{0.25}{ms}$, eleven times faster. (c) $\qty{0.28}{ms}$. (d) $\qty{29.8}{V}$; a Zener voltage of at most about $\qty{34}{V}$.
:::

::: hint exr:trn-zener-release
The loop is the one of @ex:trn-flyback with $V_\mathrm{D}$ replaced by $V_\mathrm{D} + V_\mathrm{Z}$. For (c), use $\ln(1 + x) \approx x$ for small $x$. For (d), go round from the ground through the supply, the Zener and the diode to the collector.
:::

::: solution exr:trn-zener-release
(a) Round the loop, $L\,\mathrm{d}I/\mathrm{d}t = -(RI + V_\mathrm{D} + V_\mathrm{Z})$. With $V = V_\mathrm{D} + V_\mathrm{Z}$, the solution that starts at $I_0$ is $I(t) = (I_0 + V/R)\mathrm{e}^{-t/\tau} - V/R$. It is zero when $\mathrm{e}^{t/\tau} = 1 + RI_0/V$, which gives $t_0$.

(b) $RI_0 = \qty{70}{Ω} \times \qty{69}{mA} = \qty{4.83}{V}$, and $V = \qty{24.8}{V}$. Then $t_0 = \qty{1.43}{ms} \times \ln(1 + 4.83/24.8) = \qty{0.25}{ms}$, eleven times less than $\qty{2.8}{ms}$.

(c) When $V$ is large next to $RI$, the coil has nearly the fixed voltage $V$, and its current falls at the steady rate $V/L$. In the formula, $\ln(1 + x) \approx x$ gives $t_0 \approx \tau RI_0/V = LI_0/V = \qty{0.10}{H} \times \qty{69}{mA}/\qty{24.8}{V} = \qty{0.28}{ms}$. Here $x = 0.19$ is not small, so this is 10 % high.

(d) The collector sits at $\qty{5}{V} + \qty{24}{V} + \qty{0.8}{V} = \qty{29.8}{V}$, below the $\qty{40}{V}$ of the 2N3904. The limit is $V_\mathrm{Z} \le \qty{40}{V} - \qty{5}{V} - \qty{0.8}{V} = \qty{34}{V}$. A designer keeps a margin, so $\qty{24}{V}$ is a sensible choice. The faster release costs nothing in energy: the same $\qty{0.24}{mJ}$ goes into the Zener in place of the resistance of the coil.
:::

::: answer exr:trn-gate-charge
(a) $\qty{26}{ns}$. (b) $\qty{0.54}{nJ}$. (c) $\qty{3.3}{\mu A}$, a tenth of the $\qty{33}{\mu A}$ of the resistor while the pin is high.
:::

::: solution exr:trn-gate-charge
(a) The gate follows $V(t) = \qty{3.3}{V}\,(1 - \mathrm{e}^{-t/RC})$, with $RC = \qty{11}{ns}$. It reaches $\qty{3.0}{V}$ when $\mathrm{e}^{-t/RC} = 0.3/3.3$, at $t = \qty{11}{ns} \times \ln 11 = \qty{26}{ns}$.

(b) The pin moves the charge $CV = \qty{50}{pF} \times \qty{3.3}{V} = \qty{165}{pC}$ through $\qty{3.3}{V}$, so it gives $CV^2 = \qty{0.54}{nJ}$. Half is stored in the gate, and half turns to heat in the resistor.

(c) Each cycle takes the charge $\qty{165}{pC}$ from the pin, so the mean current is $\qty{165}{pC} \times \qty{20000}{s^{-1}} = \qty{3.3}{\mu A}$. The resistor of $\qty{100}{kΩ}$ takes $\qty{33}{\mu A}$ while the pin is high. Both are tiny next to the $\qty{6.7}{mA}$ of the bipolar switch.
:::

::: answer exr:trn-square-law
(b) $K = \qty{0.116}{A/V^2}$, and $\qty{0.67}{A}$ against about $\qty{0.60}{A}$ in the figure. (c) $\qty{14}{Ω}$; the LED gets about $\qty{9.2}{mA}$, so it stays on.
:::

::: hint exr:trn-square-law
Put $x = V_\mathrm{GS} - V_\mathrm{th}$. The slope of the lower part at $V_\mathrm{DS} = 0$ is $\mathrm{d}I_\mathrm{D}/\mathrm{d}V_\mathrm{DS}$, and the resistance is its inverse. For (c), check that the current of the LED is below the flat part, $Kx^2$.
:::

::: solution exr:trn-square-law
(a) Put $x = V_\mathrm{GS} - V_\mathrm{th}$. At $V_\mathrm{DS} = x$ the lower part gives $K(2x^2 - x^2) = Kx^2$, the value of the upper part, so they meet. The slope of the lower part is $K(2x - 2V_\mathrm{DS})$, which is $2Kx$ at $V_\mathrm{DS} = 0$. So $R_\mathrm{on} = 1/(2Kx)$.

(b) $x = \qty{2.4}{V}$, so $K = 1/(2 \times \qty{1.8}{Ω} \times \qty{2.4}{V}) = \qty{0.116}{A/V^2}$. The flat part is $Kx^2 = 0.116 \times 2.4^2 = \qty{0.67}{A}$. The model of @fig:trn-mosfet-curves gives $\qty{604}{mA}$ at $\qty{4.5}{V}$, 10 % less, because its current grows less steeply at large currents.

(c) Now $x = \qty{0.3}{V}$ and $R_\mathrm{on} = 1/(2 \times 0.116 \times 0.3) = \qty{14}{Ω}$. With the LED at $\qty{1.76}{V}$, the current would be $(\qty{5.0}{V} - \qty{1.76}{V})/(\qty{330}{Ω} + \qty{14}{Ω}) = \qty{9.4}{mA}$. But the flat part is only $Kx^2 = \qty{10.4}{mA}$, so the channel is near its bend, and its resistance there is larger than $R_\mathrm{on}$. Solving the lower law with the line of the resistor gives $V_\mathrm{DS} = \qty{0.20}{V}$ and $\qty{9.2}{mA}$. The LED stays on, but with little margin. This simple model is more pessimistic than the model of the figure.
:::
