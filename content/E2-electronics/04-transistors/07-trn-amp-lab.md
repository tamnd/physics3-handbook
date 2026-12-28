---
title: "Lab: an amplifier on a battery"
---

The amplifier of this chapter has been drawn and computed. In this lab you build it on a breadboard from a $\qty{9}{V}$ battery and measure it with the sound card of @sec:sig-sound-card. You measure its operating point with the multimeter, its gain from $\qty{20}{Hz}$ to $\qty{20}{kHz}$, and its distortion as the signal grows. The stage has an unbypassed resistor of $\qty{100}{Ω}$ in its emitter, so its gain is about 28 and set mostly by resistors. A wire across that resistor then gives the full gain, and you hear and see what it costs.

::: lab lab:trn-amp (The gain and the distortion of a common-emitter stage) {kind=home kit=maker}
*Goal.* Build a common-emitter stage of a 2N3904 on a $\qty{9}{V}$ battery. Measure its operating point, its gain from $\qty{20}{Hz}$ to $\qty{20}{kHz}$, and its second-harmonic distortion at $\qty{1}{kHz}$ with and without degeneration. Compare them with @eq:trn-bias, @eq:trn-degen and @fig:trn-distortion.

*Kit.* A 2N3904. A $\qty{9}{V}$ battery with a clip. Resistors of $\qty{47}{kΩ}$, $\qty{10}{kΩ}$ (four), $\qty{4.7}{kΩ}$, $\qty{820}{Ω}$, $\qty{220}{Ω}$ and $\qty{100}{Ω}$. Electrolytic capacitors of $\qty{10}{\mu F}$ (two) and $\qty{22}{\mu F}$, for at least $\qty{16}{V}$. A breadboard and jumper wires. The multimeter of the maker kit. The sound card, cables and program of @lab:sig-bode, and a way to fit a sine and its second harmonic to a record.

*Before you build: the lab in thought.* Take each step with real numbers.

1. *The bias.* With $R_\mathrm{E} = \qty{100}{Ω} + \qty{820}{Ω} = \qty{920}{Ω}$, @eq:trn-bias gives $I_\mathrm{C} = \qty{0.95}{mA}$ at $\qty{9.0}{V}$. The emitter sits at $\qty{0.88}{V}$, the base at $\qty{1.53}{V}$ and the collector at $\qty{9.0}{V} - \qty{0.95}{mA} \times \qty{4.7}{kΩ} = \qty{4.5}{V}$. A new battery gives up to $\qty{9.6}{V}$. Measure yours, and scale the numbers.
2. *The input.* The card should give a sine large beside its noise, and the stage needs about $\qty{10}{mV}$. A divider of $\qty{10}{kΩ}$ over $\qty{220}{Ω}$ does both. The stage has an input resistance of $\qty{47}{kΩ} \parallel \qty{10}{kΩ} \parallel (r_\pi + 151 \times \qty{100}{Ω}) = \qty{5.8}{kΩ}$, which lowers the $\qty{220}{Ω}$ to $\qty{212}{Ω}$. So $\qty{0.50}{V}$ from the card gives $\qty{10.4}{mV}$ at the node A of @fig:trn-lab-setup. The left channel reads the node A itself, so these numbers need not be exact.
3. *The output.* The collector sits at $\qty{4.5}{V}$, and the card must never see that. The capacitor of $\qty{10}{\mu F}$ blocks the steady voltage. A divider of two $\qty{10}{kΩ}$ then halves the signal. The input of the card, $\qty{20}{kΩ}$, sits in parallel with the lower one and makes the ratio $k = \qty{6.7}{kΩ}/\qty{16.7}{kΩ} = 0.40$. When the battery is joined, the capacitor charges, and the right channel sees a jump of up to $0.40 \times \qty{4.5}{V} = \qty{1.8}{V}$. The jump dies away with a time constant of a fifth of a second. Plug in the cable of the card only after the battery, and unplug it first.
4. *The gain.* The load of the divider and the card, $\qty{16.7}{kΩ}$, is in parallel with $R_\mathrm{C}$ and $r_\mathrm{o}$: together $\qty{3.57}{kΩ}$. With $1/g_\mathrm{m} = \qty{27}{Ω}$, @eq:trn-degen gives $\qty{3.57}{kΩ}/\qty{127}{Ω} = 28$ in the middle of the band. The right channel then reads $28 \times \qty{10.4}{mV} \times 0.40 = \qty{0.12}{V}$, well below the full scale.
5. *The band.* The $\qty{22}{\mu F}$ bypasses the $\qty{820}{Ω}$ only at high frequencies. Below its corner the gain falls towards $\qty{3.57}{kΩ}/\qty{947}{Ω} = 3.8$. The corner is where the capacitor matches $\qty{820}{Ω} \parallel \qty{127}{Ω} = \qty{110}{Ω}$, at $1/(2\pi \times \qty{110}{Ω} \times \qty{22}{\mu F}) = \qty{66}{Hz}$. The two coupling capacitors have corners below $\qty{3}{Hz}$. The Miller effect, $29 \times \qty{4}{pF}$ fed from $\qty{212}{Ω}$, acts only above $\qty{6}{MHz}$. So the plot should be flat from a few hundred hertz to $\qty{20}{kHz}$.
6. *The distortion.* With degeneration, $\qty{10}{mV}$ in gives $\qty{0.29}{V}$ at the collector and 0.46 % of second harmonic. With a wire across the $\qty{100}{Ω}$, @eq:trn-gain gives $\qty{3.57}{kΩ} \times \qty{36.9}{mS} = 132$. The $\qty{22}{\mu F}$, $\qty{7.2}{Ω}$ at $\qty{1}{kHz}$, now sits beside only $1/g_\mathrm{m} = \qty{27}{Ω}$ and takes about 4 %, so the gain is about 127. The wire also lowers the input resistance to about $\qty{2.8}{kΩ}$, and node A falls from $\qty{10.4}{mV}$ to $\qty{10.0}{mV}$. Then $\qty{0.50}{V}$ from the card gives $\qty{1.3}{V}$ at the collector and about 9 %. Keep the card at or below $\qty{0.5}{V}$ in that case, or the right channel goes beyond the full scale and the collector nears its limits.

