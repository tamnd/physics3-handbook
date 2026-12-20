---
title: How to use this book
---

Three ropes pull on a ring, and the ring does not move. A pendulum swings a little slower when it swings far. A cup of coffee cools fast at first and then slower and slower. A tower of rulers shaken at its base sways in a mess, yet the mess is a sum of three clean motions. Each of these is a small experiment that you can do at home, and each one needs a piece of mathematics to explain it: a sum of vectors, a series, a differential equation, an eigenvector. This book teaches that mathematics as a physicist uses it. Each method starts from a physics problem, comes with a picture, and ends with a number that you can check by a measurement. @fig:f3-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f3-chapter-graph {fig=f3-front-chapter-graph width=1 alt="Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I Vectors, series and integrals, with Chapters 1 to 3, is on the left. On the right, one above the other, are Part II Vector calculus, with Chapters 4 to 9, Part III Linear algebra, with Chapters 10 and 11, and Part IV Differential equations and Fourier series, with Chapters 12 to 14. An arrow goes from Part I to each of the other three parts."}
The fourteen chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Parts II, III and IV each use Part I, and you can read them in any order after it.
:::

## Why read it

The laws of physics are written in mathematics. A force has a direction, so it is a vector. A field fills space, so its laws use the gradient, the divergence and the curl. A small vibration is a sum of modes, and the modes are the eigenvectors of a matrix. A signal that repeats is a sum of sines. When you know the methods, a new law reads as a sentence; when you do not, it reads as a code. Most students meet these methods in a mathematics course that proves them, and in a physics course that uses them without a word of explanation. This book sits between the two. It shows what each method means for a physical system, how to set it up, how to check the answer, and when it fails.

When you finish the book, you can:

- add forces and torques as vectors in three dimensions, and write an oscillation as the real part of a turning complex number;
- expand a physical formula in a small parameter, keep the right number of terms, and bound the error;
- set up and compute the integrals of physics in one, two and three dimensions, in the coordinates that fit the symmetry of the problem;
- compute the gradient, the divergence and the curl of a field from a formula or from measured data, and say what each one means for the physics;
- compute line and surface integrals, and use the theorems of Gauss and Stokes to move a law between its integral form and its differential form;
- solve the linear system of a circuit, and find the normal modes of a coupled system as the eigenvectors of a matrix;
- solve the first-order and second-order linear equations of physics, and read a resonance curve;
- expand a periodic signal in a Fourier series and compare the coefficients with a measured spectrum.

## Who this book is for

The book is for students in the first year of university who study physics or engineering. It is also for adults who learn on their own and want the mathematics that the rest of physics uses. You need school physics: forces, work, energy and rotation, as in S15 Energy, Momentum and Rotation. You need school mathematics: algebra, trigonometry, vectors in the plane, the derivative of a polynomial and of the sine, and the integral as the area under a graph. The book does not need M1 Mechanics or Math 3.0 first. Most readers take this book in the same year as M1 Mechanics, M2 Oscillations and Waves and E1 Electricity and Magnetism, and each of those books uses methods from this one. F4 Mathematical Methods for Physics II and F5 Computational Physics start from it.

Take the test @sec:f3-are-you-ready first. It takes about 45 minutes. Each answer names the place that teaches the skill, so a wrong answer tells you what to read before you start.

## This book and Math 3.0

Math 3.0 is the series of mathematics books that goes with this series. Its books prove the theorems that this book uses: N1 Calculus, N2 Multivariable Calculus, N4 Ordinary Differential Equations, N8 Fourier Analysis, A1 Linear Algebra, and S23 Vectors and Complex Numbers. The two series share the work in this way.

- This book states each result, shows why it is true with a picture or a short argument, and uses it on physics. The full proof stays in Math 3.0, and the text names the book and the chapter, as "the proof is in math3:N2, Chapter 15".
- Each method gets a check with numbers. A worked example or a figure checks the method on a case with a known answer, so that you see the method work even when you skip the proof.
- A word of mathematics, such as vector, derivative, gradient or eigenvalue, has its definition in Math 3.0. This book names the book at the first use. The words in bold in this book are the ideas of physics that come with the methods, such as the small parameter, the mass element, the flux of a field and the mode shape.

You can read this book without Math 3.0. When a proof interests you, or when a step is not clear, follow the link.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section starts from a physics problem, sets up the method with a figure, works it step by step, and checks the result with the units and with a case whose answer you know. Worked examples give an estimate first and the numbers with their units. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are home labs with the kit below; some are data labs with a published data set. Each home lab has a box with safety rules.
7. Misconceptions: wrong ideas that many students have, and the evidence that shows why they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the methods with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can drag the vectors of a sum, move a point on a contour map and see the gradient follow, push a surface through a field and see the flux change, start a tower in one of its modes, and add sines one by one to build a square wave. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step to a proof that a computer has checked in the program Lean. You can skip these boxes. A law of physics is not a theorem: experiments support it, and Lean checks only the mathematics that follows from it.

## The labs and the kit

You do most labs at home, with a phone and a small kit. @fig:f3-kit-map shows which chapter uses which item. The phone runs the free app phyphox, which reads the accelerometer, the magnetometer, the barometer, the location and the microphone, plays tones, and shows a spectrum. The whole kit, without the phone, costs about 65 US dollars in 2026, and many homes have most of it. The lab of Chapter 14 works better with a second phone, which you can borrow from a friend; the lab also says how to do it with one phone and a laptop.

