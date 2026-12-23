---
title: "Lab: the temperature of a torch filament"
---

How hot is the filament of a torch bulb? It is a coil of tungsten wire, thinner than a hair, in a glass bulb with no air. The current heats it until it sends out light, at about $\qty{2000}{K}$. You cannot put a thermometer on it, but the filament is its own thermometer. The resistance of tungsten grows by a factor of more than 10 between room temperature and a white heat. In this lab you measure the resistance of the filament, cold and hot, and read its temperature from a table. Then you test how the power of the bulb grows with the temperature, and you check the temperature with the phone spectrometer of Chapter 1.

## Resistance as a thermometer

To read a temperature from a resistance, you need a table for tungsten. In 1925 William Forsythe and Alfred Worthing made one at a laboratory of the lamp works of General Electric in Cleveland. They measured the properties of tungsten from room temperature to its melting point, $\qty{3655}{K}$ [@forsythe1925]. Their table gives the resistance $R'$ of a wire $\qty{1}{cm}$ long and $\qty{1}{cm}$ thick at each temperature. It also gives the power $W'$ that this wire sends out as radiation. A wire of the length $L$ and the diameter $d$, both in centimetres, has the resistance $R'L/d^2$ and sends out the power $W'Ld$. The size of the wire cancels in the ratio of two resistances of the same filament. So take the resistance $R_\mathrm{f}$ of a filament at the temperature $T$ and its resistance $R_{295}$ at $\qty{295}{K}$. Their ratio is a function of $T$ only:
$$
\frac{R_\mathrm{f}}{R_{295}} = \frac{R'(T)}{R'(\qty{295}{K})}.
$$ {#eq:bbr-filament-ratio}
The table starts at $\qty{300}{K}$, and a straight line through its first two rows gives $R'(\qty{295}{K}) = 7.026 \times 10^{-6}\ \Omega$. @fig:bbr-tungsten-resistance shows the ratio. It is 7.59 at $\qty{1500}{K}$ and 12.01 at $\qty{2200}{K}$. E1 uses the recommended values of Desai and others for the resistivity of tungsten [@desai1984a]. These values give the same ratio within 1.5 percent from $\qty{300}{K}$ to $\qty{3000}{K}$. But @eq:bbr-filament-ratio holds only for pure tungsten that is at one temperature along its length. Near the ends of the filament this condition fails, because the leads cool them.

::: figure fig:bbr-tungsten-resistance {fig=q1-03-tungsten-resistance width=1 alt="A plot of the resistance over its value at 295 K, from 0 to 25, against temperature from 0 to 3600 K. A shaded band covers 1500 to 2250 K. Small dots, named in a legend as Forsythe and Worthing 1925, run from 1 at 300 K on a line that bends a little upward to 22.1 at 3655 K. Open circles, named in the legend as Desai and others 1984, lie on the same line from 300 to 3600 K, a little above it at the right end. In the band the ratio runs from 7.6 to 12.3."}
The resistance of tungsten over its value at $\qty{295}{K}$, from the table of Forsythe and Worthing (dots) [@forsythe1925] and from the resistivities of Desai and others (circles) [@desai1984a]. These are published measurements, not simulated values. The shaded band is the range of the lab.
:::

::: example ex:bbr-filament-lookup (A temperature from a resistance)
A bulb has $R_{295} = 0.69436\ \Omega$. At one setting the voltage across it is $\qty{1.843}{V}$, and the current is $\qty{0.25213}{A}$. Find the temperature of the filament.

The resistance is $R_\mathrm{f} = 1.843/0.25213 = 7.3098\ \Omega$, and $R_\mathrm{f}/R_{295} = 7.3098/0.69436 = 10.5274$. The table gives the ratio 10.0697 at $\qty{1900}{K}$ and 10.7031 at $\qty{2000}{K}$. A straight line between the two rows gives
$$
T = \qty{1900}{K} + \qty{100}{K} \times \frac{10.5274 - 10.0697}{10.7031 - 10.0697} = \qty{1972.3}{K}.
$$
Here the ratio grows by 0.0063 for each kelvin. So an error of 1 percent in $R_{295}$ gives an error of about $\qty{16.5}{K}$ in $T$.
:::

## Power and temperature

The bulb also lets you test how the radiated power grows with the temperature. The electric power that goes into the filament, $P = V_\mathrm{b}I$, leaves it in two ways. Part goes out as radiation, and part is heat that the two thick leads conduct away from its ends. There is no air in the bulb to carry heat. If the filament sends out radiation as a grey body at one temperature, then by @eq:bbr-stefan the radiated power is
$$
P_\mathrm{rad} = \varepsilon(T)\,\sigma A T^4,
$$ {#eq:bbr-filament-power}
where $A$ is the surface of the filament and $\varepsilon(T)$ is its emissivity. Here the emissivity is the ratio of the total exitance of the filament to that of a black body. The filament also absorbs radiation from the room, but at $\qty{1500}{K}$ this is less than 0.2 percent of what it sends out, because $(295/1496)^4 = 0.0015$. Tungsten is far from black. From the powers $W'$ of Forsythe and Worthing, its emissivity is 0.195 at $\qty{1500}{K}$, 0.266 at $\qty{2000}{K}$ and 0.286 at $\qty{2200}{K}$. It grows almost in proportion to $T$, so the radiated power grows as $T^5$, not as $T^4$. On logarithmic axes, $\ln P$ against $\ln T$ is a straight line with the slope 5 if all the power is radiated. The leads take a larger part of the power at low temperature, and this makes the slope smaller.

## The lab

::: lab lab:bbr-filament (The temperature of a torch filament) {kind=home kit=maker}
*Goal.* Measure the resistance of a torch filament at room temperature and at six settings. Find each temperature from @eq:bbr-filament-ratio, and fit the slope of $\ln P$ against $\ln T$. Check two of the temperatures with the spectrum of the bulb.

*Kit.* A torch bulb of $\qty{2.5}{V}$ and $\qty{0.3}{A}$ with a holder, two AA cells in a holder, and the multimeter of the maker kit. Four resistors with a tolerance of 1 percent: $\qty{220}{\ohm}$, and $\qty{1.0}{\ohm}$, $\qty{2.2}{\ohm}$ and $\qty{4.7}{\ohm}$ that are rated for at least $\qty{0.5}{W}$. The resistors are an addition to the kit of the plan of this volume. A thermometer for the room, and the phone spectrometer of @lab:cri-phone-spectrometer. If you do not have the kit, do the analysis with the sample record below.

*Set-up.* Connect the cells, a resistor $R_\mathrm{s}$ and the bulb in one loop, @fig:bbr-filament-circuit. The current is the voltage $V_\mathrm{s}$ across the resistor divided by $R_\mathrm{s}$. Measure the voltage $V_\mathrm{b}$ with the probes on the contacts of the holder, not on the wires. Then the resistance of the wires is not part of the reading. With one multimeter, measure the two voltages one after the other. A voltmeter takes a current of less than $\qty{1}{\micro A}$, which you can ignore.

::: figure fig:bbr-filament-circuit {fig=q1-03-filament-circuit width=0.5 alt="A circuit of one loop. On the left a battery of two cells, labelled E. The top wire leads to a resistor labelled R s, and the right side holds a lamp, labelled bulb. A voltmeter labelled V s is connected across the resistor, above it, and a second voltmeter labelled V b across the lamp, to its right. An arrow labelled I on the bottom wire points to the left."}
The circuit of the lab. The current is $I = V_\mathrm{s}/R_\mathrm{s}$, and the resistance of the filament is $R_\mathrm{f} = V_\mathrm{b}/I$.
:::

*Steps.*

1. Read the temperature of the room. Leave the bulb off for some minutes before the cold measurement.
2. The cold resistance: use one cell and the $\qty{220}{\ohm}$ resistor. The current is about $\qty{7}{mA}$, and it warms the filament by about $\qty{0.2}{K}$, which changes $R_\mathrm{f}$ by 0.1 percent. Read $V_\mathrm{s}$, and $V_\mathrm{b}$ on the range of $\qty{200}{mV}$. Do not use the ohm range of the meter. Its leads and contacts add about $\qty{0.2}{\ohm}$, a third of the resistance of the cold filament.
3. The hot settings: with one cell, use $R_\mathrm{s} = \qty{4.7}{\ohm}$, $\qty{2.2}{\ohm}$ and $\qty{1.0}{\ohm}$ (settings 1 to 3). With two cells, use the same three resistors (settings 4 to 6). At each setting, wait 10 seconds and read $V_\mathrm{b}$ and $V_\mathrm{s}$.
4. At settings 4, 5 and 6, take a photo of the bulb through the spectrometer. Lock the exposure, and make it shorter for the brighter settings so that no part of the band is white. Without moving the phone, also take a photo of the fluorescent lamp for the calibration.
5. From each photo, read the brightness in counts at $\qty{450}{nm}$, $\qty{500}{nm}$, $\qty{550}{nm}$, $\qty{600}{nm}$ and $\qty{650}{nm}$. Use the calibration of @lab:cri-phone-spectrometer.

*Analysis.*

1. Get $R_{295}$ from the cold readings. If the room is not at $\qty{295}{K}$, use the ratio to $R'$ at the temperature of the room in @eq:bbr-filament-ratio.
2. For each setting, compute $I$, $R_\mathrm{f}$, $R_\mathrm{f}/R_{295}$ and $P = V_\mathrm{b}I$. Find $T$ from the table as in @ex:bbr-filament-lookup.
3. Fit a straight line to $\ln P$ against $\ln T$ by least squares. Find its slope and the standard error of the slope (math3:P2, Chapter 10).
4. For the spectra: if $c_2/(\lambda T)$ is large, Wien's law @eq:bbr-wien-law holds in place of Planck's law. A reading is $N = K(\lambda)\,t\,\varepsilon_\lambda B_\lambda(T)$, where $K(\lambda)$ is the response of the camera, $t$ the exposure and $\varepsilon_\lambda$ the emissivity at the wavelength $\lambda$. For the settings 6 and 4 at the same wavelength,
$$
\ln\frac{N_6}{N_4} = \ln\frac{t_6\,\varepsilon_{\lambda,6}}{t_4\,\varepsilon_{\lambda,4}} + \frac{c_2}{\lambda}\left(\frac{1}{T_4} - \frac{1}{T_6}\right).
$$ {#eq:bbr-filament-spectra}
The response of the camera cancels. Let the emissivity at each wavelength change with the temperature by the same factor. Then the first term does not depend on $\lambda$, and $\ln(N_6/N_4)$ against $1/\lambda$ is a straight line with the slope $c_2(1/T_4 - 1/T_6)$. With $T_6$ from the resistance, the slope gives $T_4$.

*A sample record.* The readings below are simulated, not measured. They come from a model of a bulb whose filament follows the table of Forsythe and Worthing. The filament of the model has a diameter of $\qty{39.9}{\micro m}$ and a length of $\qty{1.573}{cm}$. In the model the leads take 11.5 percent of the power at $\qty{1497}{K}$ and 2.7 percent at $\qty{2243}{K}$. Each reading has a random error of 0.2 percent, and the cells give $\qty{1.55}{V}$ each with an internal resistance of $\qty{0.15}{\ohm}$. Your bulb is different: use your own readings.

The cold readings, with the room at $\qty{295}{K}$: $V_\mathrm{s} = \qty{1.543}{V}$ across $\qty{220}{\ohm}$, so $I = \qty{7.014}{mA}$, and $V_\mathrm{b} = \qty{4.87}{mV}$. Then $R_{295} = 4.87 \times 10^{-3} \times 220/1.543 = 0.69436\ \Omega$.

| Setting | $R_\mathrm{s}$ ($\Omega$) | $V_\mathrm{b}$ (V) | $V_\mathrm{s}$ (V) | $I$ (A) | $R_\mathrm{f}$ ($\Omega$) | $R_\mathrm{f}/R_{295}$ | $T$ (K) | $P$ (W) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4.7 | 0.806 | 0.721 | 0.15340 | 5.2541 | 7.5668 | 1495.6 | 0.12364 |
| 2 | 2.2 | 1.110 | 0.410 | 0.18636 | 5.9561 | 8.5778 | 1661.3 | 0.20686 |
| 3 | 1.0 | 1.316 | 0.206 | 0.20600 | 6.3883 | 9.2003 | 1761.2 | 0.27110 |
| 4 | 4.7 | 1.843 | 1.185 | 0.25213 | 7.3098 | 10.5274 | 1972.3 | 0.46467 |
| 5 | 2.2 | 2.370 | 0.644 | 0.29273 | 8.0963 | 11.6600 | 2146.2 | 0.69376 |
| 6 | 1.0 | 2.681 | 0.316 | 0.31600 | 8.4842 | 12.2187 | 2231.5 | 0.84720 |

The fit of $\ln P$ against $\ln T$ gives the slope $4.784 \pm 0.019$, @fig:bbr-filament-power. The residuals are less than 0.009 and show no pattern. The slope is far from 4. It is also below the 5.00 that the powers $W'$ of the table give over the same range for the radiation by itself. The difference is the conduction to the leads. A constant factor in all the temperatures, or in all the powers, moves the line but does not change its slope.

::: figure fig:bbr-filament-power {fig=q1-03-filament-power width=1 alt="A plot of the power of the bulb in watts, from 0.1 to 1 on a logarithmic axis, against the temperature of the filament from 1400 to 2400 K on a logarithmic axis. Six dots rise from 0.12 W at 1496 K to 0.85 W at 2232 K close to a solid line labelled slope 4.78. A dashed line labelled slope 4 and a dotted line labelled slope 5 cross the solid line in the middle of the dots; the dashed line is less steep and the dotted line is a little steeper."}
The power of the bulb against the temperature of the filament, from the simulated sample record, not a measurement, on logarithmic axes. The fit has the slope 4.78 (solid). Lines of the slope 4 (dashed) and 5 (dotted) are drawn through the middle of the points for comparison.
:::

The simulated readings of the spectrometer, in counts, with the exposures 1, 1/2 and 1/4 at the settings 4, 5 and 6:

| $\lambda$ (nm) | 450 | 500 | 550 | 600 | 650 |
| --- | --- | --- | --- | --- | --- |
| setting 4 | 65 | 201 | 474 | 911 | 983 |
| setting 5 | 125 | 335 | 707 | 1231 | 1239 |
| setting 6 | 118 | 295 | 595 | 1010 | 970 |

At $\qty{650}{nm}$ and $\qty{2231}{K}$, $c_2/(\lambda T) = 9.92$, so Wien's law differs from Planck's law by less than 1 part in $10^4$. The values of $\ln(N_6/N_4)$ are 0.5963, 0.3837, 0.2274, 0.1032 and $-0.0133$, @fig:bbr-filament-spectra. Against $1/\lambda$ in $\mu\mathrm{m}^{-1}$ they lie on a line with the slope $(0.8836 \pm 0.0145)\ \mu\mathrm{m}$. With $c_2 = \qty{14388}{\micro m K}$ and $T_6 = \qty{2231.5}{K}$ from the resistance, $1/T_4 = 1/T_6 + 0.8836/14388$, so $T_4 = \qty{1963}{K}$ with an uncertainty of $\qty{4}{K}$ from the slope. The ratio of settings 5 and 4 gives the slope $(0.6214 \pm 0.0085)\ \mu\mathrm{m}$ and, with $T_5 = \qty{2146.2}{K}$, $T_4 = \qty{1964}{K}$. The resistance gave $T_4 = \qty{1972.3}{K}$.

::: figure fig:bbr-filament-spectra {fig=q1-03-filament-spectra width=1 alt="Two panels. Left: a plot of the reading in counts, from 0 to 1600, against wavelength from 400 to 700 nm. A legend names three curves setting 4, 5 and 6. Each rises from near 0 at 410 nm to a top near 630 nm and falls steeply to near 0 at 690 nm. Five points lie on each curve at 450, 500, 550, 600 and 650 nm. The curve of setting 5 is the highest, with its top near 1560; the curves of 6 and 4 have their tops near 1240 and 1210. Right: a plot of the logarithm of the ratio, from minus 0.2 to 0.8, against 1 over the wavelength from 1.5 to 2.3 per micrometre. Two rows of five points rise to the right on straight lines, labelled 6/4, from 0 to 0.6, and 5/4, from 0.23 to 0.65."}
The spectra of the bulb at the settings 4, 5 and 6, simulated readings of the phone spectrometer, not measurements. Left: the readings (dots), and Planck's law at the temperatures from the resistance times the response of the model camera, scaled to the dots by least squares (curves). The fall above $\qty{630}{nm}$ comes from the camera, not from the bulb. Right: $\ln(N_6/N_4)$ and $\ln(N_5/N_4)$ against $1/\lambda$, with the lines of @eq:bbr-filament-spectra.
:::

*Result.* The filament of the sample record runs at $\qty{1496}{K}$ to $\qty{2232}{K}$ over the six settings. The power grows as $T^{4.78}$. The radiation goes as $T^5$ because the emissivity of tungsten grows with $T$, and the conduction to the leads makes the slope smaller. The spectra give $T_4$ within $\qty{10}{K}$ of the value from the resistance.

*Doubts.* The model knows the true temperatures: 1496.7, 1663.8, 1757.3, 1971.0, 2147.8 and $\qty{2242.9}{K}$. The analysis finds them within $\qty{4}{K}$, except setting 6, which is $\qty{11}{K}$ low. Its $V_\mathrm{s} = \qty{0.316}{V}$, read to the last digit of $\qty{1}{mV}$, has a rounding error of up to 0.3 percent. With the random errors, its resistance comes out about 0.6 percent low. With the true $T_6$, the spectra give $T_4 = \qty{1971}{K}$. An error in $T_6$ goes into $T_4$ from the spectra with the factor $\mathrm{d}T_4/\mathrm{d}T_6 = (T_4/T_6)^2 = 0.77$.

The errors of the temperatures are correlated. An error of 1 percent in $R_{295}$ changes all six by about the same fraction. If $R_{295}$ is 1 percent too large, $T_4$ from the resistance falls by $\qty{16.5}{K}$ and $T_6$ by $\qty{18.5}{K}$. The lower $T_6$ makes $T_4$ from the spectra fall by $\qty{14.3}{K}$. The difference of the two values of $T_4$ changes by only $\qty{2.1}{K}$, and the slope of $\ln P$ against $\ln T$ changes in its fifth digit. If you treat the errors as independent, you get both uncertainties too large. The room temperature enters through $R_{295}$: an error of $\qty{1}{K}$ in it changes $R'$ by 0.44 percent and $T$ by about $\qty{7}{K}$.

The ends of the filament are cooler than the middle, so the resistance gives a mean temperature, lower than that of the middle. This matters most at the low settings, where the leads take more of the power. An old bulb has a thinner filament, which changes $R_\mathrm{f}$ but not $R_\mathrm{f}/R_{295}$. Tungsten that is not pure has a different table. The resistors have a tolerance of 1 percent. This error goes into $I$ and $P$, but not into the ratio $R_\mathrm{f}/R_{295}$ of the settings that use the same resistor. Below setting 4 the bulb is too dull for the spectrometer.

*Your record.* Make the same table with your bulb, and the same plot. Is your slope between 4 and 5? Try a bulb of a different rating. A filament that is thicker for its length loses a larger part of its power to the leads.

::: safety
Use only cells of $\qty{1.5}{V}$, never a mains supply. Never connect the cells with no bulb or resistor in the loop. A short circuit heats the wires and can damage the cells. The $\qty{4.7}{\ohm}$ resistor takes $\qty{0.3}{W}$ at setting 4 and gets warm. The glass of the bulb gets hot. Do not touch it while it is on, and let it cool before you change the circuit.
:::
:::

The same method works for any lamp. Forsythe and Worthing used it to rate the lamps that General Electric made. Today a pyrometer that compares two colours, as the spectra here do, measures the temperature of molten steel.