*Set-up.*

1. Measure the voltage of the battery and every resistor with the multimeter.
2. Build the stage of @fig:trn-lab-setup without the card. Mind the poles of the capacitors. Their positive leads go to the base, to the collector and to the emitter side of the $\qty{820}{Ω}$.
3. Join the battery. Measure $V_\mathrm{B}$, $V_\mathrm{E}$ and $V_\mathrm{C}$ against the ground. Find $I_\mathrm{C}$ from $V_\mathrm{E}$ and $\qty{920}{Ω}$.
4. Calibrate $k$: join the left output of the card to the left input and, through the output divider only, to the right input. The ratio of the two readings is $k$.

::: figure fig:trn-lab-setup {fig=e2-04-lab-setup width=1}
The set-up of @lab:trn-amp. The left output of the card drives the divider of $\qty{10}{kΩ}$ and $\qty{220}{Ω}$; the left input reads its node A, the input of the stage. The stage is that of @fig:trn-amp, with an emitter of $\qty{100}{Ω}$ unbypassed and $\qty{820}{Ω}$ bypassed by $\qty{22}{\mu F}$. The output capacitor feeds a divider of two $\qty{10}{kΩ}$, and the right input reads its middle. The ground of the card is the negative pole of the battery.
:::

*Method.*

1. Set the card to $\qty{0.50}{V}$ at $\qty{1}{kHz}$. For each frequency of the plan, play a sine for one second and record both channels. A plan: $20$, $30$, $50$, $70$, $100$, $200$, $500$ Hz, $1$, $2$, $5$, $10$ and $20$ kHz.
2. From the middle half second of each record, fit the amplitude at the frequency played, as in @lab:sig-bode. The gain is the ratio of the amplitudes, right over left, divided by $k$.
3. At $\qty{1}{kHz}$, play the levels $0.1$, $0.2$, $0.5$ and $\qty{1.0}{V}$. Fit both the sine and its second harmonic to the right channel. Fit the left channel the same way, to see how much distortion the card itself brings.
4. Unplug the card. Put a wire across the $\qty{100}{Ω}$, plug in again, and repeat step 3 at $0.1$, $0.2$ and $\qty{0.5}{V}$. Read the left channel again too, since the wire changes the input resistance and so node A.

