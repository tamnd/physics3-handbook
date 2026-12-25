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
