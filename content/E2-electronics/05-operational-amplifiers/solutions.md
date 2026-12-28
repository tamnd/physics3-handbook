---
title: Solutions
---

## Check yourself

::: answer chk:opa-ready
1. The current is $\qty{2.2}{V}/\qty{110}{kΩ} = \qty{20}{\mu A}$, so the $\qty{10}{kΩ}$ has $\qty{0.20}{V}$ across it.
2. $V_\mathrm{Th} = \qty{2.5}{V}$ and $R_\mathrm{Th} = \qty{100}{kΩ} \parallel \qty{100}{kΩ} = \qty{50}{kΩ}$. With the load the middle keeps $\qty{2.5}{V} \times \qty{10}{kΩ}/\qty{60}{kΩ} = \qty{0.417}{V}$.
3. $\qty{1.5}{\mu A}$ in $\qty{20}{lx}$ and $\qty{37.5}{\mu A}$ in $\qty{500}{lx}$.
4. $1/(2\pi \times \qty{1.0}{MΩ} \times \qty{10}{pF}) = \qty{15.9}{kHz}$.
:::

::: answer chk:opa-ideal
1. $\qty{4.9}{V}/200\,000 = \qty{24.5}{\mu V}$.
2. $\beta_\mathrm{f} = 4.7/51.7 = 0.0909$, and the ideal gain is $1/\beta_\mathrm{f} = 11$. With $A_0\beta_\mathrm{f} = 2280$ the gain is low by $1/2281 = 4.4 \times 10^{-4}$, or 0.044 %.
3. The feedback is now positive. If the output rises, the non-inverting input rises with it, and the output rises further. The output runs to a supply and stays there until the input crosses a new threshold.
4. (a) No: with no feedback the output sits at a supply. (b) Yes: the output asked for is $11 \times \qty{0.30}{V} = \qty{3.3}{V}$, inside its range. (c) No: $\qty{6.6}{V}$ is above the supply, so the output stops at $\qty{4.975}{V}$ and the inputs part.
:::

::: answer chk:opa-amplifiers
1. $R_\mathrm{in} = \qty{22}{kΩ}$ and $R_\mathrm{f} = 4.7 \times \qty{22}{kΩ} = \qty{103}{kΩ}$, for example $\qty{100}{kΩ}$ and $\qty{3.3}{kΩ}$ in series. From a source of $\qty{2.2}{kΩ}$ the gain is $-\qty{103.3}{kΩ}/\qty{24.2}{kΩ} = -4.27$.
2. $G = 1 + 39/10 = 4.9$. The output may move $\qty{2.475}{V}$ from $V_\mathrm{ref}$, so the input may reach $\qty{2.475}{V}/4.9 = \qty{0.51}{V}$ in amplitude.
3. With $R_\mathrm{f} = R_i/3$ for each input, $v_\mathrm{out} = -(v_1 + v_2 + v_3)/3$: minus the mean of the three inputs.
4. The output is $V_\mathrm{ref} + 10 \times (\qty{2.51}{V} - \qty{2.50}{V}) = \qty{2.60}{V}$.
:::

::: answer chk:opa-tia
1. In $\qty{100}{lx}$ the diode gives $\qty{7.5}{\mu A}$, and the output is $\qty{7.5}{\mu A} \times \qty{220}{kΩ} = \qty{1.65}{V}$. It stops at $\qty{4.975}{V}/\qty{220}{kΩ} = \qty{22.6}{\mu A}$, or $\qty{300}{lx}$.
2. $\qty{300}{lx}$ gives $\qty{22.5}{\mu A}$, so $R_\mathrm{f} \le \qty{4.5}{V}/\qty{22.5}{\mu A} = \qty{200}{kΩ}$. The E12 value below is $\qty{180}{kΩ}$, which gives $\qty{4.05}{V}$. A step of $\qty{4.9}{mV}$ is then $\qty{27}{nA}$, or $\qty{0.36}{lx}$.
3. The amplifier holds the voltage of the diode at zero whatever the light. Its capacitance keeps the same charge, so no current is needed to charge it. With a bare resistor the voltage of the diode changes with the light, and the charge of its capacitance must flow through the resistor.
4. $C_\mathrm{f} = 1/(2\pi \times \qty{1.0}{MΩ} \times \qty{1.0}{kHz}) = \qty{159}{pF}$; the E12 value $\qty{150}{pF}$ gives $\qty{1.06}{kHz}$. The flicker at $\qty{100}{Hz}$ passes with a gain of $0.996$, so it is still seen.
:::

::: answer chk:opa-integrator
1. $RC = \qty{47}{ms}$, so the slope is $-\qty{0.50}{V}/\qty{47}{ms} = -\qty{10.6}{V/s}$. The output falls $\qty{2.475}{V}$ in $\qty{0.23}{s}$.
2. $1/(2\pi \times \qty{1}{kHz} \times \qty{1.0}{ms}) = 0.159$. The gain is 1 at $1/(2\pi RC) = \qty{159}{Hz}$.
3. By $(1 + R_\mathrm{p}/R)V_\mathrm{OS} = 101 \times \qty{2.0}{mV} = \qty{0.20}{V}$.
4. $R/R_\mathrm{s} = 10$, reached above $1/(2\pi R_\mathrm{s}C) = \qty{1.59}{kHz}$.
:::

