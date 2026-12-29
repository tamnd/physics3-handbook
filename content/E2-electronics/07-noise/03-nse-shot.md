---
title: Shot noise
---

A current that looks steady on a meter is a stream of single electrons. In a photodiode each one is set free by a photon of its own, at a moment that does not depend on the others. Some microseconds bring a few more electrons, some a few less. So the current itself has a noise, even with no resistor in sight. In 1918 Walter Schottky predicted it for the current of a vacuum tube [@schottky1918]. He called it the shot effect, after the small lead balls of a shotgun cartridge.

## Counting charges

::: figure fig:nse-shot-pulses {fig=e2-07-shot-pulses width=1}
A current made of single charges that cross at random moments, simulated. (a) A mean of 10 charges in each millisecond: each charge makes a pulse of its own, and the current over each millisecond scatters by about 30 %. (b) A mean of 1000 charges in each millisecond: the pulses merge into a steady current with a noise of about 3 %. The absolute noise grew tenfold, but the mean grew a hundredfold.
:::

@fig:nse-shot-pulses shows the idea. Charges cross a gap at random moments, each one independent of the others. Count them in windows of the same length. A window that should hold 10 on average holds 7 in one place and 13 in another. Such counts follow the Poisson statistics of independent events: their variance equals their mean. So a mean count of $N$ scatters by $\sqrt{N}$, and the relative scatter $1/\sqrt{N}$ falls as the current grows.

::: derivation der:nse-shot (The shot noise of a current) {lean="none: physics3-lean does not state the shot noise of a Poisson current yet; it is asked for, with the noise bandwidth of a moving average"}
A current $I$ is made of charges $e$ that cross independently. In a time $\tau$, a mean number $N = I\tau/e$ of them cross, with the variance $N$. The current averaged over $\tau$ is $I_\tau = Ne/\tau$. Its variance is
$$ \overline{(\Delta I_\tau)^2} = \frac{e^2 N}{\tau^2} = \frac{eI}{\tau} . $$
An average over the time $\tau$ is a filter. Its power gain is $\left(\sin(\pi f\tau)/(\pi f\tau)\right)^2$, and @eq:nse-bandwidth gives its noise bandwidth as $1/(2\tau)$. A white noise $S_I$ passed through it has the variance $S_I/(2\tau)$. Setting the two equal,
$$ S_I = 2eI , \qquad i_\mathrm{rms} = \sqrt{2eI\,\Delta f} . $$ {#eq:nse-shot}
:::

::: definition def:nse-shot (Shot noise)
The **shot noise** of a current $I$ made of charges $e$ that cross a barrier independently is a white noise with the spectral density $S_I = 2eI$.
:::

How large is it beside the current itself? The noise grows as the square root of the current, and so its share of the current falls. In a band $\Delta f$ the relative noise is $\sqrt{2e\,\Delta f/I}$. A current of $\qty{1}{nA}$ in $\qty{20}{kHz}$ carries 0.25 % of noise. A current of $\qty{1}{pA}$ carries 8 %.

::: example ex:nse-shot-microamp (The shot noise of a photodiode current)
*Problem.* A photodiode in light gives a current of $\qty{1.0}{\mu A}$. A transimpedance amplifier turns it into a voltage with a resistor of $R = \qty{1.0}{MΩ}$ (@sec:opa-transimpedance). Find the shot noise of the current in a band of $\qty{20}{kHz}$, and compare it with the Johnson noise of the resistor at $\qty{20}{°C}$.

*Solution.* By @eq:nse-shot,
$$ \sqrt{S_I} = \sqrt{2 \times \qty{1.602e-19}{C} \times \qty{1.0e-6}{A}} = \qty{0.566}{pA/\sqrt{Hz}} , $$
and in $\qty{20}{kHz}$ it gives $\qty{0.566}{pA/\sqrt{Hz}} \times 141 = \qty{80}{pA}$ rms. The resistor sends it out as $\qty{80}{\mu V}$. The noise current of the resistor is $\sqrt{4k_\mathrm{B}T/R} = \qty{0.127}{pA/\sqrt{Hz}}$, which gives $\qty{18}{\mu V}$ out. The shot noise is 4.4 times larger in rms.

*Check.* The ratio of the mean squares is $2eIR/(4k_\mathrm{B}T) = 19.8$, and $\sqrt{19.8} = 4.4$. The output is $\qty{1.0}{V}$ of signal with $\qty{82}{\mu V}$ of noise in all, a signal-to-noise ratio of $82$ dB.
:::

## Shot noise against Johnson noise

::: figure fig:nse-shot {fig=e2-07-shot width=1}
The noise current spectral density against the current, on logarithmic scales. The shot noise $\sqrt{2eI}$ rises with a slope of one half. The Johnson noise of a resistor of $\qty{1}{MΩ}$ at $\qty{20}{°C}$ is a flat floor at $\qty{0.127}{pA/\sqrt{Hz}}$. They cross at $I = 2k_\mathrm{B}T/(eR) = \qty{50.5}{nA}$, where the voltage across the resistor is $2k_\mathrm{B}T/e = \qty{50.5}{mV}$.
:::

@fig:nse-shot plots the two noises of the example against the current. Below $\qty{50}{nA}$ the resistor sets the noise. Above it the current does. The crossing has a neat form. The two mean squares are equal when $2eI = 4k_\mathrm{B}T/R$, that is, when the voltage $IR$ across the resistor is $2k_\mathrm{B}T/e$, about $\qty{50}{mV}$ at room temperature. A larger resistor reaches the shot noise at a smaller current.

That is what the lab of this chapter uses. Light a photodiode more and more, and the noise current rises as $\sqrt{I}$. The slope of the mean square against the current is $2e$, and so it gives the charge of one electron.

## Why it shows that charge comes in lumps

Look again at @eq:nse-shot. The noise is in proportion to the charge $e$ of each carrier. If charge flowed as a smooth fluid, with no smallest part, $e$ would be zero and so would the noise. A current of the same size made of charges twice as large would be twice as noisy in mean square. So the shot noise of a steady current counts the size of the lumps it is made of, with no need to see a single one.

## Where shot noise appears

Shot noise needs charges that cross a barrier one by one, at random. A photodiode, a diode in forward bias and the base of a bipolar transistor have such a barrier: the junction of @sec:dio-shockley. A vacuum tube has one too, the gap between its cathode and its anode.

A current in a metal wire or a resistor is different. The electrons there push on each other, and their crossings are not independent. A resistor carrying a current shows its Johnson noise, and almost no shot noise. So the rule of this section belongs to junctions, tubes and light, not to every current.

::: check chk:nse-shot
1. Find the shot noise of a current of $\qty{10}{nA}$ in a band of $\qty{1}{kHz}$, and its share of the current.
2. A photodiode current flows through $\qty{100}{kΩ}$ at room temperature. Above which current does its shot noise exceed the Johnson noise of the resistor?
3. A current is made of charges of $2e$ that cross a barrier independently, like the electron pairs that enter a superconductor from a metal. By what factor does its shot noise change, for the same current?
:::
