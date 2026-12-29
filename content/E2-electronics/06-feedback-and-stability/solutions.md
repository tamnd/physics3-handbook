---
title: Solutions
---

## Check yourself

::: answer chk:fbk-ready
1. The ideal gain is $1/\beta_\mathrm{f} = 101$. With $A_0\beta_\mathrm{f} = 248.5$, $G = 25\,100/249.5 = 100.6$.
2. At the corner the size is $1/\sqrt{2} = 0.707$ and the phase $-45^\circ$. At ten times the corner the size is $1/\sqrt{101} = 0.0995$ and the phase $-\arctan 10 = -84.3^\circ$.
3. About three times: each swing is $\mathrm{e}^{-\pi/Q} = 0.35$ of the last, so after three it is down to 4 %. With $Q = 1$ the overshoot is 16 %.
4. $\qty{1.0}{m}/(\qty{343}{m/s}) = \qty{2.92}{ms}$, the period of $\qty{343}{Hz}$.
:::

::: answer chk:fbk-loop
1. $L = 400$, $G = 2 \times 10^4/401 = 49.88$, and the error is $1/401 = 0.25\,\%$ of the input.
2. By @eq:fbk-desens, $G$ falls by $1\,\%/401 = 0.0025\,\%$.
3. $G = 2 \times 10^4/405 = 49.38$, a fall of 0.99 %. A change of the feedback block comes through almost in full.
4. The distortion is divided by $1 + L = 100$: $\qty{2}{mV}$.
:::

::: answer chk:fbk-stability
1. $2\sin 30^\circ = 1$, so by @eq:fbk-peak the size is exactly $1/\beta_\mathrm{f}$: no peak at all.
2. The loop has $f_\mathrm{u} = \qty{1}{MHz}$ and $f_2 = \qty{500}{kHz}$, so $f_2/f_\mathrm{u} = 0.5$. By @exr:fbk-margin-table, $f_\mathrm{x} = \qty{625}{kHz}$, the margin is $90^\circ - \arctan(625/500) = 38.7^\circ$, $Q = \sqrt{2} = 1.41$, and a step overshoots by 30 %. The gain peaks at 1.51 near $f_\mathrm{x}$.
3. Above $\qty{2.5}{Hz}$ the op-amp turns the phase by $-90^\circ$, and resistors add no phase. The phase of $L$ never reaches $-180^\circ$, so $L$ can never be $-1$, and the margin stays near $90^\circ$.
4. The band is $1/(2\pi \times \qty{1}{MΩ} \times \qty{5}{pF}) = \qty{31.8}{kHz}$, twice that with $\qty{10}{pF}$. A band twice as wide rises twice as fast, and a margin of $68^\circ$ still gives an overshoot of only 2.9 %. The output settles in $\qty{23}{\mu s}$ against $\qty{42}{\mu s}$.
:::

::: answer chk:fbk-oscillators
1. $f_0 = 1/(2\pi \times \qty{4.7}{kΩ} \times \qty{22}{nF}) = \qty{1539}{Hz}$, and $K = 3$ needs $R_\mathrm{f} = 2R_\mathrm{g} = \qty{20}{kΩ}$.
2. It dies away. $\sigma = (2.9 - 3)/(2 \times \qty{0.10}{ms}) = \qty{-500}{s^{-1}}$, so the sine falls by the factor $\mathrm{e}$ every $\qty{2}{ms}$.
3. $f_0 = 1/(2\pi\sqrt{6} \times \qty{10}{kΩ} \times \qty{22}{nF}) = \qty{295}{Hz}$, and $R_\mathrm{f} = 29R = \qty{290}{kΩ}$.
4. $\tau = \qty{1.5}{m}/(\qty{343}{m/s}) = \qty{4.37}{ms}$, and the allowed pitches lie $1/\tau = \qty{229}{Hz}$ apart.
:::