::: answer chk:opa-filters
1. $f_\mathrm{in} = 1/(2\pi \times \qty{4.7}{ms}) = \qty{33.9}{Hz}$ and $f_\mathrm{f} = 1/(2\pi \times \qty{47}{\mu s}) = \qty{3.39}{kHz}$. The gain in the band is near $R_\mathrm{f}/R_\mathrm{in} = 10$, or $20$ dB.
2. $f_0 = 1/(2\pi \times \qty{10}{kΩ} \times \qty{10}{nF}) = \qty{1.59}{kHz}$ and $Q = \tfrac{1}{2}\sqrt{1} = 0.5$. That is softer than the Butterworth corner, $Q = 0.707$.
3. $C_1 = 2C_2 = \qty{9.4}{nF}$. The E12 value $\qty{10}{nF}$ gives $Q = \tfrac{1}{2}\sqrt{10/4.7} = 0.729$.
4. The output of an active stage comes from the op-amp, which holds it whatever current the next stage takes. The output of an RC filter is the middle of a divider, and the next filter draws current from it, which changes its response.
:::

::: answer chk:opa-real
1. $\beta_\mathrm{f} = 10/57 = 0.175$, so $f_\mathrm{c} = 0.175 \times \qty{1}{MHz} = \qty{175}{kHz}$.
2. $f_\mathrm{c} = \qty{1}{MHz}/50 = \qty{20}{kHz}$, so the gain is $50/\sqrt{1 + 0.75^2} = 40.0$.
3. $V_\mathrm{p} = S/(2\pi f) = \qty{4.8}{V}$ at $\qty{20}{kHz}$, more than $\qty{5}{V}$ allows, so the slew rate sets no limit there. At $\qty{100}{kHz}$ it is $\qty{0.95}{V}$.
4. Yes. The inputs work from $\qty{2.5}{V}$ to $\qty{8.5}{V}$ and the output from $\qty{0.5}{V}$ to $\qty{10.8}{V}$, and $\qty{6}{V}$ lies inside both. The output may swing $\qty{4.8}{V}$ each way, limited at the top. A non-inverting input may move $\qty{2.5}{V}$ each way.
:::

## Exercises

::: answer exr:opa-window
(a) $A_0 = 10^5$. (b) $\qty{32}{\mu V}$. (c) 62 windows.
:::

::: solution exr:opa-window
(a) $A_0 = 10^{100/20} = 100\,000$.

(b) The output moves over $\qty{3.3}{V} - 2 \times \qty{0.05}{V} = \qty{3.2}{V}$. The window is $\qty{3.2}{V}/100\,000 = \qty{32}{\mu V}$.

(c) $\qty{2}{mV}/\qty{32}{\mu V} = 62$. With no feedback, the offset by itself could hold the output at a supply, and nobody can say in advance which one.
:::

::: answer exr:opa-a0-needed
(a) See the solution. (b) $A_0 \ge 99\,900$, or 100 dB. The typical part meets it (0.025 %); the worst does not (0.40 %). (c) $2.8 \times 10^{-6}$ of the gain.
:::

::: solution exr:opa-a0-needed
(a) By @eq:opa-loop, $G\beta_\mathrm{f} = A_0\beta_\mathrm{f}/(1 + A_0\beta_\mathrm{f})$. So $1 - G\beta_\mathrm{f} = 1/(1 + A_0\beta_\mathrm{f})$, with no approximation. For large $A_0\beta_\mathrm{f}$ it is close to $1/(A_0\beta_\mathrm{f})$.

(b) The error must be at most $10^{-3}$, so $1 + A_0\beta_\mathrm{f} \ge 1000$. With $\beta_\mathrm{f} = 1/100$, $A_0 \ge 999 \times 100 = 99\,900$, which is 100 dB. The typical MCP6002, $398\,000$, gives an error of $1/(1 + 3981) = 0.025\,\%$ and meets it. The worst, $25\,100$, gives $1/(1 + 251) = 0.40\,\%$ and does not.

(c) $\mathrm{d}G/\mathrm{d}A_0 = [(1 + A_0\beta_\mathrm{f}) - A_0\beta_\mathrm{f}]/(1 + A_0\beta_\mathrm{f})^2 = 1/(1 + A_0\beta_\mathrm{f})^2$. Divide by $G = A_0/(1 + A_0\beta_\mathrm{f})$: $\mathrm{d}G/G = (\mathrm{d}A_0/A_0)/(1 + A_0\beta_\mathrm{f})$. In @ex:opa-sixteen, $A_0\beta_\mathrm{f} = 36\,200$ for the typical chip. A change of 10 % in $A_0$ changes $G$ by $0.10/36\,200 = 2.8 \times 10^{-6}$. The loop divides every change of the chip by $1 + A_0\beta_\mathrm{f}$.
:::

::: answer exr:opa-inverting-design
(a) $R_\mathrm{in} = \qty{10}{kΩ}$, $R_\mathrm{f} = \qty{220}{kΩ}$. (b) $-20.8$. (c) From $-21.6$ to $-22.4$. (d) $\qty{0.11}{V}$.
:::

