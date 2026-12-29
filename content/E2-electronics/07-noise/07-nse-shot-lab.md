---
title: "Lab: the electron charge from light"
---

A photocurrent is a stream of single electrons, and @eq:nse-shot says its noise is $2eI$ in each hertz. Measure that noise at several currents, and the slope against $I$ gives the charge of one electron. In this lab a red LED lights a photodiode, and the current flows through a load resistor at the input of the amplifier of @lab:nse-johnson-kb. The same card, program and calibration do the rest. The lab also gives the ratio $e/k_\mathrm{B}$ with no calibration at all.

::: lab lab:nse-shot-e (The electron charge from light) {kind=home kit=maker}
*Goal.* Measure the spectral density of the noise on a load resistor at six photocurrents from $\qty{2}{\mu A}$ to $\qty{50}{\mu A}$, and in the dark. Fit a straight line to the density against the current, and find $e$ within 10 %. From the dark run and the slope, find $e/k_\mathrm{B}$ without the calibration.

*Kit.* The amplifier, the tin and the calibration of @lab:nse-johnson-kb, with its battery of $\qty{9}{V}$. A BPW34 photodiode [@vishay2011bpw34] and a red TLDR5800 LED [@vishay2015redled]. Four AA cells in a holder. Resistors of 1 %: $\qty{10}{kΩ}$ for the load $R_\mathrm{L}$ and $\qty{220}{Ω}$. A pot of $\qty{100}{kΩ}$. Black tape and a strip of card to roll into a tube. The multimeter of the maker kit.

*Before you build: the lab in thought.* Take each step with real numbers.

1. *The idea.* The photocurrent $I$ flows through $R_\mathrm{L}$ and makes a DC voltage $V = IR_\mathrm{L}$. Its shot noise, $2eI$ in each hertz, flows through $R_\mathrm{L}$ too. The photodiode is a current source, and the input of the chip takes no current, so all of it does. It adds $2eIR_\mathrm{L}^2$ to the density at the input. A plot of $\bar{S}$ against $I$ is a straight line of slope $2eR_\mathrm{L}^2$. Its intercept is the floor of the amplifier plus the Johnson noise of $R_\mathrm{L}$.
2. *The bias.* The anode of the photodiode goes to $\qty{-4.5}{V}$, its cathode to the input and to $R_\mathrm{L}$. The photocurrent flows up through $R_\mathrm{L}$ into the cathode, so the input sits at $-IR_\mathrm{L}$. At $\qty{50}{\mu A}$ that is $\qty{-0.50}{V}$, well inside the input range of $\qty{-2.0}{V}$ to $\qty{+1.0}{V}$. The diode keeps at least $\qty{4}{V}$ in reverse, and its current hardly depends on that voltage (@sec:dio-zener-led).
3. *The size of the signal.* At $\qty{50}{\mu A}$ the shot noise is $\qty{4.0}{pA/Hz^{1/2}}$, which makes $\qty{40}{nV/Hz^{1/2}}$ on $\qty{10}{kΩ}$. The Johnson noise of $R_\mathrm{L}$ is $\qty{12.7}{nV/Hz^{1/2}}$, and the floor of the amplifier $\qty{9.4}{nV/Hz^{1/2}}$. The ratio of the shot term to the Johnson term is $IR_\mathrm{L}/(2k_\mathrm{B}T/e)$, the DC voltage over $\qty{51}{mV}$. At $\qty{0.5}{V}$ it is nearly 10.
4. *The light.* The cells give $\qty{6}{V}$ through $\qty{220}{Ω}$ and the pot. The LED current runs from about $\qty{45}{\mu A}$ to $\qty{19}{mA}$, below its limit of $\qty{50}{mA}$. At $\qty{19}{mA}$ the TLDR5800 gives about $\qty{2.4}{cd}$ in a narrow beam, whose intensity falls to half at 4 degrees from its axis. At its red of $\qty{648}{nm}$ a lumen carries about $\qty{13}{mW}$, so that is some $\qty{32}{mW}$ in each steradian. At $\qty{3}{cm}$ the beam brings about $\qty{3.6}{mW/cm^2}$ to the middle of the photodiode. Its $\qty{7.5}{mm^2}$ catch some $\qty{0.22}{mW}$, since the beam is weaker towards the edges. At $\qty{650}{nm}$ the BPW34 gives about $\qty{0.36}{A/W}$, 57 % of its $\qty{0.63}{A/W}$ at $\qty{950}{nm}$. So the photocurrent at full light is near $\qty{80}{\mu A}$, and the pot brings it down to $\qty{50}{\mu A}$. An LED at the bottom of its class, $\qty{1.0}{cd}$ at $\qty{20}{mA}$, gives 0.4 of that and needs a tube of about $\qty{2}{cm}$. The photodiode catches a small random share of the photons, and that brings a steady stream close to a Poisson stream. A flicker of the light itself would stay, so the LED runs from cells. Its own cells also keep its current out of the supply of the amplifier.
5. *The capacitance.* The BPW34 has about $\qty{25}{pF}$ in reverse, and the input adds some $\qty{15}{pF}$. With $\qty{10}{kΩ}$ that puts the corner near $\qty{400}{kHz}$, far above the band. No correction is needed.
6. *The dark current.* The data sheet gives $\qty{2}{nA}$ at $\qty{10}{V}$. That is $\qty{20}{\mu V}$ on $R_\mathrm{L}$, and its shot noise adds 0.03 % to the floor.
7. *The scatter.* The band, the segments and the scatter are those of @lab:nse-johnson-kb: 0.40 % for each record. Seven records spread from 250 to $\qty{1900}{nV^2/Hz}$ fix the slope to about 0.2 %.
8. *The room light.* A lamp on the power grid flickers at $\qty{100}{Hz}$ and its multiples, and its light adds a current with noise of its own. The tube of black tape and the closed tin keep it out.
9. *The calibration.* The amplifier and the setting of the card are those of the last lab, so its factor $K$ holds. Three readings set the uncertainty: the calibration, which gave 3.5 % on $k_\mathrm{B}$, the meter on $R_\mathrm{L}$, about 1 %, and the meter on DC volts, about 0.5 %.