::: answer chk:fbk-schmitt
1. $\beta_\mathrm{f} = 10/57 = 0.175$. The thresholds are $\qty{2.5}{V} \pm 0.175 \times \qty{2.475}{V}$, so $\qty{2.93}{V}$ and $\qty{2.07}{V}$, and the gap is $\qty{0.87}{V}$.
2. $(1 + \beta_\mathrm{f})/(1 - \beta_\mathrm{f}) = \mathrm{e}$ gives $\beta_\mathrm{f} = (\mathrm{e} - 1)/(\mathrm{e} + 1) = 0.462$.
3. The noise reaches about three times its rms on either side, so it spans some $\qty{0.6}{V}$ from peak to peak. A gap of $\qty{0.20}{V}$ is smaller, and the noise can still carry the input back across the other threshold. The gap should exceed the span of the noise: $\qty{0.45}{V}$ switches once in this record, and $\qty{0.6}{V}$ or more is safer.
:::

::: answer chk:fbk-555
1. $f = 1.44/(\qty{104}{kΩ} \times \qty{1}{\mu F}) = \qty{13.8}{Hz}$, and the output is high for $57/104 = 55$ % of each period.
2. The output is high while $C$ charges through $R_\mathrm{A} + R_\mathrm{B}$, and low while it discharges through $R_\mathrm{B}$ only, over the same step of voltage. Since $R_\mathrm{A} + R_\mathrm{B} > R_\mathrm{B}$, the high time is always the longer.
3. Only $t_\mathrm{L}$, which grows: the switch makes it 3.7 % longer than $R_\mathrm{B}C\ln 2$ on $\qty{9}{V}$, and 7.0 % longer on $\qty{5}{V}$. The time $t_\mathrm{H}$ does not involve the switch.
:::

## Exercises

::: answer exr:fbk-spread
(a) $L = 100$, $G = 19.80$. (b) 19.75 and 19.83. (c) $-0.25\,\%$ and $+0.17\,\%$, against $\pm 0.20\,\%$ from @eq:fbk-desens.
:::

::: solution exr:fbk-spread
(a) $L = 2000 \times 0.05 = 100$, and $G = 2000/101 = 19.80$.

(b) With $A = 1600$, $L = 80$ and $G = 1600/81 = 19.75$. With $A = 2400$, $L = 120$ and $G = 2400/121 = 19.83$.

(c) The gain falls by 0.25 % and rises by 0.17 %. @eq:fbk-desens gives $20\,\%/101 = 0.20\,\%$ each way, which holds for small changes. A change of 20 % is not small. When $A$ falls, $L$ falls with it and the loop corrects less, so the fall is larger. When $A$ rises, the loop corrects more. A spread of 40 % in the part becomes a spread of 0.42 % in the gain.
:::

::: answer exr:fbk-distortion
(a) 0.05 %. (b) $L = 499$. (c) Up to $\qty{200}{Hz}$. At $\qty{10}{kHz}$ the distortion is 0.45 %.
:::

::: solution exr:fbk-distortion
(a) By @eq:fbk-distortion the distortion is divided by $1 + L = 100$: $5\,\%/100 = 0.05\,\%$.

(b) $1 + L = 5\,\%/0.01\,\% = 500$, so $L = 499$.

(c) A gain of 10 has $\beta_\mathrm{f} = 0.1$, so the forward gain must be $A = 4990$. The MCP6002 gives that up to $f = \qty{1}{MHz}/4990 = \qty{200}{Hz}$. Above that $L$ falls as $1/f$. At $\qty{2}{kHz}$, $L = 50$ and the distortion is $5\,\%/51 = 0.10\,\%$; at $\qty{10}{kHz}$, $L = 10$ and it is 0.45 %. The loop cleans the bass best and the treble worst, which is why amplifiers for audio use op-amps with far more gain-bandwidth.
:::

::: answer exr:fbk-crossover-treble
(a) $\qty{20.5}{\mu s}$. (b) $L = 100$. (c) At least $\qty{13}{mV}$ and $\qty{126}{mV}$. The model gives $\qty{0.05}{V}$ and $\qty{0.17}{V}$, about 3.5 times as much. (d) See the solution.
:::

::: solution exr:fbk-crossover-treble
(a) The output is dead while $\lvert\sin 2\pi ft\rvert < 0.6$, which lasts $2\arcsin(0.6)/(2\pi f)$ at each crossing. At $\qty{10}{kHz}$ that is $\qty{20.5}{\mu s}$; at $\qty{1}{kHz}$ it is the $\qty{0.2}{ms}$ of the text.

(b) The follower has $\beta_\mathrm{f} = 1$, and $A = \qty{1}{MHz}/\qty{10}{kHz} = 100$, so $L = 100$.