::: solution exr:opa-inverting-design
(a) The ratio 22 needs $R_\mathrm{f} = 22R_\mathrm{in}$. With $R_\mathrm{in} = \qty{4.7}{kΩ}$ the feedback resistor would be $\qty{103}{kΩ}$, not an E12 value. With $R_\mathrm{in} = \qty{10}{kΩ}$, $R_\mathrm{f} = \qty{220}{kΩ}$ is one, and the input resistance of $\qty{10}{kΩ}$ meets the limit.

(b) The source adds its resistance to $R_\mathrm{in}$: $G = -\qty{220}{kΩ}/\qty{10.6}{kΩ} = -20.8$, 6 % low.

(c) The largest ratio is $22 \times 1.01/0.99 = 22.4$, and the smallest $22 \times 0.99/1.01 = 21.6$.

(d) The output may move $\qty{2.475}{V}$ from $V_\mathrm{ref}$, so the input may reach $\qty{2.475}{V}/22 = \qty{0.11}{V}$ in amplitude.
:::

::: answer exr:opa-mixer
(a) $\qty{22}{kΩ}$, $\qty{4.7}{kΩ}$, $\qty{47}{kΩ}$. (b) The same three resistances. (c) No: the peaks add to $\qty{3.07}{V}$. $R_\mathrm{f} = \qty{33}{kΩ}$ gives $\qty{2.15}{V}$. (d) No.
:::

::: solution exr:opa-mixer
(a) Each input needs a gain of $\qty{1.0}{V}$ over its amplitude, and its resistor is $R_\mathrm{f}$ over that gain. The keyboard needs a gain of 2, so $\qty{23.5}{kΩ}$, and $\qty{22}{kΩ}$ gives $\qty{1.07}{V}$. The microphone stage needs 10, so $\qty{4.7}{kΩ}$ and $\qty{1.00}{V}$. The phone needs 1, so $\qty{47}{kΩ}$ and $\qty{1.00}{V}$.

(b) Each source sees its resistor to the virtual ground, so $\qty{22}{kΩ}$, $\qty{4.7}{kΩ}$ and $\qty{47}{kΩ}$.

(c) The output may move $\qty{2.475}{V}$ from $V_\mathrm{ref}$. The three peaks add to $\qty{1.07}{V} + \qty{1.00}{V} + \qty{1.00}{V} = \qty{3.07}{V}$, so the mix clips when they meet. Every gain is in proportion to $R_\mathrm{f}$, so $R_\mathrm{f}$ may be at most $\qty{47}{kΩ} \times 2.475/3.07 = \qty{37.9}{kΩ}$. The E12 value $\qty{33}{kΩ}$ brings the peaks to $\qty{0.75}{V}$, $\qty{0.70}{V}$ and $\qty{0.70}{V}$, $\qty{2.15}{V}$ in all.

(d) No. The node of the three resistors stays at $V_\mathrm{ref}$ whether the phone is there or not. The current of the keyboard is its voltage over $\qty{22}{kΩ}$ in both cases, and so is its share of the output. Without the op-amp, three sources joined through resistors to one point would each change that point, and unplugging one would change the others.
:::

::: answer exr:opa-ph-meter
(a) $1/21$, or 4.8 %. (b) $0.003$ pH from the bias current, $0.08$ pH from the offset at $\qty{25}{°C}$. (c) The offset. (d) Put the reference electrode on $V_\mathrm{ref} = \qty{2.5}{V}$.
:::

::: solution exr:opa-ph-meter
(a) By @eq:ckt-meter-reading the meter reads $10/(200 + 10) = 1/21$ of the voltage. A change of one unit of pH shows as $\qty{2.8}{mV}$. Worse, the resistance of the electrode changes with its temperature and its age, so the fraction is not even known.

(b) The bias current flows through the $\qty{200}{MΩ}$ of the electrode and makes $\qty{1}{pA} \times \qty{200}{MΩ} = \qty{0.2}{mV}$, or $0.2/59.2 = 0.003$ pH. At $\qty{85}{°C}$ it would be $\qty{3.8}{mV}$, about $0.06$ pH, so the electronics should stay cool. The offset of up to $\qty{4.5}{mV}$ is $4.5/59.2 = 0.08$ pH.

(c) Both are constant voltages, so a reading in a buffer of known pH, say 7.00, measures their sum and removes it. The bias current changes with the temperature, so the calibration holds only at the temperature where it was made. Buffers of two pH values also fix the slope.

(d) Join the reference electrode, the other half of the cell, to $V_\mathrm{ref} = \qty{2.5}{V}$ from the other half of the MCP6002, and the glass electrode to the follower. The output is then $\qty{2.5}{V}$ plus the voltage of the cell. A range of $\pm\qty{0.4}{V}$, about pH 0 to 14, fits well inside the inputs and the output.
:::

::: answer exr:opa-difference-cmrr
(a), (b), (c) See the solution; the common-mode gain is $(R_1R_4 - R_2R_3)/[R_1(R_3 + R_4)]$. (d) $\qty{0.50}{V}$; up to $\qty{0.18}{V}$ of error with 1 %, $\qty{18}{mV}$ with 0.1 %.
:::

