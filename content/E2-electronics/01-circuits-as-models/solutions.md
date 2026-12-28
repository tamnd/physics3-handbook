---
title: Solutions
---

## Check yourself

::: answer chk:ckt-ready
1. $V = IR = 0.012 \times 470 = \qty{5.64}{V}$, and $P = I^2R = 0.012^2 \times 470 = \qty{0.0677}{W}$, about $\qty{68}{mW}$.
2. $I = 9.0/102 = \qty{0.0882}{A}$, and $V = 9.0 - 0.0882 \times 2.0 = \qty{8.82}{V}$.
3. In parallel, $\qty{5.0}{kΩ}$; with the third in series, $\qty{15}{kΩ}$.
4. With no load, $9.0 \times 1.0/3.0 = \qty{3.0}{V}$. With the load, $R_2$ and the load in parallel give $\qty{0.50}{kΩ}$, and the output is $9.0 \times 0.50/2.5 = \qty{1.8}{V}$.
5. In: $2.0 + 0.5 = \qty{2.5}{A}$; out through the third: $\qty{1.2}{A}$. So $\qty{1.3}{A}$ flows out through the fourth wire.
:::

::: answer chk:ckt-parts
1. An ideal voltage source of $\qty{3.0}{V}$. A wire across it would need an infinite current. A real source gives a large current, heats, and leaves the range of the model: its voltage falls, or a fuse or its limit stops the current.
2. $0.0010 \times 4700 = \qty{4.7}{V}$. The open circuit is the larger risk: a current source then raises its voltage as far as it can.
3. The current is $1.40/2.0 = \qty{0.70}{A}$, and $r = (1.58 - 1.40)/0.70 = \qty{0.26}{Ω}$.
4. At $\qty{5.0}{V}$ on the voltage axis and at $5.0/50 = \qty{0.10}{A}$ on the current axis. At $\qty{40}{mA}$ the load has $5.0 - 0.040 \times 50 = \qty{3.0}{V}$.
:::

::: answer chk:ckt-nodes
1. $1/470 = \qty{2.13}{mS}$ and $1/2200 = \qty{0.455}{mS}$. The pair has $\qty{2.58}{mS}$, so $1/0.002582 = \qty{387}{Ω}$.
2. $(V - 5.0)/1 + (V - 2.0)/2 + V/2 = 0$, with $V$ in volts and the resistances in kilohms. Multiply by 2: $4V = 12$, so $V = \qty{3.0}{V}$.
3. In millisiemens, the rows are $(2.1, -0.1)$ and $(-0.1, 2.0901)$. The off-diagonal entries are both $-0.1$, the conductance of the meter, so it is symmetric.
4. About $5.0 \times 0.0010/4 = \qty{1.25}{mV}$.
:::

::: answer chk:ckt-thevenin
1. $V_\mathrm{Th} = \qty{12.0}{V}$ and $R_\mathrm{Th} = 12.0/0.030 = \qty{400}{Ω}$. On $\qty{200}{Ω}$ the voltage is $12.0 \times 200/600 = \qty{4.0}{V}$.
2. $V_\mathrm{Th} = 9.0 \times 1.0/3.0 = \qty{3.0}{V}$, and $R_\mathrm{Th} = 2.0 \times 1.0/3.0 = \qty{0.67}{kΩ}$.
3. A wire draws a current of an ampere or more, near the limit of the battery. The battery and the wire heat, the internal resistance changes while you read, and the battery is far outside the range of its model. Two loads that take a few tens of milliamperes give $R_\mathrm{Th}$ safely.
4. A load of $\qty{0.67}{kΩ}$, equal to $R_\mathrm{Th}$. It takes $3.0^2/(4 \times 667) = \qty{0.0034}{W}$, about $\qty{3.4}{mW}$.
:::

