---
title: Zeners, LEDs and photodiodes
---

The diodes so far have been valves. Three other kinds use what a valve avoids: the breakdown, and the light that a junction can give out or take in. A Zener diode works in breakdown and holds a fixed voltage. A light-emitting diode turns a current into light, and a photodiode turns light into a current. All three are pn junctions, and the law of @sec:dio-shockley still describes their forward curves.

## The Zener diode

A large enough reverse voltage breaks a junction down (@sec:dio-one-way). For the 1N4148 that happens at $\qty{100}{V}$ or more, and a circuit must never let it. A **Zener diode** is made to break down at a low, chosen voltage, and it is used there on purpose. Its curve in breakdown falls almost straight down (@fig:dio-zener a). Once the current has passed the bend, the voltage hardly changes with it. That is what a reference of voltage needs.

::: figure fig:dio-zener {fig=e2-03-zener width=1}
A Zener diode of $\qty{5.1}{V}$, the BZX55C5V1 [@vishay2024bzx55]. (a) Its curve: in the forward direction it is an ordinary silicon diode; in reverse it passes almost nothing down to about $\qty{-5}{V}$, then breaks down, and the current falls almost straight down. The point marks $\qty{-5}{mA}$ at $\qty{-5.1}{V}$. (b) A reference of $\qty{5.1}{V}$ from a battery of $\qty{9.0}{V}$: the diode goes in reverse, with its cathode, the bar with bent ends, towards the positive side. Of the $\qty{5.7}{mA}$ in the resistor, $\qty{1.0}{mA}$ goes to the load and $\qty{4.7}{mA}$ through the diode.
:::

The BZX55C5V1 is a small Zener diode in glass, much like a 1N4148 to look at [@vishay2024bzx55]. At $\qty{5}{mA}$ in reverse its voltage lies between $\qty{4.8}{V}$ and $\qty{5.4}{V}$. Its nominal value, the *Zener voltage*, is $V_\mathrm{Z} = \qty{5.1}{V}$. The dynamic resistance there is at most $r_\mathrm{z} = \qty{35}{Ω}$, the slope of the steep part of the curve. At $\qty{1}{mA}$, near the bend, it may be as large as $\qty{550}{Ω}$. So a Zener diode wants a current of a few milliamperes, $I_\mathrm{Z}$, to hold its voltage well. Its symbol has small bent ends on the bar, and it goes in with its cathode towards the positive side (@fig:dio-zener b).

What makes a junction break down, and why at $\qty{5}{V}$ in one diode and at $\qty{100}{V}$ in another? Two effects do it. In a junction doped heavily, the depletion region is so thin that its field pulls electrons straight through the barrier. This is quantum tunnelling, the Zener effect proper, and it rules below about $\qty{5}{V}$. In a junction doped less, a carrier that the field speeds up knocks more carriers free, and each of those knocks out still more. This *avalanche* rules above about $\qty{6}{V}$, and it is the breakdown of the 1N4148. The two effects change with the temperature in opposite ways. The data sheet gives $\qty{-2.6}{mV/K}$ to $\qty{-1.7}{mV/K}$ for the diode of $\qty{3.3}{V}$, and $\qty{+2.0}{mV/K}$ to $\qty{+4.8}{mV/K}$ for the diode of $\qty{6.8}{V}$. Near $\qty{5}{V}$ the two mix, and the diode of $\qty{5.1}{V}$ changes by at most $\pm 0.02$ percent for each kelvin, about $\qty{1}{mV/K}$.

::: example ex:dio-zener (A reference of 5.1 V from a 9 V battery)
*Problem.* In @fig:dio-zener(b) a battery of $\qty{9.0}{V}$ feeds a BZX55C5V1 through $\qty{680}{Ω}$, and a load takes a steady $\qty{1.0}{mA}$. Find the currents. By how much does the output move when the battery falls by $\qty{1.0}{V}$, and when the load is taken off?

*Solution.* The diode holds $\qty{5.1}{V}$, so the resistor has $\qty{9.0}{V} - \qty{5.1}{V} = \qty{3.9}{V}$ across it. It carries $\qty{3.9}{V}/\qty{680}{Ω} = \qty{5.7}{mA}$. The load takes $\qty{1.0}{mA}$, and the diode the other $\qty{4.7}{mA}$, close to the $\qty{5}{mA}$ of the data sheet. For small changes the diode acts as $r_\mathrm{z} = \qty{35}{Ω}$ at most. The load takes a fixed current, so a change of the battery sees a divider of $\qty{680}{Ω}$ and $\qty{35}{Ω}$:
$$ \Delta V_\mathrm{out} = \qty{1.0}{V} \times \frac{\qty{35}{Ω}}{\qty{680}{Ω} + \qty{35}{Ω}} = \qty{49}{mV} . $$
When the load is taken off, its $\qty{1.0}{mA}$ flows into the diode instead. The output sees the resistor and the diode in parallel, $\qty{33}{Ω}$, so it rises by $\qty{1.0}{mA} \times \qty{33}{Ω} = \qty{33}{mV}$.