::: hint exr:opa-difference-cmrr
The non-inverting input takes no current, so it sits at $v_2R_4/(R_3 + R_4)$. The inverting input sits there too, and the current of $R_1$ flows on through $R_2$. For (c), choose the signs of the errors that make $R_1R_4$ as large and $R_2R_3$ as small as they can be.
:::

::: solution exr:opa-difference-cmrr
(a) The divider gives $v_+ = v_2R_4/(R_3 + R_4)$, and by the first rule $v_- = v_+$. The current from $v_1$ through $R_1$ is $(v_1 - v_-)/R_1$. By the second rule it all flows on through $R_2$, so $v_\mathrm{out} = v_- - (R_2/R_1)(v_1 - v_-) = (1 + R_2/R_1)v_- - (R_2/R_1)v_1$. Put in $v_-$:
$$ v_\mathrm{out} = \frac{R_4}{R_3 + R_4}\left(1 + \frac{R_2}{R_1}\right)v_2 - \frac{R_2}{R_1}\,v_1 . $$

(b) With $v_1 = v_2 = v_\mathrm{cm}$,
$$ \frac{v_\mathrm{out}}{v_\mathrm{cm}} = \frac{R_4(R_1 + R_2)}{R_1(R_3 + R_4)} - \frac{R_2}{R_1} = \frac{R_1R_4 - R_2R_3}{R_1(R_3 + R_4)} . $$
It is zero when $R_4/R_3 = R_2/R_1$: the two pairs must have the same ratio. Their sizes need not match.

(c) Take the worst case, $R_1 = R(1 + \varepsilon)$, $R_4 = GR(1 + \varepsilon)$, $R_2 = GR(1 - \varepsilon)$ and $R_3 = R(1 - \varepsilon)$. The numerator is $GR^2[(1 + \varepsilon)^2 - (1 - \varepsilon)^2] = 4\varepsilon GR^2$. The denominator is $R^2(1 + \varepsilon)[(1 - \varepsilon) + G(1 + \varepsilon)]$, which is $R^2(1 + G)$ to first order in $\varepsilon$. So the common-mode gain is at most about $4\varepsilon G/(1 + G)$. For $G = 1$ and 1 %, it is 0.02, as in @sec:opa-amplifiers.

(d) The shunt has $\qty{0.10}{Ω} \times \qty{0.50}{A} = \qty{50}{mV}$ across it. $v_2$ goes to the supply side and $v_1$ to the load side, so the output is $10 \times \qty{50}{mV} = \qty{0.50}{V}$. Both inputs sit near $\qty{5.0}{V}$. The non-inverting input sits at $\qty{5.0}{V} \times 10/11 = \qty{4.55}{V}$, inside the input range of the MCP6002. With 1 %, the common-mode gain is up to $4 \times 0.01 \times 10/11 = 0.036$, so up to $0.036 \times \qty{5.0}{V} = \qty{0.18}{V}$ of error, 36 % of the reading. With 0.1 %, it is $\qty{18}{mV}$, or 3.6 %. A current monitor on one chip, with resistors trimmed to match, does much better.
:::

::: answer exr:opa-psrr
(a) $\qty{25}{\mu V}$ at the input, $\qty{0.28}{mV}$ at the output. (b) $\qty{25}{mV}$ at $V_\mathrm{ref}$, $\qty{0.28}{V}$ at the output. (c) $\qty{88}{\mu V}$ through the reference and $\qty{0.28}{mV}$ from the chip, up to $\qty{0.36}{mV}$ in all.
:::

::: solution exr:opa-psrr
(a) With the 66 dB read off the plot, $10^{66/20} \approx 2000$. The ripple acts like $\qty{50}{mV}/2000 = \qty{25}{\mu V}$ at the input, and the gain of 11 makes $\qty{0.28}{mV}$ at the output. That is well below a step of the converter: the chip itself rejects the ripple well. At $\qty{100}{Hz}$ and below, with 86 dB, it would let through ten times less.

(b) The divider of two equal resistors passes half the ripple, $\qty{25}{mV}$, to $V_\mathrm{ref}$. For the reference the circuit is a non-inverting amplifier: the input capacitor joins $R_\mathrm{in}$ to the source, which is at the ground for the ripple. So the gain is $1 + R_\mathrm{f}/R_\mathrm{in} = 11$, and the output carries $\qty{0.28}{V}$ of ripple, 56 steps of the converter. The $\qty{0.28}{mV}$ from the chip is a thousand times smaller.

(c) The capacitor and the $\qty{50}{kΩ}$ of the divider form a low-pass with its corner at $\qty{0.32}{Hz}$. At $\qty{1}{kHz}$ it passes $0.32/1000$ of the ripple, $\qty{8}{\mu V}$ at $V_\mathrm{ref}$. The output carries $11 \times \qty{8}{\mu V} = \qty{88}{\mu V}$ from the reference. The chip adds its $\qty{0.28}{mV}$, so the output carries at most $\qty{0.36}{mV}$ if the two add in phase, well below a step. Without its capacitor the reference is the weak point of a single supply. With it, the chip lets through more than the reference.
:::

