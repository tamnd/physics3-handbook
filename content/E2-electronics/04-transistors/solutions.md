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

::: answer chk:trn-bias
1. $V_\mathrm{Th} = \qty{9.0}{V} \times 12/59 = \qty{1.83}{V}$ and $R_\mathrm{Th} = \qty{9.56}{kΩ}$. Then $I_\mathrm{C} \approx (\qty{1.83}{V} - \qty{0.65}{V})/(\qty{1.0}{kΩ} + \qty{9.56}{kΩ}/151) = \qty{1.1}{mA}$. The collector falls to $\qty{9.0}{V} - \qty{1.1}{mA} \times \qty{4.7}{kΩ} = \qty{3.8}{V}$, below the middle.
2. The current is the voltage across $R_\mathrm{E}$ divided by $R_\mathrm{E}$. A change of $V_\mathrm{BE}$ comes off that voltage, so it should be a small part of it. With $\qty{100}{Ω}$ at $\qty{0.88}{mA}$ the emitter sits at only $\qty{88}{mV}$. A fall of $\qty{0.1}{V}$ in $V_\mathrm{BE}$ would raise it to $\qty{188}{mV}$ and the current more than twofold. The term $R_\mathrm{Th}/(\beta + 1)$ would also no longer be small beside $R_\mathrm{E}$.
3. With one base resistor the current doubles, to $\qty{1.7}{mA}$. In @fig:trn-bias it rises from $\qty{0.88}{mA}$ to $\qty{0.90}{mA}$, by a factor of 1.03.
:::

::: answer chk:trn-small-signal
1. At $\qty{0.10}{mA}$, $g_\mathrm{m} = \qty{3.9}{mS}$ and $r_\pi = 200/g_\mathrm{m} = \qty{51}{kΩ}$. At $\qty{10}{mA}$, $g_\mathrm{m} = \qty{0.39}{S}$ and $r_\pi = \qty{514}{Ω}$.
2. The gain doubles, to about $-300$. The steady collector voltage would be $\qty{9.0}{V} - \qty{0.88}{mA} \times \qty{9.4}{kΩ} = \qty{0.76}{V}$, below the emitter, so the transistor saturates. The gain $I_\mathrm{C}R_\mathrm{C}/V_\mathrm{T}$ grows only with the steady drop across $R_\mathrm{C}$, and the supply limits that drop.
3. An ideal battery keeps its voltage whatever its current, so its terminals carry no signal voltage. A battery with a large internal resistance turns the signal current into a signal voltage on the supply. That voltage reaches the divider and the other stages, and may even make a circuit oscillate. A large capacitor across the supply keeps it a short for signals.
4. By less than 1 %. The gain is $-R_\mathrm{C}/(R_\mathrm{E} + 1/g_\mathrm{m})$, and $1/g_\mathrm{m}$ changes only from $\qty{30}{Ω}$ to $\qty{28}{Ω}$ beside $\qty{1.0}{kΩ}$. The model gives $-4.52$ and $-4.56$.
:::

::: answer chk:trn-limits
1. $V = 4 \times 0.05 \times \qty{25.7}{mV} = \qty{5.1}{mV}$, and the output is $155 \times \qty{5.1}{mV} = \qty{0.80}{V}$.
2. Down. The collector voltage is $V_\mathrm{CC} - I_\mathrm{C}R_\mathrm{C}$, so the larger rise of the current is a larger fall of the voltage. For $\qty{10}{mV}$ the collector falls by $\qty{1.9}{V}$ and rises by only $\qty{1.3}{V}$.
3. The capacitor sees $1 + A$ times the voltage of the base. With a gain of 10 it acts as $11 \times \qty{4}{pF} = \qty{44}{pF}$, fourteen times less than $\qty{620}{pF}$. The corner is fourteen times higher.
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

