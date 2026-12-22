---
title: "Lab: an RC and an RLC circuit"
---

Tap a wine glass, and it rings for a while. A circuit with a coil and a capacitor rings too, but each swing takes less than a thousandth of a second. No eye can follow that. An Arduino can. You step the voltage on an RC circuit first and fit its time constant. Then you add a coil and let the circuit ring. The period and the decay of the ring give $\omega_0$ and $\gamma$, and @eq:sod-rlc-constants predicts both from the parts.

::: lab lab:sod-rc-rlc (An RC and an RLC circuit) {kind=home kit=maker}
*Goal.* Step the voltage on an RC circuit and fit its time constant. Then step it on an RLC circuit, and fit the damping rate and the frequency of the ring. Compare the two with $R/(2L)$ and $1/\sqrt{LC}$.

*Kit.* An Arduino Uno or a clone, its USB cable and a laptop. A breadboard and jumper wires. Resistors of \qty{10}{kΩ}, \qty{100}{Ω} and two of \qty{47}{kΩ}. An electrolytic capacitor of \qty{100}{\micro F} rated for at least \qty{16}{V}, and a film capacitor of \qty{0.10}{\micro F} with a tolerance of 5 percent. A coil of \qty{100}{mH} with a tolerance of 10 percent, such as a radial choke. A multimeter.

*Steps.*

1. With the board unplugged, measure the resistors and the coil with the multimeter on its ohm range, and write down the values. A coil of \qty{100}{mH} of this kind has a resistance of some tens of ohms.
2. Build the RC circuit of @fig:sod-lab-setup a: pin 8, the \qty{10}{kΩ} resistor, and the electrolytic capacitor with its $+$ lead toward the resistor and its stripe to ground. Run a wire from the $+$ lead to the input A0.
3. Write a sketch that sets pin 8 low for \qty{10}{s} to empty the capacitor, and then sets it high. It then reads A0 every \qty{50}{ms} for \qty{3}{s} and prints each reading. A reading $n$ from 0 to 1023 is the voltage $n \times \qty{5}{V}/1023$.
4. Plug in the board, run the sketch, and copy the 61 readings into a spreadsheet. Unplug the board.
5. Build the RLC circuit of @fig:sod-lab-setup b: pin 8, the \qty{100}{Ω} resistor, the coil and the film capacitor to ground. Set the two \qty{47}{kΩ} resistors in series across the capacitor, with A0 at their middle. The input sees half the voltage of the capacitor, so it stays below \qty{5}{V} when the ring overshoots.
6. Change the sketch: set the clock of the converter to \qty{1}{MHz} (a prescaler of 16), set pin 8 high, and take 400 readings of A0 in a tight loop. Then set pin 8 to an input, so that the capacitor empties slowly through the \qty{94}{kΩ} and never swings below zero. Time the 400 readings with `micros()` and print the mean interval and the readings.
7. Run it, copy the readings, and double each voltage to get the voltage of the capacitor. Repeat the run three times to see that the ring repeats.

::: safety
Power the board only from the USB port of a laptop, never from a wall supply. Do not join the 5 V pin to ground. Keep a resistor of at least \qty{100}{Ω} in series with pin 8 in both circuits. An electrolytic capacitor must sit with its stripe to ground and must be rated for at least \qty{16}{V}. The wrong way round it can heat and burst. The ring lifts the capacitor of the RLC circuit to nearly \qty{9}{V} for a moment, so use a film capacitor rated for at least \qty{50}{V} there. Before you touch or move a capacitor, empty it through a resistor of \qty{1}{kΩ} for a few seconds.
:::
:::

::: figure fig:sod-lab-setup {fig=f3-13-lab-setup width=1}
(a) The RC circuit: pin 8 of the Arduino, a resistor of \qty{10}{kΩ} and an electrolytic capacitor of \qty{100}{\micro F} to ground, with A0 at the capacitor. (b) The RLC circuit: pin 8, a resistor of \qty{100}{Ω}, a coil of \qty{100}{mH} and a capacitor of \qty{0.10}{\micro F} to ground, with two resistors of \qty{47}{kΩ} across the capacitor and A0 at their middle.
:::

## The analysis

*Simulated readings.* The readings below are simulated readings, not a measurement. We computed them from the two circuits, with values inside the tolerances of the parts. The first circuit has a time constant of \qty{0.962}{s}. The second has $L = \qty{104}{mH}$, $C = \qty{0.098}{\micro F}$ and \qty{140}{Ω} in the loop. To each reading we added a noise of half a count, and then we rounded it to a whole count. The multimeter gave \qty{10.0}{kΩ}, \qty{100}{Ω} and \qty{38}{Ω} for the coil, so the loop has $R = \qty{138}{Ω}$ by the meter. Make your own run and use your own numbers.

The voltage of the RC circuit, in volts. The time in seconds is the number of the row plus that of the column:

| s | +0 | +0.05 | +0.10 | +0.15 | +0.20 | +0.25 | +0.30 | +0.35 | +0.40 | +0.45 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.000 | 0.254 | 0.489 | 0.723 | 0.938 | 1.144 | 1.339 | 1.525 | 1.701 | 1.867 |
| 0.5 | 2.028 | 2.175 | 2.322 | 2.454 | 2.586 | 2.713 | 2.825 | 2.937 | 3.035 | 3.138 |
| 1.0 | 3.231 | 3.319 | 3.407 | 3.490 | 3.568 | 3.636 | 3.710 | 3.763 | 3.832 | 3.891 |
| 1.5 | 3.949 | 4.003 | 4.052 | 4.101 | 4.150 | 4.189 | 4.228 | 4.267 | 4.306 | 4.340 |
| 2.0 | 4.374 | 4.409 | 4.433 | 4.462 | 4.497 | 4.521 | 4.541 | 4.560 | 4.580 | 4.609 |
| 2.5 | 4.629 | 4.648 | 4.668 | 4.682 | 4.697 | 4.712 | 4.726 | 4.741 | 4.761 | 4.770 |
| 3.0 | 4.780 | | | | | | | | | |

*The RC fit.* The pin and the converter share the 5 V of the board, so the final voltage reads \qty{5.000}{V} whatever the exact supply. By @eq:fod-rc-solution, $\ln(5 - V)$ falls on a line of slope $-1/(RC)$. The least-squares line through the readings from 0 to \qty{2.5}{s}, where $5 - V$ is still more than 70 counts, has the slope $\qty{-1.0384(8)}{s^{-1}}$, so $\tau = \qty{0.9631(7)}{s}$ (@fig:sod-lab-fits a). With $R = \qty{10.0}{kΩ}$ this gives $C = \qty{96.3}{\micro F}$, inside the tolerance of 20 percent that such capacitors are sold with.

*The ring.* The 400 readings took \qty{6400}{\micro s}, one each \qty{16}{\micro s}. The voltage of the capacitor overshoots to \qty{8.95}{V} and rings about its final value $V_\mathrm{f} = \qty{4.990}{V}$, the mean of the last 100 readings (@fig:sod-lab-fits b). It crosses $V_\mathrm{f}$ 20 times, and a straight line between the two readings on either side gives the time of each crossing. These times lie on a line of slope \qty{318.08(15)}{\micro s} per crossing. That is half a period, so $T_\mathrm{d} = \qty{636.2(3)}{\micro s}$ and $\omega_\mathrm{d} = \qty{9877(5)}{s^{-1}}$. For the decay take the 14 extremes of $\lvert V - V_\mathrm{f} \rvert$ above \qty{0.20}{V}, from \qty{3.96}{V} at \qty{320}{\micro s} to \qty{0.20}{V} at \qty{4448}{\micro s}. Their logarithms lie on a line with the slope $-\gamma = \qty{-725.7(19)}{s^{-1}}$. By @eq:sod-damped-frequency, $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \qty{9903(5)}{s^{-1}}$, and $Q = \omega_0/(2\gamma) = 6.82$.

*The prediction.* With the printed values, @eq:sod-rlc-constants gives $\omega_0 = 1/\sqrt{(\qty{0.100}{H})(\qty{1.00e-7}{F})} = \qty{10000}{s^{-1}}$; the \qty{94}{kΩ} across the capacitor shifts it by less than 0.1 percent. The damping has two parts. The loop gives $R/(2L) = \qty{138}{Ω}/\qty{0.200}{H} = \qty{690.0}{s^{-1}}$. The \qty{94}{kΩ} across the capacitor drains it like a leak and gives $1/(2R_\mathrm{p}C) = \qty{53.2}{s^{-1}}$. The total is \qty{743.2}{s^{-1}}.

*What the lab shows.* The fitted $\omega_0$ lies 1.0 percent below the prediction and $\gamma$ 2.4 percent below it. The tolerances of the parts, 10 percent for the coil and 5 percent for the capacitor, allow both. You can also turn the argument round and let the fit measure the parts: $L = R/\big(2(\gamma - \qty{53.2}{s^{-1}})\big) = \qty{102.6}{mH}$ and $C = 1/(L\omega_0^2) = \qty{0.0994}{\micro F}$. The ring has the shape that @eq:sod-complex-roots predicts, a cosine inside an exponential. The residuals of the line through the logarithms of the extremes are at most 0.021 and show no bow. At the smallest extremes that is no more than one count of the converter. In these simulated readings the shape is built in; your own run tests it. With a real coil you may find a bow in the residuals. It would point to losses in the iron core that grow with the current.

::: figure fig:sod-lab-fits {fig=f3-13-lab-fits width=1}
The fits of @lab:sod-rc-rlc to the simulated readings. (a) $\ln(5 - V)$ for the RC circuit, with $V$ in volts, from 0 to \qty{2.5}{s} (dots), and the least-squares line with $\tau = \qty{0.9631}{s}$. (b) The voltage of the RLC capacitor from 0 to \qty{3.2}{ms}, one reading each \qty{16}{\micro s} (dots), the final value \qty{4.990}{V} (dashed) and the envelope $V_\mathrm{f} \pm A\,e^{-\gamma t}$ with $\gamma = \qty{725.7}{s^{-1}}$ from the fit of the extremes (solid).
:::
