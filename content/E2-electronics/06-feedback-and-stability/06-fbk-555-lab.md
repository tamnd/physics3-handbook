---
title: "Lab: a 555 oscillator"
---

@eq:fbk-555 says that the frequency of a 555 depends only on two resistors and a capacitor. In this lab you test that claim with an NE555 on a battery of $\qty{9}{V}$ and three capacitors, each ten times the last. The sound card of the computer records the output, and the multimeter reads the parts and the frequency. From the two times of each period you also find the capacitor in the circuit and the voltage of the discharge switch.

::: lab lab:fbk-555 (The frequency of a 555 oscillator) {kind=home kit=maker}
*Goal.* Build the oscillator of @ex:fbk-555 with $R_\mathrm{A} = \qty{1.0}{kΩ}$ and $R_\mathrm{B} = \qty{6.8}{kΩ}$ on a battery of $\qty{9}{V}$. Measure its frequency and its two times with $C = \qty{10}{nF}$, $\qty{100}{nF}$ and $\qty{1}{\mu F}$, and compare them with @eq:fbk-555. Find $C$ from $t_\mathrm{H}$, and the voltage $V_\mathrm{d}$ of the discharge switch from $t_\mathrm{L}/t_\mathrm{H}$.

*Kit.* An NE555 in a case of eight pins. A battery of $\qty{9}{V}$ with its clip. Resistors of $\qty{1.0}{kΩ}$ (two), $\qty{6.8}{kΩ}$ and $\qty{10}{kΩ}$, of 1 %. Two film capacitors of 5 %, of $\qty{10}{nF}$ and $\qty{100}{nF}$, and an electrolytic capacitor of $\qty{1}{\mu F}$ rated $\qty{16}{V}$ or more. Two ceramic capacitors, of $\qty{10}{nF}$ and $\qty{100}{nF}$. A breadboard and jumper wires. The multimeter of the kit, with ranges for capacitance and frequency. A computer with a sound input, a cable with a plug of $\qty{3.5}{mm}$ and two clips, and a free oscilloscope program.

*Before you build: the lab in thought.* Take each step with real numbers and real parts.

1. *The supply.* A fresh battery reads about $\qty{9.4}{V}$ with no load. The NE555 runs from $\qty{4.5}{V}$ to $\qty{16}{V}$, so the battery suits it from fresh to nearly flat. The chip draws $\qty{3}{mA}$ on $\qty{5}{V}$ and $\qty{10}{mA}$ on $\qty{15}{V}$ with its output low, so about $\qty{6}{mA}$ on $\qty{9}{V}$. While the switch is on, $R_\mathrm{A}$ adds $\qty{9}{mA}$, for 47 % of each period. The mean is about $\qty{11}{mA}$. At $\qty{10}{mA}$ the battery of Chapter 1 gave about $\qty{600}{mA h}$, so it lasts for some fifty hours of the lab.
2. *The predictions.* With the marked values, @eq:fbk-555 gives $\qty{9863}{Hz}$, $\qty{986.3}{Hz}$ and $\qty{98.63}{Hz}$. The times are $t_\mathrm{H} = \qty{54.1}{\mu s}$, $\qty{541}{\mu s}$ and $\qty{5.41}{ms}$, and $t_\mathrm{L} = \qty{47.1}{\mu s}$, $\qty{471}{\mu s}$ and $\qty{4.71}{ms}$. All three frequencies lie inside the hearing of the sound card and the range of the meter.
3. *The tolerances.* The film capacitors are good to 5 %, so their frequencies should land within about 5 % of the predictions. The electrolytic is good only to $\pm 20$ % [@nichicon2023uvr]. Its frequency may lie anywhere from $\qty{82}{Hz}$ to $\qty{123}{Hz}$, and a miss of 10 % is no fault. Its leakage after two minutes is at most $0.01CV$, which is $\qty{0.16}{\mu A}$ at $\qty{16}{V}$ for $\qty{1}{\mu F}$, and less at the $\qty{6}{V}$ it sees here. The charging current is at least $\qty{0.38}{mA}$, so the leak takes less than 0.05 % of it.
4. *The polarity.* The capacitor sits between pins 2 and 6 and the ground, and its voltage stays between $\qty{3}{V}$ and $\qty{6}{V}$. So the electrolytic goes in with its plus lead to pins 2 and 6, and its minus lead, marked by a stripe, to the ground. Its rating of $\qty{16}{V}$ is well above the battery.
5. *The meter on the parts.* The meter reads resistance to 0.9 % and two counts, so $R_\mathrm{A}$ and $R_\mathrm{B}$ are known to about 1 %. Its range of $\qty{1000}{nF}$ reads capacitance to 1.9 % and two counts of $\qty{1}{nF}$ [@fluke2020]. The $\qty{100}{nF}$ capacitor is then known to about $\pm\qty{4}{nF}$, and the $\qty{1}{\mu F}$ one, on the range of $\qty{10}{\mu F}$, to about $\pm\qty{0.04}{\mu F}$. The $\qty{10}{nF}$ one is known only to $\pm\qty{2.2}{nF}$, worse than its marking. The meter measures each part out of the circuit, never in it.
6. *The meter on the frequency.* On the range of hertz the meter counts the periods of a signal at its volts input. It reads to 0.1 % and two counts from $\qty{5}{Hz}$ to $\qty{50}{kHz}$, so it can check all three frequencies. Its input of some megohms hardly loads the output.
7. *The level for the sound card.* On $\qty{9.3}{V}$ the output swings from about $\qty{0.1}{V}$ to a high level a volt or two below the supply, say $\qty{7.6}{V}$. The sound input takes about $\qty{1}{V}$ at most (@sec:sig-sound-card). A divider of $\qty{10}{kΩ}$ over $\qty{1.0}{kΩ}$ brings $\qty{7.6}{V}$ down to $\qty{0.66}{V}$, with the $\qty{20}{kΩ}$ of the input in parallel with the lower resistor. The divider takes $\qty{0.7}{mA}$ from the output, which the 555 does not notice.
8. *What the sound card sees.* It takes 48 000 samples each second, one every $\qty{20.8}{\mu s}$, and its input is AC-coupled through about $\qty{1}{\mu F}$ and $\qty{20}{kΩ}$. That coupling makes each flat part of the square wave tilt towards zero with a time constant of $\qty{20}{ms}$, by about a quarter over the $\qty{5.4}{ms}$ of $t_\mathrm{H}$ at $\qty{99}{Hz}$. The edges stay where they are, and the times are read at the edges. At $\qty{986}{Hz}$, $t_\mathrm{H}$ spans 26 samples, enough to time it to a few microseconds. At $\qty{9.9}{kHz}$ it spans only 2.6 samples, and the filter of the card, near $\qty{20}{kHz}$, rounds the edges. There the card gives the frequency, by counting periods over a long record, but not the two times.
9. *Where not to put the instruments.* The sound card must never go on the capacitor. Its $\qty{20}{kΩ}$ through its coupling capacitor would draw current from $C$, against the $\qty{6.8}{kΩ}$ of $R_\mathrm{B}$, and change the times it is meant to measure. The meter on the capacitor would follow only the mean of a voltage that swings a thousand times a second. Both instruments read the output, pin 3, where a small load does no harm.

