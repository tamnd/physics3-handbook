---
title: "Lab: a nail transformer and an LC resonance"
---

An [iron nail]{.idx sub="transformer on"}, some thin wire and your phone are enough to test two results of the chapter. You wind two coils on the nail. In the first part, the phone drives one coil with a tone, and you compare the voltage of the other coil with the turns ratio of the ideal transformer, @eq:far-transformer. In the second part, a coil and a capacitor in parallel pick out one frequency of the tone, and you compare it with $1/\sqrt{LC}$. @fig:lac-lab-setup shows the two set-ups. You need the maker kit for the coils and the multimeter, and the phone as the source. There is no version with the phone kit only.

::: figure fig:lac-lab-setup {fig=e1-11-lab-setup width=1}
(a) The nail transformer. The nail and the length of the coils are to scale, but the windings are drawn thicker than they are. The primary of 200 turns is one layer on $\qty{7}{cm}$ of the nail. The secondary of 400 turns is two layers over it, with taps at 50, 100 and 200 turns. The phone drives the primary through $R_\mathrm{s} = \qty{33}{\Omega}$, and the multimeter reads $V_R$, $V_1$ and $V_2$ in turn. (b) The LC circuit. The whole secondary is in parallel with a capacitor $C$, fed from the phone through $R_\mathrm{f} = \qty{1.0}{k\Omega}$. The multimeter reads the voltage across the pair.
:::

::: lab lab:lac-nail-transformer (The voltage ratio of a nail transformer) {kind=home kit=maker}
*Kit.* A phone with phyphox, for its [tone generator]{.idx}. An audio cable with a plug of $\qty{3.5}{mm}$ whose other end you can open, such as an old pair of earphones, with a USB-C adapter if the phone has no socket for earphones. An iron nail about $\qty{6}{mm}$ thick and $\qty{15}{cm}$ long. About $\qty{15}{m}$ of enamelled copper wire, $\qty{0.3}{mm}$ across. Resistors of $\qty{33}{\Omega}$ and $\qty{1.0}{k\Omega}$, the breadboard, clip leads and the multimeter. Tape, fine sandpaper and a marker.

*Steps.*

1. Wrap the nail in one layer of tape. Wind the primary: 200 turns side by side in one layer over $\qty{7}{cm}$ of the nail, with $\qty{20}{cm}$ of wire free at each end. Tape the turns down, and sand the enamel off the last $\qty{1}{cm}$ of each lead. Measure the resistance $R_1$ of the primary with the multimeter, and take away the reading with the two probes touching.
2. Wind the secondary over the primary, in the same direction and over the same $\qty{7}{cm}$: 400 turns in two layers. At turn 50, turn 100 and turn 200, pull out a loop of about $\qty{5}{cm}$, twist it, and sand the enamel off its tip. These are the taps. Mark them with the marker.
3. Open the end of the audio cable. With the multimeter on its range for resistance, find the wire that goes to the tip of the plug (the left channel) and the wire that goes to the sleeve (the common wire). Join the tip wire, the resistor $R_\mathrm{s} = \qty{33}{\Omega}$, the primary and the sleeve wire in series on the breadboard, and plug the cable into the phone.
4. In phyphox open the tone generator. Set a sine wave at $\qty{400}{Hz}$, and set the volume of the phone to about half.
5. Set the multimeter to its AC range of $\qty{2}{V}$, and read the voltage $V_R$ across $R_\mathrm{s}$. Then set it to its AC range of $\qty{200}{mV}$, and read the voltage $V_1$ across the primary. Read the voltage $V_2$ between the start of the secondary and the tap of 50 turns.
6. Repeat step 5 with the taps of 100 and 200 turns, and with the whole secondary. Read $V_R$ and $V_1$ again each time, since the phone may change its output a little.
7. Optional, a steady current. Unplug the phone, and join one AA cell in its place, with $R_\mathrm{s}$ still in series. Read the voltage of the whole secondary on the DC range of $\qty{200}{mV}$. It stays at zero. It may jump for a moment when you join or break the cell.

::: safety
Use only the phone, one AA cell, or a low-voltage AC adapter of $\qty{12}{V}$ or less. Never join any part of the circuit to the mains. Always keep a resistor or a fuse in series with a cell or an adapter, and never join a coil straight across a cell. A coil gives a sharp spark when its current is cut (@sec:lac-lr), so do not hold the bare ends while you break the current. The wire and the nail get hot when a large current flows: switch off between readings, and touch the nail with care after a run. The cut ends of the wire are sharp.
:::
:::