*Set-up.*

1. Measure $R_\mathrm{L}$ with the multimeter, and write down its value.
2. Find the cathode of the photodiode with the meter on its diode range: the diode conducts when the red lead touches the anode.
3. In the circuit of @fig:nse-lab-setup (a), take out the resistor under test. Join the photodiode as in @fig:nse-shot-setup: its anode to $\qty{-4.5}{V}$, its cathode to the input. Put $R_\mathrm{L}$ from the input to ground.
4. Roll a tube of card about $\qty{3}{cm}$ long, and wrap it in black tape. Push the LED into one end and the photodiode into the other, face to face. Join the LED to its cells through $\qty{220}{Ω}$ and the pot, with its long lead towards the plus side.
5. Put the meter on DC volts across $R_\mathrm{L}$. Turn the pot to full light. The meter should read between $\qty{-0.40}{V}$ and $\qty{-0.50}{V}$. If it reads more, make the tube longer. If it reads less, make it shorter.
6. Put everything inside the biscuit tin, with the pot where you can reach it through the gap under the lid.

::: figure fig:nse-shot-setup {fig=e2-07-shot-setup width=1}
The circuit of @lab:nse-shot-e. The red LED runs from four AA cells through $\qty{220}{Ω}$ and a pot of $\qty{100}{kΩ}$. A tube of black tape about $\qty{3}{cm}$ long holds it face to face with the BPW34. The anode of the photodiode goes to $\qty{-4.5}{V}$, and its cathode to the load $R_\mathrm{L} = \qty{10}{kΩ}$ and to the input of the amplifier of @fig:nse-lab-setup. The meter reads the DC voltage on $R_\mathrm{L}$ before and after each record, and it is taken off during the record.
:::

*Method.*

1. Keep the setting of the card from @lab:nse-johnson-kb. If it changed, calibrate again as in step 1 of its method.
2. Take one cell out of the holder of the LED. Close the lid, wait a minute, and record $\qty{60}{s}$. This is the dark run.
3. Put the cell back. Turn the pot until the meter reads about $\qty{-20}{mV}$, and read the voltage to $\qty{0.1}{mV}$. Take the meter off $R_\mathrm{L}$: left on, it would put its own noise and the pick-up of its leads on the input. Close the lid, wait a minute, and record $\qty{60}{s}$. Then join the meter again, read the voltage, and take the mean of the two readings.
4. Do the same at about $-50$, $-100$, $-200$, $-350$ and $\qty{-500}{mV}$.
5. Save each record as a file without compression, with 48 000 samples each second.

*Analysis.*

1. Find the spectral density of each record as in the last lab, times $K^2$, and its mean $\bar{S}$ over the bins of the band.
2. For each run, find the photocurrent $I = \lvert V\rvert/R_\mathrm{L}$ with your measured $R_\mathrm{L}$.
3. Plot $\bar{S}$ against $I$, and fit a straight line by least squares. Do not force it through the origin.
4. The slope is $2eR_\mathrm{L}^2$. Divide by $2R_\mathrm{L}^2$ to find $e$.
5. Plot the residuals from the line, with 0.40 % of each $\bar{S}$ as its error bar. Do they scatter as the error bars say?
6. Compare the intercept with the dark run, and with the floor $S_0$ of the last lab plus $4k_\mathrm{B}TR_\mathrm{L}$.
7. Find $e/k_\mathrm{B}$ from the slope against $V$ and the Johnson noise of $R_\mathrm{L}$, as in the discussion below.
8. Make a list of the errors, each in per cent of $e$. Which one is the largest?

