---
title: "Lab: a ringing glass"
---

Tap a wine glass and it rings, then fades. The amplitude of the sound falls by the same factor in each equal interval of time, so its level in decibels falls on a line. A phone can record that level ten times a second. Does a line fit the record, and if not, what does the misfit tell you about the glass?

::: figure fig:gof-lab-setup {fig=f2-10-lab-setup width=1}
The set-up of the lab, not to scale. (a) A wine glass stands on a folded towel on a table. A pencil taps its rim. A phone lies on the table about 20 cm from the glass, with its microphone toward it. (b) A sketch of the record the phone shows: the sound level in decibels against time, flat at the level of the room before the tap, a sharp jump at the tap, then a fall that looks straight until it meets the level of the room again.
:::

::: lab lab:gof-ringing-glass (A ringing glass) {kind=home kit=phone}
*Goal.* Record the sound level of a ringing glass against time, fit a line to the level, and judge the fit with $\chi^2$ and the residuals. Find the decay time of the amplitude with its uncertainty.

*Kit.* A phone with an app that records the sound level against time, such as the Audio Amplitude tool of phyphox [@staacks2018]. A wine glass with a thin rim. A wooden pencil. A folded towel. A quiet room. A second phone or a speaker that can play a steady tone, for step 3.

*Steps.*

1. Stand the glass on the folded towel. Lay the phone on the table about 20 cm from the glass, as in @fig:gof-lab-setup.
2. Open the Audio Amplitude tool. It analyses the sound in blocks of 100 ms and reports one level per block in decibels [@staacks2018]. Its zero is not calibrated, which does not matter here: a calibration multiplies the amplitude by a constant, so it shifts every level by the same number of decibels and leaves the slope unchanged.
3. Play a steady tone from the second phone at about the loudness of the glass, for 5 s. Record it, and take the experimental standard deviation of the levels as $u$ of one reading.
4. Record 2 s of the quiet room. Their mean is the level of the room, the floor.
5. Start a new record, tap the rim once with the side of the pencil, and keep still until the sound has gone, about 5 s. Export the record.
6. Set $t = 0$ at the first block after the loudest one. Keep the readings that lie at least 20 dB above the floor.
7. Fit $L_p = A + Bt$ with the weights $1/u^2$. Find $\chi^2$, $\nu$ and the probability of a larger $\chi^2$. Plot the residuals against $t$ and count the runs of signs.
8. Find the decay time from the slope, as below. Tap again three times and compare.

::: safety
Tap gently with wood, never with metal, and keep the glass on the towel. A thin glass can crack. If it does, stop, and pick up the pieces with a cloth, not with bare fingers.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. They were made for a decay time $\tau = \qty{0.850}{s}$ of the amplitude, a scatter of 0.40 dB in each reading, a level of the room of $-64$ dB and a start at $-12$ dB on the uncalibrated scale. The glass in the simulation also has a second mode of vibration, at 12 percent of the amplitude of the first and 1.25 Hz higher in frequency. The readings are rounded to 0.1 dB:

| $t$ (s) | $+0.0$ | $+0.1$ | $+0.2$ | $+0.3$ | $+0.4$ | $+0.5$ | $+0.6$ | $+0.7$ | $+0.8$ | $+0.9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | $-11.0$ | $-12.0$ | $-14.3$ | $-15.9$ | $-16.9$ | $-18.1$ | $-17.5$ | $-17.1$ | $-20.2$ | $-20.7$ |
| 1 | $-22.5$ | $-24.5$ | $-25.1$ | $-25.8$ | $-26.5$ | $-26.1$ | $-27.4$ | $-28.4$ | $-30.0$ | $-32.4$ |
| 2 | $-33.1$ | $-34.3$ | $-34.2$ | $-35.1$ | $-35.5$ | $-37.1$ | $-38.3$ | $-40.6$ | $-42.1$ | $-41.9$ |
| 3 | $-42.1$ | $-42.7$ | $-43.7$ | $-45.0$ | $-46.9$ | $-48.5$ | $-50.0$ | $-50.8$ | $-50.1$ | $-51.0$ |
| 4 | $-51.7$ | $-52.2$ | $-55.4$ | $-55.9$ | $-57.0$ | $-57.6$ | | | | |

Each row starts at the time in the first column, and the column heads add to it, so the reading at 2.8 s is $-42.1$ dB.

