---
title: "Lab: Planck's constant from LEDs"
---

Millikan needed a vacuum and a freshly cut metal surface to measure $h$, but you can do it on a table with LEDs. In the photoelectric effect a photon gives its energy to one electron. A light-emitting diode, an LED, does the reverse: an electron that the current pushes through it gives its energy to one photon. This lab uses six LEDs of different colours and the kit of a microcontroller board. The result is less accurate than Millikan's, and the reasons why are part of the lab.

## The LED as the photoelectric effect in reverse

An LED is a small crystal of a semiconductor in which two regions meet (@fig:pho-band-gap). One region has extra electrons in the conduction band, and the other has extra holes in the valence band. A voltage $V$ in the forward direction pushes electrons and holes into the region where they meet. When an electron falls from the conduction band into a hole, it gives a photon with an energy near the gap, $h\nu \approx E_\mathrm{g}$. So the gap of the material sets the colour of an LED. Red, orange and yellow LEDs are made of AlGaInP, a compound of aluminium, gallium, indium and phosphorus. Green, blue and violet LEDs are made of InGaN, a compound of indium, gallium and nitrogen.

Each electron that crosses gains the energy $eV$ from the source. To give a photon of $h\nu$, an electron needs about $eV \approx h\nu$. So the current is small until the voltage comes near $h\nu/e$, and then it grows fast. The voltage at which a chosen current flows, here $\qty{1}{mA}$, is the **turn-on voltage** $V_\mathrm{on}$ of the LED, and the simple model is