::: answer exr:trn-bias-design
(a) $\qty{1.2}{kΩ}$. (b) $\qty{5.6}{kΩ}$. (c) $R_\mathrm{Th} = \qty{12}{kΩ}$, $V_\mathrm{Th} = \qty{1.93}{V}$; $R_1 = \qty{82}{kΩ}$, $R_2 = \qty{15}{kΩ}$. (d) $\qty{0.90}{mA}$, $\qty{0.93}{mA}$ and $\qty{0.97}{mA}$; the collector at $\qty{7.0}{V}$, $\qty{6.8}{V}$ and $\qty{6.6}{V}$.
:::

::: solution exr:trn-bias-design
(a) $R_\mathrm{E} = \qty{1.2}{V}/\qty{1.0}{mA} = \qty{1.2}{kΩ}$, with $I_\mathrm{E} \approx I_\mathrm{C}$.

(b) The edge of saturation is at $\qty{1.4}{V}$, so the collector should sit at $(\qty{12}{V} + \qty{1.4}{V})/2 = \qty{6.7}{V}$. Then $R_\mathrm{C} = \qty{5.3}{V}/\qty{1.0}{mA} = \qty{5.3}{kΩ}$, and the nearest value is $\qty{5.6}{kΩ}$.

(c) $R_\mathrm{Th} = 100 \times \qty{1.2}{kΩ}/10 = \qty{12}{kΩ}$. The base current is $\qty{1.0}{mA}/150 = \qty{6.7}{\mu A}$, so $V_\mathrm{Th} = \qty{1.2}{V} + \qty{0.65}{V} + \qty{6.7}{\mu A} \times \qty{12}{kΩ} = \qty{1.93}{V}$. From $R_\mathrm{Th} = R_1R_2/(R_1 + R_2)$ and $V_\mathrm{Th} = V_\mathrm{CC}R_2/(R_1 + R_2)$ follow $R_1 = R_\mathrm{Th}V_\mathrm{CC}/V_\mathrm{Th} = \qty{75}{kΩ}$ and $R_2 = R_\mathrm{Th}V_\mathrm{CC}/(V_\mathrm{CC} - V_\mathrm{Th}) = \qty{14.3}{kΩ}$. $R_2$ rounds to $\qty{15}{kΩ}$, and the same $V_\mathrm{Th}$ then needs $R_1 = \qty{78}{kΩ}$, so $\qty{82}{kΩ}$.

(d) Now $V_\mathrm{Th} = \qty{12}{V} \times 15/97 = \qty{1.86}{V}$ and $R_\mathrm{Th} = \qty{12.7}{kΩ}$. For $\beta = 150$, @eq:trn-bias gives $I_\mathrm{E} = \qty{1.21}{V}/(\qty{1.2}{kΩ} + \qty{0.084}{kΩ}) = \qty{0.94}{mA}$, so $I_\mathrm{C} = \qty{0.93}{mA}$ and the collector sits at $\qty{12}{V} - \qty{0.93}{mA} \times \qty{5.6}{kΩ} = \qty{6.8}{V}$. For 100 and 300 the same steps give $\qty{0.90}{mA}$ and $\qty{0.97}{mA}$. The rounding lowered the current by 7 %, which is harmless. The spread of $\beta$ moves it by 7 % from end to end.
:::

::: answer exr:trn-input-resistance
(c) The input resistance is $\qty{5.0}{kΩ}$, $\qty{5.8}{kΩ}$ and $\qty{6.8}{kΩ}$; the gain is $-36.7$, $-36.8$ and $-36.9$. The input resistance depends on $\beta$, the gain hardly.
:::

::: hint exr:trn-input-resistance
The current $i_\mathrm{b}$ into the base and the current $\beta i_\mathrm{b}$ of the source both flow out through $R_\mathrm{E}$. Write $v_\mathrm{in}$ round the loop of the base and the emitter.
:::