*The model.* If the amplitude of the sound is $a(t) = a_0 e^{-t/\tau}$, its level is
$$ L_p = 20 \log_{10}\frac{a}{a_\mathrm{ref}} = L_0 - \frac{20}{\ln 10}\,\frac{t}{\tau} , $$ {#eq:gof-level}
a line with slope $B = -20/(\tau \ln 10)$. So
$$ \tau = \frac{20}{|B| \ln 10} , \qquad \frac{u(\tau)}{\tau} = \frac{u(B)}{|B|} . $$ {#eq:gof-tau}
The reference $a_\mathrm{ref}$ only shifts $L_0$, so the uncalibrated scale does not touch $\tau$.

*The cut.* The room adds its own sound power to that of the glass. At 3.0 s the glass is about 21 dB above the floor of $-64$ dB, and the room raises the level by only 0.03 dB. At 4.5 s the glass is about 6 dB above it, and the room raises the level by about 1 dB, so the record bends flat at the end (@fig:gof-lab-level). The fit keeps the 31 readings from 0 to 3.0 s.

::: figure fig:gof-lab-level {fig=f2-10-lab-level width=1}
The simulated record of the ringing glass. (a) The 46 sound levels from 0 to 4.5 s, in decibels on the uncalibrated scale, against time, with error bars of 0.40 dB. The fitted line runs through the 31 filled points from 0 to 3.0 s; the 15 open points after 3.0 s lie mostly above it, by up to 1.9 dB. A dashed line marks the level of the room at $-64$ dB. (b) The normalized residuals of the 31 fitted points against time. They swing between about $-3.4$ and $+4.9$ in a wave with crests near 0.1, 0.7, 1.6, 2.4 and 3.0 s.
:::

The weighted fit gives
$$ A = \qty{-11.83}{dB} , \quad u(A) = \qty{0.14}{dB} , \quad B = \qty{-10.320}{dB/s} , \quad u(B) = \qty{0.080}{dB/s} . $$
Then $\chi^2 = 140.7$ for $\nu = 29$, a reduced chi-square of 4.85 and a Birge ratio of 2.20. The probability of a chi-square this large, if the line and the $u$ were right, is $1.3 \times 10^{-16}$. Something is wrong.

*The residuals.* @fig:gof-lab-level (b) shows the fault. The residuals are not scattered: they rise and fall in a wave, with crests about 0.8 s apart. The signs form 11 runs where 16.5 are expected, and the probability of 11 or fewer is 0.033. A wave with a period of 0.8 s is a beat at $1/0.8 = 1.25$ Hz. A real glass is never perfectly round, so its main mode of vibration splits into two with slightly different frequencies, and their sum swells and fades at the difference frequency. The line is the right model for the decay, but not for the whole sound.

*The decay time.* With @eq:gof-tau, $\tau = \qty{0.8417}{s}$ and $u(\tau) = \qty{0.0066}{s}$ from the fit. That $u$ assumes independent scatter of 0.40 dB about the line, which the residuals deny. Scaling by the Birge ratio, as in @sec:cmb-consistency, gives $u(\tau) = \qty{0.014}{s}$, so $\tau = 0.842(14)$ s. The scaling assumes that the misfit acts like extra random scatter; a wave is not random, so the scaled $u$ is a rough patch, not a measured uncertainty.

## Comparison and limits

The simulation used $\tau = \qty{0.850}{s}$. The fit is 0.0083 s short, 0.58 of the scaled $u$, and 1.3 of the unscaled one. Both are plausible for one run, so a single run cannot say which $u$ is better. Three more taps, as in step 8, give a spread of $\tau$ that measures the scatter directly. With a real glass, compare $\tau$ between taps, and between glasses of different shape.

The fit rests on a model, and the model has limits:

- The beat. A line through a whole number of beat periods averages the wave out, so the slope suffers less than the residuals suggest. A fit from 0 to 2.4 s, three periods, is a fair test of that, and @exr:gof-glass-tau asks for it. A fit of $a_0 e^{-t/\tau}$ times a beat, by a program that searches for the minimum of $\chi^2$, would describe the record with no misfit at all.
- Two decay rates. If the two modes decay at different rates, the level is not one line but two, joined by a knee. @exr:gof-knee shows the residual pattern that it leaves.
- The floor. Readings near the floor bend the record flat. The cut at 20 dB above it keeps that bias below 0.05 dB.
- The blocks. Each reading averages 100 ms of sound, during which the level falls by about 1 dB. An average over a block that falls linearly in decibels is close to the level at its middle, so the time of each reading is the middle of its block. That shifts $A$ but not $B$.

A $\chi^2$ of 140 for 29 is not a failed lab. It is the glass telling you that it has two modes, and the residual plot names the beat between them.