::: answer exr:opa-tia-daylight
(a) $\qty{750}{\mu A}$; $R_\mathrm{f} = \qty{5.6}{kΩ}$, giving $\qty{4.2}{V}$. (b) $\qty{12}{lx}$; up to $\qty{11}{lx}$. (c) $\qty{27}{nF}$. (d) Too low: daylight has less infrared for each lux than lamplight.
:::

::: solution exr:opa-tia-daylight
(a) $10 \times \qty{75}{\mu A} = \qty{750}{\mu A}$. The output must stay below $\qty{4.975}{V}$, so $R_\mathrm{f} \le \qty{4.975}{V}/\qty{750}{\mu A} = \qty{6.6}{kΩ}$. The E12 value below is $\qty{5.6}{kΩ}$, and the output at $\qty{10}{klx}$ is $\qty{750}{\mu A} \times \qty{5.6}{kΩ} = \qty{4.2}{V}$. The MCP6002 can give this current, far below its limit of about $\qty{20}{mA}$.

(b) A step of $\qty{4.9}{mV}$ is $\qty{4.9}{mV}/\qty{5.6}{kΩ} = \qty{0.87}{\mu A}$, or $\qty{12}{lx}$. The offset of up to $\qty{4.5}{mV}$ is $\qty{0.80}{\mu A}$, or $\qty{11}{lx}$.

(c) $C_\mathrm{f} = 1/(2\pi \times \qty{5.6}{kΩ} \times \qty{1}{kHz}) = \qty{28}{nF}$, and the E12 value $\qty{27}{nF}$ gives $\qty{1.05}{kHz}$.

(d) The figure of $\qty{75}{\mu A}$ for each klx is for a filament lamp, rich in the infrared where the BPW34 is most sensitive. Daylight has less infrared for each lux, so it gives less current. The meter, scaled for lamplight, then reads daylight low, and the $\qty{750}{\mu A}$ errs on the high side. The circuit is safe, with room to spare.
:::

::: answer exr:opa-tia-flicker
(a) About $\qty{16}{lx}$. (b) About $\qty{1.2}{V}$. (c) About $\qty{60}{mV}$ in amplitude with $\qty{10}{pF}$; about $\qty{0.1}{mV}$ with $\qty{1}{\mu F}$. (d) $\qty{1}{\mu F}$ for the mean, $\qty{10}{pF}$ for the flicker.
:::

::: solution exr:opa-tia-flicker
(a) The $\qty{800}{lm}$ spread over a sphere of radius $\qty{2.0}{m}$, of area $4\pi(\qty{2.0}{m})^2 = \qty{50}{m^2}$, give $\qty{16}{lm/m^2} = \qty{16}{lx}$. A shade or a white ceiling would change this by tens of percent, so the estimate is good to perhaps a factor of 1.5.

(b) $\qty{16}{lx}$ gives $0.016 \times \qty{75}{\mu A} = \qty{1.2}{\mu A}$, and $\qty{1.2}{V}$ with $\qty{1}{MΩ}$. That sits well inside the range of $\qty{66}{lx}$.

(c) A dip of 10 % is a swing of about $\pm 5\,\%$ about the mean, $\pm\qty{60}{mV}$ at $\qty{100}{Hz}$. With $\qty{10}{pF}$ the corner is $\qty{16}{kHz}$, and the ripple passes in full. With $\qty{1}{\mu F}$ the corner is $1/(2\pi \times \qty{1}{MΩ} \times \qty{1}{\mu F}) = \qty{0.16}{Hz}$. At $\qty{100}{Hz}$ the filter passes $0.16/100$, so about $\qty{0.1}{mV}$ of ripple remains, far below a step of the converter.

(d) To log the mean light, $\qty{1}{\mu F}$: each reading is the mean, and a slow logger needs no more. It takes a few seconds, five times $\qty{1}{s}$, to settle after the light changes. To study the flicker, $\qty{10}{pF}$, and the board must then sample far faster than $\qty{100}{Hz}$, a few thousand times a second.
:::

::: answer exr:opa-inverting-finite
(a), (b), (c) See the solution. (d) $G = -9.9956$; the inverting input is $\qty{80}{\mu V}$ from the reference; the resistance is $\qty{4.0}{Ω}$.
:::

::: hint exr:opa-inverting-finite
The current into the node through $R_\mathrm{in}$ is $(v_\mathrm{in} - v_-)/R_\mathrm{in}$, and the current out through $R_\mathrm{f}$ is $(v_- - v_\mathrm{out})/R_\mathrm{f}$. Put $v_- = -v_\mathrm{out}/A_0$ in both. For (c), find the ratio of $v_-$ to the current that flows from $R_\mathrm{in}$ into the node.
:::