(c) At the crossing the input changes at the rate $2\pi f \times \qty{1.0}{V}$. In $\qty{2}{\mu s}$ it moves $\qty{12.6}{mV}$ at $\qty{1}{kHz}$ and $\qty{126}{mV}$ at $\qty{10}{kHz}$. During the jump the output stays at the middle, so these are the least errors at each crossing.

The op-amp moves its output at the rate $2\pi f_\mathrm{GBW}$ times the error, so a small error gives a slow jump. At $\qty{1}{kHz}$ the error never grows large enough to reach the slew rate, and the jump takes $\qty{7.6}{\mu s}$. In that time the input moves $2\pi \times \qty{1}{kHz} \times \qty{7.6}{\mu s} \times \qty{1.0}{V} = \qty{48}{mV}$, and the model gives $\qty{0.05}{V}$. At $\qty{10}{kHz}$ the error grows ten times as fast. The op-amp soon reaches its slew rate, and the jump takes $\qty{2.6}{\mu s}$, near the least time. The input moves $\qty{163}{mV}$, and the model ends near $\qty{0.17}{V}$. The input runs ten times as fast, but the jump takes only a third of the time, so the glitch grows about 3.5 times.

(d) With both transistors at the edge of conduction the gap is gone. The forward block then only bends a little near the middle, and the loop divides that bend by $1 + L$ as @eq:fbk-distortion says. The op-amp no longer has to slew across $\qty{1.2}{V}$.
:::

::: answer exr:fbk-margin-table
(a) and (b) See the solution. (c) $f_\mathrm{x} = 0.972f_\mathrm{u}$ and $76^\circ$; $f_\mathrm{x} = 0.786f_\mathrm{u}$ and $52^\circ$. (d) See the solution.
:::

::: hint exr:fbk-margin-table
For (a), square the size: $\lvert L\rvert^2 = 1$ is a quadratic equation in $f^2$, and only one of its roots is positive. For (b), the phase of $L$ is $-90^\circ - \arctan(f/f_2)$. For (d), expand the square root for a small or a large $f_\mathrm{u}/f_2$.
:::

::: solution exr:fbk-margin-table
(a) $\lvert L\rvert^2 = (f_\mathrm{u}/f)^2/(1 + f^2/f_2^2)$. Setting it to 1 gives $f^4/f_2^2 + f^2 - f_\mathrm{u}^2 = 0$, a quadratic in $f^2$. Its positive root is $f^2 = \tfrac{1}{2}f_2^2\left(\sqrt{1 + 4f_\mathrm{u}^2/f_2^2} - 1\right)$.

(b) The factor $1/\mathrm{i}$ gives $-90^\circ$, and the pole gives $-\arctan(f/f_2)$. At $f_\mathrm{x}$ the phase is $-90^\circ - \arctan(f_\mathrm{x}/f_2)$, and adding $180^\circ$ gives the margin.

(c) For $f_2 = 4f_\mathrm{u}$, $f_\mathrm{x}^2 = 8f_\mathrm{u}^2(\sqrt{1.25} - 1) = 0.944f_\mathrm{u}^2$, so $f_\mathrm{x} = 0.972f_\mathrm{u}$ and $\varphi_\mathrm{m} = 90^\circ - \arctan 0.243 = 76^\circ$. For $f_2 = f_\mathrm{u}$, $f_\mathrm{x}^2 = \tfrac{1}{2}(\sqrt{5} - 1)f_\mathrm{u}^2 = 0.618f_\mathrm{u}^2$, so $f_\mathrm{x} = 0.786f_\mathrm{u}$ and $\varphi_\mathrm{m} = 90^\circ - \arctan 0.786 = 52^\circ$. Both agree with the table.

(d) For $f_2 \ll f_\mathrm{u}$ the root is about $2f_\mathrm{u}/f_2$, and $f^2 \approx f_\mathrm{u}f_2$. For $f_2 \gg f_\mathrm{u}$, $\sqrt{1 + \varepsilon} \approx 1 + \varepsilon/2$ with $\varepsilon = 4f_\mathrm{u}^2/f_2^2$, and $f^2 \approx f_\mathrm{u}^2$: the far pole does not move the crossing.
:::