::: answer chk:ckt-norton
1. $I_\mathrm{N} = I_\mathrm{sc} = \qty{15}{mA}$, and $R_\mathrm{N} = \qty{3.0}{V}/\qty{15}{mA} = \qty{200}{Ω}$: a current source of $\qty{15}{mA}$ with $\qty{200}{Ω}$ in parallel.
2. $V_\mathrm{Th} = \qty{4.0}{mA} \times \qty{2.5}{kΩ} = \qty{10}{V}$, in series with $R_\mathrm{Th} = \qty{2.5}{kΩ}$.
3. The currents add to $\qty{3.0}{mA}$, and the resistors in parallel make $3.0 \times 6.0/9.0 = \qty{2.0}{kΩ}$. With no load the whole $\qty{3.0}{mA}$ flows through $\qty{2.0}{kΩ}$, so the voltage is $\qty{6.0}{V}$.
4. A load sees only the voltage and the current at the terminals, and for every load the Norton model gives the same pair as the battery. The heat in the model is inside it, where no load can measure it. The Thévenin model of the same battery gives no heat at all on the shelf, so the heat inside is not something that an equivalent describes.
:::

::: answer chk:ckt-multimeter
1. By the fraction $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in}) = 0.1/10.1$, about 1 %.
2. $\pm(0.005 \times 1.234 + 0.002)\ \mathrm{V} = \pm\qty{0.008}{V}$, so the true voltage is between $\qty{1.226}{V}$ and $\qty{1.242}{V}$.
3. $I = \qty{9.0}{V}/\qty{11}{Ω} = \qty{0.82}{A}$, not the $\qty{0.90}{A}$ without the meter. The burden voltage is $\qty{0.82}{A} \times \qty{1.0}{Ω} = \qty{0.82}{V}$.
4. On DC volts it reads the mean, $\qty{2.0}{V}$. The changing part is $\pm\qty{1.0}{V}$, so the true-rms meter on AC volts reads $\qty{1.0}{V}$.
:::

## Exercises

::: answer exr:ckt-wire-model
(a) $\qty{0.067}{Ω}$. (b) 0.7 % with $\qty{10}{Ω}$, 12 % with $\qty{0.50}{Ω}$.
:::

::: solution exr:ckt-wire-model
(a) $R = \rho L/A = 1.68 \times 10^{-8} \times 1.0/(0.25 \times 10^{-6}) = \qty{0.067}{Ω}$. (b) The current falls in the ratio $R_\mathrm{L}/(R_\mathrm{L} + R)$, so by the fraction $R/(R_\mathrm{L} + R)$: $0.067/10.067 = 0.0067$, and $0.067/0.567 = 0.12$. The model of a perfect wire is good when the resistance of the wire is small next to the rest of the circuit, as with the load of $\qty{10}{Ω}$. With a load of a fraction of an ohm, as a heater or a motor, the wire is part of the circuit.
:::

::: answer exr:ckt-lamp-six-volts
(a) About $\qty{3.7}{V}$ and $\qty{0.23}{A}$. (b) About $\qty{17}{Ω}$. (c) $\qty{12}{V}$.
:::

::: solution exr:ckt-lamp-six-volts
(a) The load line is $V = 6.0 - 10I$, in volts and amperes. Try $V = \qty{3.7}{V}$: the lamp takes $0.30 \times (3.7/6.0)^{0.6} = \qty{0.224}{A}$, and the load line at that current gives $6.0 - 2.24 = \qty{3.76}{V}$, close. A finer search gives $\qty{3.74}{V}$ and $\qty{0.226}{A}$. (b) $3.74/0.226 = \qty{16.5}{Ω}$, less than the $\qty{20}{Ω}$ of the rated point, because the filament is cooler. (c) At the rated point the lamp has $\qty{6.0}{V}$ and $\qty{0.30}{A}$, so the source needs $6.0 + 0.30 \times 20 = \qty{12}{V}$.
:::

::: answer exr:ckt-battery-hours
(a) About $\qty{22}{h}$ at $\qty{25}{mA}$ and $\qty{60}{h}$ at $\qty{10}{mA}$. (b) $\qty{44}{h}$, too short.
:::

::: solution exr:ckt-battery-hours
(a) $560/25 = \qty{22.4}{h}$ and $600/10 = \qty{60}{h}$. (b) At $\qty{50}{mA}$ the battery runs $440/50 = \qty{8.8}{h}$, and five times that is $\qty{44}{h}$. Scaling assumes that the battery holds a fixed charge, but it gives more charge at a smaller current, so the true time at $\qty{10}{mA}$ is longer.
:::

::: answer exr:ckt-two-node
(b) $V_1 = \qty{4.75}{V}$, $V_2 = \qty{2.88}{V}$.
:::

