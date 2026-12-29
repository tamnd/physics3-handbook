---
title: Solutions
---

## Check yourself

::: answer chk:dig-ready
1. The current is $\qty{5.0}{V}/\qty{10}{kΩ} = \qty{0.50}{mA}$, and the power is $\qty{5.0}{V} \times \qty{0.50}{mA} = \qty{2.5}{mW}$.
2. The time constant is $\qty{10}{kΩ} \times \qty{15}{pF} = \qty{150}{ns}$. After one time constant the capacitor has $\qty{5.0}{V} \times (1 - \mathrm{e}^{-1}) = \qty{3.2}{V}$.
3. $13 = 8 + 4 + 1$, so it is 1101. The number 1011 is $8 + 2 + 1 = 11$.
4. On the way up the output changes at $\qty{2.5}{V}$, and on the way down at $\qty{1.6}{V}$.
:::

::: answer chk:dig-levels
1. $\mathit{NM}_\mathrm{H} = \qty{2.4}{V} - \qty{2.0}{V} = \qty{0.4}{V}$ and $\mathit{NM}_\mathrm{L} = \qty{0.8}{V} - \qty{0.4}{V} = \qty{0.4}{V}$.
2. Nothing. $\qty{2.5}{V}$ lies between $V_\mathrm{IL} = \qty{1.5}{V}$ and $V_\mathrm{IH} = \qty{3.5}{V}$, so the output may be high, low or in between, and noise may make it flip. Both transistors also conduct, so the chip takes more current.
3. The power falls ten times, to $\qty{0.25}{mW}$, and the rise takes ten times as long, about $\qty{1.8}{\mu s}$.
:::

::: answer chk:dig-gates
1. The rows $AB = 00$, 01, 10 and 11 give 1, 1, 0 and 1. Only $A = 1$, $B = 0$ gives 0.
2. $\overline{\overline{A} + B} = \overline{\overline{A}} \cdot \overline{B} = A\overline{B}$.
3. An OR needs three NAND gates, and an AND needs two.
:::

::: answer chk:dig-memory
1. $Q$ is 0, 1, 1, 0 and 0.
2. At $\qty{3}{\mu s}$ the latch is open and $D = 1$, so it shows 1; the flip-flop took $D = 0$ at the edge at $t = 0$ and shows 0. At $\qty{9}{\mu s}$ the latch still holds the 1 it had when the clock fell at $\qty{5}{\mu s}$. The flip-flop shows 0 until the next rising edge at $\qty{10}{\mu s}$.
3. When a single contact bounces open, the resistor pulls the input high, which is the same level as a release. Nothing tells the latch that the button is still pressed. The second throw of a changeover switch gives that signal.
:::

::: answer chk:dig-counters
1. $37 = 2 \times 16 + 5$, so it reads 0101.
2. $Q_0$ is at $\qty{500}{kHz}$, $Q_1$ at $\qty{250}{kHz}$, $Q_2$ at $\qty{125}{kHz}$ and $Q_3$ at $\qty{62.5}{kHz}$.
3. The stages 0 to 5. The lower five bits are all 1, so they and the next bit change; the top two bits hold.
:::

## Exercises

::: answer exr:dig-sensor
(a) $\mathit{NM}_\mathrm{H} = \qty{-0.6}{V}$ and $\mathit{NM}_\mathrm{L} = \qty{1.1}{V}$. (b) A high output may not be read as 1.
:::

::: solution exr:dig-sensor
(a) $\mathit{NM}_\mathrm{H} = V_\mathrm{OH} - V_\mathrm{IH} = \qty{2.9}{V} - \qty{3.5}{V} = \qty{-0.6}{V}$ and $\mathit{NM}_\mathrm{L} = V_\mathrm{IL} - V_\mathrm{OL} = \qty{1.5}{V} - \qty{0.4}{V} = \qty{1.1}{V}$.

(b) The high margin is negative. A high output of $\qty{2.9}{V}$ falls in the band where the gate promises nothing, even without noise. Some chips will read it as 1 and others will not, and a warm day may change the answer. The low level is safe. The cure is a gate whose $V_\mathrm{IH}$ is below $\qty{2.9}{V}$, or a supply for the gate low enough that $0.7\,V_\mathrm{CC}$ falls below it.
:::

::: answer exr:dig-pullup
(a) $\qty{11.4}{mW}$. (b) $\qty{53}{ns}$. (c) $\qty{57}{W}$.
:::

::: solution exr:dig-pullup
(a) With the output low, the whole supply lies across the resistor: $P = (\qty{5.0}{V})^2/\qty{2.2}{kΩ} = \qty{11.4}{mW}$.