::: solution exr:trn-input-resistance
(a) The current of the base flows through $r_\pi$, so $v_\mathrm{be} = i_\mathrm{b}r_\pi$, and the source carries $g_\mathrm{m}v_\mathrm{be} = \beta i_\mathrm{b}$. Both leave through $R_\mathrm{E}$, which carries $(\beta + 1)i_\mathrm{b}$. Round the loop, $v_\mathrm{in} = i_\mathrm{b}r_\pi + (\beta + 1)i_\mathrm{b}R_\mathrm{E}$. So the base has the input resistance $v_\mathrm{in}/i_\mathrm{b} = r_\pi + (\beta + 1)R_\mathrm{E}$. The emitter resistor looks $\beta + 1$ times larger from the base.

(b) The output is $v_\mathrm{out} = -\beta i_\mathrm{b}R_\mathrm{C}$, and with (a)
$$ A = -\frac{\beta R_\mathrm{C}}{r_\pi + (\beta + 1)R_\mathrm{E}} = -\frac{R_\mathrm{C}}{1/g_\mathrm{m} + R_\mathrm{E}(\beta + 1)/\beta} , $$
since $r_\pi/\beta = 1/g_\mathrm{m}$. For large $\beta$ this is @eq:trn-degen.

(c) $g_\mathrm{m} = \qty{0.947}{mA}/\qty{25.69}{mV} = \qty{36.9}{mS}$. For $\beta = 150$, $r_\pi = \qty{4.07}{kΩ}$ and the base has $\qty{4.07}{kΩ} + 151 \times \qty{100}{Ω} = \qty{19.2}{kΩ}$. With the divider of $\qty{8.25}{kΩ}$ in parallel, the stage has $\qty{5.8}{kΩ}$. The gain is $-150 \times \qty{4.7}{kΩ}/\qty{19.2}{kΩ} = -36.8$. For $\beta = 100$ the base has $\qty{12.8}{kΩ}$, the stage $\qty{5.0}{kΩ}$, and the gain is $-36.7$. For $\beta = 300$ they are $\qty{38.2}{kΩ}$, $\qty{6.8}{kΩ}$ and $-36.9$. The input resistance changes by a third, the gain by half a percent.
:::

::: answer exr:trn-mic-distortion
(a) About 5 %, with an output of $\qty{0.78}{V}$. (b) An output of $\qty{0.19}{V}$; the bypassed stage would have 1.2 % there, and the degenerated one about 0.25 %.
:::

::: solution exr:trn-mic-distortion
(a) By @eq:trn-hd2, $\mathrm{HD}_2 \approx \qty{5}{mV}/(4 \times \qty{25.7}{mV}) = 4.9 \%$. The output is $155 \times \qty{5}{mV} = \qty{0.78}{V}$.

(b) The output is $37 \times \qty{5}{mV} = \qty{0.19}{V}$. The bypassed stage gives that output from $\qty{0.19}{V}/155 = \qty{1.2}{mV}$, with $\qty{1.2}{mV}/\qty{103}{mV} = 1.2 \%$. The degenerated stage has about $1.2 \%/4.7 = 0.25 \%$. The model of @fig:trn-distortion gives 0.22 %. The degenerated stage gives a quarter of the output, with a twentieth of the distortion of (a).
:::

::: answer exr:trn-pickup
(a) About $\qty{6.7}{MHz}$. (b) 5.5 %; about $\qty{0.19}{MHz}$. (c) About 360. The loss of signal in (b) matters far more.
:::

::: solution exr:trn-pickup
(a) The capacitance acts as $(1 + 28) \times \qty{4}{pF} = \qty{116}{pF}$. It sees $\qty{212}{Ω} \parallel \qty{5.8}{kΩ} = \qty{204}{Ω}$, so the corner is $1/(2\pi \times \qty{204}{Ω} \times \qty{116}{pF}) = \qty{6.7}{MHz}$.