::: solution exr:opa-inverting-finite
(a) No current enters the op-amp, so the two currents are equal: $(v_\mathrm{in} - v_-)/R_\mathrm{in} = (v_- - v_\mathrm{out})/R_\mathrm{f}$. With $v_- = -v_\mathrm{out}/A_0$, multiply by $R_\mathrm{f}$:
$$ \frac{R_\mathrm{f}}{R_\mathrm{in}}\,v_\mathrm{in} + \frac{R_\mathrm{f}}{R_\mathrm{in}}\,\frac{v_\mathrm{out}}{A_0} = -\frac{v_\mathrm{out}}{A_0} - v_\mathrm{out} . $$
Collect $v_\mathrm{out}$: $-(R_\mathrm{f}/R_\mathrm{in})v_\mathrm{in} = v_\mathrm{out}[1 + (1 + R_\mathrm{f}/R_\mathrm{in})/A_0]$, which gives $G$. As $A_0 \to \infty$, $G \to -R_\mathrm{f}/R_\mathrm{in}$, as in @eq:opa-inverting.

(b) The divider from the output to the input, with the input source at zero, feeds back $\beta_\mathrm{f} = R_\mathrm{in}/(R_\mathrm{in} + R_\mathrm{f})$. Then $(1 + R_\mathrm{f}/R_\mathrm{in})/A_0 = 1/(A_0\beta_\mathrm{f})$. Multiply @eq:opa-loop by $-R_\mathrm{f}/(R_\mathrm{f} + R_\mathrm{in})$:
$$ -\frac{R_\mathrm{f}}{R_\mathrm{f} + R_\mathrm{in}}\cdot\frac{1}{\beta_\mathrm{f}}\cdot\frac{1}{1 + 1/(A_0\beta_\mathrm{f})} = -\frac{R_\mathrm{f}/R_\mathrm{in}}{1 + 1/(A_0\beta_\mathrm{f})} , $$
the same result. The loop is the loop of @sec:opa-ideal; only the input enters through a divider.

(c) The current that reaches the node from $R_\mathrm{in}$ leaves through $R_\mathrm{f}$: $i = (v_- - v_\mathrm{out})/R_\mathrm{f} = v_-(1 + A_0)/R_\mathrm{f}$. The node takes the current $i$ at the voltage $v_-$, as a resistance $v_-/i = R_\mathrm{f}/(1 + A_0)$ to the ground would.

(d) For the worst MCP6002, $A_0 = 25\,100$, and $G = -10/(1 + 11/25\,100) = -9.9956$. At an output $\qty{2.0}{V}$ from the reference the inverting input is $\qty{2.0}{V}/25\,100 = \qty{80}{\mu V}$ from it, on the other side. The node acts as $\qty{100}{kΩ}/25\,100 = \qty{4.0}{Ω}$: beside $\qty{10}{kΩ}$, a ground indeed.
:::

::: answer exr:opa-charge
(a) $-\qty{1.0}{V}$. (b) $\qty{4.95}{s}$. (c) Up to $\qty{0.094}{V}$, about 9 % of the reading. (d) The output would reach only $-\qty{0.43}{V}$.
:::

::: solution exr:opa-charge
(a) $RC = \qty{0.10}{s}$, so the slope is $-\qty{50}{mV}/\qty{0.10}{s} = -\qty{0.50}{V/s}$. After $\qty{2.0}{s}$ the output is $\qty{1.0}{V}$ below $V_\mathrm{ref}$.

(b) The output may fall $\qty{2.475}{V}$, which takes $\qty{2.475}{V}/(\qty{0.50}{V/s}) = \qty{4.95}{s}$.

(c) The offset holds the inverting input at $V_\mathrm{OS}$ above $V_\mathrm{ref}$, so the current is $(v_\mathrm{in} - V_\mathrm{OS})/R$. The output starts at $V_\mathrm{OS}$ and ramps by $V_\mathrm{OS}t/(RC)$ more than it should. After $\qty{2.0}{s}$ the error is $\qty{4.5}{mV} \times (1 + 20) = \qty{0.094}{V}$, about 9 % of $\qty{1.0}{V}$. A calibration with the input at zero would measure it and take it off.

(d) With $R_\mathrm{p}$ the circuit leaks with the time constant $R_\mathrm{p}C = \qty{1.0}{s}$, as long as the measurement itself. A steady input then drives the output towards $-(R_\mathrm{p}/R) \times \qty{50}{mV} = -\qty{0.50}{V}$. After $\qty{2.0}{s}$ it has reached $-\qty{0.50}{V} \times (1 - \mathrm{e}^{-2}) = -\qty{0.43}{V}$, not $-\qty{1.0}{V}$. The switch does the work of $R_\mathrm{p}$ here: it stops the drift by emptying the capacitor before each measurement.
:::

::: answer exr:opa-lab-capacitor
(a) $\qty{98.4}{nF}$. (b) $\qty{0.25}{V}$, about 52 steps. (c) About $\qty{26}{Hz}$, below $\qty{31}{Hz}$: no frequency of `tone()` clips it. (d) $V_\mathrm{OS} = \qty{1.2}{mV}$ to about $\pm\qty{0.2}{mV}$.
:::

::: solution exr:opa-lab-capacitor
(a) The slope is $V_\mathrm{CC}/(2RC)$, so $C = \qty{4.950}{V}/(2 \times \qty{99.6}{kΩ} \times \qty{252.5}{V/s}) = \qty{98.4}{nF}$.

