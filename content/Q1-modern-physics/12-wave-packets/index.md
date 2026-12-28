---
title: Wave packets and the uncertainty relation
---

::: figure fig:wpk-opening {fig=q1-12-opening width=1 alt="Four graphs in two rows of two, labelled a to d. Graph a: the pressure of a beep against the time in milliseconds, from minus 8 to 8, an oscillation of about 16 cycles whose size rises and falls in a bell-shaped curve drawn dashed. Graph b: the power of the beep against the frequency, from 800 to 1200 hertz, one bell-shaped peak at 1000 hertz. Graph c: the real part of a wave packet against the position in nanometres, from minus 4 to 4, an oscillation of about 40 crests inside a dashed bell-shaped envelope. Graph d: the probability density against the momentum, from 3.1 to 3.5 in units of 10 to the minus 24 kilogram metres per second, one bell-shaped peak near 3.3."}
A short beep and a short packet of a matter wave. (a) The pressure of a beep of $\qty{1000}{Hz}$ whose loudness rises and falls in a Gaussian. The envelope of the power has the standard deviation $\sigma_t = \qty{2}{ms}$. (b) The power spectrum of the beep: a peak at $\qty{1000}{Hz}$ with the standard deviation $\qty{40}{Hz}$. (c) The real part of a Gaussian packet of an electron with $\Delta x = \qty{1}{nm}$ and the mean wavelength $\qty{0.2}{nm}$. (d) The probability density of its momentum: a peak with the standard deviation $\hbar/(2\Delta x)$. Both pairs follow from the same mathematics.
:::

A phone that plays a steady tone of $\qty{1000}{Hz}$ has a clear pitch. Cut the tone to a beep of a few milliseconds and the pitch is less sure. The beep of @fig:wpk-opening holds about ten cycles, and its spectrum spreads by about 40 Hz on each side of 1000 Hz. Only a tone that sounds forever has a single frequency.

Chapter 11 gave every particle a wave with the wavelength $h/p$. A wave of one exact wavelength fills all of space, so a particle with an exact momentum could be found anywhere. An electron that leaves a cathode and lands on a screen is somewhere. Its wave must be a packet, a sum of waves with a spread of wavelengths, and so with a spread of momenta. This chapter asks how large that spread must be.

The answer is the uncertainty relation of Heisenberg, $\Delta x\,\Delta p \geq \hbar/2$. It is the rule for the beep, written for a matter wave. The chapter derives it from the mathematics of waves and states what the two widths mean. Then it follows a packet as it moves and spreads.

Section 1 builds a packet from plane waves and finds the speed at which it moves (@sec:wpk-packets). Section 2 measures the widths of a packet in space and in wave number, and shows that their product has a least value (@sec:wpk-widths). Section 3 turns this into Heisenberg's relation for the position and the momentum, and applies it to a single slit (@sec:wpk-heisenberg). Section 4 follows a free packet as it spreads, for an electron and for a grain of dust (@sec:wpk-spreading). Section 5 uses the relation to estimate the size of an atom, and Section 6 tests it with Shull's neutrons. In the lab of Section 7 a phone and a laser measure the same trade, and Section 8 lists six wrong ideas.

## Goals

- Build a wave packet from plane waves $e^{i(kx - \omega t)}$ with the Fourier integral, and write down the Gaussian packet and its transform.
- Show that a packet moves at the group velocity $\mathrm{d}\omega/\mathrm{d}k$, which for a free particle is its speed $p/m$. Explain why the phase velocity has no measured value.
- Compute the widths $\Delta x$ and $\Delta k$ of a packet as standard deviations, and show that $\Delta x\,\Delta k \geq 1/2$, with equality only for the Gaussian.
- State $\Delta x\,\Delta p_x \geq \hbar/2$ with its conditions, and say what the two widths mean.
- Explain Heisenberg's microscope as history, and estimate the spread of momentum behind a single slit.
- Compute the width of a free Gaussian packet at any time and its time to double, for an electron and a grain of dust.
- Use the relation to estimate the size of hydrogen, the zero-point energy of a spring and the natural width of a spectral line, and state what $\Delta t$ means in $\Delta E\,\Delta t \geq \hbar/2$.
- Describe Shull's test with neutrons and compute the spread of directions behind a slit from $\Delta\theta = 0.886\,\lambda/a$.
- Measure the trade of widths with tone bursts and a laser behind slits, and fit the results with lines through zero.
- Recognize six common wrong ideas about the uncertainty relation and the evidence against each.

## Prerequisites

You need from M2 the Fourier transform and the time-frequency uncertainty relation (@sec:fou-transform; @sec:fou-bound). You also need the phase and group velocities of a wave packet (@sec:dsp-phase-group; @sec:dsp-packets). The rms widths of F4 help in Section 2 (@sec:ftr-widths). From Chapter 11 you need de Broglie's relations (@eq:dbw-de-broglie) and Born's rule (@law:dbw-born-rule). The pattern of a single slit comes from F4 (@eq:ftr-slit). The mathematics is the complex exponential, the Gaussian integral (math3:N2, Chapter 10) and the standard deviation (math3:P1, Chapter 6). The Fourier transform is treated with full rigour in math3:N8, Chapter 1.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. A phone plays a tone for $\qty{0.01}{s}$. Can a listener tell its frequency to within $\qty{1}{Hz}$?
2. You squeeze the packet of an electron into a region half as wide. What happens to the spread of its momentum?
3. An electron packet moves through empty space with nothing to push it. Does its width stay the same?
4. Does the uncertainty relation come from the clumsiness of our instruments, which push the particle when they look at it?
5. Does a grain of dust spread out in the same way as an electron? If so, how fast?