*Set-up.*

1. Measure the battery on its own with the meter on DC volts. Measure $R_\mathrm{A}$, $R_\mathrm{B}$ and the three capacitors before they go into the board. Discharge each capacitor first by touching its leads together.
2. Build the circuit of @fig:fbk-lab-setup with the battery off. Mind the notch of the NE555: pin 1 sits to its left, as you look from above with the notch up. Put the ceramic capacitor of $\qty{100}{nF}$ from pin 8 to pin 1, as close to the chip as the board allows. Put the one of $\qty{10}{nF}$ from pin 5 to the ground, and join pin 4 to pin 8.
3. Start with the film capacitor of $\qty{100}{nF}$ from pins 2 and 6 to the ground. Build the divider from pin 3, and clip the sound cable across its $\qty{1.0}{kΩ}$, the tip to the top and the sleeve to the ground.
4. Unplug the charger of the laptop from the wall, or use a USB sound adapter. Then put the battery on, and measure its voltage again, now with the load.

::: figure fig:fbk-lab-setup {fig=e2-06-lab-setup width=1}
The circuit of @lab:fbk-555. The NE555 runs from a battery of $\qty{9}{V}$, with $\qty{100}{nF}$ across its supply pins 8 and 1 and $\qty{10}{nF}$ from its control pin 5 to the ground. Pin 4 is joined to pin 8. $R_\mathrm{A} = \qty{1.0}{kΩ}$ and $R_\mathrm{B} = \qty{6.8}{kΩ}$ charge the capacitor $C$ at pins 2 and 6, and pin 7 discharges it. From the output, pin 3, a divider of $\qty{10}{kΩ}$ over $\qty{1.0}{kΩ}$ feeds the sound input, and the meter on hertz reads the output directly.
:::

*Method.*

1. In the oscilloscope program, record the sound input for $\qty{2}{s}$ and save the record as a file of samples.
2. Right after the recording, set the meter to hertz and touch its leads to pin 3 and the ground. Write down its reading.
3. Take the battery off. Change the capacitor to $\qty{10}{nF}$, put the battery back, and repeat steps 1 and 2. Do the same with the electrolytic of $\qty{1}{\mu F}$, with its stripe to the ground.
4. Measure the battery with the load once more at the end.

*Analysis.*