$$
eV_\mathrm{on} \approx h\nu = \frac{hc}{\lambda}.
$$ {#eq:pho-led}

A line of $V_\mathrm{on}$ against $\nu$ for several LEDs has the slope $h/e$, as the line of Millikan has. But the model is less exact than Einstein's equation. The current does not start at one sharp voltage. It grows as $e^{eV/(nk_\mathrm{B}T)}$, where $n$ is between 1 and 3 for most LEDs, so $V_\mathrm{on}$ depends on the chosen current. The thermal motion in the crystal gives the electrons and holes a spread of energies. The light of an LED also has a spread of wavelengths, about 20 to $\qty{30}{nm}$. In some materials a photon has more energy than $eV_\mathrm{on}$, and in others less. The lab shows how large these effects are.

## The lab

::: lab lab:pho-led-planck (Planck's constant from six LEDs) {kind=home kit=maker}
*Goal.* Measure the current through six LEDs of different colours against the voltage. Find the turn-on voltage $V_\mathrm{on}$ of each LED at $\qty{1}{mA}$. Then get $h$ from the slope of $V_\mathrm{on}$ against the frequency of the light.

*Kit.* You need the microcontroller board of the maker kit with its USB cable, the breadboard and wires. You also need six resistors: $\qty{10}{k\ohm}$, $\qty{4.7}{k\ohm}$, $\qty{2.2}{k\ohm}$, $\qty{1}{k\ohm}$, $\qty{470}{\ohm}$ and $\qty{220}{\ohm}$. The other parts are the six LEDs of the kit (red, orange, yellow, green, blue and violet), the multimeter, and the phone spectrometer of @lab:cri-phone-spectrometer. If you do not have the kit, do the analysis with the sample record below.

*Set-up.* Connect the $\qty{5}{V}$ pin through a resistor $R$ to the long leg of the LED, the anode. Connect the short leg, the cathode, to the ground pin, @fig:pho-led-circuit. Connect the point between the resistor and the LED to an analog input of the board. The input reads the voltage $V_\mathrm{b}$ across the LED with 10 bits: one step is $5/1024 = \qty{4.88}{mV}$. The current is the same in the resistor and the LED,

$$
I = \frac{V_5 - V_\mathrm{b}}{R},
$$ {#eq:pho-led-current}

where $V_5$ is the voltage of the $\qty{5}{V}$ pin. The analog input takes a current of less than $\qty{1}{\micro A}$, which you can ignore.

::: figure fig:pho-led-circuit {fig=q1-04-led-circuit width=0.6 alt="A circuit. A box on the left labelled board has three pins labelled 5 V, A0 and GND. A wire from the 5 V pin goes to a resistor labelled R and then to the top of an LED symbol, a triangle with a bar, with two small arrows that point away from it. The bottom of the LED goes back to the GND pin. A wire from the point between the resistor and the LED goes to the A0 pin, and a label V b is beside the LED. An arrow labelled I points down along the LED."}
The circuit of the lab. The board gives $V_5$ and reads $V_\mathrm{b}$ at its input A0. The current is $I = (V_5 - V_\mathrm{b})/R$.
:::

*Steps.*

1. Connect the board to a computer with the USB cable, and measure $V_5$ with the multimeter. It is often 0.5 to 2 percent below $\qty{5}{V}$.
2. Load a program that reads the input A0 and prints the reading in volts, $V_\mathrm{b} = 5 \times N/1024$ for the count $N$.
3. For each LED, put in each of the six resistors, from $\qty{10}{k\ohm}$ to $\qty{220}{\ohm}$, and write down $V_\mathrm{b}$. The current goes from about $\qty{0.2}{mA}$ to about $\qty{13}{mA}$.
4. Measure the peak wavelength of each LED with the phone spectrometer, at the $\qty{1}{k\ohm}$ resistor. Point the LED at the slit from a distance of some centimetres. If you do not have the spectrometer, take the peak wavelength from the data sheet of the LED.

*Analysis.*

1. For each reading compute $I$ by @eq:pho-led-current. Plot $\ln I$ against $V_\mathrm{b}$ for the six LEDs on one graph.
2. For each LED, find the two readings on each side of $\qty{1}{mA}$, and interpolate on a straight line in $\ln I$ to find $V_\mathrm{on}$.
3. Compute the frequency $\nu = c/\lambda$ of each peak wavelength.
4. Fit a straight line $V_\mathrm{on} = a + b\nu$ to the six points by least squares, with the standard error of the slope (math3:P2, Chapter 10). Then $h = eb$.

*A sample record.* The readings below are simulated, not measured. They come from a model in which each LED follows

$$
V_\mathrm{b} = V_\mathrm{x} + n\,\frac{k_\mathrm{B}T}{e}\ln\frac{I}{\qty{1}{mA}} + IR_\mathrm{s},
$$ {#eq:pho-led-model}

at $T = \qty{298.15}{K}$, where $k_\mathrm{B}T/e = \qty{25.69}{mV}$. The model has $n = 2$ and $R_\mathrm{s} = 8$ to $\qty{9}{\ohm}$ for the red, orange and yellow LEDs, and $n = 3$ and $R_\mathrm{s} = \qty{12}{\ohm}$ for the other three. Its values of $V_\mathrm{x}$, the voltage at $\qty{1}{mA}$ with no series resistance $R_\mathrm{s}$, are 1.80, 1.87, 1.92, 2.40, 2.60 and $\qty{2.98}{V}$. The model board has $V_5 = \qty{4.961}{V}$. Each reading has a random error of 0.6 of a step and is rounded to the step of the input. The six LEDs have true peaks at 630, 605, 590, 525, 470 and $\qty{405}{nm}$. Your LEDs are different, so use your own readings.

| LED | $\lambda$ (nm) | $\qty{10}{k\ohm}$ | $\qty{4.7}{k\ohm}$ | $\qty{2.2}{k\ohm}$ | $\qty{1}{k\ohm}$ | $\qty{470}{\ohm}$ | $\qty{220}{\ohm}$ | $V_\mathrm{on}$ (V) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| red | 631 | 1.743 | 1.787 | 1.826 | 1.885 | 1.948 | 2.041 | 1.808 |
| orange | 606 | 1.816 | 1.851 | 1.899 | 1.948 | 2.012 | 2.104 | 1.878 |
| yellow | 589 | 1.865 | 1.904 | 1.948 | 2.007 | 2.070 | 2.158 | 1.929 |
| green | 523 | 2.300 | 2.358 | 2.422 | 2.505 | 2.583 | 2.695 | 2.410 |
| blue | 469 | 2.495 | 2.554 | 2.612 | 2.686 | 2.773 | 2.886 | 2.607 |
| violet | 406 | 2.861 | 2.920 | 2.988 | 3.052 | 3.130 | 3.232 | 2.997 |

The columns under the resistors give $V_\mathrm{b}$ in volts, and $\lambda$ is the peak measured with the spectrometer. In @fig:pho-led-iv you see $\ln I$ against $V_\mathrm{b}$. Each LED gives an almost straight line, as @eq:pho-led-model has it. At the largest currents the line bends up a little, because $IR_\mathrm{s}$ adds to the voltage.

::: figure fig:pho-led-iv {fig=q1-04-led-iv width=1 alt="A plot of the current in milliamperes, from 0.1 to 20 on a logarithmic axis, against the voltage across the LED from 1.6 to 3.4 volts. Six rows of six dots, each joined by a line, rise from left to right. They are labelled red, orange, yellow, green, blue and violet from left to right. The red row starts near 1.74 volts and the violet row near 2.86 volts. A horizontal dashed line at 1 milliampere crosses all six rows."}
The current against the voltage of six LEDs, from the simulated sample record, not a measurement, on a logarithmic axis of the current. The dashed line marks $\qty{1}{mA}$, where each row gives its turn-on voltage.
:::

*The red LED.* The readings on each side of $\qty{1}{mA}$ are those with $\qty{4.7}{k\ohm}$ and $\qty{2.2}{k\ohm}$. By @eq:pho-led-current, $I_1 = (4.961 - 1.787)/4700 = \qty{0.6753}{mA}$ and $I_2 = (4.961 - 1.826)/2200 = \qty{1.4250}{mA}$. On a straight line in $\ln I$,

$$
V_\mathrm{on} = 1.787 + (1.826 - 1.787)\,\frac{\ln(1/0.6753)}{\ln(1.4250/0.6753)} = \qty{1.808}{V}.
$$

The peak at $\qty{631}{nm}$ has $h\nu = hc/\lambda = \qty{1.965}{eV}$, so $eV_\mathrm{on}$ is $\qty{0.157}{eV}$ below the energy of the photon.

The six points and the fit are in @fig:pho-led-fit. The fit gives the slope $b = (4.66 \pm 0.34) \times 10^{-15}\ \mathrm{V\,s}$ and the intercept $a = \qty{-0.395}{V}$, so

$$
h = eb = (7.47 \pm 0.55) \times 10^{-34}\ \mathrm{J\,s}.
$$

This is 12.8 percent above the exact $h$, and 1.5 standard errors from it. The residuals are $-0.014$, $-0.035$, $-0.050$, $+0.131$, $+0.020$ and $\qty{-0.052}{V}$, with the green LED far above the line.

::: figure fig:pho-led-fit {fig=q1-04-led-fit width=1 alt="A plot of the turn-on voltage in volts, from 1.6 to 3.2, against the frequency from 4.5 to 7.5 times 10 to the 14 hertz. Six dots rise from left to right, the first three close together near 1.8 to 1.9 volts and the last three at 2.41, 2.61 and 3.00 volts. A solid line labelled fit, h = 7.47 times 10 to the minus 34 J s, passes near the dots. A dashed line labelled slope h over e is less steep and lies above the first three dots and below the last three. The dots are labelled red, orange, yellow, green, blue and violet."}
The turn-on voltages at $\qty{1}{mA}$ of the six LEDs against the frequency at their peaks, from the simulated sample record, not a measurement. The solid line is the least-squares fit. The dashed line has the slope $h/e$ of the exact $h$ and goes through the mean of the points.
:::

*Result.* The sample record gives $h = (7.47 \pm 0.55) \times 10^{-34}\ \mathrm{J\,s}$, 13 percent above the exact value. The LEDs show that the energy of a photon grows in proportion to its frequency, with a slope of the right size. But they do not measure $h$ as well as Millikan's line does.

*Doubts.* The model knows why the result is high. In the model the offset $eV_\mathrm{on} - h\nu$ is $-0.157$, $-0.168$ and $\qty{-0.176}{eV}$ for the red, orange and yellow LEDs. For the green, blue and violet LEDs it is $+0.039$, $-0.037$ and $\qty{-0.057}{eV}$. So the two materials have different offsets. The three LEDs of each material give the slopes $3.60 \times 10^{-15}\ \mathrm{V\,s}$ and $3.59 \times 10^{-15}\ \mathrm{V\,s}$, both 13 percent below $h/e$. A line across the two materials is steeper because the offset jumps by about $\qty{0.15}{eV}$ between them. This is a systematic error: more readings do not make it smaller, and the standard error of the fit does not show it. Real LEDs show offsets of this size, of either sign.

The choice of the current also moves the result. At $\qty{0.5}{mA}$ the sample record gives a slope 10.3 percent above $h/e$, at $\qty{1}{mA}$ 12.8 percent and at $\qty{3}{mA}$ 16.3 percent. This is because the voltage grows with the current as $n\,k_\mathrm{B}T/e$ times $\ln I$, and $n$ is larger for the InGaN LEDs. Other errors are small: a step of the input is $\qty{4.88}{mV}$, and the interpolation in $\ln I$ adds less than $\qty{2}{mV}$. A tolerance of 5 percent in $R$ changes $I$ by 5 percent and $V_\mathrm{on}$ by $3 \times \qty{25.7}{mV} \times 0.05 = \qty{3.9}{mV}$ at the most. The light of an LED has a width of about 4 to 6 percent of its wavelength. Its peak moves by some nanometres with the current and the temperature. An error of $\qty{2}{nm}$ in the peak at $\qty{631}{nm}$ changes $\nu$ by 0.3 percent.

The violet LED shows the size of the offsets at one point. Its peak at $\qty{406}{nm}$ has $h\nu = \qty{3.054}{eV}$, and $V_\mathrm{on} = \qty{2.997}{V}$: the simple model of @eq:pho-led is good to 2 percent for this LED. For the red LED it is good to 8 percent.

*Your record.* Make the same table and the two plots with your LEDs. Is your slope within 20 percent of $h/e$? Fit the LEDs of each material by themselves and compare the slopes. Choose $\qty{0.5}{mA}$ and $\qty{3}{mA}$ in place of $\qty{1}{mA}$ and see how $h$ changes.

::: safety
Always put a resistor of at least $\qty{220}{\ohm}$ in series with the LED. With no resistor, an LED on the $\qty{5}{V}$ pin takes too much current and fails. Do not look into the violet LED from a short distance. Its light at $\qty{405}{nm}$ is near the ultraviolet, and the eye sees it as dim, so you do not notice that it is bright. Look at the LEDs from the side, or through the spectrometer.
:::
:::

An LED of $\qty{1}{mA}$ at $\qty{2}{V}$ takes $\qty{2}{mW}$ and sends out a part of it as light. The best LEDs of today change more than half of the electric power into light. A lamp with a filament at $\qty{2700}{K}$ sends out only about 5 percent of its power as visible light (@mis:bbr-black-looks-black).
