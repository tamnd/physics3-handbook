---
title: How to use this book
---

Rub a balloon on your hair, and it sticks to a wall. Put a wire next to a compass and connect a battery, and the needle turns. Drop a magnet through a copper pipe, and it falls slowly, as if the pipe were full of honey. This book starts from experiments like these, which you can do at home, and it ends with four equations that explain all of them. The same four equations predict waves that move at the speed of light. At the end of the book you compute that speed from two constants that you measure on your desk. @fig:e1-chapter-graph shows the three parts of the book and how they depend on each other.

::: figure fig:e1-chapter-graph {fig=e1-front-chapter-graph width=1 alt="Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. Part I Electrostatics is on the left, Part II Currents and magnetism in the middle, Part III Induction and waves on the right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III."}
The thirteen chapters of this book in three parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II uses the field and the potential of Part I. Part III uses the magnetic field of Part II, and the capacitor and the field energy of Part I.
:::

## Why read it

Every motor, phone, power line and radio works by the laws of this book. A charger, a speaker, a hard disk, an induction cooker and a microwave oven are uses of one chapter or two. The laws are also the first complete field theory of physics. In mechanics a force acts between two bodies. In electromagnetism a charge makes a field, the field fills the space, and the field pushes on other charges. The field carries energy and momentum, and a field that changes in time makes waves. Light is such a wave.

When you finish the book, you can:

- compute the electric field and the potential of any static distribution of charge, by superposition, by Gauss's law where a symmetry allows it, and by a computer on a grid;
- design and analyse capacitors, resistor networks and RC circuits, and fit a measured discharge to an exponential with its uncertainty;
- compute the magnetic field of wires and coils with the Biot-Savart law and with Ampère's law, and check the result with the magnetometer of a phone;
- explain the magnetism of matter with atomic dipoles, and read a hysteresis loop;
- use Faraday's law and Lenz's law for generators, transformers and magnetic brakes, and analyse AC circuits with complex impedance;
- write Maxwell's equations in integral and differential form, name the experiment that tests each one, and derive the wave equation;
- compute the speed of light from your own values of the two constants $\varepsilon_0$ and $\mu_0$.

## Who this book is for

The book is for students in the first year of university, after a first course of mechanics with calculus. It is also for adults who learn on their own and want to know how electricity and magnetism work, with the mathematics that the subject needs. It comes after M1 Mechanics. E2 Electronics, E3 Optics, E4 Electrodynamics, Q1 Modern Physics and R1 Special Relativity start from it.

You need M1: forces and free-body diagrams, work and potential energy, circular motion, torque and gravitation. You also need the calculus of several variables of Math 3.0 N2 Multivariable Calculus (math3:N2): vectors, gradients, and line, surface and volume integrals. The book recalls the divergence theorem and Stokes' theorem when it first uses them. The labs use the uncertainties and the straight-line fits of F2 Measurement and Uncertainty, which most students take at the same time. Take the test @sec:e1-are-you-ready first. It takes about 45 minutes. Each answer names the chapter of M1 or of N2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters and books that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section gives the laws with the experiments that support them, the models with their assumptions, the derivations step by step, and worked examples with the numbers and the units. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are home labs with the kit below; some are data labs with a historic or a modern data set. Each home lab has a box with safety rules.
7. Misconceptions: wrong ideas that many students have, and the evidence that shows why they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the ideas with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can drag a charge, turn a coil or change a resistor, and see the field or the current change. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step of a derivation to a proof that a computer has checked in the program Lean. You can skip these boxes. A law of physics is not a theorem: experiments support it, and Lean checks only the mathematics that follows from it.

## The labs and the kit

You do most labs at home, with a phone and a small kit. @fig:e1-kit-map shows which chapter uses which item. The phone runs the free app phyphox, which reads the magnetometer, the microphone and the clock of the phone. The whole kit costs about 70 US dollars in 2026, and many homes have most of it.

::: figure fig:e1-kit-map {fig=e1-front-kit-map width=1 alt="A grid with the twelve items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter that uses an item. The phone is used in Chapters 1, 7, 8, 9, 10, 11 and 13. Balloons, tape and foil are used in Chapters 1, 2, 3 and 5. Chapter 12 uses no item, because its lab uses the results of Chapters 5 and 8."}
The kit of the book and the chapters that use each item. Chapter 12 uses no new item: its lab computes the speed of light from your results of Chapters 5 and 8.
:::

The labs of this book use no mains electricity and no voltage above 20 V. These rules hold in every lab:

- Use batteries and USB power only. Never connect a lab circuit to a wall socket.
- A coil or a wire across a battery gets hot in seconds. Put a resistor of at least 1 Ω in series, and disconnect after each reading.
- Do not open, short or charge a lithium cell outside its charger.
- An electrolytic capacitor has a polarity and a voltage rating. Connect it the right way round and below its rating.
- Neodymium magnets pinch skin and break when they snap together. Keep them away from pacemakers, bank cards and small children, who can swallow them.
- The lab of Chapter 13 uses a microwave oven as it is made, closed, with food inside, for at most 20 seconds, and with an adult. Never open the oven, never run it empty, and put no metal in it.

## Numbers, units and constants

The book uses SI units in every chapter. Two old papers in the notes use the Gaussian units of their time, and the text gives the conversion next to them. The constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025]. Since 2019 the SI fixes the values of the elementary charge $e$ and the speed of light $c$ exactly. The constants $\varepsilon_0$ and $\mu_0$ are now measured, and Chapter 13 explains why.

Each number from a measurement has an uncertainty. The worked examples keep two or three significant figures, and the labs give each result with its uncertainty and compare it with the accepted value.

## Notation

Vectors are bold and upright: $\mathbf{E}$, $\mathbf{B}$, $\mathbf{F}$. A unit vector has a hat: $\hat{\mathbf{r}}$. The book uses these conventions from Chapter 1 to the end.

- The direction of the electric field $\mathbf{E}$ at a point is the direction of the force on a small positive charge at that point.
- A current $I$ flows in the direction in which positive charge would move. In a metal the electrons move the other way.
- The normal of a closed surface points out. The normal of an open surface and the direction around its edge go together by the right-hand rule.
- In a circuit, the current enters a resistor, a capacitor or an inductor at the end with the higher potential.
- In AC circuits the book writes $i$ for $\sqrt{-1}$. Engineers write $j$, because they use $i$ for a current.

The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The three parts

Part I, Chapters 1 to 5, is electrostatics: charges at rest. It goes from charge and Coulomb's law to the electric field, Gauss's law, the potential and the energy of the field, and ends with conductors, capacitors and dielectrics. Part II, Chapters 6 to 9, starts the charges moving. It treats current and circuits, the force of a magnetic field on moving charges, the fields that currents make, and the magnetism of matter. Part III, Chapters 10 to 13, lets the fields change in time. It treats induction, inductance and AC circuits, and the displacement current that completes Maxwell's equations. It ends with electromagnetic waves.

## Reading paths

You can read the book in order. The two paths below are shorter.

- The circuits path: Chapters 1 to 8, 10 and 11. It leads to E2 Electronics.
- The light path: Chapters 1 to 4, 7, 8, 10, 12 and 13. It leads to E3 Optics and R1 Special Relativity.

Of Chapter 9, the later chapters use only the relative permeability of iron, and Chapter 11 recalls it where it needs it. Read Chapter 9 before B2 Energy and Environmental Physics and before the courses on solids.
