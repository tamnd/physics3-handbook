---
title: How to use this book
---

Send electrons through one slit, and they land everywhere behind it. Open a second slit, and there are places where they stop landing. Put a sheet of polarizing film between two crossed sheets that let no light through, and light comes through all three. Turn a neutron once around, by 360 degrees, and it is not yet back as it was: it needs a second turn. Each of these facts was measured, and you can see the one with the films at home. One theory covers all three, and it needs only a few rules. This book teaches the rules, and how to calculate with them. @fig:q2-chapter-graph shows the thirteen chapters and how they depend on each other.

::: figure fig:q2-chapter-graph {fig=q2-front-chapter-graph width=1 alt="Thirteen boxes, one for each chapter, in eight rows from top to bottom. The colour of a box tells its part. Arrows go from Chapter 1 to 2, from 2 to 3, 4 and 5, from 4 and 5 to 6, from 6 to 7, from 7 to 8 and 9, from 8 and 9 to 10 and 11, from 3, 10 and 11 to 12, and from 11 to 13."}
The chapters of this book in four parts. The colour of a box shows its part. An arrow says that the lower chapter uses the upper one. A chapter also uses what lies further up along the arrows. Look at Chapter 3: only Chapter 12 needs it, so you may leave it for later.
:::

## Why read it

Two hydrogen atoms hold together, and matter takes up room. The elements repeat their habits, row by row, in the periodic table. An alpha particle leaves a nucleus after a microsecond or after ten billion years. The clocks that keep the world's time count the swings of a caesium atom. Behind each of these facts stands the same equation, and this book solves it for the cases that matter most.

When you finish the book, you can:

- turn a wave function into expected counts, mean values and spreads, and say what each means in a real experiment;
- solve the Schrödinger equation for a well, a step, a barrier and an oscillator by hand, and for any potential with a short program;
- calculate how often a particle tunnels, and explain why the half-lives of alpha emitters span more than twenty powers of ten;
- write a state as a vector and an observable as a Hermitian operator, describe a measurement as a projection, and change the basis;
- prove the uncertainty relation for any two observables, and find the quantities that stay constant;
- solve the hydrogen atom, with its levels, its states and their number;
- describe a spin one half with Pauli matrices, and follow it through filters and magnetic fields;
- explain the Pauli principle and the order of the periodic table;
- correct a solved problem for a small change, and test the result on the Balmer lines of the NIST Atomic Spectra Database;
- choose between an exact solution, perturbation theory, a trial function, the WKB approximation and a computer;
- drive an atom from one state to another with an oscillating field, and calculate how fast an excited atom decays.

The milestone of the book has two halves. In the first you start from an empty sheet, solve the hydrogen atom and count its $n^2$ states to each level. In the second you correct the red line of hydrogen step by step, until it agrees with the value of NIST. At the back of the book, @sec:q2-milestone-check puts the two halves together.

## Who this book is for

The book is for students in the second year of university, and for adults who learn on their own. It comes after Q1 Modern Physics. Q1 tells which experiments made physicists accept the photon, the matter wave and the levels of atoms. This book takes them as known, and builds the theory that explains them.

You need the wave function, the particle in a box and the filters of Stern and Gerlach from Q1. From M2 you need complex numbers for oscillations, standing waves and coupled pendulums. From M1 you need angular momentum and the motion under a central force. The mathematics is the calculus of one and several variables, complex numbers, and matrices with two rows and two columns. In Math 3.0 these are math3:N1, math3:N2 and math3:A1.

The books F3 and F4 on the mathematical methods of physics are a help, but you can do without them. Each tool that goes beyond the list above is built in the text at the place where it is first needed. For the full mathematical story, the text names a book of Math 3.0: math3:A2 for vectors and operators, math3:N4 for differential equations, math3:N8 for Fourier integrals and math3:P1 for probability.

Take the test in @sec:q2-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill.

## What this book takes from earlier books

This book does not derive again what an earlier book has shown. It recalls the result in a sentence, with a reference, and goes on from there. These are the results it uses most:

- the wavelength of a particle, @sec:dbw-de-broglie, and electrons that arrive one at a time, @sec:dbw-one-at-a-time, for Chapters 1 and 3;
- wave packets and Heisenberg's relation, @sec:wpk-packets and @sec:wpk-heisenberg, for Chapters 1 and 6;
- the Schrödinger equation, Born's rule and the particle in a box, @sec:sch-equation, @sec:sch-born and @sec:sch-box, for Chapters 1 and 2;
- the Bohr model with the reduced mass, @sec:bhr-bohr-model and @sec:bhr-reduced-mass, for Chapter 8;
- the filters of Stern and Gerlach, @sec:stg-filters, for Chapters 5 and 9;
- from M2, the block on a spring, @sec:sho-complex, the modes of a string, @sec:stw-string-modes, and coupled pendulums, @sec:cpl-beats, for Chapters 2, 4 and 13;
- from M1, central forces and the effective potential, @sec:central-forces and @sec:effective-potential, for Chapters 7 and 8;
- from E3, the polarization of light, @sec:pol-polarizers, for Chapter 5.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on what the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down, even if it is a guess. The chapter comes back to it.
5. The sections. Each one goes from a question or a measurement to a model, and from the model to numbers with units. Worked examples show a whole calculation. A section ends with "Check yourself" questions, and their answers are at the end of the chapter.
6. A lab, with your own readings or with published data.
7. Misconceptions: wrong ideas that many students have, and what shows that they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) join two or three ideas. Three stars (★★★) need a plan of your own, and each has a hint. All problems have an answer or a solution at the end of the chapter.
10. Notes: how the ideas came about, with the first papers, their uses today, and other books to read.

