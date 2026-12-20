---
title: How to use this book
---

Hang your phone on a rubber band and pull it down a little. It bounces up and down, and the time of one bounce stays the same while the bounces get smaller. Tap a wine glass, and it rings at one note for a second or two. Tie two pendulums to one string and start one of them: after a minute the first one stands still and the second one swings, and then the swing comes back. This book starts from experiments like these, which you can do at home. It explains all of them with one method: you write a small motion as a sum of normal modes. Then you let the number of oscillators grow, and waves appear. @fig:m2-chapter-graph shows the three parts of the book and how they depend on each other.

::: figure fig:m2-chapter-graph {fig=m2-front-chapter-graph width=1 alt="Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. Part I Oscillators, with Chapters 1 to 3, is on the left, Part II Normal modes, with Chapters 4 to 6, in the middle, and Part III Waves, with Chapters 7 to 12, on the right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III."}
The twelve chapters of this book in three parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II couples the oscillators of Part I. Part III uses the wave equation of Part II, and the complex amplitude and the resonance of Part I.
:::

## Why read it

Almost every system near equilibrium oscillates: a bridge, a guitar string, a molecule, the air in a bottle, the water in a bay. Near equilibrium the restoring force is proportional to the displacement, and the motion obeys a linear equation. So one set of ideas describes all of them: the natural frequency, the damping, the response to a drive and the resonance. When many oscillators are coupled, the motion is a sum of normal modes. When the oscillators become a continuous string, a tube of air or a surface of water, the modes become waves. The same ideas describe sound, light, the vibrations of a crystal and the waves of quantum physics.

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

You need M1: Newton's second law, Hooke's law and the motion of a mass on a spring (@der:oscillator-solution), energy, and the small oscillations about a minimum of the potential energy (@der:small-oscillations). You also need the matrices of Math 3.0 A1 Linear Algebra (math3:A1): eigenvalues and eigenvectors of a small symmetric matrix. The book recalls complex numbers, the linear equation of second order and Fourier series when it first uses them. The labs use the uncertainties and the straight-line fits of F2 Measurement and Uncertainty, which most students take at the same time. Take the test @sec:m2-are-you-ready first. It takes about 45 minutes. Each answer names the chapter of M1 or of Math 3.0 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters and books that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section gives the laws with the experiments that support them, the models with their assumptions, the derivations step by step, and worked examples with the numbers and the units. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are home labs with the kit below; some are data labs with a published data set. Each home lab has a box with safety rules.
7. Misconceptions: wrong ideas that many students have, and the evidence that shows why they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the ideas with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can change the damping, drive an oscillator, pluck a string or move a source, and see the motion change. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step of a derivation to a proof that a computer has checked in the program Lean. You can skip these boxes. A law of physics is not a theorem: experiments support it, and Lean checks only the mathematics that follows from it.

## The labs and the kit

You do most labs at home, with a phone and a small kit. @fig:m2-kit-map shows which chapter uses which item. The phone runs the free app phyphox, which reads the accelerometer and the microphone, plays tones, and shows a spectrum. For the labs that film a motion, the free program Tracker reads the positions from a video. The whole kit costs about 60 US dollars in 2026, and many homes have most of it. Three labs work better with a second phone, which you can borrow from a friend; each of these labs also says how to do it with one phone.

::: figure fig:m2-kit-map {fig=m2-front-kit-map width=1 alt="A grid with the fifteen items of the kit in rows and the twelve chapters in columns. A dot marks each chapter that uses an item. The phone is used in Chapters 1, 2, 3, 4, 8, 9, 11 and 12. Tracker and the phone camera are used in Chapters 2, 4, 5, 6, 7 and 10. Every chapter uses at least one item."}
The kit of the book and the chapters that use each item. The phone is the main instrument: it is an accelerometer, a microphone, a tone generator and a spectrum analyser.
:::

The labs of this book use no mains electricity and no sound louder than a phone speaker at its normal volume. These rules hold in every lab:

- A rubber band or a cord under tension can snap and hit an eye. Wear glasses, and stand to the side of a stretched band.
- Put the phone in a zip bag in each lab with water, and keep it above the water.
- Drive a wine glass with a phone speaker at normal volume only. Never use an amplifier to break a glass.
- Keep each tone below the volume of loud talk, and stop when a tone is unpleasant. Long loud tones harm hearing.
- The lab of Chapter 11 swings a phone on a cord. Use a strong cord with a knot that you test first, and put the phone in a closed pouch. Swing it outdoors, below the height of your head, and keep other people at more than twice the length of the cord.
- A slinky or a rope across a room is a trip hazard. Tie it at knee height or lower, and remove it after the lab.
- Do not stand on a chair or a table to hang a pendulum. Hang it from a broom handle between two chairs or from a door frame.

## Numbers, units and constants

The book uses SI units in every chapter. The constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025]. The speed of sound in air is not a constant: it changes with the temperature. The book gives it as a measured value at a stated temperature, and Chapter 8 measures it.

Each number from a measurement has an uncertainty. The worked examples keep two or three significant figures, and the labs give each result with its uncertainty and compare it with the prediction.

## Notation

The book keeps the symbols of M1. $T$ is a period, $F_\mathrm{T}$ is a tension, $f$ is a frequency, and $b$ is the coefficient of a drag force $-b\mathbf{v}$. The book uses these conventions from Chapter 1 to the end.

- An oscillation is $x(t) = A\cos(\omega t - \varphi)$, as in M1. The amplitude $A$ is positive, $\omega$ is the angular frequency in rad/s, and $\varphi$ is the phase constant. The frequency in Hz is $f = \omega/(2\pi)$.
- The complex form of an oscillation is $\tilde{x}\,e^{i\omega t}$, with the complex amplitude $\tilde{x} = A e^{-i\varphi}$. The physical displacement is the real part. The book writes $i$ for $\sqrt{-1}$, as the chapter on AC circuits of E1 does.
- A wave that moves towards $+x$ is $y = A\cos(\omega t - kx - \varphi)$, where $k$ is the wave number. Books on quantum physics and optics write $e^{i(kx - \omega t)}$. This is the complex conjugate of the form of this book, and the real parts are the same.
- Up to Chapter 4 the letter $k$ is a spring constant, as in M1. From Chapter 5 on, $k$ is the wave number, and the spring constant of one link of a chain is $\kappa$.

The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The three parts

Part I, Chapters 1 to 3, is the single oscillator. It starts with the simple harmonic oscillator, its energy and its complex amplitude. It adds damping, with the quality factor $Q$, and then a driving force, with the resonance and its width. Part II, Chapters 4 to 6, couples oscillators. Two coupled pendulums have two normal modes and beats. A chain of $N$ masses has $N$ modes, which are sines, and a dispersion relation. When $N$ becomes infinite, the chain becomes a string and the wave equation appears. Part III, Chapters 7 to 12, is waves. It treats the energy and the impedance of a wave, standing waves and Fourier series, and the spectrum of a recorded sound. Then it treats dispersion, waves on membranes and in space with the Doppler effect, and interference and diffraction.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference. This book does not derive again what M1 derived: the motion of a mass on a spring, $\omega = \sqrt{k/m}$, and the small oscillations about a minimum of the potential energy. It refers to them where it uses them. This book is the home of the simple harmonic oscillator, the complex amplitude, the damped oscillator and its quality factor, the resonance and its width, and the mechanical impedance of a string. The chapter on inductance and AC circuits of E1 uses them for electric circuits, and it is the home of the electric impedance and of the phasor. M5 Fluids derives the dispersion relation of water waves, which Chapter 10 uses. M6 Acoustics derives the wave equation of sound and the decibel. E3 Optics treats the interference and the diffraction of light, which Chapter 12 prepares.

## Reading paths

You can read the book in order. The two paths below are shorter.

- The engineering path: Chapters 1 to 4 and 6 to 8. It covers vibrations, resonance and the modes of strings and tubes, and it leads to M6 Acoustics and to the mechanics of structures.
- The path to quantum physics: Chapters 1, 4 to 6, 8 to 10 and 12. It covers the normal modes, the wave equation, Fourier analysis, the group velocity and interference, and it leads to Q1 Modern Physics.

The milestone of the book is at the end of Part II. In the lab of Chapter 5 you measure the modes of a chain of beads and compare its dispersion relation with your measurement. Chapter 6 takes the limit of the chain to the wave equation.