::: solution exr:ckt-two-node
(a) Node 1 has $\qty{1.0}{mS}$ to the source, $\qty{0.5}{mS}$ to the reference node and $\qty{1.0}{mS}$ to node 2: $G_{11} = 2.5$. Node 2 has $\qty{1.0}{mS}$ to node 1 and $\qty{1.0}{mS}$ to the reference node: $G_{22} = 2$. Off the diagonal, $-1$. The source currents are $9.0 \times 1.0 = \qty{9.0}{mA}$ into node 1 and $\qty{1.0}{mA}$ into node 2. (b) The rows are $2.5V_1 - V_2 = 9$ and $-V_1 + 2V_2 = 1$, in volts. The second gives $V_1 = 2V_2 - 1$; the first then gives $4V_2 = 11.5$, so $V_2 = \qty{2.875}{V}$ and $V_1 = \qty{4.75}{V}$. (c) The source of $\qty{9.0}{V}$ by itself, with the current source open: the rows have $(9, 0)$ on the right, and give $\qty{4.5}{V}$ and $\qty{2.25}{V}$. The current source by itself, with the voltage source a wire: the rows have $(0, 1)$ on the right, and give $\qty{0.25}{V}$ and $\qty{0.625}{V}$. The sums are $4.5 + 0.25 = \qty{4.75}{V}$ and $2.25 + 0.625 = \qty{2.875}{V}$.
:::

::: answer exr:ckt-bridge-balance
(a) $\qty{1.03}{kΩ}$. (b) $\qty{36}{mV}$, with $a$ the higher.
:::

::: solution exr:ckt-bridge-balance
(a) The balance needs $R_1/R_2 = R_3/R_4$, so $R_4 = R_3R_2/R_1 = 470 \times 2.2/1.0 = \qty{1034}{Ω}$. (b) $V_\mathrm{a} = 5.0 \times 2.2/3.2 = \qty{3.4375}{V}$ and $V_\mathrm{b} = 5.0 \times 1.00/1.47 = \qty{3.401}{V}$. The meter reads $\qty{36}{mV}$, with $a$ above $b$.
:::

::: answer exr:ckt-thevenin-network
$V_\mathrm{Th} = \qty{2.88}{V}$, $R_\mathrm{Th} = \qty{0.625}{kΩ}$; $\qty{1.77}{V}$ with the load.
:::

::: solution exr:ckt-thevenin-network
The open-circuit voltage is the $V_2$ of @exr:ckt-two-node, $\qty{2.875}{V}$. With the sources set to zero, the voltage source is a wire and the current source is open. From node 2, the resistor of $\qty{1.0}{kΩ}$ to the reference node is in parallel with $\qty{1.0}{kΩ}$ in series with the pair of $\qty{1.0}{kΩ}$ and $\qty{2.0}{kΩ}$ in parallel, which is $\qty{0.667}{kΩ}$. So $R_\mathrm{Th} = 1.0 \times 1.667/2.667 = \qty{0.625}{kΩ}$. The second way: a wire from node 2 to the reference node makes $V_2 = 0$, so node 1 has $2.5V_1 = 9$, $V_1 = \qty{3.6}{V}$. The wire carries $\qty{3.6}{mA}$ from node 1 and the $\qty{1.0}{mA}$ of the current source: $I_\mathrm{sc} = \qty{4.6}{mA}$, and $2.875/4.6 = \qty{0.625}{kΩ}$. With the load, $2.875 \times 1.0/1.625 = \qty{1.77}{V}$.
:::

::: answer exr:ckt-charger
(a) $\qty{5.15}{V}$ in series with $\qty{0.20}{Ω}$. (b) About $\qty{26}{A}$. (c) The model holds only up to about $\qty{2}{A}$.
:::

::: solution exr:ckt-charger
(a) $V_\mathrm{Th} = \qty{5.15}{V}$, and $R_\mathrm{Th} = (5.15 - 4.95)/1.0 = \qty{0.20}{Ω}$. (b) $I_\mathrm{sc} = 5.15/0.20 \approx \qty{26}{A}$. (c) The charger is not a network of batteries and resistors: a circuit inside it holds the voltage and then the current. So the straight line of the model holds over the range of currents in which the charger works as a voltage source, up to about $\qty{2}{A}$. Beyond that it acts more like a current source, and the model of (a) says nothing about it.
:::

