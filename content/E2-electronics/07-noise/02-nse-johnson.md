---
title: Johnson noise
---

Every resistor at a temperature above absolute zero makes a noise voltage of its own. Its electrons move at random with the heat, and at each moment a few more of them happen to sit at one end than at the other. That gives a small voltage between the ends, which changes sign many million times each second. This section gives its size, shows where the formula comes from, and looks at the data of 1928 that found it.

## Johnson's measurement

Johnson built an amplifier of six stages of vacuum tubes, in a steel cabinet, with a filter that passed a band of about $\qty{500}{Hz}$ to $\qty{1000}{Hz}$ [@johnson1928]. A thermocouple and a meter at its output read the mean square of the output voltage. The tubes by themselves gave about a tenth of the readings he took with his resistors, and he subtracted that part.

He then tried many kinds of conductor: films of ink, a carbon filament, films of platinum and copper, a wire of a copper alloy, and tubes of salt solutions. He set each in a bath of boiling water, melting ice, dry ice in acetone or liquid air. Two facts came out. The mean square voltage grew in proportion to the resistance, and in proportion to the absolute temperature. And the material made no difference: a tube of salt water gave the same noise as a metal wire of the same resistance.

::: figure fig:nse-johnson-data {fig=e2-07-johnson-data width=1}
Boltzmann's constant from the 23 runs of Table I of Johnson's paper [@johnson1928], each found from the noise of a resistor near $\qty{298}{K}$ and the measured gain of the amplifier. The solid line is their mean, $\qty{1.27e-23}{J/K}$, with a mean deviation of 13 %. The dashed line is the exact value of today, $\qty{1.380649e-23}{J/K}$.
:::

From the slope Johnson found a constant, which matched Boltzmann's constant $k_\mathrm{B}$ of the gas laws. @fig:nse-johnson-data shows his 23 values from runs at room temperature. They scatter by 13 % about a mean of $\qty{1.27e-23}{J/K}$, 8 % below the exact value. The hiss of a resistor measures the constant that links temperature to energy, with a meter on a bench.

## The formula