::: answer exr:fbk-peak
(a) See the solution. (b) 1.93. (c) At least $54^\circ$.
:::

::: solution exr:fbk-peak
(a) Write $\theta = \varphi_\mathrm{m} - 180^\circ$. Then $1 + \mathrm{e}^{\mathrm{i}\theta} = \mathrm{e}^{\mathrm{i}\theta/2}\cdot 2\cos(\theta/2)$, whose size is $2\lvert\cos(\varphi_\mathrm{m}/2 - 90^\circ)\rvert = 2\sin(\varphi_\mathrm{m}/2)$. Since $\lvert L\rvert = 1$, $\lvert G\rvert = (1/\beta_\mathrm{f})/\lvert 1 + L\rvert$, which is @eq:fbk-peak.

(b) $1/(2\sin 15^\circ) = 1.93$.

(c) $2\sin(\varphi_\mathrm{m}/2) \ge 1/1.1$ gives $\varphi_\mathrm{m}/2 \ge 27.0^\circ$, so $\varphi_\mathrm{m} \ge 54^\circ$.
:::

::: answer exr:fbk-tia-bright
(a) $f_\mathrm{p} = \qty{36.7}{kHz}$, $f_\mathrm{x} = \qty{190}{kHz}$, $\varphi_\mathrm{m} = 11^\circ$, $Q = 5.2$, an overshoot of 74 %. (b) $C_\mathrm{f} = \qty{13}{pF}$, a band of $\qty{192}{kHz}$. (c) $\qty{171}{kHz}$.
:::

::: solution exr:fbk-tia-bright
(a) $f_\mathrm{p} = 1/(2\pi \times \qty{62}{kΩ} \times \qty{70}{pF}) = \qty{36.7}{kHz}$. The crossing is near $\sqrt{f_\mathrm{u}f_\mathrm{p}} = \qty{192}{kHz}$; the exact root of @exr:fbk-margin-table gives $\qty{190}{kHz}$. The margin is $90^\circ - \arctan(190/36.7) = 10.9^\circ$, and $Q = \sqrt{10^6/36\,700} = 5.2$. With $\zeta = 1/(2Q)$, a step overshoots by $\mathrm{e}^{-\pi\zeta/\sqrt{1 - \zeta^2}} = 74\,\%$. The smaller resistor moves the second pole up, so the loop is better than the margin of $2.7^\circ$ with $\qty{1}{MΩ}$, but it still rings badly.

(b) $C_\mathrm{f} = \sqrt{\qty{70}{pF}/(2\pi \times \qty{62}{kΩ} \times \qty{1}{MHz})} = \qty{13.4}{pF}$. The band is $1/(2\pi \times \qty{62}{kΩ} \times \qty{13.4}{pF}) = \qty{192}{kHz}$. Here $C_\mathrm{f}$ is a fifth of $C_\mathrm{d}$, not small beside it, so the margin comes out at $56^\circ$ rather than $53^\circ$.

(c) $1/(2\pi \times \qty{62}{kΩ} \times \qty{15}{pF}) = \qty{171}{kHz}$. A smaller $R_\mathrm{f}$ needs a larger $C_\mathrm{f}$, and gives a wider band.
:::

::: answer exr:fbk-wien-a
(a) $\qty{36.2}{kΩ}$. (b) $\qty{482}{Hz}$, $\qty{408}{Hz}$ and $\qty{442}{Hz}$. (c) $\qty{21}{kΩ}$.
:::

::: solution exr:fbk-wien-a
(a) $R = 1/(2\pi \times \qty{440}{Hz} \times \qty{10}{nF}) = \qty{36.2}{kΩ}$.

(b) With $\qty{33}{kΩ}$, $f_0 = \qty{482}{Hz}$, 9.6 % high. With $\qty{39}{kΩ}$, $f_0 = \qty{408}{Hz}$, 7.3 % low. With $\qty{36}{kΩ}$, $f_0 = \qty{442}{Hz}$, 0.5 % high: a little sharp, but tuned within the spread of the parts.

(c) $K = 1 + R_\mathrm{f}/R_\mathrm{g} = 3.1$ needs $R_\mathrm{f} = 2.1R_\mathrm{g} = \qty{21}{kΩ}$, a value of the E96 series, or $\qty{20}{kΩ}$ and $\qty{1}{kΩ}$ in series.
:::

