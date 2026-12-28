---
title: "Lab: the curve of a diode"
---

The curves of this chapter came from data sheets. In this lab you measure two of them yourself, the forward curves of a 1N4148 and of a red LED. They run from a few microamperes to about two milliamperes. The board of the maker kit makes a voltage that you can set, and it reads the voltages on both sides of a resistor. A plot on a log scale of current then gives the ideality factor $n$ of each diode, as in @sec:dio-shockley.

::: lab lab:dio-iv (The curves of a 1N4148 and of a red LED) {kind=home kit=maker}
*Goal.* Measure the forward curves of a 1N4148 and of a red LED from about $\qty{3}{\mu A}$ to $\qty{2}{mA}$. Plot them on a log scale of current, fit the law of @eq:dio-shockley to each, and find $n$ and $I_\mathrm{S}$ with their uncertainties.

*Kit.* The microcontroller board of the maker kit (an Arduino Uno or a compatible board) with its USB cable and a computer. A breadboard and jumper wires. Two resistors of $\qty{1.0}{kΩ}$ and one of $\qty{10}{kΩ}$. An electrolytic capacitor of $\qty{100}{\mu F}$ for at least $\qty{10}{V}$. A 1N4148 and a red LED, as the TLDR5800. The multimeter of the maker kit. You write the short program for the board yourself: the method lists its steps.

*Before you build: the lab in thought.* Take each step with real numbers.

1. *The source.* The board has no output of a steady voltage between $\qty{0}{V}$ and $\qty{5}{V}$. Pin 9 gives a square wave between $\qty{0}{V}$ and $\qty{5}{V}$ at $\qty{490}{Hz}$. The command `analogWrite(9, d)` keeps it high for the fraction $d/255$ of each period, so its mean is $d/255$ of the supply. A filter of $\qty{1.0}{kΩ}$ and $\qty{100}{\mu F}$, with $RC = \qty{0.1}{s}$, keeps the mean and smooths the rest. The ripple is largest at $d = 128$. Then the wave swings $\qty{2.5}{V}$ about its mean and drives $\qty{2.5}{mA}$ into the capacitor for half a period, $\qty{1.0}{ms}$. That changes its voltage by $\qty{2.5}{mA} \times \qty{1.0}{ms}/\qty{100}{\mu F} = \qty{25}{mV}$ from peak to peak.
2. *The current.* Why not work out the voltage at the node A from $d$? The supply of the board is not exactly $\qty{5}{V}$, and the resistor of the filter takes a part of the voltage once a current flows. So the input A0 reads A, the input A1 reads the diode at D, and $I = (V_\mathrm{A} - V_\mathrm{D})/R$ (@fig:dio-lab-setup). Neither the filter nor the leak of its capacitor enters this. With $R = \qty{10}{kΩ}$ and the pin always high, the 1N4148 gets $(\qty{4.95}{V} - \qty{0.5}{V})/\qty{11}{kΩ} = \qty{0.40}{mA}$. With $R = \qty{1.0}{kΩ}$ it gets up to $\qty{2.2}{mA}$, and the LED up to $\qty{1.6}{mA}$. A pin of the board gives this with ease.
3. *The resolution.* An input turns a voltage from zero to the supply into a whole number from 0 to 1023. With the supply at $\qty{4.95}{V}$ one step is $\qty{4.95}{V}/1024 = \qty{4.83}{mV}$. Keep only readings with $V_\mathrm{A} - V_\mathrm{D}$ of at least $\qty{20}{mV}$, four steps: with $\qty{10}{kΩ}$ that is $\qty{2}{\mu A}$. Each input has a noise of a step or so, and the mean of 100 readings is good to a millivolt or two.
4. *The time.* After each change of $d$ the filter must settle, with a time constant of $\qty{0.1}{s}$ at most. A wait of $\qty{1}{s}$, ten time constants, leaves less than $10^{-4}$ of the change. Reading A0 and A1 in turn 100 times takes about $\qty{22}{ms}$, eleven periods of the square wave, so the ripple averages out. The inputs want a source of less than $\qty{10}{kΩ}$. At $\qty{3}{\mu A}$ the diode, about $\qty{17}{kΩ}$ for small changes, in parallel with $R$ gives $\qty{6}{kΩ}$.
5. *The heat.* At $\qty{2}{mA}$ the 1N4148 takes $\qty{1.3}{mW}$, and its junction warms by $\qty{1.3}{mW} \times \qty{350}{K/W} = \qty{0.5}{K}$. That lowers its voltage by about $\qty{1}{mV}$ (@sec:dio-shockley). The LED takes $\qty{2.5}{mW}$ at $\qty{1.5}{mA}$, also a small effect.
6. *The room.* The temperature enters the fit through $V_\mathrm{T}$, and $n$ is in proportion to $1/T$. An error of $\qty{2}{K}$ in the temperature of the room is 0.7 percent in $n$.