(b) At $\qty{500}{Hz}$ a half period lasts $\qty{1.0}{ms}$, and the output moves $\qty{252.5}{V/s} \times \qty{1.0}{ms} = \qty{0.25}{V}$. That is $\qty{0.2525}{V}/\qty{4.83}{mV} = 52$ steps, over only 9 readings of each ramp.

(c) $K = 10.04 \times \qty{2.475}{V} = \qty{24.85}{V}$ and $\tau = \qty{1.00}{MΩ} \times \qty{98.4}{nF} = \qty{98.4}{ms}$. With the middle at $V_\mathrm{ref} = \qty{2.478}{V}$, the upper tip may rise $\qty{4.925}{V} - \qty{2.478}{V} = \qty{2.447}{V}$, so the triangle may have $\qty{4.894}{V}$ from peak to peak. Then $\tanh(T/4\tau) = \qty{4.894}{V}/\qty{49.70}{V} = 0.0985$, so $T/4\tau = 0.0988$ and $T = \qty{38.9}{ms}$, or $f = \qty{25.7}{Hz}$. Below about $\qty{26}{Hz}$ the tips are cut off. The lowest tone of an Uno, $\qty{31}{Hz}$, gives $T/4\tau = 0.0820$ and $\qty{4.07}{V}$ from peak to peak, with $\qty{0.4}{V}$ to spare at each tip. No frequency that `tone()` plays can clip it.

(d) From the formula of the lab, $V_\mathrm{OS} = (\Delta + 10.04\,\delta)/11.04$, where $\Delta$ is the height of the middle above $V_\mathrm{ref}$. The sample gives $(\qty{43.6}{mV} - \qty{30.1}{mV})/11.04 = \qty{1.2}{mV}$. An error of $\qty{2.4}{mV}$ in $\Delta$ gives $\qty{0.22}{mV}$, and $\qty{0.1}{mV}$ in $\delta$ gives $\qty{0.09}{mV}$. Together they leave $V_\mathrm{OS}$ known to about $\pm\qty{0.2}{mV}$, far better than the meter could read it directly.
:::

::: answer exr:opa-woofer
(a) $C_1 = \qty{220}{nF}$, $Q = 0.742$. (b) $R = \qty{10}{kΩ}$, $f_0 = \qty{107}{Hz}$. (c) $-38.8$ dB against $-19.4$ dB. (d) $\qty{22}{H}$.
:::

::: solution exr:opa-woofer
(a) Butterworth needs $C_1 = 2C_2 = \qty{200}{nF}$. The nearest E12 value is $\qty{220}{nF}$, which gives $Q = \tfrac{1}{2}\sqrt{2.2} = 0.742$, as in @ex:opa-sallen-key.

(b) $\sqrt{C_1C_2} = \qty{148}{nF}$, and a corner of $\qty{100}{Hz}$ needs $R = 1/(2\pi \times \qty{100}{Hz} \times \qty{148}{nF}) = \qty{10.7}{kΩ}$. The E12 value $\qty{10}{kΩ}$ gives $f_0 = \qty{107}{Hz}$; $\qty{12}{kΩ}$ would give $\qty{89}{Hz}$.

(c) At $\qty{1}{kHz}$, $x = 9.32$, the same as at $\qty{10}{kHz}$ in @ex:opa-sallen-key. Every part is ten times larger, so the whole response moves down a decade. The gain is $0.0115$, or $-38.8$ dB, against $-19.4$ dB for the RC low-pass.

(d) $L = 1/(\omega_0^2C) = 1/[(2\pi \times \qty{107}{Hz})^2 \times \qty{100}{nF}] = \qty{22}{H}$, a large and heavy coil. The active filter does the same job with four small parts and half of an MCP6002.
:::

::: answer exr:opa-leak
(a), (b), (c) See the solution. (d) $0.083$ %, against $5.0$ % at the tips. (e) $\qty{0.62}{s}$.
:::

::: hint exr:opa-leak
For (a), the current of $R$ splits between $C$ and $R_\mathrm{p}$. Write the law at the virtual ground and solve the equation of the first order. For (b), use the symmetry: in the steady state the output at the end of each half is minus its value at the start. For (c), use $\tanh x \approx x - x^3/3$ for small $x$.
:::

::: solution exr:opa-leak
(a) Measure every voltage from $V_\mathrm{ref}$. At the virtual ground the input current $V/R$ flows on into $C$ and $R_\mathrm{p}$: $V/R = -C\,\mathrm{d}v/\mathrm{d}t - v/R_\mathrm{p}$, where $v$ is the output. Multiply by $R_\mathrm{p}$: $\tau\,\mathrm{d}v/\mathrm{d}t = -(K + v)$. The solution is $v(t) = -K + (v_0 + K)\,\mathrm{e}^{-t/\tau}$, which relaxes towards $-K$, the output of the inverting amplifier of gain $-R_\mathrm{p}/R$.

(b) In the steady state the half with $+V$ starts at $+A$ and ends at $-A$, and the other half mirrors it. Put $v_0 = A$ and $v = -A$ at $t = T/2$, with $h = T/(2\tau)$:
$$ -A = -K + (A + K)\,\mathrm{e}^{-h} , \qquad A = K\,\frac{1 - \mathrm{e}^{-h}}{1 + \mathrm{e}^{-h}} = K\tanh\frac{h}{2} = K\tanh\frac{T}{4\tau} . $$
The output runs from $-A$ to $+A$, so the triangle has $2A$ from peak to peak.