*A sample record.* The numbers are simulated, not measured, with the same model of the amplifier and the same scatter as in the last lab. The simulation again holds what the reader would not know. The meter reads $R_\mathrm{L}$ 0.5 % low, the room is $\qty{0.3}{K}$ warmer than the thermometer, and the calibration is 0.6 % high, as before. The band means are referred to the input, in $\mathrm{nV^2/Hz}$.

| Run | $\lvert V\rvert$ (mV) | $I$ (µA) | $\bar{S}$ |
| --- | --- | --- | --- |
| dark | 0 | 0 | 251.3 |
| 1 | 21.1 | 2.11 | 319.3 |
| 2 | 52.2 | 5.23 | 424.1 |
| 3 | 104.3 | 10.45 | 590.3 |
| 4 | 198.6 | 19.90 | 898.2 |
| 5 | 354.1 | 35.48 | 1397.9 |
| 6 | 497.5 | 49.85 | 1869.2 |

The meter read $R_\mathrm{L} = \qty{9.98}{kΩ}$.

::: figure fig:nse-shot-record {fig=e2-07-shot-record width=1}
The sample record of @lab:nse-shot-e, simulated. (a) The band means against the photocurrent, with the straight line of least squares. The dashed level is the dark run: the floor of the amplifier and the Johnson noise of $R_\mathrm{L}$. (b) The residuals from the line, with the scatter of each record as error bars.
:::

The line has an intercept of $\qty{252.0}{nV^2/Hz}$ and a slope of $(3.2402 \pm 0.0052) \times 10^{-11}$ in units of $\mathrm{V^2/Hz}$ for each ampere. That unit is $\mathrm{Ω^2\,C}$. So
$$ e = \frac{3.2402 \times 10^{-11}\ \Omega^2\,\mathrm{C}}{2 \times (9.98 \times 10^{3}\ \Omega)^2} = \qty{1.627e-19}{C} , $$
1.5 % above the exact value. The residuals in @fig:nse-shot-record (b) lie within two error bars, so the line is straight within the scatter. The intercept agrees with the dark run. It also agrees with the last lab: its floor, $\qty{87.7}{nV^2/Hz}$, plus its slope times $R_\mathrm{L}$, $\qty{163.4}{nV^2/Hz}$, makes $\qty{251.1}{nV^2/Hz}$.

Which error is the largest? The slope scatters by 0.16 %. The calibration gives 3.5 %, the meter on $R_\mathrm{L}$ 1 % and the meter on DC volts 0.5 %. So $e = (1.63 \pm 0.06) \times 10^{-19}$ C. The exact value lies inside, and the goal of 10 % is met. Part of the 1.5 % is known now: the calibration and $R_\mathrm{L}$ together push the result up by 1.7 %.

The calibration can be made to cancel. Against the voltage the slope is $\mathrm{d}\bar{S}/\mathrm{d}V = 2eR_\mathrm{L}$. The Johnson noise of the same resistor is $S_\mathrm{J} = 4k_\mathrm{B}TR_\mathrm{L}$. Their ratio is $e/(2k_\mathrm{B}T)$, and both pass through the same $K^2$ and the same $R_\mathrm{L}$. Here $\mathrm{d}\bar{S}/\mathrm{d}V = \qty{3.247e-15}{V/Hz}$, and the dark run less the floor gives $S_\mathrm{J} = \qty{163.6}{nV^2/Hz}$. At $\qty{294.15}{K}$ that makes $e/k_\mathrm{B} = \qty{1.168e4}{K/V}$, 0.6 % above the exact $\qty{1.1605e4}{K/V}$. The scatter of the two records gives 0.7 %. Besides that, only the thermometer and the meter on DC volts enter, with about 0.3 % and 0.5 %.

At $\qty{50}{\mu A}$ some $3 \times 10^{14}$ electrons pass each second. Their noise still shows that each one carries $\qty{1.6e-19}{C}$.

::: safety
Use only $\qty{9}{V}$ DC or less, from a battery or from USB, never the mains: this is the rule for every lab of this volume. Here the supplies are the battery of $\qty{9}{V}$ and four AA cells. Run the laptop on its own battery, with its charger unplugged. Never join the LED to its cells without the resistor of $\qty{220}{Ω}$: with the pot at zero, that resistor keeps the current near $\qty{20}{mA}$, well below the limit of $\qty{50}{mA}$. Do not look into the lit LED from close up. Check the polarity of each electrolytic capacitor and the notch of the chip, as in the last lab. Take both batteries off before each change of the circuit.
:::
:::
