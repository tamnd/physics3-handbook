---
title: "Lab: the resonance of a wine glass"
---

Tap a wine glass gently, and you hear one clear note that takes a second or more to fade. A glass that rings so long is an oscillator with a high $Q$, and two phones are enough to measure it. In this lab you find its natural frequency with a gentle tap, and $Q$ in two ways. The ring after the tap gives $Q$ from the decay, as in Chapter 2. A slow sweep of a quiet tone gives $Q$ from the width of the resonance, by @eq:rsn-q-width. If the ideas of this chapter are right, the two values agree. @fig:rsn-lab-setup shows the mode of the rim and the set-up.

::: figure fig:rsn-lab-setup {fig=m2-03-lab-setup width=1}
The wine glass lab. (a) The lowest mode of the rim, seen from above and much enlarged. The rim at rest (dashed) bends into an oval (solid), then into the opposite oval (dotted), and back. Four nodes stay still. (b) The set-up, side view, roughly to scale. A glass with a rim \qty{8}{cm} across stands on a table, and phone 1 lies on the table to play the tone. Phone 2 sits on a pile of books with its microphone \qty{2}{cm} from the rim. A clear shield stands between the set-up and you.
:::

## The mode of the rim

When you tap a glass, its rim bends. In the lowest mode it becomes an oval, wide in one direction, then an oval wide in the direction at right angles, and so on, as in @fig:rsn-lab-setup (a). Four points of the rim, at $45^\circ$ from the widest points, stay nearly still. They are the nodes, and the four widest points are the antinodes. A tap at an antinode drives the mode best, and the microphone hears it best near an antinode. The bending of the thin glass is slight, but the rim pushes the air on both sides, so the glass rings as a clear note of a few hundred to a thousand hertz. The ring lasts a second or more, so $Q$ is several hundred or more.

## The lab

::: lab lab:rsn-glass-resonance (The resonance of a wine glass) {kind=home kit=phone}
*Goal.* Find the natural frequency $f_0$ of a wine glass from the sound of a tap. Find $Q$ from the decay of the ring and, again, from the width of a resonance curve measured with a quiet tone. Compare the two values of $Q$.

*Kit.* Two phones with the free app phyphox: one plays the tone with the Tone Generator, and the other listens with Audio Spectrum and Audio Amplitude. A thin wine glass with a stem, empty and dry. A pencil with a rubber at its end. A pile of books, a ruler, and a quiet room. A clear shield, such as a sheet of acrylic or a clear plastic box. Ear protection. A computer with the free program Audacity helps, but it is not needed.

*Steps.*

1. Stand the glass on a table with a cloth under its foot. Put phone 2 on the books with its microphone $\qty{2}{cm}$ from the rim. Put the shield between the set-up and your face.
2. Tap the rim gently with the rubber end of the pencil, in line with the microphone. In Audio Spectrum, read the frequency of the highest peak. Tap five times at different points of the rim, and take the mean as $f_0$.
3. Record the sound of a tap for $\qty{2}{s}$, with phyphox or a recorder app. In Audacity, or in the graph of Audio Amplitude, read the amplitude $a$ of the ring every $\qty{0.05}{s}$ from the tap until it sinks into the noise of the room. An app that gives the level $L$ in decibels gives $a = 10^{L/20}$, in units of its own.
4. Lay phone 1 on the table with its speaker $\qty{4}{cm}$ from the foot of the glass. In the Tone Generator, set the volume low, and set the frequency to $f_0 - \qty{2}{Hz}$.
5. Play the tone for $\qty{3}{s}$, and read the mean amplitude of the sound in the last $\qty{2}{s}$ with phone 2. Raise the frequency by $\qty{0.1}{Hz}$ and repeat, up to $f_0 + \qty{2}{Hz}$. That is 41 tones in about 3 minutes.
6. Take the glass away and play the tone at $f_0$ once more. The amplitude you read now is the direct sound of the speaker, which the microphone hears with or without the glass.
7. Fit $\ln a$ of the ring against $t$ with a straight line, and fit the square of the swept amplitude against $f$ with the curve of @eq:rsn-lorentzian plus a constant floor.

::: safety
Rub the rim with a wet finger or tap it gently, and record the ring with the phone. Do not try to break a glass with sound. If you drive it with a speaker, keep the volume low and ear protection on, put the glass in a box or behind a clear shield, and keep hands and eyes away. Wrap a cracked glass and throw it away.
:::
:::

## The readings

*Simulated readings.* The numbers in this section and the next are simulated readings, not a measurement. They were computed from a model of a glass, with random errors, by the program of the data set `rsn-glass-resonance`. A real run should take their place, and the doubts of the chapter ask for one. Make your own run and use your own numbers.