(b) The output rises as $v = V_\mathrm{CC}(1 - \mathrm{e}^{-t/\tau})$ with $\tau = \qty{2.2}{kΩ} \times \qty{20}{pF} = \qty{44}{ns}$. It reaches $\qty{3.5}{V}$ when $\mathrm{e}^{-t/\tau} = 1.5/5.0$, at $t = \tau \ln(5.0/1.5) = \qty{44}{ns} \times 1.20 = \qty{53}{ns}$.

(c) The 5000 low gates take $5000 \times \qty{11.4}{mW} = \qty{57}{W}$, the heat of a lamp. A CMOS chip of the same size takes almost nothing at rest.
:::

::: answer exr:dig-de-morgan-three
See the solution.
:::

::: solution exr:dig-de-morgan-three
(a) Write $ABC = (AB)\,C$. The law gives $\overline{(AB)\,C} = \overline{AB} + \overline{C}$, and the law again gives $\overline{AB} = \overline{A} + \overline{B}$. So $\overline{ABC} = \overline{A} + \overline{B} + \overline{C}$.

(b) In the same way, $\overline{(A + B) + C} = \overline{A + B}\;\overline{C} = \overline{A}\,\overline{B}\,\overline{C}$.

(c) $\overline{A + B} = \overline{A}\,\overline{B}$, so a NOR gate is an AND gate with a bubble on each input and none on the output.
:::

::: answer exr:dig-nor
NOT takes one NOR gate, OR takes two, and AND takes three.
:::

::: solution exr:dig-nor
A NOR with its inputs joined gives $\overline{A + A} = \overline{A}$, a NOT. A NOR followed by such a NOT gives $A + B$, an OR, with two gates. A NOT on each input of a NOR gives $\overline{\overline{A} + \overline{B}} = \overline{\overline{A}}\;\overline{\overline{B}} = AB$ by @eq:dig-de-morgan, an AND, with three gates. The table checks the AND:

| $A$ | $B$ | $\overline{A}$ | $\overline{B}$ | $\overline{\overline{A} + \overline{B}}$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 |
:::

::: answer exr:dig-simplify
(a) $\overline{A}BC + A\overline{B}\,\overline{C} + A\overline{B}C + AB\overline{C} + ABC$. (c) Three gates: $Y = \overline{\overline{A} \cdot \overline{BC}}$.
:::

::: solution exr:dig-simplify
(a) One product for each row that gives 1:
$$ Y = \overline{A}BC + A\overline{B}\,\overline{C} + A\overline{B}C + AB\overline{C} + ABC . $$

(b) The last four products share $A$, and their brackets hold all four combinations of $B$ and $C$: $A(\overline{B}\,\overline{C} + \overline{B}C + B\overline{C} + BC) = A(\overline{B} + B)(\overline{C} + C) = A$. So $Y = A + \overline{A}BC$. Since $A = A + ABC$, $Y = A + ABC + \overline{A}BC = A + BC(A + \overline{A}) = A + BC$.

(c) By @eq:dig-de-morgan, $A + BC = \overline{\overline{A} \cdot \overline{BC}}$. One NAND with joined inputs gives $\overline{A}$, a second gives $\overline{BC}$, and a third joins them. That is three gates.
:::

::: answer exr:dig-full-adder
(c) The carries out of the columns, from the lowest, are 0, 1, 1 and 0, and the result is 1101, thirteen.
:::

::: solution exr:dig-full-adder
(a) $S$ is 1 when an odd number of the inputs are 1, and $C_\mathrm{out}$ is 1 when at least two are:

| $A$ | $B$ | $C_\mathrm{in}$ | $S$ | $C_\mathrm{out}$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

(b) The first half adder gives $S_1 = A \oplus B$ and $C_1 = AB$. The second gives $S = S_1 \oplus C_\mathrm{in} = A \oplus B \oplus C_\mathrm{in}$, which is 1 for an odd number of ones, and $C_2 = (A \oplus B)\,C_\mathrm{in}$. The OR gives $C_\mathrm{out} = AB + (A \oplus B)\,C_\mathrm{in}$. This is 1 when both $A$ and $B$ are 1, or when one of them and $C_\mathrm{in}$ are 1: at least two ones, as the table asks.

(c) Column 0: $0 + 1 = 1$, carry 0. Column 1: $1 + 1 = 10$ in binary, so 0, carry 1. Column 2: $1 + 1 + 1 = 11$, so 1, carry 1. Column 3: $0 + 0 + 1 = 1$, carry 0. The result is 1101, and indeed $6 + 7 = 13$.
:::

::: answer exr:dig-nor-latch
(b) $S = R = 1$ is not allowed. (c) Active when high.
:::