::: answer exr:fbk-wien-start
(a) $\sigma = \qty{500}{s^{-1}}$, $\qty{28}{ms}$. (b) $\qty{50}{s^{-1}}$, $\qty{0.28}{s}$. (c) From 2.96 to 3.04; not every one starts.
:::

::: solution exr:fbk-wien-start
(a) $\sigma = (3.1 - 3)/(2 \times \qty{0.10}{ms}) = \qty{500}{s^{-1}}$. The output reaches $\qty{1}{V}$ in $\ln(10^6)/\sigma = 13.8/\qty{500}{s^{-1}} = \qty{28}{ms}$.

(b) $\sigma = \qty{50}{s^{-1}}$, and the start takes $\qty{0.28}{s}$, long enough to notice.

(c) The largest gain is $1 + 2 \times 1.01/0.99 = 3.04$, and the smallest $1 + 2 \times 0.99/1.01 = 2.96$. Oscillators with $K$ below 3 never start; those above 3 grow until the supplies cut off the tops. A lamp or two diodes make the gain depend on the size of the output. The gain is set above 3 for a small sine, so every circuit starts. It falls to exactly 3 as the output grows, so the size settles below the supplies.
:::

::: answer exr:fbk-ladder
(a) to (c) See the solution. (d) At $f_0 = 1/(2\pi\sqrt{6}\,RC)$, where $1/29$ of the output reaches the third resistor, upside down.
:::

::: hint exr:fbk-ladder
Each step down the ladder does two things. The current through a capacitor raises the voltage by $Z$ times that current, and the resistor at the new node adds its own current $v/R$. Keep the voltage and the current of each node as a pair.
:::

::: solution exr:fbk-ladder
(a) The third capacitor carries the current $i_3$ of the third resistor, so $v_2 = v_3 + i_3Z = v_3(1 - \mathrm{i}x)$. The second resistor has $v_2$ across it, so the second capacitor carries $i_2 = i_3 + v_2/R = (v_3/R)(2 - \mathrm{i}x)$.

(b) Then $v_1 = v_2 + i_2Z = v_3[(1 - \mathrm{i}x) - \mathrm{i}x(2 - \mathrm{i}x)] = v_3(1 - x^2 - 3\mathrm{i}x)$. The first resistor adds $v_1/R$, so $i_1 = (v_3/R)(3 - x^2 - 4\mathrm{i}x)$. At the output
$$ v_\mathrm{out} = v_1 + i_1Z = v_3\left[1 - x^2 - 3\mathrm{i}x - \mathrm{i}x(3 - x^2 - 4\mathrm{i}x)\right] = v_3\left[1 - 5x^2 - \mathrm{i}(6x - x^3)\right] . $$
The fraction $\beta_\mathrm{f} = v_3/v_\mathrm{out}$ is the inverse, as in @ex:fbk-phase-shift.

(c) $x = 0$ is the limit of high frequency. The capacitors are then short circuits, all nodes sit at the output voltage, and the ratio is 1, as the formula gives.

(d) The phase is $180^\circ$ where the imaginary part vanishes, at $x^2 = 6$, or $f_0 = 1/(2\pi\sqrt{6}\,RC)$. There $v_\mathrm{out}/v_3 = 1 - 30 = -29$, so the third resistor gets $1/29$ of the output with its sign turned.
:::

::: answer exr:fbk-howl-closer
(a) $\tau = \qty{2.33}{ms}$; the pitches lie about $\qty{400}{Hz}$ apart against $1/\tau = \qty{429}{Hz}$. (b) 1.21, 1.31 and 1.17; $\qty{2567}{Hz}$ howls, in 3.7 trips. (c) $\qty{2171}{Hz}$, 1.4 times as long. (d) $K < 0.80$.
:::

::: solution exr:fbk-howl-closer
(a) $\tau = \qty{0.80}{m}/(\qty{343}{m/s}) = \qty{2.33}{ms}$, and $1/\tau = \qty{429}{Hz}$. The pitches lie 396 and $\qty{402}{Hz}$ apart: the band pulls them together towards its peak, as at $\qty{1.0}{m}$.