## The analysis of the voltage ratio

If the transformer were ideal, it would give $V_2/V_1 = N_2/N_1$, as in @sec:far-transformer. Plot $V_2/V_1$ against $N_2/N_1$. The points should lie on a line through the origin, and an ideal transformer gives the slope 1.

*A sample record.* The numbers of this lab come from a simulated run, computed from the formulas of this chapter with random errors. They are not a measurement. Make your own runs and use your own numbers.

In the simulated run, $R_1 = \qty{1.1}{\Omega}$, and the readings are in the table. The mean of $V_R$ is $\qty{0.4818}{V}$, and the mean of $V_1$ is $\qty{46.4}{mV}$.

| Turns $N_2$ | $V_R$ (V) | $V_1$ (mV) | $V_2$ (mV) | $V_2/V_1$ |
|---|---|---|---|---|
| 50 | 0.481 | 46.6 | 11.0 | 0.236 |
| 100 | 0.482 | 46.1 | 20.7 | 0.449 |
| 200 | 0.482 | 46.5 | 41.5 | 0.892 |
| 400 | 0.482 | 46.4 | 83.1 | 1.791 |

@fig:lac-lab-ratio shows the four ratios. The line through the origin that fits them best has the slope 0.896, with a standard error of 0.003. The points lie on a line, as the ideal transformer predicts, but the slope is ten percent below 1.

::: figure fig:lac-lab-ratio {fig=e1-11-lab-ratio width=0.7}
A simulated run of the nail transformer, not a measurement. The ratio of the voltages $V_2/V_1$ against the turns ratio $N_2/N_1$, with error bars from a reading error of $\qty{0.3}{mV}$. The solid line through the origin fits best, with the slope 0.896. The dashed line, with the slope 1, is the ideal transformer.
:::

Two effects make the slope less than 1. First, $V_1$ is the voltage across the whole primary, and that includes the voltage across the resistance of its wire. In phasors, $\hat{V}_1 = \hat{I}(R_1 + i\omega L_1)$, and only the part $i\omega L_1\hat{I}$ is the emf of the changing flux. The readings give the size of each part. The current is $I = V_R/R_\mathrm{s} = \qty{0.4818}{V}/\qty{33.0}{\Omega} = \qty{14.60}{mA}$, so the primary has $|Z_1| = V_1/I = \qty{3.178}{\Omega}$, and
$$ \omega L_1 = \sqrt{|Z_1|^2 - R_1^2} = \qty{2.982}{\Omega} . $$
So $L_1 = \qty{1.19}{mH}$, and the emf is the fraction $\omega L_1/|Z_1| = 0.938$ of $V_1$.

