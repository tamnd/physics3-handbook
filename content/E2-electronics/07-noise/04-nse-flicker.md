---
title: $1/f$ noise and interference
---

Johnson noise and shot noise are white, and they follow from physics in one line each. Real spectra show two more things. At low frequencies the noise rises, more and more steeply the lower you look. And at the frequency of the mains, sharp lines stand up out of the floor. Neither has a formula of the same kind. Both can be recognised in a spectrum, and both can be kept small.

## Noise that grows towards low frequencies

::: figure fig:nse-flicker {fig=e2-07-flicker width=1}
The spectral density of an amplifier with a white noise of $\qty{8}{nV/\sqrt{Hz}}$ and a $1/f$ corner at $\qty{100}{Hz}$, on logarithmic scales. Below the corner the root of the density goes as $1/\sqrt{f}$, a slope of $-1/2$ on these scales. Each decade of frequency below the corner holds the same mean square of $1/f$ noise, $(\qty{121}{nV})^2$.
:::

Measure the noise of a transistor, an op-amp or a carbon resistor that carries a current, and its spectrum rises at the left, as in @fig:nse-flicker. The density goes as $1/f$:
$$ S_V(f) = S_\mathrm{w}\left(1 + \frac{f_\mathrm{c}}{f}\right) , $$ {#eq:nse-flicker}
where $S_\mathrm{w}$ is the white floor and $f_\mathrm{c}$ the *corner*, the frequency where the two parts are equal.

::: definition def:nse-flicker (Flicker noise)
A **flicker noise**, or **$1/f$ noise**, has a spectral density that falls in proportion to $1/f$. The **corner** of a device is the frequency where its $1/f$ noise equals its white noise.
:::

The same law turns up in places that have nothing to do with each other: the resistance of carbon films, the currents of transistors, the pitch of music, the rate of a quartz clock. No single cause explains all of them. For a device the data sheet gives the corner, and the circuit designer works with that.

A $1/f$ noise has a strange property. The mean square in a band from $f_1$ to $f_2$ is
$$ \int_{f_1}^{f_2} S_\mathrm{w}\frac{f_\mathrm{c}}{f}\,\mathrm{d}f = S_\mathrm{w} f_\mathrm{c}\ln\frac{f_2}{f_1} . $$
It depends only on the ratio of the edges. So every decade holds the same share: from $\qty{1}{Hz}$ to $\qty{10}{Hz}$ as much as from $\qty{0.1}{Hz}$ to $\qty{1}{Hz}$. For the amplifier of @fig:nse-flicker that share is $(\qty{121}{nV})^2$ for each decade.

## Where $1/f$ noise matters

In the band of hearing it hardly counts. For the amplifier of @fig:nse-flicker, from $\qty{20}{Hz}$ to $\qty{20}{kHz}$ the white part gives $\qty{1.13}{\mu V}$ and the $1/f$ part adds three decades of $\qty{121}{nV}$ each. In quadrature the sum is $\qty{1.15}{\mu V}$, only 2 % more.

For slow signals it rules. A thermometer, a strain gauge or a scale is read below $\qty{10}{Hz}$. From $\qty{0.1}{Hz}$ to $\qty{10}{Hz}$ the white part of the same amplifier gives $\qty{25}{nV}$, but the $1/f$ part gives $\qty{172}{nV}$. Data sheets quote the noise of this band for that reason.

Does waiting longer help? Two questions hide in this one. The first is how much the mean scatters from one record to the next. For a white noise it falls as you average over a longer time, since the band shrinks. For a $1/f$ noise it does not. A mean over a time $T$ cuts what lies above about $1/T$. A comparison of one mean with the next cuts what lies far below. That band has a fixed ratio of edges, so it holds the same share of $1/f$ noise for any $T$. The second question is how much the values within one record spread. A longer record reaches down to lower frequencies, and each new decade brings its full share. Ten times longer adds one more decade, so the record spreads more. This is why a reading of a steady voltage drifts, however long you average it.

The cure is to move the signal. Switch it on and off, or let it drive a sine, at a frequency well above the corner, and measure it there. The noise at that frequency is white. That is the idea of the lock-in amplifier of Chapter 11.

## Hum

::: figure fig:nse-hum {fig=e2-07-hum width=1}
A spectrum of the noise at the input of a sound card, simulated, with lines of hum at $\qty{50}{Hz}$ and its multiples on a white floor of $\qty{20}{nV/\sqrt{Hz}}$. It is drawn as a density for bins of $\qty{10}{Hz}$ and of $\qty{2.5}{Hz}$. The floor stays where it is. A line sits whole in one bin, so its root stands twice as high for bins a quarter as wide. The odd harmonics at 150 and 250 Hz come from the pulses of current drawn by rectifiers.
:::

The second thing in a real spectrum is a set of narrow lines at $\qty{50}{Hz}$ and its multiples, as in @fig:nse-hum. This is *hum*, picked up from the mains wiring around the circuit. It is not noise in the strict sense: it is a signal from outside, at frequencies you know in advance. Two lines of hum from the same source are not independent, and they do not add in quadrature.

How do you tell a line from noise in a spectrum? Change the width of the bins. A noise spreads over all bins, so a bin of half the width holds half its mean square. A sine of $\qty{50}{Hz}$ sits in one bin with its full power, whatever the width. What you see depends on the kind of spectrum. In a spectrum of the rms value in each bin, the floor falls by $\sqrt{2}$ and the lines stay where they are. A density divides the mean square of each bin by its width, as in @fig:nse-hum. There the floor stays, and each line rises by $\sqrt{2}$. Either way the lines and the floor move apart, and that tells you at once which is which.

Hum gets in by three paths.

*Magnetic pick-up.* The current in a mains cable makes a field that changes 50 times a second. A loop of wire in it, of area $A$, picks up an emf of peak value $2\pi f B A$ by Faraday's law. A loop of $\qty{10}{cm^2}$ in a field of $\qty{1}{\mu T}$ picks up $\qty{0.31}{\mu V}$ in peak, or $\qty{0.22}{\mu V}$ rms. That is about 17 times the noise of $\qty{10}{kΩ}$ in a bin of $\qty{1}{Hz}$, $\qty{12.7}{nV}$ rms. The cure is a small loop: keep the wires of a signal close together, or twist them.

*Electric pick-up.* A wire near a mains cable forms a small capacitor with it. A capacitance of $\qty{1}{pF}$ to $\qty{230}{V}$ at $\qty{50}{Hz}$ passes a current of $\qty{72}{nA}$. Into an input of $\qty{1}{MΩ}$ that is $\qty{72}{mV}$, thousands of times its Johnson noise. Into $\qty{10}{kΩ}$ it is a hundred times less. The cure is a shield, a metal screen joined to ground, or a low impedance.

*Ground loops.* Two instruments that are both joined to the mains earth, and also joined to each other by a cable, close a loop. Current flows round it, and its drop along the ground wire of the cable adds to the signal. The cure is one path to ground, or a battery. The laptop in the labs of this chapter runs on its battery for that reason.

A shield stops electric pick-up, but it does nothing to the Johnson noise of the resistors inside. That noise is made by the heat of the resistor itself, not picked up from outside.

::: check chk:nse-flicker
1. An op-amp has a white noise of $\qty{10}{nV/\sqrt{Hz}}$ and a corner at $\qty{10}{Hz}$. Find the noise density at $\qty{1}{Hz}$ and at $\qty{1}{kHz}$.
2. You take the mean of a steady voltage over records of $\qty{10}{s}$, and then over records of $\qty{100}{s}$. Its noise is all $1/f$. Does the scatter of the mean from one record to the next become smaller, larger or stay the same?
3. In a spectrum of the rms value in each bin, a line stays at the same height when you halve the width of the bins. Is it noise or hum?
:::