*Check.* A divider of two resistors that gave $\qty{5.1}{V}$ from $\qty{9.0}{V}$ would move by $\qty{1.0}{V} \times 5.1/9.0 = \qty{0.57}{V}$, about twelve times more. A fresh battery of $\qty{9.6}{V}$ drives $\qty{6.6}{mA}$. With no load all of it goes through the diode, which takes $\qty{6.6}{mA} \times \qty{5.1}{V} = \qty{34}{mW}$, far below its limit of $\qty{500}{mW}$. At $\qty{7.0}{V}$ the resistor passes only $\qty{2.8}{mA}$ and the diode $\qty{1.8}{mA}$, near its bend, where $r_\mathrm{z}$ grows. The reference holds well only while the battery stays above about $\qty{7}{V}$.
:::

A Zener reference is cheap and simple, but it has faults. It wastes a current all the time, and its voltage differs by $\pm 6$ percent from one diode to the next. Chips that need more use a reference built from transistors. It adds the voltage of a junction, which falls by about $\qty{2}{mV/K}$, to a voltage that grows with $T$, as in the thermometer of @sec:dio-shockley. The two changes cancel.

## The LED and its series resistor

A **light-emitting diode**, or LED, gives out light when a forward current flows. In its junction, electrons from the n side meet holes from the p side and fill them. Each electron that falls into a hole gives up some energy. In silicon that energy becomes heat in the crystal. In crystals such as gallium arsenide and gallium phosphide, much of it leaves as light. The forward curve of an LED has the same exponential shape as that of a 1N4148, but it lies further to the right (@fig:dio-led b). The red TLDR5800 passes $\qty{20}{mA}$ at a typical $\qty{1.8}{V}$, and at up to $\qty{2.2}{V}$ in the worst case [@vishay2015redled]. The green TLHG4400 needs a typical $\qty{2.4}{V}$ [@vishay2023greenled]. The red one may carry up to $\qty{50}{mA}$, and it is bright at $\qty{10}{mA}$.

::: figure fig:dio-led {fig=e2-03-led width=1}
An LED on the $\qty{5.0}{V}$ of a USB port. (a) The circuit: the resistor of $\qty{330}{Ω}$ in series with a red LED, whose two arrows stand for its light. (b) The curves of a 1N4148, of the red TLDR5800 and of the green TLHG4400 [@vishay2015redled; @vishay2023greenled], with the load line of $\qty{5.0}{V}$ and $\qty{330}{Ω}$. The line meets the red curve at $\qty{9.8}{mA}$ and the green one at $\qty{8.0}{mA}$. The resistor, not the LED, sets the current.
:::

Why not feed a red LED from a source of exactly $\qty{1.8}{V}$? The curve is far too steep for that. With $n = 1.9$, a change of $\qty{0.1}{V}$ changes the current by the factor $\mathrm{e}^{\qty{0.1}{V}/(1.9 V_\mathrm{T})} = 7.8$. The spread of $\qty{0.4}{V}$ between the typical and the worst LED is a factor of 3600. A voltage that gives one LED $\qty{20}{mA}$ may give another from the same box only a few microamperes, or far more than its limit. So an LED is fed with a current, not a voltage. The simplest way is a resistor in series.

::: example ex:dio-led-resistor (The resistor of a red LED on USB)
*Problem.* A red TLDR5800 is to glow at about $\qty{10}{mA}$ on the $\qty{5.0}{V}$ of a USB port. Find the resistor. Find the current with the typical forward voltage and with the largest, and the power in each part.