(b) The loop has $K/d = 1.3125$ at the peak. At $\qty{2567}{Hz}$, $Q(f/f_\mathrm{s} - f_\mathrm{s}/f) = 0.079$, and $\lvert L\rvert = 1.3125/\sqrt{1.006} = 1.308$. In the same way $\qty{2171}{Hz}$ gives 1.208 and $\qty{2969}{Hz}$ gives 1.165. All three exceed 1, but $\qty{2567}{Hz}$ grows fastest and howls. It grows by $\mathrm{e}$ in $1/\ln 1.308 = 3.7$ trips, or $\qty{8.7}{ms}$.

(c) The next largest is $\qty{2171}{Hz}$, with 1.208. It needs $1/\ln 1.208 = 5.3$ trips, $\qty{12}{ms}$, to grow by $\mathrm{e}$, 1.4 times as long. The hall still howls, a little lower. A notch moves the howl; less gain stops it.

(d) No pitch may have $\lvert L\rvert \ge 1$. The largest is the one at $\qty{2567}{Hz}$, so $K$ must fall below $1.05/1.308 = 0.80$. Since the band never passes more than its peak, $K < d = 0.80$ is a safe rule for this distance.
:::

::: answer exr:fbk-schmitt-design
(a) $\beta_\mathrm{f} = 0.0606$. (b) $\qty{155}{kΩ}$; $\qty{150}{kΩ}$. (c) $\qty{2.655}{V}$ and $\qty{2.345}{V}$, a gap of $\qty{0.309}{V}$.
:::

::: solution exr:fbk-schmitt-design
(a) The output swings by $\qty{4.95}{V}$, so @eq:fbk-schmitt asks for $\beta_\mathrm{f} = \qty{0.30}{V}/\qty{4.95}{V} = 0.0606$.

(b) $\beta_\mathrm{f} = R_1/(R_1 + R_2)$ gives $R_2 = R_1(1/\beta_\mathrm{f} - 1) = \qty{10}{kΩ} \times 15.5 = \qty{155}{kΩ}$. The nearest value of the E12 series is $\qty{150}{kΩ}$.

(c) Now $\beta_\mathrm{f} = 10/160 = 0.0625$. The thresholds are $\qty{2.5}{V} \pm 0.0625 \times \qty{2.475}{V}$, so $\qty{2.655}{V}$ and $\qty{2.345}{V}$, and the gap is $\qty{0.309}{V}$, 3 % wider than asked.
:::

::: answer exr:fbk-relaxation-duty
(a) $\qty{3.49}{V}$ and $\qty{1.01}{V}$. (b) $0.980RC$ high and $1.255RC$ low. (c) $\qty{448}{Hz}$, high for 44 % of each period.
:::

::: solution exr:fbk-relaxation-duty
(a) The output is $\qty{2.975}{V}$ above the reference when high and $\qty{1.975}{V}$ below it when low. Half of each gives $V_\mathrm{T+} = \qty{3.4875}{V}$ and $V_\mathrm{T-} = \qty{1.0125}{V}$.

(b) While the output is high, $C$ charges towards $\qty{4.975}{V}$ from $V_\mathrm{T-}$ to $V_\mathrm{T+}$: $t_1 = RC\ln(3.9625/1.4875) = 0.980RC$. While it is low, $C$ discharges towards $\qty{0.025}{V}$ from $V_\mathrm{T+}$ to $V_\mathrm{T-}$: $t_2 = RC\ln(3.4625/0.9875) = 1.255RC$.

(c) $T = 2.234RC = \qty{2.234}{ms}$, so $f = \qty{448}{Hz}$, and the output is high for $0.980/2.234 = 44$ % of each period. @eq:fbk-relaxation assumed that the output swings equally about the reference. Here the capacitor moves by the same $\qty{2.475}{V}$ each way. But the high output lies $\qty{1.49}{V}$ beyond the upper threshold, and the low output only $\qty{0.99}{V}$ beyond the lower one. So the charge ends on a steeper part of its arc than the discharge, and takes less time. The frequency moved by only 1.7 %, but the square wave is no longer even.
:::

::: answer exr:fbk-hc14-spread
(a) $\qty{12.2}{kHz}$. (b) $\qty{28.0}{kHz}$ and $\qty{4.90}{kHz}$. (c) Only chip by chip; a 555 has thresholds fixed at thirds of its supply.
:::