The model gave the rim the natural frequency $f_0 = \qty{810.0}{Hz}$ and $Q = 900$. These two numbers fix everything else. The damping rate is $\gamma = 2\pi f_0/Q = \qty{5.655}{1/s}$, the full width is $\Delta f = f_0/Q = \qty{0.900}{Hz}$, and the amplitude of a free ring falls by $e$ in $2/\gamma = \qty{0.354}{s}$. In the sweep, the microphone also heard the direct sound of the tone, 0.030 times the peak amplitude of the glass and in step with the force on the glass. Each swept amplitude had a random error of 1.5 %. In the ring, each amplitude had a random error of 2 %, and the noise of the room, 0.004, added to it. All amplitudes are in units of the app, set so that the glass gives about 1 at its peak.

The tap of step 2 gave the peak of the spectrum at $\qty{810}{Hz}$. A spectrum of $\qty{1}{s}$ of sound resolves only about $\qty{1}{Hz}$, so the tap gives $f_0$ to about half a hertz. That is enough to centre the sweep.

The table gives the ring every $\qty{0.1}{s}$; the data set has it every $\qty{0.05}{s}$.

| $t$ (s) | $a$ | $\ln a$ | $t$ (s) | $a$ | $\ln a$ |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 1.0095 | 0.009 | 0.8 | 0.1053 | $-2.251$ |
| 0.1 | 0.7446 | $-0.295$ | 0.9 | 0.0793 | $-2.535$ |
| 0.2 | 0.5771 | $-0.550$ | 1.0 | 0.0589 | $-2.832$ |
| 0.3 | 0.4166 | $-0.876$ | 1.1 | 0.0441 | $-3.121$ |
| 0.4 | 0.3236 | $-1.128$ | 1.2 | 0.0339 | $-3.384$ |
| 0.5 | 0.2483 | $-1.393$ | 1.3 | 0.0252 | $-3.681$ |
| 0.6 | 0.1815 | $-1.706$ | 1.4 | 0.0196 | $-3.932$ |
| 0.7 | 0.1382 | $-1.979$ | 1.5 | 0.0146 | $-4.227$ |

The table gives all 41 amplitudes of the sweep, $f$ in hertz.

| $f$ | $a$ | $f$ | $a$ | $f$ | $a$ | $f$ | $a$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 808.0 | 0.231 | 809.0 | 0.422 | 810.0 | 1.021 | 811.0 | 0.419 |
| 808.1 | 0.242 | 809.1 | 0.449 | 810.1 | 0.985 | 811.1 | 0.398 |
| 808.2 | 0.244 | 809.2 | 0.506 | 810.2 | 0.944 | 811.2 | 0.361 |
| 808.3 | 0.264 | 809.3 | 0.546 | 810.3 | 0.867 | 811.3 | 0.344 |
| 808.4 | 0.282 | 809.4 | 0.619 | 810.4 | 0.797 | 811.4 | 0.322 |
| 808.5 | 0.299 | 809.5 | 0.704 | 810.5 | 0.687 | 811.5 | 0.293 |
| 808.6 | 0.311 | 809.6 | 0.786 | 810.6 | 0.631 | 811.6 | 0.280 |
| 808.7 | 0.334 | 809.7 | 0.872 | 810.7 | 0.526 | 811.7 | 0.265 |
| 808.8 | 0.364 | 809.8 | 0.917 | 810.8 | 0.503 | 811.8 | 0.251 |
| 808.9 | 0.384 | 809.9 | 1.014 | 810.9 | 0.461 | 811.9 | 0.236 |
| | | | | | | 812.0 | 0.225 |

## $Q$ from the ring

By @eq:dmp-underdamped the amplitude of the free ring falls as $e^{-\gamma t/2}$, so $\ln a$ against $t$ is a straight line with the slope $-\gamma/2$. @fig:rsn-lab-ring shows it. A fit of the 21 readings up to $\qty{1.00}{s}$, each with the error 0.02 in $\ln a$, gives the slope $\qty{-2.812}{1/s}$, with a standard error of $\qty{0.014}{1/s}$. The weighted sum of the squares of the residuals is 14 for 19 degrees of freedom, so the line fits. With $Q = \omega_0/\gamma$ and $\gamma/2 = |\text{slope}|$,
$$ Q = \frac{\pi f_0}{|\text{slope}|} = \frac{\pi\times\qty{810.0}{Hz}}{\qty{2.812}{1/s}} = 905 , $$
with a standard error of 5. The readings after $\qty{1.0}{s}$ are left out of the fit, because there the noise of the room is a few percent of the ring. A fit of all 31 points gives the slope $\qty{-2.809}{1/s}$, so they hardly matter here. In a real room they may matter more. You can check the fit by hand from the table: from $t = 0$ to $\qty{1.0}{s}$, $\ln a$ falls from 0.009 to $-2.832$, so the slope is $\qty{-2.84}{1/s}$ and $Q = \pi\times\qty{810.0}{Hz}/\qty{2.84}{1/s} = 896$.

::: figure fig:rsn-lab-ring {fig=m2-03-lab-ring width=1}
Simulated readings of the ring of the glass after a tap, not a measurement. $\ln a$ against time, every $\qty{0.05}{s}$, with the straight line fitted to the 21 filled dots up to $\qty{1.0}{s}$. Its slope, $\qty{-2.81}{1/s}$, gives $Q = 905$. The open dots, left out of the fit, lie close to the line.
:::