This is a book to work through with a pencil. When a derivation starts, cover it and try the first step yourself. When it ends, put numbers in. A result that you have used once stays with you longer than one that you have read three times.

Three figures of each chapter have a moving form on the website of the book. There you can close a slit, widen a barrier, turn a film or change the length of a pulse, and watch what follows. The printed book shows one state of each. The text never needs the moving form.

A few boxes state a theorem: a mathematical fact, with its proof beside it. A law of physics is something else. The Schrödinger equation has no proof. We trust it because its results agree with measurements, and this book shows you many of them.

## The labs and the kit

The book has fourteen labs, one in each chapter and two in Chapter 4. Seven of them are home labs, in Chapters 1 to 5, 9 and 13. The other seven are data labs, in Chapters 4, 6 to 8 and 10 to 12. There you take published measurements and find a number or test a formula.

An electron needs a vacuum and an atom needs a laboratory, so most home labs use a stand-in that obeys the same mathematics. Laser light behind two slits stands for electrons, and sound in two joined pipes stands for an electron in two wells. Light in a prism tunnels like a particle, and pendulums play the part of a molecule or of an atom. Each lab says where the likeness holds, and where it ends.

The home labs of Chapters 1 to 5 print a set of readings, so that you can follow the calculation before you start. These readings are simulated: they come from a computer model of the lab, and nobody took them with a real kit. The text marks them each time. Use your own readings in their place. The lab of Chapter 13 prints calculated times, and says so. The numbers of the data labs are real, from the papers and databases that the labs name.

::: figure fig:q2-kit-map {fig=q2-front-kit-map width=1 alt="A grid with twelve items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter that uses an item. The phone has dots in Chapters 1 to 5 and 13. Card, tape and rulers have dots in Chapters 1 to 5, 9 and 13. The calculator with squared paper has dots in Chapters 4, 6, 7, 8, 10, 11 and 12. Each other item has one to five dots."}
The kit of the book and the chapters that use each item. Look at the last row: from Chapter 6 on, most labs need only a calculator and squared paper.
:::

@tbl:q2-kit lists the items, and @fig:q2-kit-map shows them by chapter. In 2026 the kit costs about 57 US dollars besides the phone. Nearly half of that is for the prism, the lens and the magnifier of Chapter 3. Each lab gives the sizes and the details.

| Item | Chapters | About (US dollars) |
| --- | --- | --- |
| A phone with the free app phyphox and a light meter app that reads in lux | 1 to 5, 13 | your own phone |
| Black card, tape, rulers, a protractor | 1 to 5, 9, 13 | 2 |
| A red laser pointer, class 2 (below 1 mW) | 1 | 5 |
| A microscope slide, black spray paint or ink, two new razor blades | 1 | 6 |
| A plastic drainpipe of 40 mm, five steel washers, modelling clay, a wired earphone | 2 | 8 |
| A right-angle glass prism with clear faces, a lens of 1 m focal length, a magnifier | 3 | 25 |
| A sheet of linear polarizing film, about 10 cm by 15 cm | 5 | 8 |
| An LED lamp without a dimmer, a sheet of clear plastic or glass | 5 | 0 |
| Cord, string, sewing thread, rubber bands, six large metal nuts | 4, 13 | 3 |
| Three plastic bottles of water, a broomstick, two tables | 4 | 0 |
| A belt with a buckle, some heavy books | 1, 3, 5, 9, 13 | 0 |
| A calculator with ten digits or a spreadsheet, squared paper | 4, 6 to 8, 10 to 12 | 0 |