*Solution.* At $\qty{10}{mA}$ the resistor has $\qty{5.0}{V} - \qty{1.8}{V} = \qty{3.2}{V}$ across it, so $R = \qty{3.2}{V}/\qty{0.010}{A} = \qty{320}{Ω}$. The nearest common value is $\qty{330}{Ω}$, which gives $\qty{3.2}{V}/\qty{330}{Ω} = \qty{9.7}{mA}$. The model of the curve does a little better. The load line meets it at $\qty{1.77}{V}$ and $\qty{9.8}{mA}$ (@fig:dio-led b), because at half of $\qty{20}{mA}$ the LED needs less than $\qty{1.8}{V}$. An LED at the top of its spread, $\qty{2.2}{V}$, gets $(\qty{5.0}{V} - \qty{2.2}{V})/\qty{330}{Ω} = \qty{8.5}{mA}$, about an eighth less. The resistor takes $(\qty{9.8}{mA})^2 \times \qty{330}{Ω} = \qty{32}{mW}$, against its rating of $\qty{250}{mW}$. The LED takes $\qty{9.8}{mA} \times \qty{1.77}{V} = \qty{17}{mW}$, against its limit of $\qty{100}{mW}$.

*Check.* On a fixed voltage the spread of the forward voltage changed the current by a factor of 3600. With the resistor it changes it by an eighth. The resistor turns a steep curve into a gentle one. A port that gives $\qty{0.25}{V}$ more moves the current by $\qty{0.25}{V}/\qty{330}{Ω} = \qty{0.76}{mA}$, or 8 percent, which the eye hardly notices.
:::

The same resistor serves other diodes too. A green TLHG4400 in place of the red one gets $\qty{8.0}{mA}$, and a 1N4148 would get $\qty{12.9}{mA}$ and give no light. Each crossing lies on the same load line, and the steep curves move the current much less than they move the voltage.

## Colour and forward voltage

