---
title: The Schrödinger equation, a first look
---

::: figure fig:sch-opening {fig=q1-13-opening width=1 alt="Five small bottles stand in a row, each filled with a colour: from left to right blue, green, yellow, orange and red. Under each bottle are two numbers: a diameter, 2.1, 2.6, 3.3, 4.2 and 6.2 nanometres, and a wavelength, 470, 520, 560, 590 and 630 nanometres. An arrow below the row points to the right and is labelled larger grains."}
Five vials of grains of cadmium selenide, drawn in the colours in which they glow under an ultraviolet lamp. The grains in the five vials differ only in size. Below each vial are the diameter of its grains and the wavelength of their first absorption peak. The fit of Yu and co-workers to measured grains relates the two [@yu2003]. Each kind glows at a wavelength a little longer than its peak.
:::

Five small vials stand in a row under an ultraviolet lamp. They glow blue, green, yellow, orange and red, @fig:sch-opening. All five hold the same substance, grains of the semiconductor cadmium selenide. Only the size of the grains differs, from about 2 to 6 nm. A large crystal of cadmium selenide is nearly black, and a piece a millimetre across looks the same as a piece a metre across. In the vials the colour comes from the size itself.

Carrots are orange for a related reason. A molecule of β-carotene holds a chain of 22 carbon atoms joined by bonds that are in turn single and double. Some of its electrons move along the whole chain. The molecule absorbs blue light near 450 nm, and the light that is left looks orange. Can a wave in a box of the length of the chain tell its colour?

Chapter 11 gave every particle a wave, and Chapter 12 built packets out of plane waves. Neither chapter said how the wave changes when a force acts on the particle. This chapter writes the equation that does, the equation of Schrödinger of 1926. Its solutions in a box have separate energies that depend on the size of the box. That is the step from a size to a colour.

Section 1 reads the equation off a plane wave and adds a potential energy (@sec:sch-equation). Section 2 gives the solution its meaning through Born's rule and fixes its size (@sec:sch-born). Section 3 separates the time from the place and finds the states whose densities stand still (@sec:sch-stationary). Section 4 solves the equation for a particle between two walls (@sec:sch-box). Section 5 lowers the walls and lets the particle tunnel through them. Section 6 applies the box to dyes and to grains of semiconductor, and Section 7 looks ahead to the oscillator and the hydrogen atom. In the lab of Section 8 a phone measures the colour of carrot oil, and Section 9 lists six wrong ideas.

## Goals

- Read the free Schrödinger equation off the plane wave $e^{i(kx - \omega t)}$ with $E = \hbar\omega$ and $p = \hbar k$, and add a potential energy $U(x)$.
- Explain why the equation is linear, and why its solutions that change in time must be complex.
- Use Born's rule to compute a probability and a mean position from a wave function, and normalize a wave function.
- Separate the time from the place, write the time-independent equation as an eigenvalue problem, and state the conditions on $\psi$ at a step and at a wall.
- Find the energies $n^2h^2/(8mL^2)$ and the wave functions of a particle in a box, and explain the nodes, the zero-point energy and the motion of a sum of two states.
- Describe the decaying wave outside a finite well, and estimate the probability of tunnelling through a barrier.
- Apply the box to cyanine dyes, to β-carotene and to grains of cadmium selenide, and compare it with measured data.
- State the levels of the harmonic oscillator and of hydrogen, and say what Q2 adds.
- Measure the absorption of carrot oil with a phone spectrometer, and compare the peak with the box.
- Recognize six common wrong ideas about the wave function and the evidence against each.

## Prerequisites

From Chapter 11 you need de Broglie's relations (@eq:dbw-de-broglie) and Born's rule (@law:dbw-born-rule). From Chapter 12 you need $\hbar$, the plane wave and the packet built from plane waves (@eq:wpk-hbar; @eq:wpk-packet-t), and the zero-point energy (@sec:wpk-estimates). From Chapter 8 you need Bohr's stationary states and energy levels (@sec:bhr-bohr-model). From M2 you need the wave equation (@eq:weq-wave) and the modes of a string with fixed ends (@sec:stw-string-modes). From mathematics you need the complex exponential (math3:N1, Chapter 16) and linear differential equations of the second order (math3:N1, Chapter 17). You also need partial derivatives (math3:N4, Chapters 7 and 8), the integral of $\sin^2$ (math3:N1, Chapter 11) and eigenvalues (math3:A1, Chapter 8).

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. An electron is held in a box $\qty{1}{nm}$ long. Can its energy be zero?
2. The box is made half as long. By what factor does the lowest energy change?
3. In the lowest state of the box, where is the electron found most often: near the walls, in the middle, or equally often everywhere?
4. The wave of a particle reaches a wall that is lower than infinite but higher than the energy of the particle. Does the wave stop at the face of the wall?
5. Which grains of @fig:sch-opening have the larger gap between their levels, the small ones or the large ones?