*Set-up.*

1. Join the board to the computer. Measure the voltage of the pin marked 5V against GND with the multimeter, and write it down as $V_\mathrm{ref}$. Measure the three resistors too.
2. Unplug the board. Build the circuit of @fig:dio-lab-setup with $R = \qty{10}{kΩ}$ and the 1N4148. Its band, the cathode, goes to GND. The negative lead of the capacitor, the shorter one, also goes to GND.
3. Plug the board in and load your program.

::: figure fig:dio-lab-setup {fig=e2-03-lab-setup width=0.8}
The circuit of @lab:dio-iv. Pin 9 gives a square wave; the filter of $\qty{1.0}{kΩ}$ and $\qty{100}{\mu F}$ turns it into a steady voltage at the node A, which the input A0 reads. The resistor $R$, first $\qty{10}{kΩ}$ and then $\qty{1.0}{kΩ}$, carries the current to the diode at D, which the input A1 reads. The diode is a 1N4148 or a red LED, with its cathode at GND.
:::

*Method.* The program does the steps below once for each run.

1. For $d$ from 0 to 255 in steps of 5, it calls `analogWrite(9, d)` and waits $\qty{1}{s}$.
2. It reads A0 and A1 in turn 100 times and adds up the readings of each.
3. It sends a line to the computer with $d$ and the two means, in steps of the input.

A run takes about a minute. Do four runs: the 1N4148 with $\qty{10}{kΩ}$ and with $\qty{1.0}{kΩ}$, then the LED with each. Unplug the board before each change. On the runs with $\qty{1.0}{kΩ}$ you may see the LED glow faintly.

*Analysis.*

1. Turn each mean $N$ into a voltage, $V = N \times V_\mathrm{ref}/1024$. Find $I = (V_\mathrm{A} - V_\mathrm{D})/R$ with your measured $R$. Drop the lines with $V_\mathrm{A} - V_\mathrm{D} < \qty{20}{mV}$.
2. Plot $\ln(I/\qty{1}{A})$ against $V_\mathrm{D}$ for each diode. Do the points of the two values of $R$ join up?
3. Fit a straight line $\ln(I/\qty{1}{A}) = a + bV_\mathrm{D}$ to each diode. By @eq:dio-voltage, $n = 1/(bV_\mathrm{T})$ and $I_\mathrm{S} = \mathrm{e}^{a} \times \qty{1}{A}$, with $V_\mathrm{T}$ at the temperature of your room.
4. Find the uncertainty of $n$. Combine the standard error of the slope with the error of $V_\mathrm{ref}$ and of the temperature. An error of $V_\mathrm{ref}$ scales every voltage, and so $n$, by the same fraction. An error of $R$ only shifts $\ln I$ and changes $I_\mathrm{S}$, not $n$.

