---
title: Wave trains
---

Chapter 7 said that the phase of lamplight jumps at random (@sec:ifr-two-beams). How long does the light keep one phase, and what happens to fringes over that time? This section builds a model of the light of a real source, as short trains of waves with random phases. From the model it finds how the fringes of one source fade as one path grows, and why two sources give no fringes at all.

## Light from atoms

A lamp makes light when its atoms fall from an excited state to a lower one. An excited atom of sodium sends out its yellow light for about \qty{16}{ns}, the lifetime of the state (@tbl:coh-trains). In this time the field swings about $8 \times 10^{6}$ times, and the front of the wave travels about \qty{5}{m}. So one atom sends out a **wave train**, a sine wave of a fixed phase that starts and stops.

| Quantity | Value |
| --- | --- |
| Frequency $\nu_0 = c/\lambda$ | \qty{5.090e14}{Hz} |
| Lifetime of the excited state | \qty{16.2}{ns} |
| Swings of the field in a lifetime | $8.25 \times 10^{6}$ |
| Length of the train, $c$ times the lifetime | \qty{4.86}{m} |

: The wave train of one sodium atom of a lamp, for the yellow line of \qty{589.0}{nm}. The lifetime is that of the excited state in the NIST Atomic Spectra Database. {#tbl:coh-trains}

A real lamp has a great many atoms, and each sends its train at its own moment with its own phase. Collisions between the atoms cut many trains short, and the motion of the atoms shifts their colours a little (@sec:coh-temporal). At a point in front of the lamp the trains add. Over a time much shorter than a train, the sum is a sine wave with one amplitude and one phase. Over a longer time new trains start and old ones end, so the phase of the sum wanders at random (@fig:coh-wave-train).

::: figure fig:coh-wave-train {fig=e3-08-wave-train width=1}
Wave trains. (a) The field of one atom: a sine wave that lasts for a time and then stops. (b) A simulated model of the light of a lamp, not measured data. The phase of a sine wave jumps to a new random value at random moments, on average once in the time $\tau_0$. The dots mark the jumps, and between them the wave keeps its phase.
:::

## A model with random jumps

The simplest model keeps the amplitude and the frequency $\nu_0$ fixed and lets the phase $\phi$ jump. At random moments the phase takes a new value, and every value from 0 to $2\pi$ is equally likely. The jumps come independently, on average once in the time $\tau_0$, so each piece of steady wave is a wave train of random length. @fig:coh-wave-train (b) draws this model. It is the model of @fig:ifr-phase-jumps in Chapter 7, now with the wave drawn too.

Fringes compare the field at one moment with the field a time $\tau$ later. Take a Michelson interferometer with the path difference $\Delta$. The light of one arm left the source a time $\tau = \Delta/c$ after the light of the other arm. The two beams meet with the phase difference
$$ \delta = 2\pi\nu_0\tau + \phi(t + \tau) - \phi(t) . $$
If no jump falls between the two moments, the phases cancel and $\delta = 2\pi\nu_0\tau$. If a jump falls between them, $\phi(t + \tau)$ is a new random phase, and $\delta$ is random too.

::: derivation der:coh-mean-cos (The mean interference term of the model)
For a phase $\phi$ that takes every value from 0 to $2\pi$ with equal chance,
$$ \langle\cos(a + \phi)\rangle = \frac{1}{2\pi}\int_0^{2\pi}\cos(a + \phi)\,\mathrm{d}\phi = 0 $$
for any fixed angle $a$. So a pair of moments with a jump between them adds nothing to the mean of $\cos\delta$. The jumps come at random at the rate $1/\tau_0$. So the chance of no jump in a time $\tau$ is $e^{-\tau/\tau_0}$, as for the decay of nuclei. Only these pairs count, and each gives $\cos(2\pi\nu_0\tau)$, so
$$ \langle\cos\delta\rangle = e^{-\lvert\tau\rvert/\tau_0}\cos(2\pi\nu_0\tau) . $$ {#eq:coh-mean-cos}
:::

## Fringes that fade

Put the mean of @eq:coh-mean-cos into the sum of two beams (@eq:ifr-two-beam). Two equal beams of irradiance $I_1$ give
$$ I = 2I_1\left[1 + e^{-\lvert\tau\rvert/\tau_0}\cos(2\pi\nu_0\tau)\right] . $$ {#eq:coh-model-fringes}
The cosine makes the fringes, one for each period $1/\nu_0$ of delay, or one for each wavelength of path difference. The exponential is the visibility of the fringes, $\mathcal{V} = e^{-\lvert\tau\rvert/\tau_0}$. It is 1 at equal paths and falls smoothly as the delay grows. The fringes do not stop at a sharp limit, but at a delay of $3\tau_0$ only 5 percent of the visibility is left (@fig:coh-fade).

::: figure fig:coh-fade {fig=e3-08-fade width=1 interactive=coh-wave-trains}
The fringes of the model with random jumps, drawn with a short train so that the fringes show. (a) The irradiance of two equal beams against the delay $\tau$, for trains of mean length $\tau_0 = 10/\nu_0$: fringes with the envelope $1 \pm e^{-\lvert\tau\rvert/\tau_0}$. (b) The mean of $\cos[\phi(t + \tau) - \phi(t)]$ in a simulation of the model with $10^{4}$ pairs of moments, as dots, against $e^{-\lvert\tau\rvert/\tau_0}$ from @eq:coh-mean-cos, as a line.
:::

The mean length $\tau_0$ of the trains is the **coherence time** $\tau_\mathrm{c}$ of this model. It is the delay at which the visibility has fallen to $1/e$. Light travels the distance $c\tau_\mathrm{c}$ in this time, the coherence length of Chapter 7. @sec:coh-temporal defines $\tau_\mathrm{c}$ for any light and links it to the spectrum.

::: example ex:coh-sodium-trains (Trains of a sodium lamp)
Collisions in a sodium lamp cut the trains to a mean length of $\tau_0 = \qty{0.20}{ns}$. Find the path difference in a Michelson at which the visibility falls to $1/e$, and that at which it falls to 0.10. How many fringes lie out to the first of these?

*Estimate.* Light travels \qty{30}{cm} in a nanosecond, so \qty{0.2}{ns} is about \qty{6}{cm}.

*Solution.* The visibility is $1/e$ at $\tau = \tau_0$, so at the path difference $\Delta = c\tau_0 = \qty{2.998e8}{m/s} \times \qty{0.20e-9}{s} = \qty{6.0}{cm}$. It falls to 0.10 at $\tau = \tau_0\ln 10 = 2.30\tau_0$, so at $\Delta = \qty{13.8}{cm}$. The first path difference holds $\Delta/\lambda = \qty{0.060}{m}/\qty{589e-9}{m} = 1.0 \times 10^{5}$ fringes.

*Check.* The number of fringes is $\nu_0\tau_0 = \qty{5.09e14}{Hz} \times \qty{0.20e-9}{s} = 1.0 \times 10^{5}$, the number of swings in one mean train.
:::

## Two sources that do not keep step

Two candles are two sources, and each has its own trains. Their phases jump independently. So the phase difference $\delta$ of their light at a point takes a new random value about once in a coherence time. Then $\langle\cos\delta\rangle = 0$ by @der:coh-mean-cos, and the irradiances add. In fact the light of two sources does form fringes for an instant. But the fringes move to a new place about once in a coherence time. For two sodium lamps this is a fraction of a nanosecond, and the eye adds more than $10^{8}$ patterns in a twentieth of a second (@fig:coh-two-sources). The light of a candle keeps its phase for only a few femtoseconds, so its fringes move far more often still.

::: figure fig:coh-two-sources {fig=e3-08-two-sources width=1}
A simulated model of the light of two independent sources on a screen, not measured data. (a) The irradiance across the screen at three moments, each a coherence time apart: fringes with the same spacing at three random places. (b) The mean over 1000 coherence times: the fringes are gone, and the screen has the sum $I_1 + I_2$ everywhere.
:::

Two lasers keep their phases far longer, for a microsecond or more, but no two lasers have the same frequency. If their frequencies differ by $\Delta\nu$, their phase difference turns once in the time $1/\Delta\nu$, and their fringes slide across the screen at that rate. In 1963 Magyar and Mandel crossed the beams of two independent ruby lasers and recorded fringes over a time short enough to catch them [@magyar1963]. So the light of two sources does interfere. Steady fringes need one source split into two beams, with paths equal to within about a coherence length.

::: check chk:coh-wave-trains
1. A train of red light of \qty{650}{nm} lasts \qty{1.0}{ps}. How long is the train, and how many wavelengths does it hold?
2. In the model with random jumps, what is the visibility at a delay of $2\tau_0$?
3. Why does the mean of $\cos\delta$ over a random phase vanish, whatever the fixed part of $\delta$?
4. Two lasers differ in frequency by \qty{1.0}{MHz}. How long do their fringes stay in one place?
:::
