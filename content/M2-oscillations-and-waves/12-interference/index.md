---
title: Superposition and interference
---

::: figure fig:itf-opening {fig=m2-12-opening width=1}
(a) Two stones fall into still water at the same moment, two wavelengths apart. The thin circles are the crests of the two sets of ripples at one instant. The pattern is computed, not photographed. Look along the dashed curves: there a crest of one set always meets a trough of the other, and the water stays still. (b) The amplitude of the water along the grey dashed line, in units of the amplitude of one set of ripples. The two sets are taken as equal there.
:::

Drop two stones into a still pond at the same moment. Each stone sends out rings of ripples, and the two sets of rings soon cross. Where they cross, the water does not show two sets of rings. It shows lines that fan out from the space between the stones. Along some lines the water moves up and down more than it does for one stone. Along the lines between them the water hardly moves at all. @fig:itf-opening shows the crests at one instant and the lines of still water.

The same thing happens with sound. Two speakers that play the same steady tone fill a room with loud and quiet places. Walk across the room and the tone fades and comes back, although both speakers play all the time. A sound engineer who tests a stage with one tone hears this, and moves the speakers or changes the tone. Noise-cancelling headphones use the same effect on purpose: a small speaker in each ear cup plays the noise of the outside with its sign changed, and the two sounds cancel at the ear.

The rule behind all of this is superposition. When two waves meet in a medium that obeys a linear wave equation, the displacement at each point is the sum of the two displacements. The sum of two waves can be larger than each of them, or it can be zero. This chapter finds where each case happens. The answer depends on one length, the difference of the distances from the point to the two sources.

Section 12.1 adds the waves of two sources and finds the loud and the quiet places. Section 12.2 asks when the pattern stays still, and shows why two violins or two lamps do not make quiet lines. Section 12.3 adds the waves of many sources in a line, which gives the narrow beams of speaker columns and of the antennas of radar. Section 12.4 treats a gap in a wall as a row of many sources, and explains why sound bends round a door and why a wave spreads after it passes a narrow opening. In the lab, one phone drives two speakers with one tone. You find the quiet places in front of them, and their positions give the speed of sound.

## Goals

After this chapter you can:

- find the loud and the quiet places of two sources from the path difference: two speakers \qty{1.00}{m} apart that play \qty{680}{Hz} in step have quiet directions at \qty{14.6}{°} and \qty{49.2}{°} on each side of the line midway between them;
- compute the intensity of two equal sources in step, $4I_1\cos^2(\pi\Delta/\lambda)$, and show that its mean over many loud and quiet places is $2I_1$, so that no energy is lost;
- tell when two sources give a steady pattern: two violins that differ by \qty{1}{Hz} give a pattern that moves across the room once each second, and the ear hears the sum of their intensities;
- compute the pattern of $N$ sources in a line and the width of its beam: eight speakers \qty{0.20}{m} apart at \qty{1.00}{kHz} have their first zero at \qty{12.4}{°}, and a delay of \qty{292}{\mu s} from one speaker to the next turns the beam to \qty{30}{°};
- explain the spread of a wave through a gap with Huygens' construction, with the first zero at $\sin\theta = \lambda/a$: a door \qty{0.90}{m} wide sends sound of \qty{200}{Hz} into all of the room behind it, but sound of \qty{5.0}{kHz} into a beam with its first zero at \qty{4.4}{°};
- map the quiet places between two phones that play the same tone, and compare them with the rule of the path difference.

## Are you ready?

1. A tone of \qty{1.00}{kHz} travels in air at \qty{343}{m/s}. Find its wavelength. Chapter 7 has travelling waves.
2. Write $\cos\omega t + \cos(\omega t - \pi/2)$ as one cosine $A\cos(\omega t - \varphi)$. @eq:sho-sum adds two oscillations of the same frequency with complex amplitudes.
3. A small speaker gives the intensity \qty{0.010}{W/m^2} at \qty{2.0}{m}. Find the intensity at \qty{4.0}{m} with the inverse square law of @eq:wsp-inverse-square.
4. Let $z = i$. Find $1 + z + z^2 + z^3$. Draw the four numbers as arrows head to tail in the complex plane. Read math3:S23 on sums of powers of a complex number.

The answers are \qty{0.343}{m}; $\sqrt{2}\cos(\omega t - \pi/4)$; \qty{0.0025}{W/m^2}; 0, because the four arrows close into a square.

## Predict

::: figure fig:itf-predict-loudness {fig=m2-12-predict-loudness width=1}
(a) One speaker plays a steady tone, and a sound meter at $P$ reads the intensity $I_1$. (b) A second, equal speaker plays the same tone in step with the first. What do the meters at $P$ and $Q$ read now?
:::

Look at @fig:itf-predict-loudness. One speaker plays a steady tone of \qty{1.00}{kHz}. A sound meter at $P$, \qty{3.00}{m} in front of it, reads the intensity $I_1$. Now a second, equal speaker plays the same tone in step with the first, and the two speakers are \qty{0.50}{m} apart. $P$ is \qty{3.00}{m} in front of the point midway between them. A second meter $Q$ is \qty{1.10}{m} to the side of $P$. What does the meter at $P$ read: $I_1$, $2I_1$, $4I_1$ or another value? Does the meter at $Q$ read more than $I_1$ or less? Write down your answers and a reason before you read on. Section 12.1 gives the answer.
