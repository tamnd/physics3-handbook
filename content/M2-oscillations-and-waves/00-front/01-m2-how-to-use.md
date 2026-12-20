---
title: How to use this book
---

Hang your phone on a rubber band and pull it down a little. It bounces up and down, and the time of one bounce stays the same while the bounces get smaller. Tap a wine glass, and it rings at one note for a second or two. Tie two pendulums to one string and start one of them: after a minute the first one stands still and the second one swings, and then the swing comes back. This book starts from experiments like these, which you can do at home. It explains all of them with one method: you write a small motion as a sum of normal modes. Then you let the number of oscillators grow, and waves appear. @fig:m2-chapter-graph shows the three parts of the book and how they depend on each other.

::: figure fig:m2-chapter-graph {fig=m2-front-chapter-graph width=1 alt="Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. Part I Oscillators, with Chapters 1 to 3, is on the left, Part II Normal modes, with Chapters 4 to 6, in the middle, and Part III Waves, with Chapters 7 to 12, on the right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III."}
The twelve chapters of this book in three parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II couples the oscillators of Part I. Part III uses the wave equation of Part II, and the complex amplitude and the resonance of Part I.
:::

## Why read it

Almost every system near equilibrium oscillates: a bridge, a guitar string, a molecule, the air in a bottle, the water in a bay. Near equilibrium the restoring force is proportional to the displacement, and the motion obeys a linear equation. So one set of ideas describes all of them: the natural frequency, the damping, the response to a drive and the resonance. When many oscillators are coupled, the motion is a sum of normal modes. When the oscillators become a continuous string, a tube of air or a surface of water, the modes become waves. @fig:m2-one-to-many shows this path in four steps. The same ideas describe sound, light, the vibrations of a crystal and the waves of quantum physics.

::: figure fig:m2-one-to-many {fig=m2-front-one-to-many width=1 alt="Four small drawings in a row. The first is one block on a spring fixed to a wall. The second is two blocks joined by three springs between two walls, with arrows that show the blocks moving in opposite directions. The third is a string with five beads, fixed at both ends, bent into one and a half waves; a dashed sine curve passes through the beads. The fourth is a smooth string in the same shape."}
The plan of the book. (a) One mass on a spring, the oscillator of Part I. (b) Two coupled masses in one of their two normal modes (Chapter 4). (c) A chain of five beads in its third mode (Chapter 5). The beads sit on a sine curve. (d) When the number of beads grows, the chain becomes a string, and the mode becomes a standing wave (Chapters 6 and 8).
:::

When you finish the book, you can:

- describe each linear oscillator by its natural frequency $\omega_0$ and its quality factor $Q$, and predict its free motion, its response to a drive and its resonance curve;
- find the normal modes of coupled oscillators as the eigenvectors of a matrix, and write any motion as a sum of modes;
- derive the wave equation as the limit of a chain of masses, and solve it for pulses and for standing waves;
- compute the energy, the intensity and the impedance of a wave, and the reflection at a join;
- compute the Fourier series of a periodic signal and the discrete Fourier transform of a recording, and read a spectrum;
- tell the phase velocity from the group velocity, and measure a dispersion relation;
- predict the Doppler shift, the quiet places near two sources, and the spread of a wave through a gap.

## Who this book is for

The book is for students in the first year of university, after a first course of mechanics with calculus. It is also for adults who learn on their own and want to know how vibrations, sound and waves work, with the mathematics that the subject needs. It comes after M1 Mechanics. M3 Analytical Mechanics, M5 Fluids, M6 Acoustics, E3 Optics and Q1 Modern Physics start from it. E1 Electricity and Magnetism is often read in the same year. Its chapter on inductance and AC circuits uses the oscillator of this book for the electric circuit with a coil and a capacitor.

You need M1: Newton's second law, Hooke's law and the motion of a mass on a spring (@der:oscillator-solution), energy, and the small oscillations about a minimum of the potential energy (@der:small-oscillations). You also need the matrices of Math 3.0 A1 Linear Algebra (math3:A1): eigenvalues and eigenvectors of a small symmetric matrix. The book recalls complex numbers, the linear equation of second order and Fourier series when it first uses them. The labs use the uncertainties and the straight-line fits of F2 Measurement and Uncertainty, which most students take at the same time. Take the test @sec:m2-are-you-ready first. It takes about 45 minutes. Each answer names the section of M1 or the chapter of Math 3.0 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts, in the order of @fig:m2-chapter-parts.

::: figure fig:m2-chapter-parts {fig=m2-front-chapter-parts width=1 alt="Ten boxes in two rows of five, joined by arrows in reading order. The first row is Opening, Goals, Are you ready?, Predict and Sections. An arrow goes down from Sections to the second row: Lab, Misconceptions, Summary, Problems and Notes. The boxes Sections and Lab are tinted."}
The ten parts of a chapter. You learn the physics in the sections and test it in the lab (tinted). The parts before them prepare you, and the parts after them help you check and use what you learned.
:::