1. Find the edges in each record. Because the flat parts tilt, use for each edge the middle between the levels right before and right after it. Find the moment when the samples cross that middle, by a straight line between the two samples on either side.
2. Take the frequency as the number of whole periods divided by the time from the first rising edge to the last one. Compare it with the meter. Compare both with @eq:fbk-555 for your measured $R_\mathrm{A}$, $R_\mathrm{B}$ and $C$.
3. For $\qty{100}{nF}$ and $\qty{1}{\mu F}$, average $t_\mathrm{H}$ and $t_\mathrm{L}$ over all whole periods. Find $C = t_\mathrm{H}/((R_\mathrm{A} + R_\mathrm{B})\ln 2)$, which does not involve the switch. Is it inside the error of the meter?
4. Compare $t_\mathrm{L}/t_\mathrm{H}$ with the ideal $R_\mathrm{B}/(R_\mathrm{A} + R_\mathrm{B})$. Solve @eq:fbk-555-switch for $V_\mathrm{d}$ with your $V_\mathrm{CC}$. Is it inside the $\qty{0.4}{V}$ of the data sheet?
5. For $\qty{10}{nF}$ the card gives no times. Take the ratio $t_\mathrm{L}/t_\mathrm{H}$ from the other two records, which share the chip, the resistors and the supply. Then $C = 1/(f\,(R_\mathrm{A} + R_\mathrm{B})\ln 2\,(1 + t_\mathrm{L}/t_\mathrm{H}))$.

*A sample record.* The numbers are simulated, not measured. They come from an ideal 555 with $V_\mathrm{d} = \qty{0.15}{V}$, on $V_\mathrm{CC} = \qty{9.30}{V}$ with the load, with $R_\mathrm{A} = \qty{0.996}{kΩ}$ and $R_\mathrm{B} = \qty{6.79}{kΩ}$ as measured. The true capacitors are $\qty{10.3}{nF}$, $\qty{98.4}{nF}$ and $\qty{1.118}{\mu F}$, and the meter read them as $\qty{10}{nF}$, $\qty{98}{nF}$ and $\qty{1.12}{\mu F}$. Your record will differ, and finding why is part of the lab.

| $C$ (marked) | $\qty{10}{nF}$ | $\qty{100}{nF}$ | $\qty{1}{\mu F}$ |
| --- | --- | --- | --- |
| $f$, sound card (Hz) | 9450.0 | 989.2 | 87.06 |
| $f$, meter (Hz) | 9450 | 989.2 | 87.06 |
| $t_\mathrm{H}$ (µs) | | 531.0 | 6033.7 |
| $t_\mathrm{L}$ (µs) | | 479.9 | 5452.4 |
| $f$ from @eq:fbk-555, marked $C$ (Hz) | 9879 | 987.9 | 98.79 |
| difference | $-4.3$ % | $+0.1$ % | $-11.9$ % |

::: figure fig:fbk-lab-record {fig=e2-06-lab-record width=1}
The sample record of @lab:fbk-555, simulated. (a) The sound card on the output with $\qty{1}{\mu F}$, over $\qty{35}{ms}$. The flat parts tilt towards zero, since the input is AC-coupled, but the edges stay sharp and in place. (b) Each frequency divided by that of @eq:fbk-555 for the measured resistors and the capacitor found in the analysis, against that capacitor on a log scale. The ideal chip gives 1. The dashed line adds the switch of $\qty{0.15}{V}$, 1.7 % lower, and the three points sit on it.
:::

The film capacitor of $\qty{100}{nF}$ lands within 0.1 % of @eq:fbk-555 with its marked value. That is luck. Its true value is 1.6 % low, which raises the frequency, and the switch lowers it by 1.7 %. The rounded 1.44 adds 0.2 %. The capacitor from $t_\mathrm{H}$ is $\qty{531.0}{\mu s}/(\qty{7.786}{kΩ} \times 0.6931) = \qty{98.4}{nF}$, inside the $\pm\qty{4}{nF}$ of the meter. For the electrolytic, $t_\mathrm{H}$ gives $\qty{1.118}{\mu F}$, and its frequency is 11.9 % below the prediction. That is large, but it is inside the 20 % of its tolerance, and the meter agrees.

In both records $t_\mathrm{L}/t_\mathrm{H} = 0.904$, while the resistors by themselves give $6.79/7.786 = 0.872$. The low time is 3.6 % too long. @eq:fbk-555-switch then gives $V_\mathrm{d} = \qty{0.155}{V}$, near the $\qty{0.15}{V}$ that went into the simulation. With that ratio, the record of $\qty{10}{nF}$ gives $C = \qty{10.3}{nF}$. That is 3 % above its marking, within its 5 %, and inside the wide error of the meter. Its frequency is 4.3 % low, about 3 % from the capacitor and 1.7 % from the switch. Read with @eq:fbk-555 and no switch, the frequencies would put each capacitor 1.7 % higher than it is.

::: safety
Use only one battery of $\qty{9}{V}$, or USB, never the mains: this is the rule for every lab of this volume. Never let the two snaps of the battery or the two leads of its clip touch, and keep the battery away from keys and coins in a pocket: a short heats the wire and the battery in seconds. Take the battery off before each change of a part. Put the NE555 in with its notch as in step 2 of the set-up; a chip put in backwards gets hot. A part too hot to touch is a fault: take the battery off. The electrolytic capacitor goes in with its stripe to the ground, and its rating must be $\qty{16}{V}$ or more; a capacitor in reverse can burst. The sound input joins the ground of the circuit to the ground of the computer. So the laptop runs on its battery, with its charger out of the wall, or the input is a USB sound adapter. The sound card gets only the output of the divider, never the $\qty{9}{V}$ of the battery or pin 3 itself.
:::
:::