Light is given out in packets, the photons. A photon of the wavelength $\lambda$ carries the energy $hc/\lambda$, with $hc = \qty{1240}{eV nm}$. In an LED each photon comes from one electron that crossed the junction. So the electron must bring about that energy from the source, and
$$ eV_\mathrm{F} \approx \frac{hc}{\lambda} . $$ {#eq:dio-colour}
The red TLDR5800 gives light at $\qty{648}{nm}$, photons of $\qty{1240}{eV nm}/\qty{648}{nm} = \qty{1.91}{eV}$, and it runs at $\qty{1.8}{V}$. The green TLHG4400 gives light at $\qty{565}{nm}$, photons of $\qty{2.19}{eV}$, and it needs $\qty{2.4}{V}$. The red TLHR4400, of a third material, gives light near $\qty{620}{nm}$ at $\qty{2.0}{V}$ [@vishay2023greenled].

The match is rough in both directions. The red LED gives photons with a little more energy than $eV_\mathrm{F}$. The heat of the crystal makes up the difference of $\qty{0.1}{eV}$, about four times $k_\mathrm{B}T$. The green LED needs more voltage than its photons carry, because a part of its voltage drops across the resistance of the crystal. Still, the rule gives the voltage from the colour within a few tenths of a volt. An LED of infrared at $\qty{950}{nm}$, as in a remote control, needs about $\qty{1.3}{V}$. A blue one at $\qty{470}{nm}$ needs at least $\qty{2.6}{V}$, more than a cell of $\qty{1.5}{V}$ can give. The colour is set by the material, not by the plastic of the case, which only tints the light. The lab of this chapter measures the curve of a red LED next to that of a 1N4148 (@lab:dio-iv).

## The photodiode as a current source

A **photodiode** turns light into a current. Its junction lies close under a window, and its depletion region is made wide. The BPW34 is a PIN diode: a layer of pure silicon between the p and the n side widens it. A photon absorbed there frees an electron and a hole, and the field of the junction sweeps them apart. The electron goes to the n side and the hole to the p side. So the light drives a current backwards through the junction, from cathode to anode inside the diode. Each absorbed photon gives at most one electron, and the current is in proportion to the light.

::: figure fig:dio-photodiode {fig=e2-03-photodiode width=1}
A photodiode as a sensor of light, the BPW34 [@vishay2011bpw34]. (a) The circuit: a source of $\qty{5.0}{V}$ holds the diode in reverse, and the current that the light frees flows on through $\qty{4.7}{kΩ}$, whose voltage is the signal. (b) The reverse current against the voltage of the diode, in the dark, at $\qty{500}{lx}$ and at $\qty{1}{klx}$. The lines are flat in reverse: a current source. Near zero each bends and crosses the axis at the open-circuit voltage. The load line of the circuit meets the two lit lines near $\qty{-4.7}{V}$.
:::

With a reverse voltage on it, a photodiode is the current source of @sec:ckt-norton. The current hardly depends on the voltage, as the flat lines of @fig:dio-photodiode(b) show. Light for the eye is measured in lux (lx): an office has about $\qty{500}{lx}$, and a bright cloudy day outdoors about $\qty{10}{klx}$. The BPW34 has a window of $\qty{7.5}{mm^2}$ and gives $\qty{75}{\mu A}$ in $\qty{1}{klx}$ of the light of a lamp [@vishay2011bpw34]. Its current stays in proportion to the light from $\qty{10}{lx}$ to $\qty{10}{klx}$. In the dark it passes only $\qty{2}{nA}$, even at $\qty{10}{V}$. It responds from $\qty{430}{nm}$ to $\qty{1100}{nm}$, best near $\qty{900}{nm}$, in the near infrared.

::: example ex:dio-bpw34 (The current of a BPW34 in daylight)
*Problem.* A BPW34 lies behind a window in daylight of about $\qty{10}{klx}$. Estimate its current. In the circuit of @fig:dio-photodiode(a), on $\qty{5.0}{V}$, choose the resistor that gives the largest signal while the diode keeps at least $\qty{1}{V}$ in reverse. Find the signal in daylight, at $\qty{500}{lx}$ and in the dark.

*Solution.* In proportion, $\qty{10}{klx}$ gives $10 \times \qty{75}{\mu A} = \qty{750}{\mu A}$. The resistor carries this current and may take at most $\qty{5.0}{V} - \qty{1.0}{V} = \qty{4.0}{V}$. So $R \le \qty{4.0}{V}/\qty{750}{\mu A} = \qty{5.3}{kΩ}$, and the next common value below is $\qty{4.7}{kΩ}$. It gives $\qty{750}{\mu A} \times \qty{4.7}{kΩ} = \qty{3.5}{V}$ in daylight and $\qty{37.5}{\mu A} \times \qty{4.7}{kΩ} = \qty{0.18}{V}$ at $\qty{500}{lx}$. In the dark it gives $\qty{2}{nA} \times \qty{4.7}{kΩ} = \qty{9.4}{\mu V}$.

*Check.* The $\qty{75}{\mu A}$ for each klx holds for the light of a lamp, which is rich in infrared. Daylight has less infrared for each lux, so $\qty{750}{\mu A}$ errs on the high side. In direct sun, near $\qty{100}{klx}$, the current would need $\qty{35}{V}$ across the resistor. The reverse voltage of the diode then falls to zero, and the signal stops near $\qty{5}{V}$: outdoors the resistor must be smaller. The diode has $\qty{25}{pF}$ at $\qty{3}{V}$, so the circuit answers in about $RC = \qty{4.7}{kΩ} \times \qty{25}{pF} = \qty{0.12}{\mu s}$.
:::

What does a voltmeter read across a bare photodiode in the light? The current that the light frees now has nowhere to go but forward through the junction itself. The diode charges up until its forward current, by @eq:dio-shockley, equals the current of the light:
$$ V_\mathrm{oc} = nV_\mathrm{T} \ln\!\left(\frac{I_\mathrm{ph}}{I_\mathrm{S}} + 1\right) , $$ {#eq:dio-voc}
where $I_\mathrm{ph}$ is the current that the light frees. The data sheet gives $\qty{350}{mV}$ for $\qty{47}{\mu A}$, and with $n = 1$ that fixes $I_\mathrm{S}$. The model then gives $\qty{0.34}{V}$ at $\qty{500}{lx}$, $\qty{0.36}{V}$ at $\qty{1}{klx}$ and $\qty{0.42}{V}$ at $\qty{10}{klx}$. Twenty times the light adds only $\qty{0.08}{V}$, so the voltage of a bare photodiode makes a poor light meter. A solar cell is a large photodiode used in this way, with a load that takes power from it near its open-circuit voltage.

::: check chk:dio-zener-led
1. A BZX55C5V1 is fed from $\qty{12}{V}$ through $\qty{1.0}{kΩ}$, with no load. Find its current and its power.
2. Find the resistor for a green LED with $V_\mathrm{F} = \qty{2.4}{V}$ at $\qty{10}{mA}$ on $\qty{5.0}{V}$. Choose a common value, and find the current that it gives.
3. Find the energy of a photon of $\qty{940}{nm}$, and estimate the forward voltage of an LED of infrared at that wavelength.
4. A BPW34 is in light of $\qty{200}{lx}$ from a lamp. Find the signal across $\qty{4.7}{kΩ}$ and across $\qty{100}{kΩ}$ in the circuit of @fig:dio-photodiode(a).
:::
