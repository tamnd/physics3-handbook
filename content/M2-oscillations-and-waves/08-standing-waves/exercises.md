---
title: Problems
---

Take the speed of sound in air as $\qty{343}{m/s}$ at $\qty{20}{°C}$, and leave out the end correction of a tube unless a problem asks for it.

## Standing waves and the modes of a string

::: exercise exr:stw-snapshot {level=1 kind=computation}
@fig:stw-exr-snapshot shows a string $\qty{1.00}{m}$ long with fixed ends, vibrating in one mode at $\qty{60}{Hz}$. The two curves are the shapes at two times half a period apart. (a) Which mode is it? (b) Find the wavelength and the speed of waves on the string. (c) Find the fundamental frequency of the string.
:::

::: figure fig:stw-exr-snapshot {fig=m2-08-exr-snapshot width=0.9}
The string of @exr:stw-snapshot at two times half a period apart. The small ticks are $\qty{10}{cm}$ apart.
:::

::: exercise exr:stw-violin {level=1 kind=computation}
The A string of a violin is $\qty{0.325}{m}$ long between its fixed ends, has the mass per length $\qty{0.60}{g/m}$, and is tuned to $\qty{440}{Hz}$. (a) Find the speed of waves on it and its tension. (b) The note B is two semitones above A, a ratio of $2^{2/12}$. How far from the nut must the player press the string to play B?
:::

::: exercise exr:stw-unequal-waves {level=2 kind=derivation}
Two harmonic waves of the same frequency move in opposite directions on a string, with the amplitudes $A_1$ and $A_2 < A_1$, as when a wave reflects at an end that takes up part of its energy. (a) Show that the sum is a standing wave of the amplitude $2A_2$ at its antinodes plus a travelling wave of the amplitude $A_1 - A_2$. (b) Show that the largest displacement over a period is $A_1 + A_2$ at some points and $A_1 - A_2$ at others, and find how far apart these points are. (c) A string shows the largest displacements $\qty{6.0}{mm}$ and $\qty{2.0}{mm}$. Find $A_1$ and $A_2$.
:::

::: exercise exr:stw-mode-energy {level=2 kind=computation}
The guitar string of @ex:stw-guitar ($L = \qty{0.65}{m}$, $F_\mathrm{T} = \qty{70}{N}$, $\mu = \qty{0.40}{g/m}$) vibrates in its fundamental mode with the amplitude $\qty{2.0}{mm}$ at the middle. (a) Find the energy of the string. (b) Find the largest speed of the middle of the string. (c) The string vibrates in the mode 3 with the same amplitude. By what factor is the energy larger?
:::

::: exercise exr:stw-four-beads {level=2 kind=computation}
A chain of four beads, as in @sec:stw-chain-limit, has the lowest frequency $f_1$. (a) Find the frequencies of the other three modes as multiples of $f_1$. (b) A string has $f_n = nf_1$. By what percent is the mode 2 of the chain below $2f_1$, and the mode 4 below $4f_1$? (c) Would a chain of four beads make a musical note with harmonics? Explain.
:::

## Air columns

::: exercise exr:stw-tube-mode {level=1 kind=computation}
@fig:stw-exr-tube shows the displacement of the air in one mode of a tube $\qty{0.85}{m}$ long at $\qty{20}{°C}$. (a) Is the tube open at both ends, or closed at one end? Which end is closed? (b) Find the wavelength and the frequency of this mode. (c) Find the fundamental of the tube, and say which harmonic of it the mode of the figure is.
:::

::: figure fig:stw-exr-tube {fig=m2-08-exr-tube width=0.9}
The largest displacement of the air along the tube of @exr:stw-tube-mode, in one mode. The small ticks are $\qty{5}{cm}$ apart.
:::

::: exercise exr:stw-pan-flute {level=2 kind=computation}
A pipe of a pan flute is a tube closed at the bottom, with the inner radius $\qty{0.60}{cm}$. (a) The pipe must sound $\qty{440}{Hz}$ at $\qty{20}{°C}$. Find its length with the end correction of @eq:stw-end-correction at the open end. (b) The player goes outside, where the air in the pipe is at $\qty{5}{°C}$. The speed of sound falls by about $\qty{0.6}{m/s}$ for each kelvin. Find the new pitch.
:::

::: exercise exr:stw-organ-pipes {level=2 kind=context}
An organ has two pipes with the same fundamental, $\qty{131}{Hz}$: one open at both ends, one closed at its top. (a) Find the length of each pipe. (b) Give the first four frequencies of each pipe. (c) The two pipes sound the same note but do not sound the same. Why not? Which one would an organ builder choose to save space, and what does it cost in tone?
:::

## The Fourier series and tone

::: exercise exr:stw-sawtooth {level=2 kind=derivation}
Take $y_0(x) = hx/L$ on $0 \le x \le L$, a ramp. (a) Show that its Fourier coefficients are $b_n = (-1)^{n+1}\,2h/(n\pi)$. (b) The series is the ramp repeated as in @fig:stw-exr-sawtooth. What value does it give at $x = L$, and why? (c) Apply @eq:stw-parseval to find the sum $1 + 1/2^2 + 1/3^2 + \dots$.
:::

::: figure fig:stw-exr-sawtooth {fig=m2-08-exr-sawtooth width=1}
The ramp of @exr:stw-sawtooth on $[0, L]$ (ink), the odd and repeated pattern that the series gives outside (grey dashed), and the partial sum with 10 modes (accent).
:::

