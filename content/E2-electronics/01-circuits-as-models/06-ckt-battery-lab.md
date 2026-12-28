---
title: "Lab: the Thévenin model of a battery and of a box"
---

The opening of this chapter showed a 9 V battery whose reading falls on a straight line as the load grows. Its readings were simulated. In this lab you take them yourself, with a battery, a multimeter and five resistors. You fit the line and find $\mathcal{E}$ and $r$, you see how long the model holds, and then you find the equivalent of a box that a friend has closed, without opening it.

::: lab lab:ckt-battery-thevenin (The Thévenin equivalent of a battery and of a closed box) {kind=home kit=maker}
*Goal.* Measure the terminal voltage of a 9 V battery with five loads, test that it falls on a straight line, and find the emf and the internal resistance. Then find the Thévenin equivalent of a closed box from two loads, and test it with a third.

*Kit.* A new 9 V alkaline battery and a snap connector with two leads. The multimeter of the maker kit. Resistors of $\qty{1.0}{kΩ}$ and $\qty{470}{Ω}$ of $\qty{0.25}{W}$, and resistors of $\qty{220}{Ω}$, $\qty{100}{Ω}$ and $\qty{47}{Ω}$ of $\qty{2}{W}$. A breadboard, jumper wires, and a push button rated $\qty{0.5}{A}$ or more to join the load: with $\qty{47}{Ω}$ the load takes nearly $\qty{0.2}{A}$, and the small tactile buttons sold for breadboards are rated about $\qty{50}{mA}$. A jumper wire, put in and taken out by hand, does the same job. A watch with seconds. For the box, one made by a friend: a second 9 V battery and two to four resistors of $\qty{1}{kΩ}$ or more, closed in a small box with two terminals outside.

*Set-up.* @fig:ckt-lab-setup shows the circuit.

1. With the battery not yet joined, measure each resistor on the ohms range of the meter, and write down its value. A resistor marked $\qty{47}{Ω}$ with a tolerance of 5 % can be anywhere from $\qty{44.7}{Ω}$ to $\qty{49.4}{Ω}$, and this enters $r$ directly.
2. Put the snap connector on the battery and its two leads into two rows of the breadboard. Join the meter, on DC volts, across these two rows. Leave it there for the whole lab.
3. Put the load resistor in from the positive row to a free row, and join that row to the negative row with the push button or a jumper wire only while you read.

::: figure fig:ckt-lab-setup {fig=e2-01-lab-setup width=1}
The set-up of @lab:ckt-battery-thevenin. (a) The circuit: the battery, a voltmeter across its terminals, and a load $R$ joined by a push button. (b) The box: the closed box of a friend in the place of the battery, with the meter across its terminals and one load at a time.
:::

*Method.*

1. Read the voltage with no load. Then, for each load from $\qty{1.0}{kΩ}$ down to $\qty{47}{Ω}$, press the button, wait two seconds for the reading to settle, write down $V$, and let go. Keep each load on for ten seconds at most.
2. Read the voltage with no load again at the end. If it has changed by more than $\qty{0.05}{V}$, the battery was warm or tired; wait a few minutes and repeat the set.
3. Join the load of $\qty{220}{Ω}$ for ten minutes, by the watch. Take it off, wait one minute, and do the whole set of readings again.

*Analysis.*

1. For each load find the current $I = V/R$, with your measured $R$.
2. Plot $V$ against $I$ for the first set. Do the points lie on a straight line?
3. Fit a straight line by least squares. By @eq:cur-terminal its intercept is $\mathcal{E}$ and its slope is $-r$.
4. The scale of the meter is good to 0.5 %, about $\qty{0.05}{V}$ at $\qty{9}{V}$, five times the step of its last digit. Show that a scale error of the meter, the same factor on every reading, does not change $r$. Hint: $r = R(V_\mathrm{oc} - V)/V$ for each load.
5. Fit the second set in the same way, and compare $\mathcal{E}$ and $r$ before and after the ten minutes.

*A sample record.* The table is simulated from the model of @fig:ckt-real-source, $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$, for a new battery, and from $\mathcal{E} = \qty{9.28}{V}$ and $r = \qty{4.3}{Ω}$ after ten minutes on $\qty{220}{Ω}$. Each reading is rounded to the step of the meter on its range of $\qty{60.00}{V}$. The resistors are taken at their marked values.

| $R$ ($\Omega$) | open | 1000 | 470 | 220 | 100 | 47 |
| --- | --- | --- | --- | --- | --- | --- |
| $V$ (V), new | 9.40 | 9.36 | 9.32 | 9.23 | 9.04 | 8.66 |
| $I$ (mA), new | 0 | 9.36 | 19.83 | 41.95 | 90.40 | 184.26 |
| $V$ (V), after ten minutes | 9.28 | 9.24 | 9.20 | 9.10 | 8.90 | 8.50 |
| $I$ (mA), after ten minutes | 0 | 9.24 | 19.57 | 41.36 | 89.00 | 180.85 |