::: definition def:nse-johnson (Johnson noise)
The **Johnson noise** of a resistor $R$ at the absolute temperature $T$ is a white noise with the spectral density
$$ S_V = 4k_\mathrm{B}TR , \qquad v_\mathrm{rms} = \sqrt{4k_\mathrm{B}TR\,\Delta f} $$ {#eq:nse-johnson}
in a band $\Delta f$. It is also called thermal noise, or Johnson-Nyquist noise.
:::

The numbers are small. At $\qty{20}{°C}$, $4k_\mathrm{B}T = \qty{1.62e-20}{J}$. A resistor of $\qty{1}{kΩ}$ gives $\qty{4.0}{nV/\sqrt{Hz}}$, and the root grows as $\sqrt{R}$: $\qty{12.7}{nV/\sqrt{Hz}}$ for $\qty{10}{kΩ}$ and $\qty{127}{nV/\sqrt{Hz}}$ for $\qty{1}{MΩ}$. In the band of @fig:nse-opening, from $\qty{20}{Hz}$ to $\qty{20}{kHz}$, the megohm gives $\qty{127}{nV/\sqrt{Hz}} \times \sqrt{\qty{19980}{Hz}} = \qty{18.0}{\mu V}$ rms.

::: example ex:nse-ten-kilohm (The noise of a resistor on a table)
*Problem.* Find the rms noise voltage of a resistor of $\qty{10}{kΩ}$ at $\qty{20}{°C}$ in a band of $\qty{1}{Hz}$ and in a band of $\qty{10}{kHz}$. This answers @fig:nse-predict.

*Solution.* With $T = \qty{293.15}{K}$,
$$ S_V = 4 \times \qty{1.380649e-23}{J/K} \times \qty{293.15}{K} \times \qty{10000}{Ω} = \qty{1.62e-16}{V^2/Hz} . $$
Its root is $\qty{12.7}{nV/\sqrt{Hz}}$, so a band of $\qty{1}{Hz}$ holds $\qty{12.7}{nV}$ rms, the second choice of @fig:nse-predict. A band of $\qty{10}{kHz}$ holds $\sqrt{10\,000} = 100$ times more, $\qty{1.27}{\mu V}$.

*Check.* The units: $\mathrm{J} = \mathrm{V\,A\,s}$ and $\mathrm{Ω} = \mathrm{V/A}$, so $\mathrm{J\,Ω} = \mathrm{V^2\,s} = \mathrm{V^2/Hz}$. The band grew ten thousand times, but the rms value only a hundred times, as for any white noise.
:::

Does cooling help much? It helps less than you might hope. In melting ice, at $\qty{273}{K}$, the same resistor gives $\qty{12.3}{nV/\sqrt{Hz}}$, only 3.5 % less in rms. In liquid nitrogen, at $\qty{77}{K}$, it gives $\qty{6.5}{nV/\sqrt{Hz}}$, half the value at room temperature. The lab of this chapter uses the ice: a change of 7 % in the mean square is small, but it is enough to show that the noise follows the temperature.

## A model of a noisy resistor

For a circuit, a noisy resistor is a noiseless resistor with a source of noise inside it. Thévenin's form puts a voltage source of $\sqrt{4k_\mathrm{B}TR}$ in series (@sec:ckt-thevenin). Norton's form puts a current source of $\sqrt{4k_\mathrm{B}T/R}$ in parallel (@sec:ckt-norton). The two give the same noise at the terminals, since the current source times $R$ is the voltage source.

::: figure fig:nse-johnson-model {fig=e2-07-johnson-model width=1}
(a) A real resistor, noisy. (b) Thévenin's model: a noiseless $R$ in series with a noise voltage of spectral density $4k_\mathrm{B}TR$. (c) Norton's model: a noiseless $R$ in parallel with a noise current of spectral density $4k_\mathrm{B}T/R$. For $\qty{10}{kΩ}$ at $\qty{20}{°C}$ the sources are $\qty{12.7}{nV/\sqrt{Hz}}$ and $\qty{1.27}{pA/\sqrt{Hz}}$.
:::

Which form should you use? The current form shows something the voltage form hides. A larger resistor has a larger noise voltage but a smaller noise current. A circuit that reads a current, like the photodiode amplifier of @sec:opa-transimpedance, wants its resistor large, not small.

Two resistors in series have independent sources, so their mean squares add by @eq:nse-quadrature: $4k_\mathrm{B}T(R_1 + R_2)$. That is the noise of one resistor of $R_1 + R_2$, as it must be. Two resistors in parallel give the noise of their parallel value: two of $\qty{10}{kΩ}$ make $\qty{9.0}{nV/\sqrt{Hz}}$, the noise of $\qty{5}{kΩ}$. Only the resistance at the terminals counts, not the parts it is made of.

## Where the formula comes from

Harry Nyquist, Johnson's colleague at the Bell Laboratories, found the formula from thermodynamics [@nyquist1928]. His argument runs in three steps.

First, join two resistors of the same $R$, at the same temperature. The noise of each drives a current through the other and warms it. If one of them gave more noise power than the other, heat would flow from it to the other with no difference in temperature. The second law of thermodynamics forbids that. So the noise power a resistor sends into an equal resistor depends only on $R$ and $T$, not on its material. That explains Johnson's second fact.

Second, the same must hold in each band of frequency. Nyquist put a filter between the resistors that passes only one band, and the argument still holds. So the share of each band is fixed too.

Third, he found its size from a long line joining the two resistors, in which waves travel back and forth. Each way that the line can ring holds an energy $k_\mathrm{B}T$ on average, by the equipartition of energy (Q1). Counting the ways in a band $\Delta f$ gives a power of $k_\mathrm{B}T\,\Delta f$ sent from each resistor into the other.

::: figure fig:nse-nyquist {fig=e2-07-nyquist width=1}
Nyquist's argument. (a) Two resistors of the same $R$ and the same $T$ joined: each sends the power $k_\mathrm{B}T\,\Delta f$ into the other, and the flows balance. (b) The noise source $\sqrt{4k_\mathrm{B}TR\,\Delta f}$ of one resistor drives the current $v/(2R)$ through both, and puts the power $v^2/(4R)$ into the other.
:::

The last step is circuit theory. In @fig:nse-nyquist (b), the noise voltage $v$ of the left resistor drives a current $v/(2R)$ through the two in series. The power in the right one is $\overline{v^2}/(4R)$. Setting it equal to $k_\mathrm{B}T\,\Delta f$ gives $\overline{v^2} = 4k_\mathrm{B}TR\,\Delta f$, which is @eq:nse-johnson.

The power $k_\mathrm{B}T\,\Delta f$ is the most noise power a resistor can give to a load. It does not depend on $R$. At $\qty{290}{K}$ it is $\qty{4.0e-21}{W}$ in each hertz, or $\qty{-174}{dBm}$ in each hertz, the floor of every radio receiver.

## A check with a capacitor

There is a second way to the same result, and it makes a good check. Put a capacitor $C$ across a resistor $R$, as in @fig:nse-ktc. The voltage on the capacitor is the noise of the resistor, filtered by the RC low-pass.

::: figure fig:nse-ktc {fig=e2-07-ktc width=1}
(a) A resistor $R$ and a capacitor $C$, with no other parts. (b) The root of the spectral density of the voltage on $C = \qty{10}{nF}$ at $\qty{20}{°C}$, for $R$ of 1, 10 and $\qty{100}{kΩ}$. A larger $R$ raises the flat part but moves the corner down. Each curve holds the same mean square, $k_\mathrm{B}T/C$, so each gives $\qty{0.64}{\mu V}$ rms.
:::

::: derivation der:nse-ktc (The noise on a capacitor) {lean="none: physics3-lean does not state the noise of an RC circuit yet; it is asked for, with the noise bandwidth of one RC stage"}
The capacitor holds the mean energy $\tfrac12 C\overline{v^2}$. In equilibrium at the temperature $T$, equipartition gives each such store of energy the mean $\tfrac12 k_\mathrm{B}T$. So
$$ \overline{v^2} = \frac{k_\mathrm{B}T}{C} . $$ {#eq:nse-ktc}
From the circuit side, the white noise $4k_\mathrm{B}TR$ passes a low-pass with the noise bandwidth $1/(4RC)$ of @eq:nse-rc-bandwidth. The mean square is the product, $4k_\mathrm{B}TR/(4RC) = k_\mathrm{B}T/C$. The two routes agree, and $R$ drops out.
:::

So the mean square on a capacitor depends only on $C$ and $T$. For $\qty{10}{nF}$ at room temperature the rms value is $\qty{0.64}{\mu V}$, and for $\qty{10}{pF}$ it is $\qty{20}{\mu V}$. This *kT/C noise* matters in every circuit that samples a voltage onto a small capacitor and then opens the switch. The converter of a sound card does that 48 000 times a second, and a larger capacitor is the only cure.

## Where the formula stops

The formula holds for a resistor in equilibrium. Three limits are worth knowing.

The noise is white only up to about $k_\mathrm{B}T/h$, where quantum effects cut it off. At room temperature that is $\qty{6}{THz}$, far above any circuit here.

An ideal capacitor or inductor makes no Johnson noise, since it turns no energy into heat. Only the resistive part of an impedance is noisy.

A current through a resistor can add a further noise, above the Johnson noise. Carbon resistors are the worst; metal films are close to ideal. That extra noise is of the $1/f$ kind of @sec:nse-flicker. Johnson noise itself needs no current, and it is the same with or without one.

::: figure fig:nse-johnson {fig=e2-07-johnson width=1 interactive=nse-johnson}
The Johnson noise of a resistor of $\qty{100}{kΩ}$ at $\qty{20}{°C}$, simulated. (a) The trace in a band of $\qty{20}{kHz}$: $\qty{5.7}{\mu V}$ rms. (b) Its spectral density: flat at $\qty{40}{nV/\sqrt{Hz}}$ up to the edge of the band. In the moving figure you set $R$, $T$ and the band, and watch the trace and the spectrum.
:::

@fig:nse-johnson puts the pieces together. A larger $R$ or a hotter resistor raises the flat line of the spectrum. A wider band lets more of it through, and the trace grows as the square root of the band.

::: check chk:nse-johnson
1. Find the noise spectral density of $\qty{4.7}{kΩ}$ at $\qty{20}{°C}$, and its rms noise in a band of $\qty{20}{kHz}$.
2. Two resistors of $\qty{100}{kΩ}$ are in parallel. Find their noise current spectral density.
3. A sampling capacitor of $\qty{1}{pF}$ is charged through a switch, and then the switch opens. Find its rms noise voltage at room temperature.
:::