::: figure fig:f3-kit-map {fig=f3-front-kit-map width=1 alt="A grid with the thirteen items of the kit in rows and the fourteen chapters in columns. A dot marks each chapter that uses an item. The phone with phyphox is used in Chapters 1, 2, 5, 7, 8, 9, 11 and 14. The multimeter is used in Chapters 10 and 13, and the Arduino board in Chapter 13. Every chapter uses at least one item."}
The kit of the book and the chapters that use each item. The phone is the main instrument: it measures acceleration, magnetic field, pressure, position and sound.
:::

The labs of this book use no mains electricity and no voltage above 9 V. These rules hold in every lab:

- Use batteries and the USB port of a laptop only. Do not short a battery, and put a resistor of at least 100 Ω in each branch of a circuit.
- An electrolytic capacitor has a polarity and a voltage rating. Connect it the right way round, use it below its rating, and discharge it through a resistor before you touch its wires.
- Strong magnets pinch skin and break when they snap together. Keep them away from pacemakers, bank cards and small children, who can swallow them.
- A hot drink scalds. Use a mug on a stable table, start below 80 °C, and keep the cable of the thermometer away from the edge of the table.
- A pendulum and a tower of rulers swing. Do these labs in a clear space, away from faces and glass.
- In the labs that you do while you walk, on stairs or on a hill, hold the phone and let it record. Do not read it while you move.

## Numbers, units and constants

The book uses SI units in every chapter. The constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025]. Each number from a measurement has an uncertainty. The worked examples keep two or three significant figures, and the labs give each result with its uncertainty and compare it with the prediction. The labs use the straight-line fit and the rules for uncertainties of F2 Measurement and Uncertainty, and the book recalls each rule in one sentence when it uses it.

## Notation

The book uses these conventions from Chapter 1 to the end.

- A vector is in bold upright type, as $\mathbf{F}$, and its length is $\lvert\mathbf{F}\rvert$ or $F$. A unit vector has a hat. The unit vectors of the axes are $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$, so that the letter $i$ stays free for $\sqrt{-1}$.
- A matrix is a sans-serif capital, as $\mathsf{K}$, and a column vector is a bold lowercase letter, as $\mathbf{x}$.
- The cross product follows the right-hand rule. The normal of a closed surface points out. The normal of an open surface and the direction around its edge go together by the right-hand rule.
- The spherical coordinates of a point are $(r, \theta, \varphi)$: the distance from the origin, the angle from the $+z$ axis, and the angle around the $z$ axis. The cylindrical coordinates are $(s, \varphi, z)$, where $s$ is the distance from the $z$ axis. The letter $\rho$ stays free for a density.
- An oscillating quantity is the real part of a complex quantity that turns: $x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega t}\right)$. Engineers write $j$ for $\sqrt{-1}$; this book writes $i$.
- The d of a derivative or an integral is upright, as in $\mathrm{d}x$, and a dot over a letter is a derivative by time.

The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The four parts

Part I, Chapters 1 to 3, is the toolkit of every later chapter: vectors and complex numbers, derivatives and series, and integrals. Part II, Chapters 4 to 9, is vector calculus. It starts with integrals over areas and volumes, goes on to fields and their gradient, divergence and curl, then to integrals along paths and over surfaces, and to the theorems of Gauss and Stokes that join them. It ends with the same operators in cylindrical and spherical coordinates. Part III, Chapters 10 and 11, is linear algebra: linear systems, matrices, determinants, and the eigenvalues that give the modes of a vibrating system. Part IV, Chapters 12 to 14, is differential equations and Fourier series: the first-order equations of cooling and of charging, the second-order equations of damping and resonance, and the sum of sines that makes any periodic signal.

The milestone of the book has two parts. In the lab of Chapter 8 you measure the magnetic field of a magnet on the six faces of a box with your phone and show that the net flux out of the box is zero within its uncertainty. In the lab of Chapter 11 you film a tower of rulers, measure the frequencies of its three modes, and compare them with the eigenvalues of its matrix.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference. The physics in the examples of this book has its home in other books: forces, energy and rotation in S15 and M1 Mechanics, the oscillator and the normal modes in M2 Oscillations and Waves, and the fields, Gauss's law and the circuits in E1 Electricity and Magnetism. This book states in one or two sentences what each example needs, so you do not need those books first; it names them as further reading. The proofs of the methods have their home in Math 3.0. This book is the home of the ideas of physics that come with the methods: the small parameter of an expansion, the mass element, the field map, the source density and the circulation density, the flux and the circulation of a field, the integral and differential forms of a law, the mode shape, exponential relaxation, the resonance curve and the harmonic amplitudes of a signal.

## Reading paths

You can read the book in order. Parts II, III and IV each need only Part I, so you can also read them in the order that your other courses need. Three shorter paths:

- With M1 Mechanics: Chapters 1 to 4 and 12. They cover vectors, torque, series near equilibrium, work and the moment of inertia, and the equations of drag and of cooling.
- With E1 Electricity and Magnetism: Chapters 1, 4 to 9, 12 and 13. They cover the fields, the flux, the theorems of Gauss and Stokes, the operators in spherical coordinates, and the circuits.
- With M2 Oscillations and Waves: Chapters 1, 2, 10, 11, 13 and 14. They cover complex numbers, the harmonic approximation, matrices and eigenvalues, resonance, and Fourier series.
