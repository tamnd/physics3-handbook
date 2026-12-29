---
title: "Lab: Boltzmann's constant from a resistor"
---

A resistor at room temperature makes a noise of $4k_\mathrm{B}TR$ in each hertz. Measure that noise for several resistors, and the slope against $R$ gives $4k_\mathrm{B}T$. A thermometer gives $T$, so the noise of a resistor measures Boltzmann's constant. In this lab you build a quiet amplifier with a gain of about 1000 from one OPA2134 on a battery of $\qty{9}{V}$. The sound card records its output, and a short program finds the spectral density. A cup of ice water gives a second temperature.

::: lab lab:nse-johnson-kb (Boltzmann's constant from a resistor) {kind=home kit=maker}
*Goal.* Measure the spectral density of the Johnson noise of six resistors from $\qty{10}{kΩ}$ to $\qty{1}{MΩ}$ at room temperature, and of two of them in ice water. Fit the excess over the noise of the amplifier against $R$, and find $k_\mathrm{B}$ within 10 %. Check that the noise falls with the temperature as @eq:nse-johnson says.

*Kit.* An OPA2134 in a case of eight pins [@ti2024opa2134]. A battery of $\qty{9}{V}$ with its clip [@energizer2019]. Resistors of 1 %: $\qty{10}{kΩ}$ (four), $\qty{47}{kΩ}$, $\qty{100}{kΩ}$ (three), $\qty{220}{kΩ}$, $\qty{470}{kΩ}$, $\qty{1}{MΩ}$, $\qty{1}{kΩ}$ (two) and $\qty{100}{Ω}$. Electrolytic capacitors of $\qty{100}{\mu F}$ (four) and $\qty{10}{\mu F}$ (one), rated $\qty{16}{V}$ or more. A breadboard and short jumper wires. The multimeter of the maker kit. The sound card of @sec:sig-sound-card with a line input, its cables to the breadboard, and a free sound editor. A short program that finds the spectral density of a record by Welch's method, as in @sec:nse-describing. A metal biscuit tin with a lid, a small plastic bag that seals, a cup low enough to stand in the tin with its lid on, ice, water and a kitchen thermometer.

*Before you build: the lab in thought.* Take each step with real numbers.

1. *The supply.* The battery gives $\qty{9}{V}$, and two resistors of $\qty{10}{kΩ}$ split it into $\pm\qty{4.5}{V}$ about a middle point, the ground of the circuit. A capacitor of $\qty{100}{\mu F}$ across each resistor holds the middle steady. The OPA2134 runs from $\pm\qty{2.5}{V}$ to $\pm\qty{18}{V}$. At $\pm\qty{4.5}{V}$ its inputs work from $\qty{-2.0}{V}$ to $\qty{+1.0}{V}$, and its output swings from $\qty{-4.0}{V}$ to $\qty{+3.3}{V}$. Ground, in the middle, is inside both. The top of the input range lies $\qty{3.5}{V}$ below the upper supply, so the battery must stay above about $\qty{8}{V}$. Its two amplifiers take about $\qty{8}{mA}$, and the divider $\qty{0.45}{mA}$. A battery that gives about $\qty{600}{mA h}$ at $\qty{10}{mA}$ (@sec:ckt-parts-as-models) lasts some 70 hours, though not all of them above $\qty{8}{V}$.
2. *The gain.* The first stage is the non-inverting amplifier of @fig:nse-amp-model (b), with $R_\mathrm{f} = \qty{100}{kΩ}$ and $R_\mathrm{g} = \qty{1}{kΩ}$, a gain of 101. The second has $\qty{10}{kΩ}$ and $\qty{1}{kΩ}$, a gain of 11. Together they give 1111. A capacitor of $\qty{100}{\mu F}$ in series with each $R_\mathrm{g}$ makes the gain 1 for DC. So the offset of the chip, up to $\qty{3.5}{mV}$, is not amplified 1111 times into a supply. The capacitor cuts the gain below $1/(2\pi \times \qty{1}{kΩ} \times \qty{100}{\mu F}) = \qty{1.6}{Hz}$, far below the band. The first stage has $\qty{8}{MHz}/101 = \qty{79}{kHz}$ of bandwidth.
3. *The size of the signal.* At $\qty{21}{°C}$, $\qty{1}{MΩ}$ gives $\qty{127.5}{nV/Hz^{1/2}}$. At the card that is $\qty{142}{\mu V/Hz^{1/2}}$. From $\qty{20}{Hz}$ to $\qty{20}{kHz}$ that would make $\qty{20}{mV}$ rms, but the capacitance of step 5 cuts the top of the band, and about $\qty{15}{mV}$ remains. A line input has a full scale near $\qty{1}{V}$ in amplitude, so the noise is far from clipping. The floor of a cheap card is near $\qty{0.25}{\mu V/Hz^{1/2}}$, which is $\qty{0.2}{nV/Hz^{1/2}}$ at the input.
4. *The floor of the amplifier.* From @sec:nse-amplifiers, $e_\mathrm{n} = \qty{8}{nV/Hz^{1/2}}$ and the divider of $\qty{990}{Ω}$ add up to $\qty{8.9}{nV/Hz^{1/2}}$. The $1/f$ noise raises the mean over the band a little, to about $\qty{9.3}{nV/Hz^{1/2}}$. That is a floor $S_0$ of about $\qty{87}{nV^2/Hz}$. A resistor of $\qty{10}{kΩ}$ adds $\qty{162}{nV^2/Hz}$, about twice the floor, and $\qty{1}{MΩ}$ adds nearly 190 times it. The current noise gives $\qty{3}{nV/Hz^{1/2}}$ through $\qty{1}{MΩ}$, which adds 0.06 % to its mean square. The bias current, $\qty{5}{pA}$, puts only $\qty{5}{\mu V}$ across it.
5. *The capacitance.* The input of the chip has about $\qty{6}{pF}$ to ground, and the breadboard and the wires add some more: say $C = \qty{15}{pF}$ in all. With $\qty{1}{MΩ}$ that makes a low-pass at $\qty{10.6}{kHz}$, and the mean of $|H|^2$ over the band is 0.990. For $\qty{470}{kΩ}$ it is 0.998, and below that the loss is under 0.05 %. So $\qty{1}{MΩ}$ is the largest useful resistor. With $\qty{10}{MΩ}$ the corner would fall to $\qty{1}{kHz}$, inside the band.
6. *The band.* Measure from $\qty{400}{Hz}$ to $\qty{1.6}{kHz}$. That is well above the $1/f$ corner of the chip, near $\qty{90}{Hz}$, and well below the corner of the capacitance. Leave out the bins within $\qty{3}{Hz}$ of a multiple of $\qty{50}{Hz}$, where hum may stand. Of the 1201 bins of $\qty{1}{Hz}$, 1032 remain. Where the power grid runs at $\qty{60}{Hz}$, leave out the multiples of $\qty{60}{Hz}$.
7. *The scatter.* Record $\qty{60}{s}$ and cut it into 60 segments of $\qty{1}{s}$. Each bin of $\qty{1}{Hz}$ is the mean of 60 spectra, so it scatters by $1/\sqrt{60} = 12.9$ %. The mean of 1032 independent bins scatters by $12.9\,\%/\sqrt{1032} = 0.40$ %. The bins are independent only if the program cuts the segments without a window, which some programs call a rectangular or boxcar window. Most programs use a Hann window unless told otherwise. Then neighbouring bins share their noise, and the band mean scatters by about 0.56 %. So set the program to no window. A segment of $\qty{1}{s}$ holds whole cycles of $\qty{50}{Hz}$, so the hum still stays near its own bins.
8. *The temperatures.* Room temperature, read as $\qty{21.0}{°C}$, is $\qty{294.15}{K}$, and ice water is $\qty{273.15}{K}$. Their ratio is 0.929, so in ice the mean square of the noise of a resistor falls by 7.1 %. That is many times the scatter of 0.40 %. Water conducts, so the resistor goes into a sealed bag. Ten minutes in the water bring it to the temperature of the water.
9. *The calibration.* The card records numbers, not volts. Play a sine of $\qty{200}{Hz}$ at about $\qty{0.30}{V}$ rms from its output, through a divider of $\qty{100}{kΩ}$ and $\qty{100}{Ω}$, into the input of the amplifier. That is about $\qty{300}{\mu V}$ at the input and $\qty{333}{mV}$ rms at the card, an amplitude of $\qty{0.47}{V}$. That is nearly half of its full scale. The meter reads the $\qty{0.30}{V}$ to about 1 %, as @sec:sig-sound-card did, and the three readings of the calibration set the uncertainty of the lab.

*Set-up.*

1. Measure the resistors with the multimeter, and write down each value. Measure the $\qty{100}{Ω}$ too, after touching the leads together and subtracting their resistance.
2. Build the circuit of @fig:nse-lab-setup (a) with short wires. Mind the polarity of each electrolytic capacitor: its minus side goes to ground or to the lower supply, as in the figure. Mind the notch of the OPA2134: pin 1 sits to its left, as you look from above with the notch up. Join the battery last.
3. Measure the two supplies against the middle point. Each should be near $\qty{4.5}{V}$, and the battery above $\qty{8}{V}$. Measure the DC at the output: it should be within some millivolts of ground.
4. Put the breadboard inside the biscuit tin, and join the tin to the ground of the circuit with a wire. Bring the cable to the card out through a small gap under the lid.
5. Run the laptop on its battery, with the charger pulled out of the laptop. In the settings of the card, turn off automatic gain and every enhancement of the sound, and set the input level so that the calibration sine of step 9 reads near half of full scale. Do not change that level again.
6. Solder or clip each resistor to two short wires, and seal it in the bag. The ends of the wires stay out of the bag. Stand the cup of water in a small tray inside the tin, next to the breadboard.

::: figure fig:nse-lab-setup {fig=e2-07-lab-setup width=1}
The amplifier of @lab:nse-johnson-kb. (a) The resistor $R$ under test, in its bag in a cup of water, at the non-inverting input of the first half of an OPA2134, with a gain of 101. The second half adds a gain of 11. A capacitor of $\qty{100}{\mu F}$ in series with each $\qty{1}{kΩ}$ makes the gain 1 for DC. A capacitor of $\qty{10}{\mu F}$ takes the output to the line input of the card. Below: the battery of $\qty{9}{V}$, split into $\pm\qty{4.5}{V}$ by two resistors of $\qty{10}{kΩ}$, each with $\qty{100}{\mu F}$ across it. (b) The calibration: the output of the card drives the input through $\qty{100}{kΩ}$ and $\qty{100}{Ω}$, and the meter reads the output of the card.
:::

*Method.*

1. Calibrate. Join the divider of @fig:nse-lab-setup (b) to the input in place of the resistor. Play a sine of $\qty{200}{Hz}$, read the meter on AC volts, and record $\qty{10}{s}$ with the sound editor. Then take the divider out.
2. Join a short wire from the input to ground. Close the lid, wait a minute, and record $\qty{60}{s}$. This is the floor $S_0$.
3. Put each resistor, from $\qty{10}{kΩ}$ to $\qty{1}{MΩ}$, from the input to ground, in its bag in the cup of water at room temperature. Read the thermometer in the water. Close the lid, wait a minute, and record $\qty{60}{s}$.
4. Fill the cup with ice and water, and stir. When the thermometer reads $\qty{0}{°C}$, put the $\qty{470}{kΩ}$ in, wait ten minutes, and record $\qty{60}{s}$. Do the same with the $\qty{1}{MΩ}$.
5. Record the wire again at the end. If the two records of the wire differ by more than 1 %, something changed during the runs.
6. Save each record as a file without compression, with 48 000 samples each second.

*Analysis.*

1. Find the rms value of the calibration sine in the record, in units of the full scale, from the bin at $\qty{200}{Hz}$. The voltage at the input is the reading of the meter times $100/(100 + 100\,000)$, with your measured values. Their ratio $K$ turns a reading of the card into a voltage at the input.
2. Let the program find the spectral density of each record, with segments of $\qty{1}{s}$, no overlap and no window. Multiply it by $K^2$, so that it is the density at the input, in $\mathrm{V^2/Hz}$.
3. For each record, take the mean $\bar{S}$ over the bins of the band. Take $S_0$ as the mean of the two records of the wire.
4. For each resistor, the excess $\bar{S} - S_0$ is its Johnson noise, times the mean of $|H|^2$ of step 5 of the lab in thought. Divide by that mean, using $C = \qty{15}{pF}$.
5. Plot the excess against $R$, with the runs at room temperature and in ice in two colours. Fit a line through the origin to each set. The slope is $4k_\mathrm{B}T$. Divide by $4T$, with $T$ from the thermometer in kelvin.
6. For each resistor, find $k_\mathrm{B}$ from its own excess. Do they agree within their scatter?
7. Find the ratio of the excess in ice to that at room temperature for $\qty{1}{MΩ}$, and compare it with the ratio of the temperatures.
8. Make a list of the errors, each in per cent of $k_\mathrm{B}$: the scatter of the slope, the three readings of the calibration, the thermometer and the capacitance. Which one is the largest?

*A sample record.* The numbers are simulated, not measured. They come from @eq:nse-amp-total with the numbers of the data sheet, and from a scatter of each bin as 60 averaged segments give it. The simulation holds what the reader would not know. The water is $\qty{0.3}{K}$ warmer than the thermometer reads, and the ice water $\qty{0.2}{K}$ warmer. The capacitance is $\qty{17}{pF}$, not 15. And the meter reads the calibration sine 0.6 % high. Lines of hum stand at $\qty{50}{Hz}$ and its multiples. Your record will differ, and finding why is part of the lab.

The meter read $\qty{301.2}{mV}$ across the output of the card, with a divider of $\qty{99.7}{kΩ}$ and $\qty{100.2}{Ω}$. So the sine at the input was $\qty{302.4}{\mu V}$ rms. The table lists the band means, referred to the input, in $\mathrm{nV^2/Hz}$.

| Run | $R$ (kΩ) | $T$ (K) | $\bar{S}$ | excess$/\overline{\lvert H\rvert^2}$ | $k_\mathrm{B}$ ($10^{-23}$ J/K) |
| --- | --- | --- | --- | --- | --- |
| wire | 0 | 294.15 | 87.9 | | |
| 10 kΩ | 10.02 | 294.15 | 253.7 | 165.9 | 1.407 |
| 47 kΩ | 46.9 | 294.15 | 861.7 | 774.0 | 1.403 |
| 100 kΩ | 99.7 | 294.15 | 1728.6 | 1641.0 | 1.399 |
| 220 kΩ | 219.4 | 294.15 | 3671.1 | 3585.1 | 1.389 |
| 470 kΩ | 468.5 | 294.15 | 7751.8 | 7680.8 | 1.393 |
| 1 MΩ | 996.2 | 294.15 | 16231.3 | 16302.3 | 1.391 |
| 470 kΩ, ice | 468.5 | 273.15 | 7223.8 | 7151.6 | 1.397 |
| 1 MΩ, ice | 996.2 | 273.15 | 14996.1 | 15055.0 | 1.383 |
| wire, end | 0 | 294.15 | 87.6 | | |

::: figure fig:nse-lab-spectra {fig=e2-07-lab-spectra width=1}
Spectra of the sample record of @lab:nse-johnson-kb, simulated, referred to the input, on logarithmic scales from $\qty{20}{Hz}$ to $\qty{20}{kHz}$. The bins of $\qty{1}{Hz}$ are averaged in groups of equal width on the log scale, leaving out the lines of hum, which are drawn on their own. From the bottom: the wire, $\qty{100}{kΩ}$ and $\qty{1}{MΩ}$. The wire rises below about $\qty{100}{Hz}$ with the $1/f$ noise of the chip. The noise of $\qty{1}{MΩ}$ falls above about $\qty{9}{kHz}$, where the capacitance at the input shorts it. The shaded strip is the band of the analysis.
:::

::: figure fig:nse-lab-fit {fig=e2-07-lab-fit width=1}
The analysis of the sample record. (a) The excess over the floor of the amplifier, corrected for the capacitance, against $R$, with the lines through the origin at room temperature (dots) and in ice water (open circles). The slope in ice is 7.5 % lower. (b) The value of $k_\mathrm{B}$ from each resistor, with the scatter of its record as error bars. The dashed line is the exact value, $\qty{1.380649e-23}{J/K}$.
:::

The floor is $S_0 = \qty{87.7}{nV^2/Hz}$, or $\qty{9.37}{nV/Hz^{1/2}}$, as step 4 predicted. The two records of the wire agree within 0.4 %. The line through the origin at room temperature has a slope of $1.637 \times 10^{-20}$ in units of $\mathrm{V^2/Hz}$ for each ohm, which is the unit J. So
$$ k_\mathrm{B} = \frac{1.637 \times 10^{-20}\ \mathrm{J}}{4 \times 294.15\ \mathrm{K}} = \qty{1.391e-23}{J/K} , $$
0.8 % above the exact value. The two runs in ice give $\qty{1.386e-23}{J/K}$. For $\qty{1}{MΩ}$ the excess in ice is 0.9235 of that at room temperature. The ratio of the temperatures is 0.9286. With a scatter of 0.6 % in the ratio of two records, the two agree.

Which error is the largest? The scatter of the slope, from the 0.40 % of each record, is 0.3 %. The values of $k_\mathrm{B}$ from the single resistors lie within two error bars of the fit, in @fig:nse-lab-fit (b). The thermometer, good to about $\qty{1}{°C}$, gives 0.3 %. An error of $\qty{3}{pF}$ in the capacitance moves the point of $\qty{1}{MΩ}$ by 0.4 %, and the slope by about 0.3 %. The calibration is far larger. The meter reads AC volts and resistance to about 1 % each, and the density goes as the square of the voltage. So the three readings give about 3.5 % on $k_\mathrm{B}$. The result is $k_\mathrm{B} = (1.39 \pm 0.05) \times 10^{-23}$ J/K. The exact value lies well inside, and the goal of 10 % is met with room to spare.

The record has one more check in it. The noise of $\qty{1}{MΩ}$ in @fig:nse-lab-spectra falls to half its mean square near $\qty{9.4}{kHz}$, not at the $\qty{10.6}{kHz}$ of step 5. So the capacitance is nearer $\qty{17}{pF}$. With that value the point of $\qty{1}{MΩ}$ gives $\qty{1.395e-23}{J/K}$, 0.3 % higher. Without any correction it would give $\qty{1.377e-23}{J/K}$. The correction is small here, and it would not be for a larger resistor.

Johnson found $k_\mathrm{B}$ 8 % too low in 1928, with tubes and a thermocouple meter (@sec:nse-johnson). A chip of a few dollars, a sound card and a cup of ice water now do better than 4 %. The method has not changed. The noise of a resistor is still its temperature, measured in volts.

::: safety
Use only $\qty{9}{V}$ DC or less, from a battery or from USB, never the mains: this is the rule for every lab of this volume. Here the only supply is one battery of $\qty{9}{V}$. Run the laptop on its own battery, with its charger unplugged. That keeps the mains out of the circuit, and it keeps out a loop of hum through the ground of the charger as well. Keep the water in its tray inside the tin, and keep the cup far from the computer and the card. Dry your hands before you touch the circuit or the computer. An electrolytic capacitor put in backwards can get hot and burst, so check the minus side of each one before you join the battery. Put the chip in the right way round, with the notch as in step 2 of the set-up. A chip put in backwards gets hot within seconds. Take the battery off before each change of the circuit.
:::
:::