::: answer exr:ckt-box-loads
(a) $\qty{0.50}{kΩ}$. (b) $\qty{2.9}{V}$. (c) $\qty{12}{mA}$.
:::

::: solution exr:ckt-box-loads
(a) Half of $V_\mathrm{Th}$ falls across the load when the load equals $R_\mathrm{Th}$, $\qty{0.50}{kΩ}$. (b) $6.0 \times 0.47/0.97 = \qty{2.9}{V}$. (c) $I_\mathrm{sc} = 6.0/0.50 = \qty{12}{mA}$.
:::

::: answer exr:ckt-norton-source
(a) $\qty{10}{V}$ in series with $\qty{2.0}{kΩ}$. (b) $\qty{6.0}{V}$. (c) $\qty{4.0}{mA}$.
:::

::: solution exr:ckt-norton-source
(a) $V_\mathrm{Th} = I_\mathrm{N}R_\mathrm{N} = \qty{5.0}{mA} \times \qty{2.0}{kΩ} = \qty{10}{V}$, and $R_\mathrm{Th} = R_\mathrm{N} = \qty{2.0}{kΩ}$. (b) The divider of $R_\mathrm{Th}$ and the load gives $\qty{10}{V} \times 3.0/5.0 = \qty{6.0}{V}$. (c) The current of the source splits between $R_\mathrm{N}$ and the load in inverse proportion to their resistances: the load takes $\qty{5.0}{mA} \times 2.0/2.5 = \qty{4.0}{mA}$. The Thévenin form gives the same, $\qty{10}{V}/\qty{2.5}{kΩ} = \qty{4.0}{mA}$.
:::

::: answer exr:ckt-transform-ladder
(a) $V_\mathrm{Th} = \qty{3.5}{V}$, $R_\mathrm{Th} = \qty{1.0}{kΩ}$. (b) $V_b = \qty{3.5}{V}$. (c) $\qty{1.75}{V}$.
:::

::: solution exr:ckt-transform-ladder
(a) The source of $\qty{10}{V}$ behind $\qty{2.0}{kΩ}$ is $\qty{5.0}{mA}$ beside $\qty{2.0}{kΩ}$. With the $\qty{2.0}{kΩ}$ of node $a$ in parallel, that is $\qty{5.0}{mA}$ beside $\qty{1.0}{kΩ}$, or $\qty{5.0}{V}$ behind $\qty{1.0}{kΩ}$. The $\qty{1.0}{kΩ}$ between the nodes is in series: $\qty{5.0}{V}$ behind $\qty{2.0}{kΩ}$, or $\qty{2.5}{mA}$ beside $\qty{2.0}{kΩ}$. At node $b$ the current source adds $\qty{1.0}{mA}$ and the $\qty{2.0}{kΩ}$ there goes in parallel: $\qty{3.5}{mA}$ beside $\qty{1.0}{kΩ}$, which is $V_\mathrm{Th} = \qty{3.5}{V}$ behind $R_\mathrm{Th} = \qty{1.0}{kΩ}$.

(b) In kilohms, milliamperes and volts, the junction rule at $a$ is $(V_a - 10)/2 + V_a/2 + (V_a - V_b)/1 = 0$, or $2V_a - V_b = 5$, and at $b$ it is $(V_b - V_a)/1 + V_b/2 = 1$, or $-V_a + 1.5V_b = 1$. The first gives $V_a = (5 + V_b)/2$, and the second then gives $V_b = \qty{3.5}{V}$, with $V_a = \qty{4.25}{V}$.

(c) The load and $R_\mathrm{Th}$ make a divider: $\qty{3.5}{V} \times 1.0/2.0 = \qty{1.75}{V}$.
:::

::: answer exr:ckt-photodiode
(a) $\qty{0.50}{V}$; the $\qty{100}{MΩ}$ raises it by about 0.1 %. (b) About $\qty{50}{V}$, more than the $\qty{5.0}{V}$ of the source; the model holds up to about $\qty{100}{kΩ}$. (c) $\qty{2.34}{V}$, 0.5 % low.
:::

