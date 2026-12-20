---
title: Problems
---

Take the speed of sound $v = \qty{343}{m/s}$ and still air unless a problem says otherwise.

## Two sources

::: exercise exr:itf-ripple-speed {level=1 kind=computation}
Two dippers $\qty{4.0}{cm}$ apart tap the water of a ripple tank in phase, at $\qty{10.0}{Hz}$. @fig:itf-exr-ripple shows the ripples from above. Far from the dippers, the first lines of still water on each side make the angle $\qty{17}{°}$ with the middle line. (a) Find the wavelength of the ripples. (b) Find their speed. (c) How many lines of still water are there on each side of the middle line, far from the dippers, and at which angles?
:::

::: figure fig:itf-exr-ripple {fig=m2-12-exr-ripple width=0.78}
Ripples from two dippers at one instant, seen from above. The dashed lines follow the first still lines far from the dippers.
:::

::: exercise exr:itf-hyperbola-equation {level=2 kind=derivation}
Put $S_1$ at $(0, d/2)$ and $S_2$ at $(0, -d/2)$, and let the point $(x, y)$ have the path difference $r_2 - r_1 = \Delta$, with $0 < \Delta < d$. (a) Show that $r_2^2 - r_1^2 = 2yd$. (b) Write $r_2 = r_1 + \Delta$, and show that $r_1 = (2yd - \Delta^2)/(2\Delta)$. Explain why this gives $y > 0$. (c) Square the result of (b), use $r_1^2 = x^2 + (y - d/2)^2$, and derive @eq:itf-hyperbola. (d) Find the point where the curve crosses the line $S_1 S_2$, and check that its path difference is $\Delta$.
:::

::: exercise exr:itf-stage-seat {level=2 kind=context}
Two speakers L and R stand at the two sides of a stage, $\qty{8.0}{m}$ apart, and play the same signal in phase. Your seat is $\qty{20}{m}$ in front of the stage and $\qty{3.0}{m}$ to the side of the middle line, nearer to L, as in @fig:itf-exr-stage. Take $v = \qty{343}{m/s}$, and leave out the echoes of the hall. (a) Find the exact path difference at your seat. (b) Which tones below $\qty{800}{Hz}$ are quiet at your seat? (c) Find the path difference from the far-away rule, and its error. (d) The amplitude of each speaker falls as $1/r$. Find the smallest intensity at your seat as a fraction of the intensity of L by itself, and explain why the quiet tones are not silent.
:::

::: figure fig:itf-exr-stage {fig=m2-12-exr-stage width=0.8}
Two speakers at the sides of a stage and your seat, seen from above, to scale.
:::

::: exercise exr:itf-unequal {level=1 kind=computation}
Two sound waves of the same frequency reach a microphone. Their pressure amplitudes there are $\qty{0.30}{Pa}$ and $\qty{0.20}{Pa}$, and their phase difference is $\qty{60}{°}$. (a) Find the amplitude of the sum. (b) The intensity is proportional to the square of the amplitude. Find the intensity of the sum as a multiple of the sum of the two intensities. (c) The phase difference can take any value. Find the largest and the smallest amplitude of the sum.
:::

::: exercise exr:itf-energy-sphere {level=3 kind=derivation}
Two small sources in phase, $d$ apart, each send out the power $P_1$ evenly in all directions when the other is off. Far away, @eq:itf-two-intensity with @eq:itf-far-delta gives the intensity in each direction. (a) Let $u$ be the cosine of the angle between a direction and the line $S_1 S_2$. Show that $\sin\theta = u$, and that $u$ is spread evenly from $-1$ to $1$ over the directions in space. (b) Show that the total power far away is $2P_1[1 + \sin(kd)/(kd)]$. (c) Evaluate the bracket for the speakers of @ex:itf-two-speakers. (d) For $d \ll \lambda$ the power tends to $4P_1$, not $2P_1$. Where does the extra power come from?
:::

## Coherence

::: exercise exr:itf-reversed-bass {level=2 kind=context}
The two speakers of a home stereo stand $\qty{2.0}{m}$ apart, and the wires of one speaker are swapped. Take $v = \qty{343}{m/s}$, open air and the same amplitude from each speaker. (a) For a bass note of $\qty{50}{Hz}$, find $I/I_1$ far away at $\theta = 0$, $\qty{30}{°}$ and $\qty{90}{°}$, and compare with the right wiring. (b) For a note of $\qty{2.0}{kHz}$, how many wavelengths is $d$? What does the swap do to the mean intensity over a range of directions? (c) Explain why a listener notices the swap in the bass most.
:::

