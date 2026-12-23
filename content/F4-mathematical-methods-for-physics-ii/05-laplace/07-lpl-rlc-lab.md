---
title: "Lab: the step of an RLC circuit"
---

The opening asked what a capacitor does when a switch closes on a loop with a coil. @ex:lpl-rlc-step gave the answer from two poles at $-\alpha \pm i\omega_\mathrm{d}$: a ring that overshoots and fades. Can the poles be read back from a real ring? Two numbers suffice. The period gives $\omega_\mathrm{d} = 2\pi/T_\mathrm{d}$, and the fall from one peak to the next gives $\alpha$. The overshoot $v_C - V_0$ shrinks by the factor $e^{-\alpha T_\mathrm{d}}$ in each period, so the logarithmic decrement is
$$ \Lambda = \ln\frac{A_1}{A_2} = \alpha\,T_\mathrm{d} , $$ {#eq:lpl-decrement}
where $A_1$ and $A_2$ are the heights of two peaks one period apart.

## The lab

::: lab lab:lpl-rlc-step (The poles of an RLC circuit from its step) {kind=home kit=maker}
*Goal.* Switch \qty{5}{V} onto a series RLC circuit with a microcontroller, and record the ring of the capacitor. Find $\omega_\mathrm{d}$ from the period and $\alpha$ from the decrement. Compare the poles $-\alpha \pm i\omega_\mathrm{d}$ with those that $R$, $L$ and $C$ predict.

*Kit.* An Arduino Uno or a similar board, with its cable and a computer. A coil of \qty{100}{mH}, a capacitor of \qty{1.0}{\mu F} that is not electrolytic, and a resistor chosen in step 2. Two resistors of \qty{100}{k\Omega}. A breadboard, wires and a multimeter.

*Set-up.* A digital pin of the board is the source and the switch. The sketch sets it from \qty{0}{V} to \qty{5}{V} at $t = 0$. The pin drives the resistor, the coil and the capacitor in series to the ground, as in @fig:lpl-lab-setup. The capacitor rises to \qty{6.75}{V}, above the range of the analogue input. So the two resistors of \qty{100}{k\Omega} halve its voltage, and the input A0 reads the middle. The board reads A0 with analogRead about every \qty{110}{\mu s}, near \qty{9}{kHz}, which gives $19$ samples in each period of the ring at \qty{477}{Hz}.

*Steps.*

1. Before you start, write down your prediction. From $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$, how long is a period of the ring, and how high is the first peak?
2. Measure the resistance of the coil with the multimeter. Small coils of \qty{100}{mH} often have \qty{100}{\Omega} or more of their own, and the pin adds a few tens of ohms. Choose the resistor so that the total is near \qty{200}{\Omega}. If the coil by itself has more, use no resistor and expect more damping.
3. Build the circuit of @fig:lpl-lab-setup. Write a sketch that holds the pin at \qty{0}{V} for \qty{100}{ms} and then sets it to \qty{5}{V}. It then stores 100 readings of A0, with their times from micros. After that it sends the readings to the computer and sets the pin back to \qty{0}{V}.
4. Convert each reading $N$ to the voltage $v_C = 2 \times N \times \qty{5}{V}/1024$. Take the final value $V_\infty$ as the mean of the readings after \qty{8}{ms}, since the pin may give a little less than \qty{5}{V}.
5. Find the first two highest points and the lowest point between them. For each, fit a parabola through the extreme sample and its two neighbours, and take its top as the extreme.
6. Find the times at which $v_C$ crosses $V_\infty$ downwards, by straight lines between the samples on either side. Take $T_\mathrm{d}$ from two crossings one period apart, or half the time between two crossings two periods apart.
7. Compute $\Lambda$ from the heights $A_1$ and $A_2$ of the two peaks above $V_\infty$, and then $\alpha = \Lambda/T_\mathrm{d}$ and $\omega_\mathrm{d} = 2\pi/T_\mathrm{d}$. Find $\omega_0 = \sqrt{\alpha^2 + \omega_\mathrm{d}^2}$ and the total resistance $2L\alpha$, and compare them with $1/\sqrt{LC}$ and your total from step 2.

::: safety
Keep the current from a pin below \qty{20}{mA}. This circuit peaks near \qty{10}{mA}, but a short from the pin to the ground can draw far more and harm the board. Build and change the circuit with the cable unplugged. The divider also keeps the input safe when the ring dips below zero after the pin returns to \qty{0}{V}. An electrolytic capacitor can fail if its voltage reverses, so use a film or ceramic one.
:::
:::

## Results

This page has no measured data set. The readings below come from the model of @ex:lpl-rlc-step with the stated values $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$, $C = \qty{1.0}{\mu F}$ and $V_0 = \qty{5.0}{V}$. They are its values every \qty{110}{\mu s} from the switch, with no noise and no rounding to the steps of the input. A real run gives its own numbers, and the next section says where they can differ.

The highest sample of the first peak is \qty{6.7310}{V} at \qty{1.10}{ms}, \qty{0.0236}{V} below the true peak. The parabolas of step 5 give these extremes:

| Extreme | first peak | lowest point | second peak |
| --- | --- | --- | --- |
| time (ms) | 1.0486 | 2.0983 | 3.1435 |
| $v_C$ (V) | 6.7515 | 4.3841 | 5.2157 |

So $A_1 = \qty{1.7515}{V}$ and $A_2 = \qty{0.2157}{V}$, and $\Lambda = \ln(1.7515/0.2157) = 2.0943$. The downward crossings of \qty{5}{V} fall at \qty{0.6330}{ms}, \qty{2.7271}{ms} and \qty{4.8212}{ms}. Two periods take \qty{4.1883}{ms}, so $T_\mathrm{d} = \qty{2.0941}{ms}$ (@fig:lpl-lab-ring).

::: figure fig:lpl-lab-setup {fig=f4-05-lab-setup width=1}
The circuit of the lab. A digital pin of the board switches from \qty{0}{V} to \qty{5}{V} at $t = 0$. It drives the resistor $R$, the coil $L$ with its own resistance, and the capacitor $C$ to the ground. Two resistors of \qty{100}{k\Omega} halve the voltage of the capacitor for the input A0.
:::

::: figure fig:lpl-lab-ring {fig=f4-05-lab-ring width=1}
The ring of the lab, from the model with the stated values, not from a measurement. (a) The capacitor voltage (line) and its values every \qty{110}{\mu s} (dots), with the level of \qty{5}{V} (dashed). (b) The heights of the extremes above or below \qty{5}{V} on a logarithmic scale, against time. They follow $\qty{5}{V}\,e^{-\alpha t}$, a straight line on this scale, and shrink by the factor $e^{-\pi/3} = 0.351$ in each half period.
:::

These two numbers give $\alpha = 2.0943/\qty{2.0941}{ms} = \qty{1000.1}{s^{-1}}$ and $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{3000.4}{s^{-1}}$. The poles are $(-1000.1 \pm 3000.4i)\,\unit{s^{-1}}$. Then $\omega_0 = \qty{3162.7}{s^{-1}}$, against $1/\sqrt{LC} = \qty{3162.3}{s^{-1}}$, and the total resistance is $2L\alpha = \qty{200.0}{\Omega}$.

## What the lab shows

The method returns the poles of the model to within \qty{0.02}{\%}. So in a real run a larger gap comes from the circuit, not from the reading. The parts are often within \qty{5}{\%} or \qty{10}{\%} of their marked values. A shift in $C$ or $L$ moves $\omega_0$, and the fit shows by how much. A coil with an iron or ferrite core also loses energy in its core, and that loss acts as an extra resistance. If $2L\alpha$ comes out larger than the resistance from step 2, the core is the likely cause.

The divider adds a small loss of its own. Its \qty{200}{k\Omega} across the capacitor adds $1/(2 \times \qty{200}{k\Omega} \times \qty{1.0}{\mu F}) = \qty{2.5}{s^{-1}}$ to $\alpha$, a quarter of a percent. The input rounds $v_C$ to steps of \qty{9.8}{mV}, so the second peak of \qty{0.22}{V} carries about \qty{2}{\%} of rounding. That is why the lab uses only the first two peaks.

Why fit parabolas? Near a peak the curve is flat, so a sample half a step away reads only a little low. The highest sample by itself gives a first peak \qty{1.3}{\%} too low. Here the second peak reads low by about as much, so $\Lambda$ comes out right to \qty{0.1}{\%}. That is luck, since it depends on where the samples fall. A parabola through three samples removes most of the error in each peak, here all but \qty{0.2}{\%}. Near a crossing the curve is steep and nearly straight, so a straight line between two samples finds the time well.

The poles hold everything about the step. From $\alpha$ and $\omega_\mathrm{d}$, @ex:lpl-rlc-step predicts the whole curve, its peak at $\pi/\omega_\mathrm{d}$ and its final value. That is the use of the transfer function: two numbers in the $s$ plane stand for the whole response.

::: check chk:lpl-rlc-lab
1. A fit gives $\alpha = \qty{1500}{s^{-1}}$ with $L = \qty{100}{mH}$. What is the total resistance of the loop?
2. Why does the lab refine the peaks with a parabola, but the crossings with a straight line?
3. How many samples of analogRead would fall in each period of a ring at \qty{2}{kHz}? Could the lab still read the peaks?
:::