1. Opening: a large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": short questions on what the chapter uses.
4. "Predict": a question to answer before you read. The chapter comes back to it.
5. Sections: the laws with the experiments that support them, the models, the derivations step by step, and worked examples. Each section ends with "Check yourself" questions.
6. Lab: a home lab with the kit below, or a data lab with a published data set.
7. Misconceptions: wrong ideas that many students have, and the evidence against them.
8. Summary, with a table of the new symbols.
9. Problems on a ladder of three steps: one star (★) uses one section, two stars (★★) need a choice of method, and three stars (★★★) need an idea. Solutions to ★ and ★★ and hints to ★★★ are at the end of the chapter.
10. Notes: the history of the ideas, the uses today and other books.

Some figures have a moving form on the website of the book. There you can change the damping, drive an oscillator, pluck a string or move a source, and see the motion change. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step of a derivation to a proof that a computer has checked in the program Lean. You can skip these boxes. A law of physics is not a theorem: experiments support it, and Lean checks only the mathematics that follows from it.

## The labs and the kit

You do most labs at home, with a phone and a small kit. @fig:m2-kit-map shows which chapter uses which item. The phone runs the free app phyphox, which reads the accelerometer and the microphone, plays tones, and shows a spectrum. For the labs that film a motion, the phone camera records a slow-motion video, and the free program Tracker reads the positions from it. The whole kit costs about 70 US dollars in 2026, and many homes have most of it. The labs of Chapters 3, 11 and 12 use a second phone, which you can borrow from a friend. @lab:wsp-doppler-swing also says how to do it with one phone. One lab of Chapter 10 is a data lab: it reads the published records of an ocean buoy (@lab:dsp-buoy-ridge).

::: figure fig:m2-kit-map {fig=m2-front-kit-map width=1 alt="A grid with the seventeen items of the kit in rows and the twelve chapters in columns. A dot marks each chapter that uses an item. The phone with phyphox is used in Chapters 1, 3, 8, 9, 10, 11 and 12. Tracker and the phone camera are used in Chapters 2, 4, 5, 6, 7 and 10. Every chapter uses at least one item."}
The kit of the book and the chapters that use each item. The phone is the main instrument: it is an accelerometer, a microphone, a tone generator and a spectrum analyser.
:::

The labs of this book use no mains electricity and no sound louder than normal talk. These rules hold in every lab, and each home lab adds its own safety box:

- A rubber band, a cord or a rope under tension can snap or whip. Wear glasses, and keep your face out of the line of a stretched band, cord or rope.
- Test each hook, knot and cord with twice its load before the first run. Weigh down the chairs that hold a cord, and keep your feet from under a hanging load.
- Keep the phone, the computer and every plug away from water, and wipe up spilt water at once.
- A speaker runs only on a battery, a USB power bank or a plug-in adapter of \qty{5}{V}, and never on an amplifier that takes power from the mains. This rule matters most near water.
- Start each tone at a low volume. Keep the level below 70 dB at \qty{1}{m}, about the loudness of normal talk, and stop when a tone is unpleasant. Never put your ear near a speaker cone.
- Drive the wine glass of Chapter 3 with a phone speaker at normal volume only. Never use an amplifier to break a glass.
- @lab:wsp-doppler-swing swings a phone on a cord. Put the phone in a closed pouch, swing it outdoors below the height of your head, and keep other people at more than twice the length of the cord.
- A rope, a cord or a cable across a room is a trip hazard. Keep other people and pets away during a run, and remove it after the lab.
- Do not stand on a chair or a table to hang a pendulum. Hang it from a broom handle between two chairs or from a door frame.

## Numbers, units and constants

The book uses SI units in every chapter. The constants come from the CODATA 2022 adjustment, and @sec:m2-table-of-constants at the back gives them with their sources. The speed of sound in air is not a constant. It grows by about \qty{0.6}{m/s} for each degree of temperature, and a little with the humidity, @fig:m2-sound-speed. The book takes it from the data set `speed-of-sound-air`, always at a stated temperature. @lab:stw-string-tube and @lab:itf-two-speakers measure it.

::: figure fig:m2-sound-speed {fig=m2-front-sound-speed width=0.8 alt="A graph of the speed of sound in metres per second against the temperature in degrees Celsius, from 0 to 30 degrees. Three nearly straight lines rise from about 331.5 to between 349 and 351.5 metres per second: dry air at the bottom, air with 50 percent humidity in the middle and air with 100 percent humidity at the top. A dot on the line of dry air marks 343.4 metres per second at 20 degrees."}
The speed of sound in air at sea-level pressure, in dry air and at the relative humidity 50 and 100 percent, from the data set `speed-of-sound-air`. At $\qty{20}{°C}$ dry air gives $\qty{343.4}{m/s}$. An error of $\qty{1}{°C}$ in the temperature of a lab changes the speed by $\qty{0.6}{m/s}$, as much as the change from dry air to air at 50 percent humidity.
:::