::: solution exr:ckt-photodiode
(a) The $\qty{50}{\mu A}$ of the current source flows on through $R$, and the signal is $\qty{50}{\mu A} \times \qty{10}{kΩ} = \qty{0.50}{V}$. The $\qty{100}{MΩ}$ has the voltage of the source less the signal across it, about $\qty{4.5}{V}$, so it carries $\qty{4.5}{V}/\qty{100}{MΩ} = \qty{0.045}{\mu A}$. That current goes the same way as the current of the source, through the diode from its cathode to its anode and on through $R$, so the signal grows by 0.09 %, about 0.1 %. It flows in the dark too, and it is a part of the dark current of a photodiode.

(b) The model gives $\qty{50}{\mu A} \times \qty{1.0}{MΩ} = \qty{50}{V}$ across $R$. The source has only $\qty{5.0}{V}$, and the voltages round the loop must add up to it, so the diode would need $\qty{45}{V}$ in the forward direction. The model holds only while the diode keeps a voltage in the reverse direction, that is while the signal stays below $\qty{5.0}{V}$: $R$ below $\qty{5.0}{V}/\qty{50}{\mu A} = \qty{100}{kΩ}$. Beyond that the current falls, and the photodiode is no longer a current source.

(c) Leave out the small current of (a). Without the meter the signal is $\qty{50}{\mu A} \times \qty{47}{kΩ} = \qty{2.35}{V}$. The meter puts $\qty{10}{MΩ}$ in parallel with $R$, which makes $\qty{46.8}{kΩ}$, and the reading is $\qty{2.34}{V}$, low by $47/10047 \approx 0.5\,\%$. For a current source the loading error is set by the ratio $R/R_\mathrm{in}$, since $R$ is the resistance that the meter sees.
:::

::: answer exr:ckt-meter-series
$V_\mathrm{Th} = \qty{5.00}{V}$ and $R_\mathrm{Th} = \qty{0.50}{MΩ}$; with no meter the voltage is $\qty{5.00}{V}$.
:::

::: solution exr:ckt-meter-series
By @eq:ckt-meter-reading the two readings are $V_1 = V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in})$ and $V_2 = V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_x + R_\mathrm{in})$, with $R_x = \qty{10.0}{MΩ}$. Take the inverse of each and subtract: $1/V_2 - 1/V_1 = R_x/(V_\mathrm{Th}R_\mathrm{in})$. Here $1/2.439 - 1/4.762 = \qty{0.2000}{V^{-1}}$ and $R_x/R_\mathrm{in} = 1$, so $V_\mathrm{Th} = \qty{5.00}{V}$. Then $R_\mathrm{Th} = R_\mathrm{in}(V_\mathrm{Th}/V_1 - 1) = \qty{10.0}{MΩ} \times 0.050 = \qty{0.50}{MΩ}$. These are the divider and the meter of @ex:ckt-meter-divider, found without knowing the divider.
:::

::: answer exr:ckt-meter-choice
(a) $\qty{1.67}{V}$. (b) $\qty{0.67}{V}$. (c) About $\qty{200}{MΩ}$ or more.
:::

::: solution exr:ckt-meter-choice
(a) $\qty{2.00}{V} \times 10/12 = \qty{1.67}{V}$, 17 % low. (b) $\qty{2.00}{V} \times 1.0/3.0 = \qty{0.67}{V}$, a third of the true voltage. (c) The reading is low by $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in})$, which is 1 % for $R_\mathrm{in} = 99R_\mathrm{Th} = \qty{198}{MΩ}$. A source this weak needs a buffer, an amplifier whose input resistance is thousands of megohms, as in Chapter 5.
:::

::: answer exr:ckt-ammeter
(a) $\qty{199}{mA}$. (b) $\qty{191}{mA}$, and $\qty{0.19}{V}$. (c) $\qty{199}{mA}$. (d) $\qty{199}{mA}$.
:::

::: solution exr:ckt-ammeter
(a) $I = \qty{4.5}{V}/(\qty{0.60}{Ω} + \qty{22}{Ω}) = \qty{199}{mA}$. (b) With the meter the loop has $\qty{23.6}{Ω}$, so the reading is $\qty{4.5}{V}/\qty{23.6}{Ω} = \qty{191}{mA}$, 4 % low. The burden voltage is $\qty{191}{mA} \times \qty{1.0}{Ω} = \qty{0.19}{V}$. (c) Seen from the break, the rest of the loop has $R_\mathrm{Th} = \qty{22.6}{Ω}$, so $I = \qty{191}{mA} \times (1 + 1.0/22.6) = \qty{199}{mA}$. (d) $\qty{4.38}{V}/\qty{22}{Ω} = \qty{199}{mA}$. The voltmeter takes $\qty{0.4}{\mu A}$ and changes nothing, while the ammeter took 4 % of the current away. The value of the resistor must be known, so measure it first on the ohms range.
:::