Second, some of the flux of the primary leaks out between the turns and the nail, and misses the secondary. Let $k$ be the fraction of the flux of the primary that passes through the turns of the secondary. Then
$$ \frac{V_2}{V_1} = k\,\frac{\omega L_1}{|Z_1|}\,\frac{N_2}{N_1} , $$ {#eq:lac-lab-ratio}
and the simulated run gives $k = 0.896/0.938 = 0.955$. The reading of $R_1$ to $\qty{0.1}{\Omega}$ gives $k$ an uncertainty of about 0.012, much more than the scatter of the points. The eddy currents of the solid nail heat it, and this adds to the real part of $Z_1$ beyond $R_1$. So the true $k$ is a little larger than 0.955. A core of thin iron wires, insulated from each other, has smaller eddy currents.

The multimeter reads $V_1$ and $V_2$ on the same range. An error of its scale at $\qty{400}{Hz}$ then cancels in the ratio. Many cheap meters read AC well only up to a few hundred hertz, so do not use a higher frequency for this part. In the optional step 7, a steady current gives a steady flux, and Faraday's law gives no emf in the secondary: a transformer needs a changing current.

::: lab lab:lac-nail-lc (The resonance of a coil and a capacitor) {kind=home kit=maker}
*Kit.* The nail transformer and the cable of the first part. Four non-polar capacitors, film or [bipolar electrolytic]{.idx key="capacitor!bipolar electrolytic"}, of about $\qty{4.7}{\mu F}$, $\qty{10}{\mu F}$, $\qty{22}{\mu F}$ and $\qty{47}{\mu F}$. The resistor $R_\mathrm{f} = \qty{1.0}{k\Omega}$, the breadboard and the multimeter.

*Steps.*

1. If the multimeter has a range for capacitance, measure each capacitor and write down its value $C$.
2. Join the whole secondary in parallel with the capacitor of $\qty{4.7}{\mu F}$. Join the tip wire of the cable, $R_\mathrm{f}$, the pair and the sleeve wire in series, as in @fig:lac-lab-setup (b).
3. Set the multimeter to its AC range of $\qty{200}{mV}$ across the pair. Set the tone generator to $\qty{200}{Hz}$ and raise the frequency in steps of $\qty{50}{Hz}$, with a reading at each step.
4. Near the largest reading, go back and use steps of $\qty{10}{Hz}$. Write down the frequency $f_0$ of the largest reading.
5. Repeat steps 3 and 4 with each of the other capacitors.

::: safety
The same rules hold as in the first part. Use only the phone or a source of $\qty{12}{V}$ or less, never the mains. A bipolar electrolytic capacitor is safe with the small voltage of the phone, but never join a polar one, with a $+$ mark, to an alternating source.
:::
:::

## The analysis of the resonance

The coil and the capacitor in parallel have the impedance $Z$ given by $1/Z = 1/(i\omega L) + i\omega C$, so
$$ Z = \frac{i\omega L}{1 - \omega^2LC} . $$
At $\omega_0 = 1/\sqrt{LC}$ the two currents cancel, and $Z$ is infinite. The voltage across the pair is the fraction $Z/(Z + R_\mathrm{f})$ of the voltage of the phone, so it has its peak at $\omega_0$. The resistance of the wire of the coil keeps $Z$ finite at the peak, and moves the peak by less than 0.2 percent here. Square $f_0 = 1/(2\pi\sqrt{LC})$:
$$ f_0^2 = \frac{1}{4\pi^2L}\,\frac{1}{C} . $$ {#eq:lac-lab-lc}
Plot $f_0^2$ against $1/C$. The points should lie on a line through the origin, with the slope $1/(4\pi^2L)$.

The simulated run uses the same coil, the secondary of 400 turns. Each peak is found to 1 percent.

| $C$ ($\mu$F) | 4.62 | 10.3 | 21.5 | 48.1 |
|---|---|---|---|---|
| $f_0$ (Hz) | 1078 | 718 | 500 | 333 |

@fig:lac-lab-lc shows $f_0^2$ against $1/C$. The line through the origin that fits best, with each point weighted by its error bar, has the slope $\qty{5.35}{H^-1}$, with a standard error of $\qty{0.05}{H^-1}$. By @eq:lac-lab-lc,
$$ L_2 = \frac{1}{4\pi^2\times\qty{5.35}{H^-1}} = \qty{4.74}{mH} , $$
with an uncertainty of $\qty{0.05}{mH}$. The secondary has twice the turns of the primary on the same core, and @eq:lac-solenoid says that $L$ grows as $N^2$. Indeed $L_2/L_1 = 4.74/1.19 = 3.98$, close to 4.

::: figure fig:lac-lab-lc {fig=e1-11-lab-lc width=0.7}
A simulated run of the LC resonance, not a measurement. The square of the peak frequency against $1/C$, for the secondary of 400 turns and four capacitors, with error bars from a peak found to 1 percent. The line through the origin fits best. Its slope is $1/(4\pi^2L_2)$.
:::

The meter reads less at $\qty{1}{kHz}$ than at $\qty{300}{Hz}$, but it falls slowly with the frequency, and the peak is sharp, so it moves the peak only a little. The iron is a larger worry: its permeability changes with the frequency and with the size of the field, so your $L_2$ may change by several percent from one capacitor to the next. If the points of your plot bend away from a straight line, this is the reason. Keep $L_1$, $L_2$ and $k$ for @exr:lac-lab-mutual and @exr:lac-lab-tune.

::: check chk:lac-lab
1. Why does the ratio $V_2/V_1$ not change when you turn the volume of the phone up or down?
2. You wind the secondary at the other end of the nail, beside the primary and not over it. Is the slope of @fig:lac-lab-ratio then larger or smaller than 0.896? Why?
3. In the second part, why must $R_\mathrm{f}$ be large compared with the impedance of the pair away from the peak?
:::