## $Q$ from the width

The microphone hears the sound of the glass, and the glass radiates in proportion to the velocity of its rim. So $a^2$ follows the mean power of @eq:rsn-power, and near the peak the Lorentzian @eq:rsn-lorentzian. The direct sound of the speaker adds a little to the peak and a small constant floor. @fig:rsn-lab-sweep shows $a^2$ against $f$ and the curve fitted to it, the Lorentzian plus a floor, with each point given the error 3 % in $a^2$. The fit gives the centre $f_\mathrm{c} = \qty{810.001}{Hz}$ with a standard error of $\qty{0.003}{Hz}$, the full width $\Delta f = \qty{0.895}{Hz}$ with a standard error of $\qty{0.011}{Hz}$, the peak 1.061 and the floor 0.001. By @eq:rsn-q-width,
$$ Q = \frac{f_\mathrm{c}}{\Delta f} = \frac{\qty{810.001}{Hz}}{\qty{0.895}{Hz}} = 905 , $$
with a standard error of 11. The weighted sum of the squares of the residuals is 55 for 37 degrees of freedom. The scatter is thus a little larger than the errors assumed, and a fairer error of $Q$ is $11\times\sqrt{55/37} \approx 13$.

::: figure fig:rsn-lab-sweep {fig=m2-03-lab-sweep width=1}
Simulated readings of the sweep, not a measurement. The square of the amplitude of the sound against the frequency of the tone, in steps of $\qty{0.1}{Hz}$, with the Lorentzian plus a small floor fitted to it. The dashed line is half the peak above the floor. It meets the curve at 809.553 and $\qty{810.448}{Hz}$, so $\Delta f = \qty{0.895}{Hz}$ and $Q = 905$.
:::

You can check the width by hand. Half of the peak 1.061 above the floor 0.001 is $a^2 = 0.5315$, or $a = 0.729$. In the table, $a$ passes 0.729 between 809.5 and $\qty{809.6}{Hz}$, at $\qty{809.53}{Hz}$ by linear interpolation, and again between 810.4 and $\qty{810.5}{Hz}$, at $\qty{810.46}{Hz}$. That is a width of $\qty{0.93}{Hz}$ and $Q = \qty{810.0}{Hz}/\qty{0.93}{Hz} = 870$. Each crossing rests on two noisy points, so this rough value is less sure than the fit, which uses all 41.

## The two values of $Q$

The ring gives $Q = 905 \pm 5$ and the width gives $Q = 905 \pm 13$. The two methods agree, as @eq:rsn-width-time says they must: the width in frequency and the decay in time both come from the same damping. The model put in $Q = 900$. The ring is $1.1$ standard errors from it, the width less than one. Both methods recover $f_0$ and $Q$ from readings with errors of a few percent.

The two methods do not need the same care. The ring needs one tap, a clock, and a scale of the amplitude that is the same at all levels. A factor in every reading adds a constant to $\ln a$ and does not change the slope. An app that gives the level $L$ in decibels gives the slope directly, since $\ln a = L\ln10/20$. A level that falls by 24.4 decibels in a second is a slope of $\qty{-2.81}{1/s}$. The sweep needs a tone generator whose frequency is steady to a few hundredths of a hertz, and patience. Each tone must last long enough for the transient to die away, a few times $2Q/\omega_0 = \qty{0.35}{s}$. A continuous sweep must be slower than $\pi\Delta f^2 = \qty{2.5}{Hz/s}$ (@exr:rsn-sweep). The steps of $\qty{0.1}{Hz}$ every $\qty{3}{s}$ are far slower.

## What a real glass adds

A real glass is not perfectly round. Its wall is a little thicker on one side, and the two ovals of @fig:rsn-lab-setup (a) then have slightly different frequencies. The rim has two modes, a [doublet]{.idx key="wine glass!doublet"}, a fraction of a hertz or a few hertz apart. A tap excites both, and the ring then beats, with the beat frequency equal to their distance. A sweep may show two peaks, or one peak that is too wide. Tap at several points of the rim and look for beats in the ring before you trust a single $Q$.

A wet finger rubbed round the rim also makes the glass sing. The friction of a wet finger is larger when it slides slowly, so it pushes harder when the rim moves with the finger than when the rim moves against it. The friction thus feeds the motion in step with its velocity, like the walkers on the Millennium Bridge in @sec:rsn-applications. This is a [drive that the motion makes for itself]{.idx key="self-excited oscillation"}, and its frequency is $f_0$ whatever the speed of the finger.

With one phone you can still do half the lab. Tap the glass, and find $f_0$ and $Q$ from the ring. Put some water in the glass and tap it again: $f_0$ falls, because the water moves with the wall. A bottle, a bowl or a metal cup works too. A thick cup of plastic has a low $Q$, and its ring is over in a few hundredths of a second.