::: answer exr:ckt-accuracy
(a) $\pm\qty{0.07}{V}$. (b) $\pm\qty{0.0028}{V}$ (1.8 %) on the range of $\qty{6.000}{V}$, and $\pm\qty{0.0010}{V}$ (0.6 %) on the range of $\qty{600.0}{mV}$; use the second.
:::

::: solution exr:ckt-accuracy
(a) $0.005 \times \qty{9.36}{V} = \qty{0.047}{V}$, and two counts of $\qty{0.01}{V}$ are $\qty{0.02}{V}$, so $\pm\qty{0.07}{V}$. (b) On the range of $\qty{6.000}{V}$ the meter shows $\qty{0.152}{V}$, good to $\pm(0.00076 + 0.002)\ \mathrm{V} = \pm\qty{0.0028}{V}$, or 1.8 %. On the range of $\qty{600.0}{mV}$ it shows $\qty{152.0}{mV}$, good to $\pm(0.76 + 0.2)\ \mathrm{mV} = \pm\qty{0.96}{mV}$, or 0.6 %. The lower range is three times better, because the two counts are a smaller step there.
:::

::: answer exr:ckt-four-wire-leads
(a) Only that it is less than about $\qty{0.5}{Ω}$. (b) The current falls a little, from $\qty{184}{mA}$ to about $\qty{180}{mA}$; $R_x$ does not change.
:::

::: solution exr:ckt-four-wire-leads
(a) The difference is $\qty{0.1}{Ω}$, but each reading is good only to $\pm(0.009 \times 0.3 + 0.2)\ \Omega \approx \pm\qty{0.2}{Ω}$, so the difference is $(0.1 \pm 0.4)\ \Omega$. That says only that the wire has less than about $\qty{0.5}{Ω}$, and the true $\qty{0.067}{Ω}$ is not seen. (b) The clips add $\qty{1.0}{Ω}$ to the loop, and the current falls from $9.40/51.07$ to $9.40/52.07$ amperes, about $\qty{180}{mA}$. The voltage across the wire falls in the same ratio. But the current is measured, from the voltage across the $\qty{47}{Ω}$ resistor, and the voltmeter on the wire is joined inside the clips. So both readings fall together, and their ratio $R_x$ stays $\qty{0.067}{Ω}$. That is the point of the method.
:::

::: answer exr:ckt-square-wave
(a) $\qty{1.25}{V}$. (b) $\qty{2.17}{V}$. (c) $\qty{2.50}{V}$, and $\qty{6.25}{mW}$. (d) $\qty{2.08}{V}$.
:::

::: solution exr:ckt-square-wave
(a) The mean is $\qty{5.0}{V} \times 1/4 = \qty{1.25}{V}$. (b) The changing part is $\qty{3.75}{V}$ for a quarter of the time and $-\qty{1.25}{V}$ for the rest. Its mean square is $(3.75^2 \times 1 + 1.25^2 \times 3)/4 = \qty{4.69}{V^2}$, and its rms is $\qty{2.17}{V}$. (c) The mean square of the whole wave is $5.0^2/4 = \qty{6.25}{V^2}$, so the rms is $\qty{2.50}{V}$, and the power in $\qty{1.0}{kΩ}$ is $\qty{6.25}{V^2}/\qty{1.0}{kΩ} = \qty{6.25}{mW}$. Check: $1.25^2 + 4.69 = 6.25$: the square of the mean and the mean square of the changing part add. (d) The mean size of the changing part is $(3.75 \times 1 + 1.25 \times 3)/4 = \qty{1.875}{V}$, and $1.11 \times \qty{1.875}{V} = \qty{2.08}{V}$, 4 % below the true-rms reading. The frequency of $\qty{100}{Hz}$ is inside the range of $\qty{45}{Hz}$ to $\qty{500}{Hz}$ of the meter.
:::

::: answer exr:ckt-lab-two-points
(a) $\mathcal{E} = \qty{9.40}{V}$, $r = \qty{4.02}{Ω}$. (b) $r = \qty{4.3}{Ω}$, but it can be off by about $\qty{1}{Ω}$; the value from (a) by less than $\qty{0.1}{Ω}$. (c) $\qty{2.35}{A}$.
:::