*A sample record.* The tables are simulated, not measured. They come from the model of the 1N4148 in @sec:dio-shockley and from a model of the red LED with $n = 1.9$, at $\qty{25}{°C}$ and $V_\mathrm{ref} = \qty{4.95}{V}$. A noise of $\qty{1.5}{mV}$ is added to each mean. They show seven of the lines of each diode. Your record will differ, and finding why is part of the lab.

| 1N4148: $R$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{A}$ (V) | 0.344 | 0.474 | 0.731 | 1.495 | 0.848 | 1.612 | 2.649 |
| $V_\mathrm{D}$ (V) | 0.311 | 0.376 | 0.429 | 0.494 | 0.548 | 0.613 | 0.650 |
| $I$ ($\mu$A) | 3.3 | 9.8 | 30.2 | 100.1 | 300 | 999 | 1999 |

| Red LED: $R$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{A}$ (V) | 1.400 | 1.529 | 1.781 | 2.542 | 1.895 | 2.655 | 3.174 |
| $V_\mathrm{D}$ (V) | 1.370 | 1.433 | 1.481 | 1.542 | 1.594 | 1.654 | 1.675 |
| $I$ ($\mu$A) | 3.0 | 9.6 | 30.0 | 100.0 | 301 | 1001 | 1499 |

::: figure fig:dio-lab-fit {fig=e2-03-lab-fit width=0.8}
The simulated record of @lab:dio-iv on a log scale of current: the 1N4148 (dots) and the red LED (open dots), each with the straight line fitted to it. The lines are nearly parallel, with $n = 2.04$ and $n = 1.89$, and lie about $\qty{1.05}{V}$ apart.
:::

The points of each diode lie on a straight line over almost three factors of ten (@fig:dio-lab-fit), and the two runs join up. The fit gives $n = 2.04$ for the 1N4148, with a standard error of $0.02$. The multimeter reads the supply to about 0.5 percent and the room is known to $\qty{2}{K}$, so $n = 2.04 \pm 0.03$, and $I_\mathrm{S} = \qty{8.2}{nA}$. That agrees with the $n = 2.0$ fitted to the data sheet in @sec:dio-shockley. The $I_\mathrm{S}$ differs from its $\qty{6.8}{nA}$ by a fifth, but in voltage that is only $nV_\mathrm{T}\ln 1.2 = \qty{10}{mV}$. The fit also gives $\qty{0.73}{V}$ at $\qty{10}{mA}$, the value of the data sheet, outside the range of the record.

The red LED gives $n = 1.89 \pm 0.02$ and $I_\mathrm{S} = \qty{1.7e-18}{A}$. Its line lies $\qty{1.05}{V}$ to the right of that of the 1N4148, so its $I_\mathrm{S}$ is smaller by a factor of about $5 \times 10^{9}$. Its fit gives $\qty{1.80}{V}$ at $\qty{20}{mA}$, the typical value of the data sheet.

*Your record.* Make the tables and the plot of your two diodes. Give $n$ and $I_\mathrm{S}$ of each, with the uncertainty of $n$. Use your fit to find the voltage of each diode at $\qty{10}{mA}$ and at $\qty{20}{mA}$, and compare them with the data sheets [@vishay2024diode; @vishay2015redled]. Last, warm the 1N4148 between two fingers, then run again at $\qty{1.0}{kΩ}$ and $d = 255$. By how much does its voltage fall, and what temperature does that give by @fig:dio-temperature?

::: safety
Use only $\qty{9}{V}$ DC or less, from a battery or from USB, never the mains: this is the rule for every lab of this volume. In this lab the only source is the $\qty{5}{V}$ that the board takes from the USB port of the computer. Never join an LED or a diode straight from a pin or from the 5V pin to GND without a resistor. An LED on $\qty{5}{V}$ with no resistor takes far more than its limit (@sec:dio-zener-led), and it can damage the pin as well. Put the electrolytic capacitor in with its negative lead at GND. Unplug the board before you change the circuit.
:::
:::