::: solution exr:fbk-hc14-spread
(a) $RC = \qty{0.1}{ms}$ and $T = 0.818RC = \qty{81.8}{\mu s}$, so $f = \qty{12.2}{kHz}$.

(b) The narrowest gap about the middle, $\qty{2.5}{V}$ and $\qty{2.1}{V}$, gives $T = 0.357RC$ and $\qty{28.0}{kHz}$. The widest, $\qty{3.13}{V}$ and $\qty{1.03}{V}$, gives $T = 2.04RC$ and $\qty{4.90}{kHz}$.

(c) A trimming resistor can set each chip to $\qty{12}{kHz}$ by hand, but its range must span a factor of nearly six, and the setting holds only for that chip. A 555 takes its thresholds from a divider of three equal resistors, so the same $R_\mathrm{A}$, $R_\mathrm{B}$ and $C$ give the same frequency, within the tolerance of the parts, from every chip.
:::

::: answer exr:fbk-555-blink
(a) $R_\mathrm{B} = \qty{28.9}{kΩ}$ and $R_\mathrm{A} = \qty{14.4}{kΩ}$; $\qty{27}{kΩ}$ and $\qty{15}{kΩ}$. (b) $t_\mathrm{H} = \qty{0.291}{s}$, $t_\mathrm{L} = \qty{0.187}{s}$, $f = \qty{2.09}{Hz}$. (c) From $\qty{1.74}{Hz}$ to $\qty{2.61}{Hz}$.
:::

::: solution exr:fbk-555-blink
(a) $t_\mathrm{L} = R_\mathrm{B}C\ln 2$ gives $R_\mathrm{B} = \qty{0.2}{s}/(\qty{10}{\mu F} \times 0.693) = \qty{28.9}{kΩ}$. $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln 2$ gives $R_\mathrm{A} + R_\mathrm{B} = \qty{43.3}{kΩ}$, so $R_\mathrm{A} = \qty{14.4}{kΩ}$. The nearest values of the series are $\qty{27}{kΩ}$ and $\qty{15}{kΩ}$.

(b) $t_\mathrm{H} = \qty{42}{kΩ} \times \qty{10}{\mu F} \times 0.693 = \qty{0.291}{s}$ and $t_\mathrm{L} = \qty{27}{kΩ} \times \qty{10}{\mu F} \times 0.693 = \qty{0.187}{s}$. The period is $\qty{0.478}{s}$, and $f = \qty{2.09}{Hz}$.

(c) The frequency goes as $1/C$. With $C$ 20 % high it is $\qty{2.09}{Hz}/1.2 = \qty{1.74}{Hz}$, and with $C$ 20 % low it is $\qty{2.09}{Hz}/0.8 = \qty{2.61}{Hz}$. For a blinker that does not matter.
:::

::: answer exr:fbk-555-diode
(a) See the solution. (b) $t_\mathrm{H} = 0.811R_\mathrm{A}C$, 17 % more than $R_\mathrm{A}C\ln 2$. (c) $R_\mathrm{A} = \qty{5.81}{kΩ}$.
:::

::: solution exr:fbk-555-diode
(a) While the switch is off, pin 7 is pulled up by $R_\mathrm{A}$ and the diode conducts from pin 7 into $C$. It carries nearly all of the charging current, and $R_\mathrm{B}$ next to it adds little. While the switch is on, pin 7 sits near the ground, below the capacitor, so the diode is turned off and $C$ discharges through $R_\mathrm{B}$ only. With no drop, $t_\mathrm{H} = R_\mathrm{A}C\ln 2$ and $t_\mathrm{L} = R_\mathrm{B}C\ln 2$, equal for $R_\mathrm{A} = R_\mathrm{B}$.

(b) With the drop, $C$ charges towards $V_\mathrm{CC} - \qty{0.6}{V} = \qty{8.4}{V}$, from $\qty{3}{V}$ to $\qty{6}{V}$. So $t_\mathrm{H} = R_\mathrm{A}C\ln(5.4/2.4) = R_\mathrm{A}C\ln 2.25 = 0.811R_\mathrm{A}C$, which is 17 % more than $R_\mathrm{A}C\ln 2$.