(b) The pickup and the stage form a divider: $\qty{5.8}{kΩ}/(\qty{100}{kΩ} + \qty{5.8}{kΩ}) = 5.5 \%$. The capacitance acts as $38 \times \qty{4}{pF} = \qty{152}{pF}$, and it sees $\qty{100}{kΩ} \parallel \qty{5.8}{kΩ} = \qty{5.45}{kΩ}$. The corner is $1/(2\pi \times \qty{5.45}{kΩ} \times \qty{152}{pF}) = \qty{0.19}{MHz}$.

(c) A corner of $\qty{20}{kHz}$ needs $1/(2\pi \times \qty{5.45}{kΩ} \times \qty{20}{kHz}) = \qty{1.46}{nF}$, which is $365 \times \qty{4}{pF}$. So the gain would be about 360. The stage throws away 95 % of the signal of the pickup before any gain. A guitar needs an input resistance of about a megohm. A single common-emitter stage cannot give it, and an op-amp of Chapter 5 can.
:::

::: answer exr:trn-lab-corner
(a) 28.0. (b) About $\qty{65}{Hz}$. (c) About $\qty{22}{\mu F}$. (d) About 3.8.
:::

::: solution exr:trn-lab-corner
(a) The mean of 28.1, 27.9, 28.0, 28.2 and 28.0 is 28.0.

(b) The target is $28.0/\sqrt2 = 19.8$. It lies between 17.2 at $\qty{50}{Hz}$ and 20.5 at $\qty{70}{Hz}$. On a log scale, $f = \qty{50}{Hz} \times 1.4^{(19.8 - 17.2)/(20.5 - 17.2)} = \qty{65}{Hz}$. The model of the stage gives $\qty{64.5}{Hz}$.

(c) $R = \qty{820}{Ω} \parallel \qty{127}{Ω} = \qty{110}{Ω}$, so $C = 1/(2\pi \times \qty{110}{Ω} \times \qty{65}{Hz}) = \qty{22}{\mu F}$. This is the part on the breadboard. A real electrolytic capacitor may be 20 % off, and a lab record shows it here.

(d) With the bypass open, the emitter has $\qty{920}{Ω}$, and the gain is $\qty{3.57}{kΩ}/(\qty{27}{Ω} + \qty{920}{Ω}) = 3.8$. The record at $\qty{20}{Hz}$, 8.9, is still on its way down.
:::

::: answer exr:trn-battery-power
(a) $\qty{1.1}{mA}$; about 450 hours. (b) $\qty{10}{mW}$ and $\qty{3.4}{mW}$. (c) $\qty{2.5}{\mu W}$ and $\qty{9.3}{nW}$, a ratio of about 270. It comes from the battery.
:::

::: solution exr:trn-battery-power
(a) The divider takes $\qty{9.0}{V}/\qty{57}{kΩ} = \qty{0.16}{mA}$, and the collector $\qty{0.95}{mA}$. Together $\qty{1.1}{mA}$, so $\qty{500}{mAh}$ lasts $\qty{500}{mAh}/\qty{1.1}{mA} = 450$ hours, nearly three weeks.

(b) The battery gives $\qty{9.0}{V} \times \qty{1.1}{mA} = \qty{10}{mW}$. The transistor has $V_\mathrm{CE} = \qty{4.5}{V} - \qty{0.88}{V} = \qty{3.6}{V}$, and takes $\qty{3.6}{V} \times \qty{0.95}{mA} = \qty{3.4}{mW}$.

(c) A sine of peak $V$ gives $V^2/(2R)$. The output is $(\qty{0.29}{V})^2/(2 \times \qty{16.7}{kΩ}) = \qty{2.5}{\mu W}$, and the input $(\qty{10.4}{mV})^2/(2 \times \qty{5.8}{kΩ}) = \qty{9.3}{nW}$. The ratio is about 270. The signal at the base does not supply the output: it only steers the current of the battery. A four-thousandth of the $\qty{10}{mW}$ of the battery reaches the load as signal; the rest becomes heat.
:::