*Analysis.*

1. Compare the operating point with step 1 of the lab in thought, for your battery and your resistors.
2. Plot the gain against the frequency on log scales, with the model of steps 4 and 5. Where does it fall to $1/\sqrt2$ of its middle value?
3. Plot $\mathrm{HD}_2$ against the amplitude at the collector, the right amplitude divided by $k$, for both stages, as in @fig:trn-distortion(b). Does the distortion grow in proportion to the amplitude, as @eq:trn-hd2 says?
4. Find the ratio of the two distortions at the same output. Compare it with $1 + g_\mathrm{m} \times \qty{100}{Ω}$.

*A sample record.* The numbers are simulated, not measured. They come from the model of the 2N3904 of this chapter at $\qty{25}{°C}$, with $\qty{9.0}{V}$, $k = 0.40$ and a noise of 0.2 % on each amplitude. Your record will differ, and finding why is part of the lab.

| $f$ (Hz) | left (mV) | right (mV) | gain |
| --- | --- | --- | --- |
| 20 | 10.38 | 36.9 | 8.9 |
| 30 | 10.37 | 50.2 | 12.1 |
| 50 | 10.40 | 71.4 | 17.2 |
| 70 | 10.41 | 85.2 | 20.5 |
| 100 | 10.38 | 97.4 | 23.5 |
| 200 | 10.36 | 110.6 | 26.7 |
| 500 | 10.38 | 115.6 | 27.8 |
| 1000 | 10.39 | 116.7 | 28.1 |
| 2000 | 10.40 | 116.0 | 27.9 |
| 5000 | 10.38 | 116.3 | 28.0 |
| 10000 | 10.37 | 116.8 | 28.2 |
| 20000 | 10.38 | 116.0 | 28.0 |

| card (V) | 0.1 | 0.2 | 0.5 | 1.0 |
| --- | --- | --- | --- | --- |
| node A, with $\qty{100}{Ω}$ (mV) | 2.08 | 4.15 | 10.38 | 20.75 |
| collector, with $\qty{100}{Ω}$ (V) | 0.058 | 0.116 | 0.29 | 0.58 |
| $\mathrm{HD}_2$, with $\qty{100}{Ω}$ | 0.09 % | 0.18 % | 0.46 % | 0.92 % |
| node A, wire across (mV) | 2.00 | 4.00 | 10.01 | - |
| collector, wire across (V) | 0.25 | 0.51 | 1.29 | - |
| $\mathrm{HD}_2$, wire across | 1.9 % | 3.7 % | 9.2 % | - |

::: figure fig:trn-lab-record {fig=e2-04-lab-record width=1}
The sample record of @lab:trn-amp, simulated. (a) The gain against the frequency, with the model of the stage as a line. It is flat at 28 from a few hundred hertz up and falls below the corner near $\qty{66}{Hz}$. (b) The second-harmonic distortion at $\qty{1}{kHz}$ against the amplitude at the collector, with the $\qty{100}{Ω}$ in place and with a wire across it. Both grow in proportion to the amplitude, and the wire raises them about five times.
:::

The gain halves between $\qty{50}{Hz}$ and $\qty{30}{Hz}$ in the sample record, as step 5 expected. With the $\qty{100}{Ω}$ in place the distortion stays below 1 % up to more than half a volt. With the wire, the same output costs about five times as much distortion. At $\qty{0.29}{V}$ the line through the open dots gives 2.1 %, 4.6 times the 0.46 % with the $\qty{100}{Ω}$. That is close to $1 + g_\mathrm{m} \times \qty{100}{Ω} = 4.7$. A real card adds a little distortion of its own, often near 0.01 %. A real part has its own $\beta$ and Early voltage too.

::: safety
Use only $\qty{9}{V}$ DC or less, from a battery or from USB, never the mains: this is the rule for every lab of this volume. In this lab the only supply is the $\qty{9}{V}$ battery. Never join its two poles with a wire, since the short makes the wire and the battery hot. Put each electrolytic capacitor in the right way round, as in step 2 of the set-up. A capacitor put in backwards can get hot and burst. The card must see the collector only through the output capacitor, never its steady voltage. Start each record with the volume of the card low. Unplug the card and then the battery before you change the circuit.
:::
:::