(c) For small $x = T/4\tau$, $\tanh x \approx x(1 - x^2/3)$. The leading term gives $2Kx = 2(R_\mathrm{p}/R)V\,T/(4R_\mathrm{p}C) = VT/(2RC)$, the ideal triangle, in which $R_\mathrm{p}$ no longer appears. The next term makes it short by the fraction $x^2/3$.

(d) $\tau = \qty{0.10}{s}$ and $T = \qty{20}{ms}$, so $x = 0.05$, and the shortfall is $0.05^2/3 = 0.083$ %. At the tips the output is $\qty{1.24}{V}$ from the middle, and $\qty{1.24}{\mu A}$ flows through $R_\mathrm{p}$, $5.0$ % of the input current of $\qty{24.75}{\mu A}$. Each ramp is $5$ % steeper at its start and $5$ % gentler at its end. The two nearly cancel over the half period, so the size of the triangle hardly suffers. A straight line fitted to a ramp still feels the bend.

(e) A start away from the steady state decays as $\mathrm{e}^{-t/\tau}$. It falls from $\qty{2.475}{V}$ to $\qty{4.83}{mV}$ in $\tau\ln(2.475/0.00483) = \qty{0.10}{s} \times 6.24 = \qty{0.62}{s}$. The wait of $\qty{1}{s}$ in the lab leaves $\qty{0.11}{mV}$, well below a step.
:::

::: answer exr:opa-gain-1000
(a) $49.9$, $714$ and $943$: three stages. (b) $371$ for one stage and $994$ for two: two stages. (c) Yes: it needs $\qty{0.13}{V/µs}$. (d) At a supply; in each stage, a capacitor in series with the resistor from the inverting input to $V_\mathrm{ref}$.
:::

::: solution exr:opa-gain-1000
(a) One stage of 1000 has its corner at $\qty{1}{MHz}/1000 = \qty{1}{kHz}$. At $\qty{20}{kHz}$, @eq:opa-bandwidth gives $1000/\sqrt{1 + 20^2} = 49.9$. Two stages of $31.6$ have their corners at $\qty{31.6}{kHz}$, and each gives $31.6/\sqrt{1 + 0.632^2} = 26.7$, so the chain gives $714$, or $-2.9$ dB. Three stages of 10 give $9.81^3 = 943$, or $-0.51$ dB. Three stages meet the need.

(b) One OPA2134 stage of 1000 has its corner at $\qty{8}{kHz}$ and gives $1000/\sqrt{1 + 2.5^2} = 371$ at $\qty{20}{kHz}$, or $-8.6$ dB. Two stages of $31.6$ have their corners at $\qty{253}{kHz}$ and give $994$, or $-0.05$ dB. Two stages are enough.

(c) A sine of $\qty{1}{V}$ at $\qty{20}{kHz}$ changes at most at $2\pi \times \qty{20}{kHz} \times \qty{1}{V} = \qty{0.13}{V/µs}$, well below $\qty{0.6}{V/µs}$.

(d) The offset of the first stage, up to $\qty{4.5}{mV}$, is amplified by all three: up to $\qty{4.5}{V}$ at the output. The output has only $\qty{2.475}{V}$ of room on each side of $V_\mathrm{ref}$, so it may sit at a supply with no signal at all. The offsets of the later stages add up to $\qty{0.45}{V}$ and $\qty{45}{mV}$ more. The stages are non-inverting, so the cure of @sec:opa-real is a capacitor in series with the resistor from the inverting input to $V_\mathrm{ref}$ in each stage. Each stage is then a follower at zero frequency, and each offset passes with a gain of 1.
:::

::: answer exr:opa-slew-step
(a) About $\qty{5}{\mu s}$, a twentieth of one reading. (b) About $\qty{95}{kHz}$, set by the slew rate; about $\qty{1}{MHz}$, set by the bandwidth. (c) Yes.
:::

::: solution exr:opa-slew-step
(a) The output must move $\qty{3.0}{V}$ at $\qty{0.6}{V/µs}$, which takes $\qty{5}{\mu s}$. One reading of A0 takes about twenty times as long, so the board does not see the step as slow.

(b) For $\qty{1}{V}$, @eq:opa-slew gives $\qty{0.6}{V/µs}/(2\pi \times \qty{1}{V}) = \qty{95}{kHz}$, far below the corner of the follower, $\qty{1}{MHz}$, so the slew rate bites first. For $\qty{0.1}{V}$ the slew rate allows $\qty{955}{kHz}$, close to $\qty{1}{MHz}$, where the gain of the follower has fallen to $0.71$. Both limits arrive near $\qty{1}{MHz}$, and the bandwidth bites a little first.

(c) Each edge is a step of $\qty{2}{V}$, which takes $\qty{3.3}{\mu s}$. A half period lasts $\qty{500}{\mu s}$, so the edges take less than 1 % of it, and the wave stays square to the eye.
:::
