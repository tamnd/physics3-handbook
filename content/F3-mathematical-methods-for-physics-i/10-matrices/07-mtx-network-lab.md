---
title: "Lab: currents in a network"
---

A program gave you the five loop currents of the opening, to four digits. Do real resistors know about them? In this lab you build the network of @fig:mtx-opening on a breadboard, and you measure each resistance and each voltage with a multimeter. Then you compare the current in each resistor with the solution of the system. @fig:mtx-lab-setup shows the set-up.

::: figure fig:mtx-lab-setup {fig=f3-10-lab-setup width=1}
The set-up of the lab. (a) The network of @fig:mtx-opening on a breadboard, with a voltmeter (accent) across $R_1$. The voltmeter takes almost no current, so it does not change the network. (b) The same meter on its range for resistance, with one resistor out of the board.
:::

::: lab lab:mtx-network (Currents in a network) {kind=home kit=maker}
*Goal.* Measure the current in each resistor of a network with five loops, and compare it with the solution of the system of its loops.

*Kit.* A breadboard and wires. Eight resistors with the marked values of @fig:mtx-opening and a tolerance of 5 percent: \qty{1.0}{kΩ} (two), \qty{1.5}{kΩ}, \qty{2.2}{kΩ} (two), \qty{3.3}{kΩ}, \qty{4.7}{kΩ} and \qty{6.8}{kΩ}. A battery of \qty{9}{V} with a clip, and a digital multimeter.

*Steps.*

1. Before you put each resistor on the board, measure its resistance on the range of \qty{20}{kΩ}. Note the value and the place $R_1$ to $R_8$ where the resistor goes.
2. Build the network on the board. Check each joint against @fig:mtx-opening a, and then connect the battery.
3. Set the meter to the range of \qty{20}{V}. Put the two probes on the two ends of each resistor in turn, and note the voltage. A positive reading says that the current goes through the resistor from the red probe to the black probe.
4. Measure the voltage of the battery while it is connected to the network.
5. Disconnect the battery. Find the current in each resistor as $I = V/R$.

Why not measure the currents directly, with the meter on its range for current? On that range the meter puts its own resistance, often about \qty{10}{Ω}, into the network, and this changes the currents that you want to measure. On its range for voltage the meter takes less than \qty{1}{µA}, and the network hardly notices it. Measure the battery under load, because its voltage falls when it gives a current.

::: safety
Use only the battery of \qty{9}{V}, never a power supply from the mains. The currents are less than \qty{10}{mA}, and the resistors stay cool. Disconnect the battery before you change the network or set the meter to its range for resistance, and do not let a wire join the two terminals of the battery.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. We compute them for eight resistors within 4 percent of their marked values and a battery of \qty{9.42}{V} with an internal resistance of \qty{1.8}{Ω}. The simulated meter has a small random error in the last digit. Build your own network and use your own numbers.

The table gives the marked value, the measured resistance $R$ and the measured voltage $V$ of each resistor. It also gives the current $V/R$ as read, the current from the system, and the difference between the two. The battery reads \qty{9.42}{V} under load.

| Resistor | Marked (kΩ) | $R$ (kΩ) | $V$ (V) | $V/R$ (mA) | System (mA) | Difference (percent) |
| --- | --- | --- | --- | --- | --- | --- |
| $R_1$ | 1.0 | 0.990 | 3.68 | 3.717 | 3.729 | $-0.31$ |
| $R_2$ | 2.2 | 2.27 | 5.70 | 2.511 | 2.524 | $-0.50$ |
| $R_3$ | 1.5 | 1.471 | 3.06 | 2.080 | 2.086 | $-0.27$ |
| $R_4$ | 3.3 | 3.40 | 6.33 | 1.862 | 1.868 | $-0.34$ |
| $R_5$ | 4.7 | 4.71 | 4.89 | 1.038 | 1.043 | $-0.46$ |
| $R_6$ | 1.0 | 1.013 | 1.218 | 1.202 | 1.205 | $-0.24$ |
| $R_7$ | 2.2 | 2.22 | 4.49 | 2.023 | 2.030 | $-0.39$ |
| $R_8$ | 6.8 | 6.61 | 1.432 | 0.217 | 0.218 | $-0.51$ |

*The system.* Build the matrix of @eq:mtx-opening-system again with the measured resistances, and put the measured \qty{9.42}{V} on the right side. Elimination gives the loop currents \qty{3.729}{mA}, \qty{2.524}{mA}, \qty{4.554}{mA}, \qty{4.772}{mA} and \qty{6.640}{mA}. The current in each resistor is a loop current or the difference of two, as in @sec:mtx-elimination. The column "System" gives these currents in the direction in which they flow.

*The comparison.* The eight readings agree with the system to 0.6 percent or better (@fig:mtx-lab-results a). The meter has a stated accuracy of about 0.5 percent for voltage and 0.8 percent for resistance, so each $V/R$ is good to about 1 percent. The agreement is within this error.

::: figure fig:mtx-lab-results {fig=f3-10-lab-results width=1}
Simulated readings of @lab:mtx-network. (a) The current $V/R$ in each resistor, as read, against the current from the system with the measured resistances. The eight dots lie on the line $y = x$ (dashed). (b) The difference between the reading and the computed current, in percent. With the measured resistances (accent) the differences are between $-0.51$ and $-0.24$ percent. With the marked resistances (open dots) they reach $-2.5$ percent, and $+10.4$ percent for $R_8$.
:::

*One sign.* All eight differences are negative, $-0.38$ percent on the average. Random errors would go both ways. A common shift points to one number that enters all the computed currents: the voltage of the battery. The loop rule round loop 5 with the measured voltages gives $9.42 - 6.33 - 3.06 = \qty{0.03}{V}$ in place of zero, 0.3 percent of the battery. The four other loops close to \qty{0.008}{V} or better. So the reading of the battery is probably about 0.3 percent high, within the accuracy of the meter, and each computed current is high with it.

*The junction rule.* At the centre, $R_5$ and $R_6$ bring in $1.038 + 1.202 = \qty{2.240}{mA}$, and $R_7$ and $R_8$ take out $2.023 + 0.217 = \qty{2.240}{mA}$. The readings obey the junction rule. The loop currents had to, because they are built that way, but the readings did not.

*The marked values.* Now solve the system with the marked resistances and the same \qty{9.42}{V}. The currents of $R_1$ to $R_7$ then differ from the readings by up to 2.5 percent, and the current of $R_8$ differs by 10 percent (@fig:mtx-lab-results b). The current in $R_8$ is the difference $I_4 - I_3$ of two loop currents of about \qty{4.6}{mA}, and it is only \qty{0.22}{mA}. An error of 1 percent in $I_3$ only is then an error of about 20 percent in the difference. Here you see the loss of digits of @sec:mtx-ill-conditioned in a new form: a small result from two large numbers. If you also use the \qty{9.0}{V} of the label, as in @fig:mtx-opening, the readings lie 2 to 16 percent above the model.

*What the lab shows.* The loop current method predicts each current to the accuracy of the meter, when the system has the measured resistances and the voltage of the battery under load. With the marked values, a prediction is only as good as the tolerance of the parts. For a small current that is the difference of two large ones, it is much worse. @exr:mtx-lab-analysis asks you to do the analysis, @exr:mtx-lab-tolerance asks how far the tolerance moves the current in $R_8$, and @exr:mtx-lab-ammeter puts an ammeter into the network.
