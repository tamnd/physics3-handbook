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
(a) $10^{66/20} = 2000$. The ripple acts like $\qty{50}{mV}/2000 = \qty{25}{\mu V}$ at the input, and the gain of 11 makes $\qty{0.28}{mV}$ at the output. That is well below a step of the converter: the chip itself rejects the ripple well. At $\qty{100}{Hz}$ and below, with 86 dB, it would let through ten times less.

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
