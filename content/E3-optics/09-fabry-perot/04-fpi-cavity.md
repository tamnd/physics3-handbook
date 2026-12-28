---
title: Cavities
---

A helium-neon laser has a glowing tube between two mirrors that face each other. So it holds a Fabry-Pérot interferometer, with the light source inside it. Neon amplifies red light over a band about \qty{1.5}{GHz} wide. Yet the light that leaves comes in a few sharp lines, each far narrower than this band. Why does the laser pick out only these frequencies? This section treats two mirrors as a store of light, and then turns to the arms of LIGO.

## The modes of a laser

Take two mirrors a distance $L$ apart, along the beam, with air or a gas between them. A light wave that bounces back and forth between them adds to itself after each round trip. It builds up only if it comes back in step, so the round trip $2L$ must hold a whole number of wavelengths. This is @eq:fpi-peaks with $n = 1$, $d = L$ and $\theta = 0$:
$$ 2L = m\lambda , \qquad \nu_m = m\,\frac{c}{2L} , \qquad m = 1, 2, 3, \ldots $$ {#eq:fpi-modes}
Each allowed wave is a standing wave with a node at each mirror and $m$ half wavelengths between them (@fig:fpi-cavity-modes (a)).

Two mirrors that store light in this way form an **optical cavity**. Its allowed standing waves are its **longitudinal modes**. Two neighbouring modes are $c/(2L)$ apart in frequency, the free spectral range of @eq:fpi-fsr. In a laser the mirrors face each other across a tube or a crystal that amplifies the light, the gain medium. It amplifies only over a band of frequencies, the gain curve. A mode runs only where the gain is larger than the loss at the mirrors (@fig:fpi-cavity-modes (b)).

::: figure fig:fpi-cavity-modes {fig=e3-09-cavity-modes width=1 interactive=fpi-cavity}
The longitudinal modes of a laser cavity. (a) Standing waves between two mirrors a distance $L$ apart, with $m$, $m + 1$ and $m + 2$ half wavelengths between them, drawn with small $m$. (b) The modes of a helium-neon laser \qty{30.0}{cm} long, \qty{500}{MHz} apart, under the gain curve of neon, \qty{1.5}{GHz} wide at half height. The three modes where the gain is above the loss run. In the moving figure the reader changes the length and moves one mirror by less than a wavelength, and the modes slide under the curve.
:::

::: example ex:fpi-hene-modes (The modes of a 30 cm laser)
A helium-neon laser at \qty{632.8}{nm} has mirrors \qty{30.0}{cm} apart. Its gain curve is about \qty{1.5}{GHz} wide. Find the spacing of the modes, the number $m$ of a mode, and the number of modes that run. Find also the change of length that moves each mode by one spacing.

*Estimate.* The round trip is \qty{60}{cm}, and light covers it in \qty{2}{ns}. So the modes are about $1/\qty{2}{ns} = \qty{500}{MHz}$ apart.

*Solution.* @eq:fpi-modes gives the spacing
$$ \frac{c}{2L} = \frac{\qty{2.998e8}{m/s}}{2 \times \qty{0.300}{m}} = \qty{500}{MHz} . $$
The number of the mode is $m = 2L/\lambda = \qty{0.600}{m}/\qty{632.8e-9}{m} = 948\,000$, rounded. The gain curve holds $1.5/0.50 = 3$ spacings, so two or three modes run, by where the comb sits. A mode keeps its number $m$ when the length changes. Then $\nu_m L$ stays fixed, so a mode moves by one spacing, a part $1/m$ of its frequency, when $L$ changes by $L/m = \lambda/2 = \qty{0.32}{\micro m}$.

*Check.* The tube is borosilicate glass, which grows by $3.3 \times 10^{-6}$ of its length for each kelvin. So \qty{30}{cm} grows by \qty{1.0}{\micro m} for each kelvin. A warming of one kelvin moves every mode by three spacings.
:::

As the laser warms up, its modes drift across the gain curve. One mode fades at one edge while a new one grows at the other. A laser that must run on one frequency needs a short cavity, so that only one mode fits under the curve. Or it holds the length fixed with a heater and a feedback loop.

## Light stored in a cavity

Fill a cavity with light, and then switch off the source. The light keeps bouncing between the mirrors, and each mirror lets out a little at each bounce. Let the mirrors have the reflectances $R_1$ and $R_2$. After one round trip the stored energy $W$ is $R_1R_2$ times what it was. A round trip takes the time $2L/c$.

::: derivation der:fpi-storage (The storage time of a cavity)
Write the loss of one round trip as $1 - R_1R_2$, a small number. After $k$ round trips the energy is $W_0(R_1R_2)^k$. For a small loss, $\ln(R_1R_2) \approx -(1 - R_1R_2)$, so $(R_1R_2)^k \approx e^{-k(1 - R_1R_2)}$. At the time $t$ the light has made $k = ct/(2L)$ round trips. So the energy falls as
$$ W(t) = W_0\,e^{-t/\tau} , \qquad \tau = \frac{2L}{c\,(1 - R_1R_2)} . $$ {#eq:fpi-storage}
:::

The time $\tau$ is the storage time of the cavity, also called the photon lifetime (@fig:fpi-cavity-decay (a)). It is the time of one round trip times the number of round trips that the light survives on average, $1/(1 - R_1R_2)$.

::: figure fig:fpi-cavity-decay {fig=e3-09-cavity-decay width=1}
Light that leaks out of a cavity after the source is switched off. (a) The stored energy for $R_1R_2 = 0.90$, against the time in round trips. It falls by the factor 0.90 at each round trip, in steps. The smooth curve $e^{-t/\tau}$ with $\tau = 10$ round trips, from @eq:fpi-storage, lies close to the steps. (b) One arm of LIGO: the power that leaves, against the time in milliseconds. It falls to $1/e$ of its first value after $\tau = \qty{1.9}{ms}$.
:::

The storage time and the width of a peak are two views of one fact. The field of the light that leaks out dies away as $e^{-t/(2\tau)}$, since the energy goes as the square of the field. A wave that dies away in this way has a Lorentzian spectrum, and its degree of coherence falls in the same way. The last row of @tbl:coh-tau-c gives $\exp(-\pi\Delta\nu\lvert t\rvert)$ for a Lorentzian of width $\Delta\nu$. The two exponents agree when $\pi\Delta\nu = 1/(2\tau)$. So the width of a peak of the cavity is
$$ \delta\nu = \frac{1}{2\pi\tau} . $$ {#eq:fpi-width-time}

Check this against the finesse. Take two equal mirrors with $R$ close to 1. Then $1 - R^2 = (1 - R)(1 + R) \approx 2(1 - R)$, and @eq:fpi-storage gives $\tau = L/[c(1 - R)]$. So $\delta\nu = c(1 - R)/(2\pi L)$. This is $c/(2L)$ times $(1 - R)/\pi$, and $\pi/(1 - R)$ is the finesse of @eq:fpi-finesse for $\sqrt{R} \approx 1$. So $\delta\nu = \Delta\nu_\mathrm{FSR}/\mathcal{F}$, as @eq:fpi-peak-width says. A narrow peak and a long storage time go together.

Take the laser of @ex:fpi-hene-modes with mirrors of $R_1 = 0.999$ and $R_2 = 0.99$, and no gain. A round trip takes \qty{2.00}{ns}, and $1 - R_1R_2 = 0.011$. So $\tau = \qty{2.00}{ns}/0.011 = \qty{182}{ns}$, in which time the light travels \qty{55}{m}. @eq:fpi-width-time gives a peak \qty{0.87}{MHz} wide, and the finesse is $500/0.87 = 570$. In a running laser the gain makes up for the loss, and the line becomes narrower still.

## The arms of LIGO

Each arm of LIGO is a cavity (@fig:fpi-opening (b)). The beam enters through a mirror near the beam splitter, the input mirror, which passes $T = 1.4$ percent of the light. At the far end of the arm sits a mirror that reflects almost all of it. Both mirrors are dielectric stacks on blocks of fused silica of \qty{40}{kg} [@aasi2015].

With the far mirror at $R_2 = 1$, the loss of a round trip is the $T$ of the input mirror. Then @eq:fpi-storage gives $\tau = 2L/(cT)$, and @eq:fpi-width-time gives $\delta\nu = cT/(4\pi L)$. The ratio of $c/(2L)$ to this width is the finesse,
$$ \mathcal{F} = \frac{2\pi}{T} . $$ {#eq:fpi-finesse-loss}

The light inside the arm also builds up to a much higher power than the light that comes in. At a peak the waves inside add in step, as in @exr:fpi-inside. The input mirror passes the field $\sqrt{T}E_0$, and each round trip multiplies the field inside by $r_1 = \sqrt{1 - T}$. The sum of the series is $\sqrt{T}E_0/(1 - r_1)$. For a small $T$, $r_1 \approx 1 - T/2$, so $1 - r_1 \approx T/2$. The power inside is then $T/(T/2)^2 = 4/T$ times the power that comes in.

::: example ex:fpi-ligo-arm (The storage time of a LIGO arm)
An arm of Advanced LIGO is \qty{3994.5}{m} long and has the finesse 450 [@aasi2015]. Find the free spectral range, the width of a peak, the storage time, and the number of round trips that the light survives. Compare with the transmission of the input mirror, 1.4 percent, and with the stated power in the arms.

*Estimate.* A round trip of \qty{8}{km} takes about \qty{27}{\micro s}. A loss of about 1 percent for each round trip keeps the light for about a hundred round trips, a few milliseconds.

*Solution.* The free spectral range is
$$ \frac{c}{2L} = \frac{\qty{2.998e8}{m/s}}{2 \times \qty{3994.5}{m}} = \qty{37.53}{kHz} . $$
A peak is $\delta\nu = \qty{37\,530}{Hz}/450 = \qty{83.4}{Hz}$ wide. @eq:fpi-width-time gives
$$ \tau = \frac{1}{2\pi \times \qty{83.4}{Hz}} = \qty{1.91}{ms} . $$
A round trip takes $2L/c = \qty{26.65}{\micro s}$. So the light survives $\qty{1.91}{ms}/\qty{26.65}{\micro s} = 72$ round trips on average.

*Check.* @eq:fpi-finesse-loss with $T = 0.014$ gives $\mathcal{F} = 2\pi/0.014 = 449$, against the stated 450. The power at the beam splitter is \qty{5.2}{kW}, so each arm gets \qty{2.6}{kW}. The factor $4/T = 286$ raises this to \qty{740}{kW}, close to the stated \qty{750}{kW} [@aasi2015].
:::

Why store the light so long? A passing gravitational wave stretches one arm and squeezes the other. The light that has made many round trips carries the change of every trip. Near a peak, the phase of the light that comes back changes about $4/T \approx 290$ times faster with the length than for one round trip (@exr:fpi-arm-phase). So the arm acts like an arm hundreds of times longer. The storage time also sets a limit, since a signal that changes faster than this is partly averaged away. The finesse of 450 is a balance between the two [@aasi2015].

::: check chk:fpi-cavity
1. Find the spacing of the modes of a cavity \qty{1.00}{m} long in air.
2. A laser has a gain curve \qty{1.2}{GHz} wide. Find the longest cavity that keeps the modes at least \qty{1.2}{GHz} apart.
3. A cavity \qty{0.50}{m} long has mirrors of $R_1 = 0.99$ and $R_2 = 0.97$. Find its storage time.
4. The storage time of a cavity doubles. Find the change in the width of its peaks.
5. An input mirror passes 0.5 percent of the light, and the far mirror reflects all of it. Find the finesse and the factor by which the power builds up inside.
:::