## Notation

The book keeps the symbols of M1, and @fig:m2-oscillation shows the two forms of an oscillation. $T$ is a period, $F_\mathrm{T}$ is a tension, $f$ is a frequency, and $b$ is the coefficient of a drag force $-b\mathbf{v}$.

::: figure fig:m2-oscillation {fig=m2-front-oscillation width=1 alt="Two panels. On the left, a graph of x against t: a cosine curve between plus A and minus A. Its first peak comes a time phi over omega after t equals zero, and a double arrow between two peaks marks the period T equals 2 pi over omega. On the right, the complex plane with a circle of radius A. A red arrow of length A from the origin makes the angle omega t minus phi with the real axis and turns counterclockwise. A dashed line drops from its tip to the real axis, where a dot marks x of t."}
An oscillation in the notation of the book. (a) $x(t) = A\cos(\omega t - \varphi)$ reaches its first maximum at $t = \varphi/\omega$, and its period is $T = 2\pi/\omega$. (b) The same motion as an arrow of length $A$ in the complex plane. The arrow $\tilde{x}\,e^{i\omega t}$ turns counterclockwise at the rate $\omega$, and its shadow on the real axis is $x(t)$.
:::

- An oscillation is $x(t) = A\cos(\omega t - \varphi)$, as in M1. The amplitude $A$ is positive, $\omega$ is the angular frequency in rad/s, and $\varphi$ is the phase constant. The frequency in Hz is $f = \omega/(2\pi)$.
- The complex form of an oscillation is $\tilde{x}\,e^{i\omega t}$, with the complex amplitude $\tilde{x} = A e^{-i\varphi}$. The physical displacement is the real part. The book writes $i$ for $\sqrt{-1}$, as the chapter on AC circuits of E1 does.
- A wave that moves towards $+x$ is $y = A\cos(\omega t - kx - \varphi)$, where $k = 2\pi/\lambda$ is the wave number. Its crests move at the speed $v = \omega/k$. Books on quantum physics write its complex conjugate $e^{i(kx - \omega t)}$, which has the same real part.
- Up to Chapter 4 the letter $k$ is a spring constant, as in M1. From Chapter 5 on, $k$ is the wave number, and the spring constant of one link of a chain is $\kappa$.

## The three parts

Part I, Chapters 1 to 3, is the single oscillator: its complex amplitude, its damping with the quality factor $Q$, and its resonance. Part II, Chapters 4 to 6, couples oscillators: two pendulums with beats, a chain of $N$ masses with $N$ modes, and the limit to the wave equation. Part III, Chapters 7 to 12, is waves: energy and impedance, standing waves and Fourier analysis, dispersion, waves in space with the Doppler effect, and interference.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference (@fig:m2-series-map). This book does not derive again what M1 derived: the motion of a mass on a spring (@sec:springs) and the small oscillations about a minimum of the potential energy (@sec:energy-diagrams). This book is the home of the oscillator, the complex amplitude, the quality factor, the resonance and the mechanical impedance. The chapter on AC circuits of E1 uses them for the circuit with a coil and a capacitor (@sec:lac-lc), and it is the home of the electric impedance and the phasor. M6 Acoustics derives the wave equation of sound and the decibel, and E3 Optics treats the interference of light.

::: figure fig:m2-series-map {fig=m2-front-series-map width=1 alt="A map of boxes joined by arrows. In the middle is M2 Oscillations and waves. Three arrows come into it from the left: from M1 Mechanics (springs, energy), from Math 3.0 A1 (eigenvalues) and from F2 Measurement (fits). Five arrows go out to the right: to M3 Analytical mechanics (normal modes), M5 Fluids (water waves), M6 Acoustics (sound), E3 Optics (interference) and Q1 Modern physics (wave packets). Below M2 a double arrow joins it to E1 Electricity and magnetism, with the words the LC circuit."}
This book in the series. On the left are the books that it uses, and on the right the books that start from it, each with its idea. E1 is often read in the same year.
:::

## Reading paths

You can read the book in order, or take one of two shorter paths.

- The engineering path: Chapters 1 to 4 and 6 to 8, on vibrations, resonance and the modes of strings and tubes. It leads to M6 Acoustics.
- The path to quantum physics: Chapters 1, 4 to 6, 8 to 10 and 12, on modes, waves, Fourier analysis and the group velocity. It leads to Q1 Modern Physics.

The milestone of the book is @lab:chn-beaded-string: you measure the modes of a chain of beads, and Chapter 6 takes the limit of the chain to the wave equation.