::: exercise exr:stw-modes-sum {level=2 kind=computation}
At $t = 0$ a string is at rest in the shape of @fig:stw-exr-modes-sum, which is the sum of the modes 1 and 3. (a) Use the two marked displacements, at $x = L/6$ and $x = L/2$, to find $b_1$ and $b_3$. (b) Find the displacement of the middle of the string at $t = T_1/3$ and at $t = T_1/2$, where $T_1$ is the period of the fundamental. (c) Is the shape at $t = T_1/2$ the shape at $t = 0$ turned upside down? Is that true for any shape?
:::

::: figure fig:stw-exr-modes-sum {fig=m2-08-exr-modes-sum width=0.9}
The shape of the string of @exr:stw-modes-sum at $t = 0$. The marked points are at $x = L/6$, $y = \qty{2.5}{mm}$, and at $x = L/2$, $y = \qty{2.0}{mm}$.
:::

::: exercise exr:stw-gibbs-peak {level=2 kind=computation}
Take the series of the constant $h$ of @eq:stw-square-coefficients with the odd modes up to $N = 9$. Its first peak is near $x = L/10$. (a) Compute $S_9(L/10)$ from its five terms. (b) Compare it with the limit $1.179h$ of @sec:stw-gibbs. (c) Where would the first peak of $S_{99}$ be, and how high would it be?
:::

::: exercise exr:stw-bridge-pluck {level=1 kind=context}
A guitarist plays a string once at the twelfth fret, which is at the middle of the string, and once near the bridge, at a twentieth of the length. (a) Use @eq:stw-energy-share to find the share of the energy in the fundamental in each case. (b) Describe the difference in the sound, and say why the pitch is the same.
:::

::: exercise exr:stw-two-corners {level=3 kind=derivation}
A string is pushed aside by a flat bar into the shape of @fig:stw-exr-pluck-shape. It is straight from $0$ to the height $h$ at $L/3$, flat to $2L/3$, and straight down to $0$ at $L$. It is let go from rest. (a) Find its Fourier coefficients, and show that only the modes $n$ that are divisible by neither 2 nor 3 are present. (b) Find $b_1$ and $b_5$ as multiples of $h$. (c) Find the share of the energy in the fundamental, and compare it with a pluck at the middle.
:::

::: figure fig:stw-exr-pluck-shape {fig=m2-08-exr-pluck-shape width=0.9}
The shape of the string of @exr:stw-two-corners at the release.
:::

## The lab and the data

::: exercise exr:stw-lab-heavier-bottle {level=1 kind=computation}
In the simulated readings of @lab:stw-string-tube the cord with a bottle of $\qty{1.046}{kg}$ gave the slope $f_1 = \qty{77.14}{Hz}$. You hang a bottle of $\qty{2.05}{kg}$ on the same cord, with the same length $L$. (a) Predict the new $f_1$ and the frequency of four loops. (b) The speaker drives the cord well only below $\qty{500}{Hz}$. How many modes can you see now, and how many with the light bottle?
:::

::: exercise exr:stw-lab-loop-count {level=2 kind=data}
A student does part one of @lab:stw-string-tube with a cord like the one of the simulated readings, with $L = \qty{0.600}{m}$, and does not see the mode with one loop. The student numbers the modes from the first one seen, as in @fig:stw-exr-loop-count: $n = 1, 2, 3, 4, 5$ at $f = 154, 231, 309, 386, 463$ Hz. (a) Fit a straight line to the five points, and find its slope and its intercept. (b) What does the intercept tell you? (c) Find $v$ with the right numbers of loops. Find also the $v$ that the student gets from a line forced through zero, and compare.
:::

::: figure fig:stw-exr-loop-count {fig=m2-08-exr-loop-count width=0.6}
The frequencies of @exr:stw-lab-loop-count against the numbers that the student gave the modes.
:::

::: exercise exr:stw-lab-one-tone {level=3 kind=derivation}
Part two of @lab:stw-string-tube finds the end correction from a fit to twelve lengths. One tone is enough in principle. (a) Show from @eq:stw-lab-tube that the first two loud lengths at one tone give $\Delta L = (L_2 - 3L_1)/2$. (b) Find $\Delta L$ from the simulated readings at $\qty{1000}{Hz}$ and at $\qty{1800}{Hz}$. (c) Each length has an error of $\qty{2}{mm}$. Find the uncertainty of $\Delta L$ from one tone, and compare the two values with the fit, $\Delta L = \qty{7.9(10)}{mm}$.
:::

::: exercise exr:stw-cold-tube {level=2 kind=data}
You repeat part two of @lab:stw-string-tube in a garage at $\qty{5}{°C}$, with the tone $\qty{1000}{Hz}$. Use the file `extract/speed.csv` of the data set `speed-of-sound-air`. (a) Find the expected difference $L_2 - L_1$ at 50 percent humidity, and compare it with the difference at $\qty{22}{°C}$. (b) By how many degrees must the temperature change to move $L_2 - L_1$ by $\qty{1}{mm}$? Could the tube of the lab, with an error of $\qty{2}{mm}$ on each length, serve as a thermometer? (c) Find the difference between the speeds in dry air and in air at 100 percent humidity, at $\qty{5}{°C}$ and at $\qty{30}{°C}$. Why does the humidity matter more in warm air?
:::

::: exercise exr:stw-lab-guitar-check {level=2 kind=context}
The guitar string of @ex:stw-guitar has $\mu = \qty{0.40}{g/m}$, and it is tuned with its tension. (a) A kitchen scale that reads to $\qty{1}{g}$ weighs a piece of $\qty{2.0}{m}$ of this string. What uncertainty does this give for $\mu$, and for the speed $\sqrt{F_\mathrm{T}/\mu}$? (b) How long a piece would you need to know $\mu$ to 2 percent, as for the cord of the lab? (c) Suggest a way to find $\mu$ of the string with the method of part one of the lab instead, and say which quantities you must measure.
:::