(c) Equal times need $0.811R_\mathrm{A} = 0.693R_\mathrm{B}$, so $R_\mathrm{A} = \qty{6.8}{kΩ} \times 0.855 = \qty{5.81}{kΩ}$. In practice a resistor of $\qty{5.6}{kΩ}$ with a small trimmer does it.
:::

::: answer exr:fbk-555-control
(a) See the solution. (b) $\qty{1363}{Hz}$, $\qty{988}{Hz}$ and $\qty{793}{Hz}$. (c) In sirens and alarms; the thresholds are no longer fractions of the supply.
:::

::: hint exr:fbk-555-control
Repeat @der:fbk-555 with the thresholds $V_\mathrm{c}$ and $V_\mathrm{c}/2$. For the discharge, the voltage still halves.
:::

::: solution exr:fbk-555-control
(a) While the output is high, $C$ charges towards $V_\mathrm{CC}$ from $V_\mathrm{c}/2$ to $V_\mathrm{c}$. The distance still to go shrinks from $V_\mathrm{CC} - V_\mathrm{c}/2$ to $V_\mathrm{CC} - V_\mathrm{c}$, which gives the $t_\mathrm{H}$ of the problem. While it is low, $C$ discharges towards the ground from $V_\mathrm{c}$ to $V_\mathrm{c}/2$. The voltage halves, whatever $V_\mathrm{c}$ is, so $t_\mathrm{L} = R_\mathrm{B}C\ln 2$ as before.

(b) $t_\mathrm{L} = \qty{0.471}{ms}$. With $V_\mathrm{c} = \qty{4}{V}$, $t_\mathrm{H} = \qty{0.78}{ms} \times \ln(7/5) = \qty{0.262}{ms}$ and $f = \qty{1363}{Hz}$. With $\qty{6}{V}$, $\ln 2$ comes back, $t_\mathrm{H} = \qty{0.541}{ms}$ and $f = \qty{988}{Hz}$. With $\qty{7}{V}$, $t_\mathrm{H} = \qty{0.78}{ms} \times \ln(5.5/2) = \qty{0.789}{ms}$ and $f = \qty{793}{Hz}$.

(c) A pitch that sweeps up and down is the sound of a siren, of an alarm or of a toy. Two 555 make one: a slow one drives the control pin of a fast one. The supply dropped out of @eq:fbk-555 because both thresholds were fractions of it. A fixed $V_\mathrm{c}$ breaks that, and $t_\mathrm{H}$ now depends on $V_\mathrm{CC}$ through the ratio of (a).
:::

::: answer exr:fbk-lab-electrolytic
(a) Yes: the range is $\qty{82}{Hz}$ to $\qty{123}{Hz}$ for the marked parts, and the switch lowers it by 1.7 %, to about $\qty{81}{Hz}$. (b) $\qty{1.19}{\mu F}$; yes. (c) The tilt moves the levels, not the moment of the jump.
:::

::: solution exr:fbk-lab-electrolytic
(a) With $\pm 20$ %, @eq:fbk-555 gives $\qty{98.6}{Hz}/1.2 = \qty{82.2}{Hz}$ to $\qty{98.6}{Hz}/0.8 = \qty{123}{Hz}$. The switch lowers every frequency by 1.7 %, so the low end is about $\qty{80.8}{Hz}$, and $\qty{81.5}{Hz}$ lies inside. The capacitor is about 19 % high, within its tolerance.

(b) $T = t_\mathrm{H}(1 + t_\mathrm{L}/t_\mathrm{H})$ and $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln 2$, so
$$ C = \frac{1}{f\,(R_\mathrm{A} + R_\mathrm{B})\ln 2\,(1 + t_\mathrm{L}/t_\mathrm{H})} = \frac{1}{\qty{81.5}{Hz} \times \qty{7.786}{kΩ} \times 0.693 \times 1.904} = \qty{1.19}{\mu F} . $$
The meter read $\qty{1.21}{\mu F}$, good to about $\pm\qty{0.04}{\mu F}$, so the two agree.

(c) The coupling capacitor of the sound card lets the flat parts decay towards zero, but it passes a fast jump in full. Each edge is still a jump of $\qty{0.66}{V}$, taken in a fraction of a microsecond by the 555, at the same moment as before. The middle between the levels right before and right after the edge falls at that moment, whatever the tilt has done to the levels.
:::