::: solution exr:dig-nor-latch
(a) The gates give $Q = \overline{R + \overline{Q}}$ and $\overline{Q} = \overline{S + Q}$. A 1 on $S$ makes $\overline{Q} = 0$ whatever $Q$ is. With $R = 0$, the upper gate then gives $Q = \overline{0 + 0} = 1$, and the ring holds that state when $S$ returns to 0. By the same argument a 1 on $R$ makes $Q = 0$.

(b) $S = 0$, $R = 0$: hold. $S = 1$, $R = 0$: $Q = 1$. $S = 0$, $R = 1$: $Q = 0$. $S = 1$, $R = 1$: both outputs are 0, so they are not opposites, and if both inputs fall together the gates race. That row is not allowed.

(c) A 1 acts and a 0 leaves the latch as it was, so the inputs are active when high. That is why they carry no bar.
:::

::: answer exr:dig-button
(a) 7. (b) 0110.
:::

::: solution exr:dig-button
(a) The pin rises each time the contact opens. Five closings at a press have four openings between them, so the press gives 4 rising edges. The three openings at the release give 3 more. The counter adds 7 for each press.

(b) Ten presses give 70 edges. A counter of four stages wraps at 16, and $70 = 4 \times 16 + 6$, so it reads 0110.

(c) The first closing empties the capacitor at once, and the pin falls to 0. While the contact bounces open, the resistor recharges it with $\tau = \qty{10}{kΩ} \times \qty{1}{\mu F} = \qty{10}{ms}$. In a bounce of $\qty{1}{ms}$ the pin rises only to $\qty{5}{V} \times (1 - \mathrm{e}^{-0.1}) = \qty{0.48}{V}$, far below the upper threshold of the 74HC14. At the release, each bounce closed empties the capacitor again, and only the last opening lets it charge for good. The pin then rises slowly, and the two thresholds turn the slow ramp into one clean edge. The 74HC14 inverts, so its output rises once at each press, and the counter adds one.
:::

::: answer exr:dig-watch
(a) 15. (b) $\qty{32}{Hz}$. (c) 22.
:::

::: solution exr:dig-watch
(a) $32768 = 2^{15}$, so 15 stages give $\qty{1}{Hz}$.

(b) After ten stages the frequency is $\qty{32768}{Hz}/2^{10} = \qty{32}{Hz}$.

(c) $4194304 = 2^{22}$, so 22 stages give $\qty{1}{Hz}$.
:::

::: answer exr:dig-sync-speed
(a) Seven gates. (b) About $\qty{5.5}{MHz}$. (c) About $\qty{11}{MHz}$.
:::

::: solution exr:dig-sync-speed
(a) $T_1 = Q_0$ needs no gate, $T_2$ needs one AND gate, and each later $T_k$ one more, so $T_7$ comes out of six AND gates in a row. The XOR of the last stage adds a seventh gate. The longest path runs from the clock edge through the flip-flop of $Q_0$, six AND gates and one XOR to the input $D_7$.

(b) The period must be at least $\qty{35}{ns} + 7 \times \qty{18}{ns} + \qty{20}{ns} = \qty{181}{ns}$, so the clock can run up to $1/\qty{181}{ns} = \qty{5.5}{MHz}$.

(c) With one AND gate for each $T_k$ the path holds two gates: $\qty{35}{ns} + 2 \times \qty{18}{ns} + \qty{20}{ns} = \qty{91}{ns}$, and the clock can run up to $\qty{11}{MHz}$.
:::

::: answer exr:dig-glitch
(a) 1110, 1100, 1000, then 0000. (c) $\qty{20}{ns}$ each.
:::

::: hint exr:dig-glitch
At each step the lowest bits that are 1 clear one by one, from the bottom up, and then the lowest 0 becomes 1. Ask which states can be 0000 on the way.
:::

::: solution exr:dig-glitch
(a) $Q_0$ falls at $\qty{20}{ns}$: 1110. $Q_1$ falls at $\qty{40}{ns}$: 1100. $Q_2$ falls at $\qty{60}{ns}$: 1000. $Q_3$ falls at $\qty{80}{ns}$: 0000, the true next state.

(b) Take a step from $n$ to $n + 1$. Let $n$ end in $m$ ones, above which stands a 0. The ones clear one by one from the bottom, and then the 0 becomes 1. The bits above that 0 never change. So every state on the way keeps the upper bits of $n$, and it can be 0000 only if those upper bits are all 0. Then $n$ is nothing but its $m$ trailing ones: $n = 2^m - 1$, which is 1, 3, 7 or 15. At the step from 15 the state 0000 is the true one. At the steps from 1, 3 and 7 the outputs pass through 0000 when the last one has cleared and before the 0 above it has risen. No other step can show 0000.

(c) The false 0000 lasts from the fall of the last trailing one to the rise of the next bit, which that fall clocks. That is one delay of a stage, $\qty{20}{ns}$.
:::