: The kit of the book, with prices of 2026. An item with a price of zero is in most homes. {#tbl:q2-kit}

If you can do only two home labs, take the three films of Chapter 5 and the belt of Chapter 9. They are cheap and safe, and they show the two strangest facts of the book.

## Safety

The labs use no mains voltage outside a closed lamp, no high voltage, no radioactive source, no fire and no chemicals but paint. Some dangers remain. Read these rules before the first lab. Each lab repeats the ones that it needs in its own box.

- *Laser.* Use only a red pointer of class 2 with a label that says so. Never look into the beam or its reflection, and never point it at a person, an animal or a vehicle. Fix it low, below the height of the eyes. Pointers without a label are often far too strong.
- *The Sun.* Never look at the Sun through a film, a prism or a lens. A polarizing film does not protect the eye. Put the lens away after the lab, because sunlight through it can start a fire.
- *Blades and saws.* An adult handles the razor blades and saws the pipe, with the pipe held in a clamp. Sand all sharp edges. Keep the blades in a closed tin.
- *Paint.* Spray only outdoors, away from flames, and let the paint dry there.
- *Sound.* The earphone of Chapter 2 goes into the pipe, never into an ear while the tone runs. Keep the volume low.
- *Weights and strings.* Do not sit or put your feet under anything that hangs or can fall. Tight rubber bands, cords and belts can snap back, so keep your face away from them. Take the strings down when you have finished.
- *Lamp.* Use an LED lamp, which stays cool, and switch it off between the runs.

## Numbers, units and constants

The book uses SI units, with two additions that suit atoms: the electronvolt for energies, and the nanometre for lengths. The constants are those of CODATA 2022 [@mohr2025], and @sec:q2-table-of-constants lists them. You will meet three combinations so often that they are worth knowing by heart:

- $\dfrac{\hbar^2}{2m_\mathrm{e}} = \qty{0.0381}{eV.nm^2}$, for the kinetic energy of an electron from its wavelength;
- $\dfrac{e^2}{4\pi\varepsilon_0} = \qty{1.440}{eV.nm}$, for the energy of two elementary charges at a distance;
- $hc = \qty{1239.8}{eV.nm}$, for the energy of a photon from its wavelength.

With them you can estimate most energies of this book in your head. An electron in a box of width $a$, for example, has the lowest energy $\pi^2\hbar^2/(2m_\mathrm{e}a^2)$. For a box of $\qty{1}{nm}$ that is $9.87 \times \qty{0.0381}{eV}$, or $\qty{0.38}{eV}$.

The worked examples keep three or four digits. The labs give each result with its uncertainty. The lines of hydrogen in Chapters 8 and 11 need more digits, because the corrections are small. There the text says how many digits you must carry.

## Notation

The book keeps these conventions from Chapter 1 to the end.

- A free particle that moves to the right has the wave $e^{i(kx - \omega t)}$. A state with one energy turns as $e^{-iEt/\hbar}$. Some books, and many texts on electrical circuits, use the opposite sign.
- $\Psi(x, t)$ is the whole wave function. $\psi(x)$ is the part that depends on the place, in a state with one energy.
- $U(x)$ is the potential energy, where many books write $V$. Here $V$ is an electric potential.
- $a$ is the width of a well or of a barrier. Q1 called the width of the box $L$. In this book $L$ is an angular momentum.
- A hat marks an operator, as in $\hat p$ and $\hat H$. A unit vector is bold and has a hat, as in $\hat{\mathbf{z}}$.
- $\langle x\rangle$ is a mean value, and $\Delta x$ is the standard deviation. Other books write $\sigma_x$ for it, but here $\hat\sigma_x$ is a Pauli matrix.
- In the inner product $\langle\phi|\psi\rangle$ a number comes out of the second place as it is. Out of the first place it comes as its conjugate. Books on mathematics often do the reverse.
- The quantum number of $\hat L_z$ is $m_l$, and that of $\hat S_z$ is $m_s$. The letter $m$ with no index is a mass.
- A wavelength is the wavelength in vacuum, unless the text says "in air".

Three kinds of numbers stay apart in the words too. A detector gives *counts*. A wave function gives *probabilities*. A *mean* belongs to many systems, all prepared in the same way.

The table at the end of each chapter lists its new symbols. The appendix "Notation" at the back of the book gathers all of them. @sec:q2-table-of-quantities gives units and dimensions.

## The four parts

*Part I, Waves,* is Chapters 1 to 4. It says what a wave function tells you, and solves the equation in one dimension: wells, steps, barriers and the oscillator. *Part II, States,* is Chapters 5 and 6. It rewrites the rules in the language of vectors and operators, which needs no wave at all, and proves the uncertainty relation. *Part III, Atoms,* is Chapters 7 to 10. It brings in angular momentum, hydrogen, spin and particles that nobody can tell apart, and ends with the periodic table. *Part IV, Approximations,* is Chapters 11 to 13. No exact solution exists for helium, for a molecule or for an atom in light. This part gives the methods for them and tests each one on data.

Part II is the steepest part for most readers, since it is the most abstract. If you get stuck there, go back to the light and the films of @sec:brk-three-films, a state with two components. Test the statement on it. Nearly all of the formalism can be seen in that one example.

## Reading paths

You can read the book in order. The three paths below are shorter. Each path is closed: a chapter on it uses only chapters on the same path. Two paths end with half a chapter, and @fig:q2-chapter-graph shows arrows into these chapters from outside the path. Those arrows belong to the later sections. The first four sections of Chapter 13 do not use Chapter 11, and the first four of Chapter 12 do not use Chapter 3. Now and then an example mentions another chapter. You can pass over it.

- *A course of one term:* Chapters 1, 2 and 4 to 8. The path ends with the hydrogen atom, the first half of the milestone.
- *Two-state systems, for quantum computing:* Chapters 1, 2, 4 to 7 and 9. Then come the first four sections of Chapter 13, up to @sec:tdp-pulses. This path leads to Q5.
- *Chemistry:* Chapters 1, 2 and 4 to 11. Then come the first four sections of Chapter 12, up to @sec:vwk-bond. The path goes from hydrogen through the periodic table to the chemical bond.