The six points of each set lie on a straight line within a step of the meter (@fig:ckt-lab-readings(a)). The fit of the new battery gives $\mathcal{E} = \qty{9.399}{V}$ and $r = (4.01 \pm 0.01)\ \Omega$, and after ten minutes $\mathcal{E} = \qty{9.281}{V}$ and $r = (4.31 \pm 0.02)\ \Omega$. The uncertainties come from the scatter of the points about the line, which is set here by the rounding to $\qty{0.01}{V}$. Most of the information on $r$ comes from the heavy loads: the load of $\qty{1.0}{kΩ}$ lowers the reading by only four steps of the meter.

In ten minutes the battery gave $\qty{42}{mA}$, a charge of $\qty{7}{mA\,h}$, about 1 % of what it holds by @fig:ckt-capacity. Yet in the simulated record its emf fell by $\qty{0.12}{V}$ and its $r$ grew by 8 %. A real alkaline battery does change in this way after a steady load, because the chemicals near its electrodes are used faster than new ones arrive, and it recovers in part over minutes or hours. Your battery may change more or less than this record. The model $\mathcal{E}$ and $r$ is good for the seconds of one set of readings, not for the life of the battery.

::: figure fig:ckt-lab-readings {fig=e2-01-lab-readings width=1}
The simulated record of @lab:ckt-battery-thevenin. (a) The terminal voltage of the battery against the current, new (dots) and after ten minutes on $\qty{220}{Ω}$ (open dots), with the straight lines fitted to each set: $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$, then $\mathcal{E} = \qty{9.28}{V}$ and $r = \qty{4.3}{Ω}$. (b) The closed box: the readings with $\qty{1.0}{kΩ}$ and $\qty{470}{Ω}$ fix its line, and the line predicts $\qty{1.56}{V}$ with $\qty{220}{Ω}$; the third reading lies on it.
:::

*The box.* Ask a friend to build a box with a 9 V battery and two to four resistors of $\qty{1}{kΩ}$ or more, and to close it with two terminals outside. With resistors this large, no part inside takes more than about ten milliamperes. Read the box open, and with loads of $\qty{1.0}{kΩ}$ and $\qty{470}{Ω}$. Find $V_\mathrm{Th}$ and $R_\mathrm{Th}$ from the two loads, as in @ex:ckt-two-readings, and predict the reading with $\qty{220}{Ω}$ before you join it. Then join it and compare.

In the simulated record the box is the battery of the sample with $\qty{1.0}{kΩ}$ on top and $\qty{2.2}{kΩ}$ below, read across the $\qty{2.2}{kΩ}$ resistor. It reads $\qty{3.821}{V}$ with $\qty{1.0}{kΩ}$ and $\qty{2.617}{V}$ with $\qty{470}{Ω}$, on the range of $\qty{6.000}{V}$. The currents are $\qty{3.821}{mA}$ and $\qty{5.568}{mA}$, so $R_\mathrm{Th} = (3.821 - 2.617)\ \mathrm{V}/(5.568 - 3.821)\ \mathrm{mA} = \qty{689}{Ω}$ and $V_\mathrm{Th} = \qty{3.821}{V} + \qty{689}{Ω} \times \qty{3.821}{mA} = \qty{6.454}{V}$. The prediction for $\qty{220}{Ω}$ is $\qty{6.454}{V} \times 220/909 = \qty{1.562}{V}$, and the box reads $\qty{1.561}{V}$ (@fig:ckt-lab-readings(b)). Open the box only after you have written your prediction down.

*Your record.* Make the table and the plot for your battery, give $\mathcal{E}$ and $r$ with their uncertainties, and say how much they changed in ten minutes. Leave the battery to rest for an hour and read it open again. For the box, give $V_\mathrm{Th}$ and $R_\mathrm{Th}$, your prediction and the reading with the third load. Then open the box, draw its circuit, and find its Thévenin equivalent on paper by the methods of @sec:ckt-thevenin. Last, try a load of $\qty{47}{Ω}$ on the box for a second. Does it still lie on the line?

::: safety
Use only batteries of $\qty{9}{V}$ or less, never the mains or a supply that plugs into the mains: this is the rule for every lab of this volume. Never join a wire straight across the battery: it draws more than an ampere, and the battery and the wire get hot. The load of $\qty{47}{Ω}$ takes $\qty{1.6}{W}$ from a new battery, and the load of $\qty{220}{Ω}$ takes $\qty{0.4}{W}$ for ten minutes, so both are resistors of $\qty{2}{W}$; even so they get warm. Keep the load of $\qty{47}{Ω}$ on for ten seconds at most for each reading, hold the resistors only by the breadboard, and let them cool between readings.
:::
:::
