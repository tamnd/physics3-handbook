---
title: "Lab: the discharge of a capacitor"
---

The capacitor of this lab loses most of its voltage in two seconds. That is too fast to write down from a meter, but slow for a microcontroller board. One pin of the board charges the capacitor through the resistor and then discharges it. An analog input records the voltage many times each second. A plot of the logarithm of the voltage against the time is a straight line, and its slope gives $RC$.

::: lab lab:cur-rc-discharge (The time constant of an RC circuit) {kind=home kit=maker}
*Goal.* Record the discharge of a capacitor through a resistor, test that it is exponential, and measure its time constant and the capacitance.

*Kit.* The microcontroller board of the maker kit (an Arduino Uno or a compatible board) with its USB cable and a computer. A breadboard and jumper wires. A resistor of $\qty{10}{kΩ}$. An electrolytic capacitor of $\qty{100}{\mu F}$ for at least $\qty{10}{V}$. The multimeter of the maker kit. The program for the board is the sketch `labs/E1/rc-discharge/rc-discharge.ino` of this book. There is no version of this lab for the phone kit; the sample record below can take its place.

*Set-up.* @fig:cur-rc-lab shows the circuit.

1. Measure the resistor with the multimeter on its Ω range, and write down $R$.
2. Find the negative lead of the capacitor: it is the shorter lead, and a stripe with minus signs on the case is beside it. Put the capacitor in the breadboard, and join its negative lead to a pin marked GND on the board.
3. Join the resistor from pin 7 of the board to the positive lead of the capacitor.
4. Join the positive lead of the capacitor to the analog input A0.
5. Join the board to the computer, load the sketch, and open the serial monitor at 115200 baud.

::: figure fig:cur-rc-lab {fig=e1-06-rc-lab width=1}
The circuit of the lab. Pin 7 of the board gives $\qty{5}{V}$ or $\qty{0}{V}$. Through the resistor $R = \qty{10}{kΩ}$ it charges or discharges the capacitor $C = \qty{100}{\mu F}$, whose negative lead goes to GND. The input A0 reads the voltage of the capacitor. The stripe on the case of the capacitor marks its negative lead.
:::

*Method.* The sketch does the steps below once each time you press the reset button of the board.

1. It sets pin 7 to $\qty{5}{V}$ and waits $\qty{10}{s}$, about ten time constants, so that the capacitor charges fully.
2. It sets pin 7 to $\qty{0}{V}$. The capacitor now discharges through $R$ into the pin.
3. Every $\qty{50}{ms}$ for $\qty{5}{s}$ it reads A0 and sends the time in seconds and the reading to the computer, one line for each reading.

Copy the lines from the serial monitor into a spreadsheet. The reading $N$ is a whole number from 0 to 1023, and the voltage is $V = N \times \qty{5.00}{V}/1023$. Do three runs.

*Analysis.*

1. Plot $V$ against $t$. Does it look like @eq:cur-rc-discharge?
2. Plot $\ln(V/\qty{1}{V})$ against $t$, for the readings with $N \ge 50$. A small reading has a large relative error, because one step of the input is $\qty{4.9}{mV}$: at $N = 50$ it is 2 % of the reading.
3. Fit a straight line. Its slope is $-1/RC$, by @eq:cur-rc-discharge. Find $RC$, and the capacitance $C = RC/R$ with your measured $R$.
4. The scale factor $\qty{5.00}{V}/1023$ is not exact, because the input compares the voltage with the supply of the board, which is often a little less than $\qty{5}{V}$. Why does this error not change the slope of the line?

*A sample record.* The table shows part of a record. It is computed from @eq:cur-rc-discharge with $RC = \qty{1.07}{s}$, and each reading is then rounded to a whole number with a random error of about one step.

| $t$ (s) | 0.0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 | 3.5 | 4.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $N$ | 1023 | 641 | 402 | 251 | 157 | 100 | 62 | 41 | 24 |
| $V$ (V) | 5.000 | 3.133 | 1.965 | 1.227 | 0.767 | 0.489 | 0.303 | 0.200 | 0.117 |
| $\ln(V/\qty{1}{V})$ | 1.609 | 1.142 | 0.675 | 0.204 | -0.265 | -0.716 | -1.194 | -1.607 | -2.143 |

The voltage falls by about the same factor, 1.6, in each half second, so the discharge is exponential. A straight line through the 66 readings with $N \ge 50$, from $t = 0$ to $t = \qty{3.25}{s}$, has the slope $\qty{-0.934}{1/s}$, so $RC = \qty{1.071}{s}$, with a statistical uncertainty of $\qty{0.001}{s}$ (@fig:cur-rc-lab-fit). With $R = \qty{9.98}{kΩ}$ from the multimeter, $C = \qty{1.071}{s}/\qty{9.98e3}{Ω} = \qty{107}{\mu F}$. An electrolytic capacitor of $\qty{100}{\mu F}$ may differ from its marked value by 20 %, so this is a normal result. The clock of the board is good to about 0.5 %, and this is a larger error than the statistical one.

::: figure fig:cur-rc-lab-fit {fig=e1-06-rc-lab-fit width=1}
The sample record of @lab:cur-rc-discharge. (a) The voltage of the capacitor against the time, every $\qty{50}{ms}$. (b) The logarithm of the voltage, every $\qty{100}{ms}$, and the straight line fitted to the readings with $N \ge 50$, with the slope $-1/RC = \qty{-0.934}{1/s}$. The open dots, with $N < 50$, are not in the fit; there one step of the input is a large part of the reading.
:::

*Your record.* Make the table and the two plots for your runs, and give $RC$ and $C$. Do the three runs agree? Then change the sketch so that pin 7 switches every $\qty{1}{s}$, a square wave with $T_\mathrm{p} = 2RC$, and watch $V$ in the serial plotter. Compare it with @fig:cur-rc-square(b). Last, put a second capacitor of $\qty{100}{\mu F}$ in parallel with the first, and predict the new time constant before you measure it.

::: safety
Use only the USB supply of the board, at $\qty{5}{V}$. Join the capacitor the right way round: an electrolytic capacitor that is joined the wrong way can get hot, swell and burst. Never join a capacitor of this lab to the mains or to a supply above its marked voltage. Change the wiring only when the USB cable is out.
:::
:::