::: solution exr:ckt-lab-two-points
(a) The open reading is $\mathcal{E} = \qty{9.40}{V}$. With $\qty{47}{Ω}$ the current is $\qty{8.66}{V}/\qty{47}{Ω} = \qty{184}{mA}$, so $r = (9.40 - 8.66)\ \mathrm{V}/\qty{0.184}{A} = \qty{4.02}{Ω}$. (b) With $\qty{1.0}{kΩ}$, $r = \qty{1000}{Ω} \times (9.40 - 9.36)/9.36 = \qty{4.3}{Ω}$. The drop of $\qty{0.04}{V}$ is only four steps of the meter. If each reading is off by one step in opposite ways, the drop is $\qty{0.03}{V}$ or $\qty{0.05}{V}$, which gives $r$ from $\qty{3.2}{Ω}$ to $\qty{5.3}{Ω}$. In (a) the drop is $\qty{0.74}{V}$, and two steps change $r$ by 3 %, about $\qty{0.1}{Ω}$. The heavy loads carry the information on $r$. (c) $I_\mathrm{sc} = \qty{9.40}{V}/\qty{4.0}{Ω} = \qty{2.35}{A}$. A wire across the battery would draw this or more, heat the battery and the wire, and change $r$ while you read; the model is not tested out there, and the battery can be damaged.
:::

::: answer exr:ckt-lab-box-inside
(a) $V_\mathrm{Th} = \qty{6.454}{V}$, $R_\mathrm{Th} = \qty{689}{Ω}$, the same as from the two loads. (b) $\qty{0.41}{V}$. (c) $V_\mathrm{Th}$ falls to $\qty{6.42}{V}$ and $R_\mathrm{Th}$ grows to $\qty{697}{Ω}$, about 1 %.
:::

::: solution exr:ckt-lab-box-inside
(a) With nothing joined, the battery drives $9.40/3204$ amperes round the loop of $\qty{4.0}{Ω}$, $\qty{1.0}{kΩ}$ and $\qty{2.2}{kΩ}$, and the voltage across the $\qty{2.2}{kΩ}$ resistor is $V_\mathrm{Th} = 9.40 \times 2200/3204 = \qty{6.454}{V}$. With the battery made a wire, its $\qty{4.0}{Ω}$ stays, and the terminals see $\qty{1004}{Ω}$ in parallel with $\qty{2200}{Ω}$: $R_\mathrm{Th} = \qty{689}{Ω}$. The two loads of the sample gave $\qty{6.454}{V}$ and $\qty{689}{Ω}$. (b) $\qty{6.454}{V} \times 47/736 = \qty{0.41}{V}$. (c) $V_\mathrm{Th} = 9.40 \times 2200/3220 = \qty{6.42}{V}$ and $R_\mathrm{Th} = 1020 \times 2200/3220\ \Omega = \qty{697}{Ω}$. The resistors of the box are much larger than the $r$ of the battery, so the box hides the state of its battery well.
:::

::: answer exr:ckt-efficiency
(a) $\qty{5.5}{W}$, 50 %. (b) $\qty{0.82}{W}$, 96 %. (c) The load of $\qty{4.0}{Ω}$, by a factor of 1.9.
:::

::: solution exr:ckt-efficiency
(a) The current is $\qty{9.40}{V}/\qty{8.0}{Ω} = \qty{1.175}{A}$, and the load takes $(\qty{1.175}{A})^2 \times \qty{4.0}{Ω} = \qty{5.5}{W}$. The same power heats $r$, so half of the power reaches the load. (b) The current is $\qty{9.40}{V}/\qty{104}{Ω} = \qty{90.4}{mA}$, and the load takes $\qty{0.82}{W}$. The fraction is $R/(R + r) = 100/104 = 96\,\%$. (c) For each joule in the load the battery gives $1/0.50 = \qty{2.0}{J}$ with $\qty{4.0}{Ω}$ and $1/0.96 = \qty{1.04}{J}$ with $\qty{100}{Ω}$: a factor of 1.9. In fact the factor is larger, because a battery holds less charge at a large current (@fig:ckt-capacity), and $\qty{1.2}{A}$ is far outside the range of the model.
:::