::: exercise exr:itf-phone-clocks {level=2 kind=data}
Two phones play the same test tone of $\qty{2.000}{kHz}$ from one sound file. A microphone between them records the amplitude of the change of pressure for one minute, @fig:itf-exr-record. Each phone keeps its own clock. (a) Read the times of the minima, and find the difference of the two frequencies. (b) Find the difference of the two clocks as a fraction (in parts per million). (c) Find the amplitude that each phone gives at the microphone. (d) Explain why the minima are sharp and the maxima broad. (e) In a lab you map the quiet places of the two phones, and the pattern must not move by more than a tenth of a cycle during one reading. How long may one reading take?
:::

::: figure fig:itf-exr-record {fig=m2-12-exr-record width=0.85}
The amplitude that the microphone records over one minute.
:::

::: exercise exr:itf-two-fans {level=1 kind=computation}
Two fans make noise in a room. At a desk the first gives $\qty{3.0e-6}{W/m^2}$ and the second $\qty{5.0e-6}{W/m^2}$, each with the other off. (a) The noise of the two fans is incoherent. Find the intensity at the desk with both on, and how many decibels it is above the louder fan by itself. (b) Find the largest and the smallest intensity that two coherent waves of these intensities could give at the desk.
:::

::: exercise exr:itf-partial-coherence {level=3 kind=derivation}
The phase difference of two sources drifts at random, but only over a limited range: $\phi = \phi_P + \chi$, where every value of $\chi$ from $-\chi_\mathrm{m}$ to $\chi_\mathrm{m}$ is equally likely, and $0 < \chi_\mathrm{m} \le \pi$. The two sources give the same intensity $I_1$ at each point. (a) Show that the mean intensity is $\langle I\rangle = 2I_1[1 + (\sin\chi_\mathrm{m}/\chi_\mathrm{m})\cos\phi_P]$. (b) The contrast of the pattern is $(I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$. Show that it is $\sin\chi_\mathrm{m}/\chi_\mathrm{m}$. (c) Find the contrast and the range of $I/I_1$ for $\chi_\mathrm{m} = \pi/2$. (d) What do $\chi_\mathrm{m} \to 0$ and $\chi_\mathrm{m} = \pi$ give?
:::

## Many sources

::: exercise exr:itf-three-phasors {level=2 kind=derivation}
Three small sources in a line send waves of the same frequency and the same amplitude, in phase. Far away, the phase step from one source to the next is $\phi$, and one source by itself gives the intensity $I_1$. (a) Add the three arrows of @fig:itf-exr-three-phasors. Take the middle arrow as the reference, and show that $I = I_1(1 + 2\cos\phi)^2$. (b) Find the zeros between $\phi = 0$ and $\phi = 2\pi$. (c) Find the intensity of the side peak at $\phi = \pi$, as a fraction of the main peak. (d) Show that your result agrees with @eq:itf-many-intensity for $N = 3$.
:::

::: figure fig:itf-exr-three-phasors {fig=m2-12-exr-three-phasors width=0.5}
The three arrows of @exr:itf-three-phasors head to tail, each turned by $\phi$ from the one before, and their sum.
:::

::: exercise exr:itf-column-speaker {level=1 kind=context}
A small column speaker for a lecture room has six drivers in a vertical line, $d = \qty{0.15}{m}$ apart, as in @fig:itf-exr-column. All the drivers play in phase. (a) At $\qty{1.0}{kHz}$, find the angle above the horizontal of the first zero far away. (b) Above which frequency does the column send a second main beam? (c) At $\qty{4.0}{kHz}$, in which direction does this second beam go? Why is it a fault for a speaker in a lecture room?
:::

::: figure fig:itf-exr-column {fig=m2-12-exr-column width=0.6}
The column of @exr:itf-column-speaker and a far listener at the angle $\theta$ from the perpendicular bisector.
:::

::: exercise exr:itf-five-g-panel {level=2 kind=computation}
A 5G base station has a flat panel of antennas for $f = \qty{3.5}{GHz}$. The waves travel at $c = \const{c}$. One row of the panel must steer its beam to any direction up to $\qty{60}{°}$ on each side of the perpendicular bisector, with no grating lobe. (a) Find the largest spacing of the antennas in the row. (b) The row uses $d = \qty{4.5}{cm}$. How many antennas does it need so that, with all antennas in phase, the first zero beside the beam is less than $\qty{7}{°}$ from the beam?
:::

::: exercise exr:itf-phase-vs-delay {level=2 kind=context}
A phased array of six speakers, $d = \qty{0.10}{m}$ apart, sends a beam at $\theta_0 = \qty{40}{°}$ for a tone of $\qty{1.5}{kHz}$. (a) Find the phase step $\phi_0$. (b) The same circuit, with the same phase step, now plays a tone of $\qty{3.0}{kHz}$. Where does the main beam go? Is there a grating lobe, and where? (c) Another circuit gives each speaker a fixed time delay $\Delta t$ behind its neighbour. Find the $\Delta t$ that gives $\qty{40}{°}$ at $\qty{1.5}{kHz}$, and show that it gives the same angle at every frequency.
:::

::: exercise exr:itf-array-energy {level=3 kind=derivation}
A line of $N$ sources in phase with the same amplitude gives the intensity of @eq:itf-many-intensity. Show that the mean of $I$ over one full period of $\phi$, from $0$ to $2\pi$, is exactly $N I_1$. Then explain in words why the main peak $N^2 I_1$ does not break the conservation of energy.
:::

## Diffraction

::: exercise exr:itf-ripple-gap {level=1 kind=computation}
In a ripple tank, straight crests $\lambda = \qty{1.5}{cm}$ apart arrive head on at a barrier with a gap, as in @fig:itf-exr-ripple-gap. A student tries the gap widths $a = \qty{1.0}{cm}$, $\qty{3.0}{cm}$ and $\qty{6.0}{cm}$. (a) For each width, find the angle of the first zeros far behind the gap, or say that there is none. (b) For each width, how far behind the gap must the student look to see the far pattern? (c) Which width shows best that a small gap acts as a new source?
:::

::: figure fig:itf-exr-ripple-gap {fig=m2-12-exr-ripple-gap width=0.6}
The ripple tank of @exr:itf-ripple-gap, seen from above, with the gap drawn for $a = \qty{3.0}{cm}$. What do the waves do behind the barrier?
:::

::: exercise exr:itf-foil-slit {level=1 kind=computation}
A student cuts a narrow slit in a piece of aluminium foil with a razor blade. She sends the light of a red laser pointer, $\lambda = \qty{650}{nm}$, through the slit, head on, to a wall $\qty{3.0}{m}$ away. The central bright band on the wall is $\qty{26}{mm}$ wide, from the dark place on one side to the dark place on the other. (a) Find the width of the slit. (b) Check that the wall is in the far region.
:::

::: exercise exr:itf-radio-hill {level=2 kind=estimation}
A village lies in a valley, $L = \qty{2}{km}$ behind the top of a long hill, as seen from a far transmitter. Straight rays from the transmitter pass closely over the hilltop. The houses are below these rays, in the shadow of the hill. Use the width $\sqrt{\lambda L}$ of the soft edge of a shadow to estimate how far below the rays the signal reaches before it fades out. Do this (a) for FM radio at $\qty{100}{MHz}$, and (b) for a 5G network at $\qty{3.5}{GHz}$. Take $c = \const{c}$. Which network serves the valley better from a transmitter behind the hill?
:::

::: exercise exr:itf-gap-halfwidth {level=3 kind=derivation}
(a) Show that the intensity behind a gap, @eq:itf-gap-intensity, falls to half of $I_0$ at $\sin\theta = 0.443\,\lambda/a$. You need to solve one equation by computer or by trial. (b) The column speaker of @ex:itf-line-array is $Nd = \qty{1.60}{m}$ long. Treat it as a gap of this width, with $\lambda = \qty{0.343}{m}$. Estimate its half-power angle, and compare with the $\qty{5.5}{°}$ found for eight separate speakers. Why do the two agree so well?
:::

## The lab

::: exercise exr:itf-lab-thermometer {level=2 kind=data}
The simulated readings of @lab:itf-two-speakers give $v = \qty{340(4)}{m/s}$. The speed of sound in dry air is $\qty{331}{m/s}$ at $\qty{0}{°C}$ and grows by $\qty{0.60}{m/s}$ for each degree. (a) Find the temperature of the air from the lab, with its uncertainty. (b) A thermometer read $\qty{20}{°C}$. Do the two values agree? (c) The lab says that $\qty{5}{mm}$ on $d$ gives $\qty{0.0017}{m}$ on $\lambda$, and that the positions and $L$ give $\qty{0.0006}{m}$ more. How well must you measure $d$ to find the temperature to $\qty{1}{°C}$? Is this enough?
:::

::: exercise exr:itf-lab-reversed {level=2 kind=computation}
In @lab:itf-two-speakers, the wires of one speaker are the wrong way round, so the two speakers are in opposite phase. All else is as in the set-up: $d = \qty{0.50}{m}$, $L = \qty{2.00}{m}$ and $\lambda = \qty{0.1715}{m}$. (a) Which path differences now give quiet places? (b) Find all the quiet places on the rope on the side of $S_1$, with @eq:itf-hyperbola. (c) How must you change the graph of step 3 of the analysis?
:::

::: exercise exr:itf-lab-low-tone {level=2 kind=computation}
Keep the set-up of @lab:itf-two-speakers: $d = \qty{0.50}{m}$, $L = \qty{2.00}{m}$, a rope from $y = \qty{-3.6}{m}$ to $y = \qty{3.6}{m}$, and $v = \qty{343.0}{m/s}$. (a) Find the lowest frequency that gives a quiet line anywhere in front of the speakers. (b) Find the lowest frequency that gives a quiet place on the rope. (c) At $\qty{440}{Hz}$, find the quiet place on the side of $S_1$, and compare it with the far-away rule @eq:itf-far-angles.
:::
