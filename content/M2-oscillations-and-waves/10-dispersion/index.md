---
title: Dispersion
---

::: figure fig:dsp-opening {fig=m2-10-opening width=1}
Two effects of one fact: on deep water, long waves travel faster than short ones. (a) The crests behind a duck that swims to the right on deep water, computed with the construction of @sec:dsp-swell-wake. Look at the wedge that holds all the crests: its half-angle is $19.47^\circ$ and its full angle is about $39^\circ$. (b) The period of the swell at a buoy against the time since a storm $\qty{3000}{km}$ or $\qty{6000}{km}$ away, computed from the group velocity $gT/(4\pi)$ of @sec:dsp-swell-wake. It is not a measurement. Look at the order: the longest periods arrive first.
:::

Watch a duck on a calm pond. Behind it the water makes a V of curved crests, as in @fig:dsp-opening (a). Measure the angle of the V and you find about $39^\circ$. A canoe gives the same angle, and so does a large ship far out at sea. A faster ship spreads its crests further apart, but the angle does not change. Now go to a beach on a calm day. A storm $\qty{3000}{km}$ away has made waves of many periods. The waves with the longest period, $\qty{20}{s}$ or more, arrive first, more than two days after the storm. Waves with shorter periods arrive later, as in @fig:dsp-opening (b). Surfers read the forecast of swell with this rule.

Both observations come from one fact. On deep water the speed of a wave depends on its wavelength. A medium with this property has dispersion. A string under tension, which Chapter 6 and Chapter 7 studied, has no dispersion: waves of all wavelengths move at the same speed $v$, so a pulse keeps its shape. On water, in the chain of beads of Chapter 5 and on a stiff piano wire, the speed depends on the wavelength. Then a pulse does not keep its shape. It spreads, and its long and short waves separate.

Dispersion also gives a wave two speeds. One is the speed of each crest. The other is the speed of a group of crests, and that is the speed at which the energy and the signal move. @sec:dsp-phase-group finds both from the dispersion relation $\omega(k)$. @sec:dsp-packets adds many waves into a packet and finds how fast it spreads. @sec:dsp-stiff-string applies these ideas to a stiff string and to the sound of a piano. @sec:dsp-water states the dispersion relation of water waves. @sec:dsp-swell-wake uses it for the swell of a far storm and for the wake of a duck. In the lab of @sec:dsp-ripple-lab you measure the speed of ripples in a glass dish against their wavelength.

## Goals

After this chapter you can:

- define the phase velocity $\omega/k$ and the group velocity $\mathrm{d}\omega/\mathrm{d}k$ from a dispersion relation, and compute them for the chain of beads ($\qty{12.7}{m/s}$ and $\qty{10.0}{m/s}$ for waves $\qty{40}{cm}$ long on a cord of nuts), for a stiff string and for water waves ($\qty{15.6}{m/s}$ and $\qty{7.8}{m/s}$ for swell of period $\qty{10}{s}$);
- derive the group velocity from the sum of two waves of close wave numbers, and from a packet of many waves;
- explain why a pulse spreads in a medium with dispersion, and estimate the rate: a group of swell $\qty{1}{km}$ wide doubles its width in about $\qty{2.5}{h}$;
- use the deep-water relation $\omega^2 = gk$, which Volume M5 (Fluid Mechanics) derives, to read the swell of a far storm in buoy data: from a storm $\qty{3000}{km}$ away, waves of period $\qty{20}{s}$ arrive $\qty{53}{h}$ after the storm and waves of $\qty{14}{s}$ about $\qty{23}{h}$ later;
- measure the speed of ripples on water against their wavelength, and find the smallest speed, about $\qty{0.23}{m/s}$ at a wavelength of $\qty{1.7}{cm}$.

## Are you ready?

1. Write $\cos(11x) + \cos(9x)$ as a product of two cosines. Chapter 4 used this identity for beats.
2. A wave on a string is $y = A\cos(\omega t - kx)$ with $k = \qty{2.0}{rad/m}$ and $\omega = \qty{6.0}{rad/s}$. Find its wavelength, its period and the speed of its crests. Chapter 7 has travelling waves.
3. Find the derivative of $f(k) = \sqrt{k}$ at $k = 4$, and the first three terms of the Taylor series of $f$ about $k = 4$. Read math3:N1 on Taylor series.
4. A tone burst lasts $\qty{0.010}{s}$. About how wide is the band of frequencies in its spectrum? Chapter 9 has the rule for the width of a spectrum.

The answers are $2\cos(10x)\cos x$; $\qty{3.14}{m}$, $\qty{1.05}{s}$ and $\qty{3.0}{m/s}$; $f'(4) = 1/4$ and $f(k) \approx 2 + (k - 4)/4 - (k - 4)^2/64$; about $\qty{100}{Hz}$.

## Predict

::: figure fig:dsp-predict {fig=m2-10-predict width=0.7}
A group of waves on deep water moves to the right. Does the marked crest stay in the middle of the group, move ahead of the group, or fall behind?
:::

Look at @fig:dsp-predict. A short group of waves moves to the right on deep water. You follow one crest in the middle of the group with your eye. Does the crest stay in the middle of the group, does it move to the front of the group, or does it fall back to the rear? Write down your answer and a reason before you read on. @sec:dsp-phase-group gives the answer.
