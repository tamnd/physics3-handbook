---
title: How to use this book
---

How much water does a city use in a day? How high can a mountain be on Mars? How large was the first atomic explosion, when its yield was a secret? You can answer each of these questions to within a factor of a few with a pencil, a small number of known values, and the units of the quantities. A physicist does this before every long calculation, to know what answer to expect, and after it, to catch a mistake. This book teaches these methods: estimation, dimensional analysis, and scaling. Each method starts from a question, comes with a picture, and ends with a number that you compare with a measurement or with published data. @fig:f1-chapter-graph shows the twelve chapters of the book and how they depend on each other.

::: figure fig:f1-chapter-graph {fig=f1-front-chapter-graph width=1 alt="Twelve rounded boxes in three rows, one for each chapter, with its number and title. The fill of each box gives its part, as the legend under the boxes shows: Part I Estimation, Part II Dimensions, Part III Scaling and Part IV Estimates at work. The top row holds Chapters 1, 2, 3 and 4, with an arrow from each one to the next. Arrows go from Chapter 4 down to Chapters 12, 5 and 7 in the middle row. In the middle row, arrows from Chapters 5 and 7 point to Chapter 11, which is between them. Arrows go from Chapter 5 down to Chapters 6 and 10, and from Chapter 7 down to Chapters 8 and 9, in the bottom row."}
The twelve chapters of this book. The fill of a box gives the part of the chapter. An arrow from one chapter to another says that the second chapter uses the first. Read Chapters 1 to 4 in order; after Chapter 4 the book branches, and you can follow one branch before the other.
:::

## Why read it

Most problems in physics do not come with all their data. A designer must know the force on a bridge in a storm before anybody builds the bridge. A doctor gives a child a dose of a drug by the mass of the child, and not by the dose of an adult. An astronomer estimates the mass of a planet from the period of a moon. In each case, the first answer comes from a rough model, from the units of the quantities, or from a law of scale. A calculation with a computer comes later, and the rough answer tells you if the computer result is right.

These methods are old. Enrico Fermi asked his students how many piano tuners there are in Chicago. Lord Rayleigh found why the sky is blue from the dimensions of the quantities. G. I. Taylor found the energy of the first atomic explosion from the photographs of its fireball, with one page of dimensional analysis. The methods are also the start of fluid mechanics, of the design of ships and aircraft with models, and of the study of the size of animals. This book puts them in one place, with their conditions, so that you know when a method gives a correct answer and when it does not.

When you finish the book, you can:

- estimate a quantity that you cannot look up, by breaking it into factors, give the result with a factor of uncertainty, and check it against data;
- place a length, a time, a mass or an energy on the ladder of nature, and read a log-log plot;
- find the dimension of a quantity of mechanics, check a formula for dimensional homogeneity, and find an error in a formula by its dimensions;
- find the form of a law, such as the period of a pendulum or the speed of a wave, by Rayleigh's method, and say what the method cannot give;
- write the dimension matrix of a problem, find its dimensionless groups, and use the Buckingham pi theorem with its conditions;
- design a model test with the Reynolds number and the Froude number, and say when the two cannot both match;
- use the square-cube law and other scaling laws on animals, machines and planets, and find a scaling exponent from published data with its uncertainty;
- fit a power law to data by least squares on log scales and by maximum likelihood, and say when the log-log fit fails;
- use a self-similar solution, such as the spread of ink or the front of a blast wave, and find its exponent from data;
- check an answer by its units, its limiting cases, its symmetry and its order of magnitude.

## Who this book is for

The book is for students in the first year of university who study physics, engineering, chemistry or biology. It is also for adults who learn on their own and want to reason about numbers the way a physicist does. You need school physics: forces, energy, momentum and rotation, as in S15 Energy, Momentum and Rotation. You need school mathematics: algebra, powers and roots, logarithms, a straight-line graph and its slope, and the solution of two linear equations. The book does not need calculus, except in a few sections of Chapters 9 and 10, which say what they use.

Most readers take this book in the same year as M1 Mechanics, M2 Oscillations and Waves, E1 Electricity and Magnetism, F2 Measurement and Uncertainty and F3 Mathematical Methods for Physics I. This book does not need any of them first. Later books use its methods on every shelf, in particular M5 Fluid Mechanics, B1 Physics of Everyday Things and A1 Astronomy.

Take the test @sec:f1-are-you-ready first. It takes about 40 minutes. Each answer names the place that teaches the skill, so a wrong answer tells you what to read before you start.

## This book and Math 3.0

Math 3.0 is the series of mathematics books that goes with this series. This book uses little mathematics, and it says what it uses. Logarithms and power functions are in math3:N1 Calculus, Chapter 16. The rank of a matrix, its null space and the count of free variables, which give the Buckingham pi theorem its number of groups, are in math3:A1 Linear Algebra, Chapters 4 to 6. The least-squares fit of a straight line is in math3:A1, Chapter 11, and the maximum-likelihood estimate is in math3:P2 Statistics.

- This book states each mathematical result, shows it on a physics problem, and names the book that gives the proof.
- Each method gets a check with numbers. A worked example checks it on a case with a known answer. Examples are the pi theorem on the pendulum and the fit of a power law on data with a known exponent. The law of the blast wave is checked on the data of the first atomic test.
- A word of mathematics, such as logarithm, rank or least squares, has its definition in Math 3.0. The words in bold in this book are the ideas of physics, such as the Fermi problem, the dimension of a quantity, the dimensionless group and the scaling exponent.

You can read this book without Math 3.0. When a proof interests you, or when a step is not clear, follow the link.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section starts from a question, sets up the method with a figure, works it step by step, and checks the result with the units and with a case whose answer you know. A worked example gives an estimate first, then the numbers with their units. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are home labs with the kit below; three are data labs with a published data set. Each home lab has a box with safety rules.
7. Misconceptions: wrong ideas that many students have, and the evidence that shows why they are wrong.
8. A summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the methods with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can set the bounds of the factors of an estimate and see its factor of uncertainty change. You can zoom through the powers of ten from a proton to the observable universe. You can change the scale of a model ship and see its speed and its power follow, and run the time of a blast and see its front grow. The printed book shows one state of each moving figure.

## The labs and the kit

You do most labs at home, with a phone, a ruler and things from the kitchen. @fig:f1-kit-map shows which chapter uses which item. The phone runs the free app phyphox, which works as a stopwatch that starts on a sound, records video, and shows the spectrum of a sound. The whole kit, without the phone, costs less than 30 US dollars in 2026, and most homes have most of it. The labs of Chapters 3, 8 and 12 are data labs: you need only a calculator or a spreadsheet and the data set that the lab names.

::: figure fig:f1-kit-map {fig=f1-front-kit-map width=1 alt="A grid with the thirteen items of the kit in rows and the twelve chapters in columns. A dot marks each chapter that uses an item. The calculator or spreadsheet is used in every chapter. The ruler, tape measure and squared paper are used in Chapters 2, 4, 5, 6, 7, 9, 10 and 11. The phone with phyphox is used in Chapters 4, 5, 6, 7 and 10, and the kitchen scale in Chapters 1, 9 and 11. Each of the other nine items is used in one chapter."}
The kit of the book and the chapters that use each item. The phone, the ruler and the calculator are the main instruments; the other items cost a few dollars or less.
:::

The labs of this book use no mains electricity, no heat and no sharp tools other than scissors, a pin and the hand drill of Chapter 5, which an adult uses. These rules hold in every lab:

- Never look at the Sun, not with your eyes, and not through a pinhole, a lens, binoculars or a phone camera. In the pinhole lab of Chapter 2, stand with your back to the Sun and look only at the image on a card.
- In Chapter 5 an adult drills the holes in the bottle caps, with the cap in a clamp or on a block of wood and never in the hand, and cuts the bottom off the bottle. Do not use a hot nail. Cover the cut edge with tape, and wipe water off the floor at once, so that nobody slips.
- A swinging nut (Chapter 4) swings in a clear space, away from faces and glass.
- A ruler that vibrates over the edge of a table (Chapter 7) is held down by a heavy book. Keep your face out of the path of its free end.
- Food colouring (Chapter 10) stains cloth and wood. Use an old plate.
- Washing-up liquid (Chapter 11) is not for eating. Wash the dropper or the syringe after the lab, and never fit a needle to the syringe.

## Numbers, units and constants

The book uses SI units in every chapter. The constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025]. An estimate gives one or two significant figures and its factor of uncertainty. A worked example gives three significant figures where its inputs allow, and computes each printed result from the unrounded values of the steps before it. A lab gives each result with its uncertainty and compares it with the prediction. Some labs offer readings for readers who cannot do the measurement. These readings are simulated, and the text and the caption of each such table or figure say so.

## Notation

The book uses these conventions from Chapter 1 to the end.

- The sign $\approx$ means equal to within a few percent. The sign $\sim$ means equal to within a factor of about 3, or "of the order of". The sign $\propto$ means proportional to. At the first use in each chapter, the text says which one it means.
- An estimate is written with its factor of uncertainty, as $N \approx 50 \times\!/\!\div 3$: the true value is most likely between $50/3$ and $50 \times 3$.
- A logarithm always has its base: $\log_{10}$ or $\ln$, never a bare $\log$. A log-log plot has its axes labelled with the quantity and its unit, and its ticks at powers of ten.
- The dimension of a quantity $x$ is written $\dim x$, with the dimensions of the base quantities as sans-serif capitals: $\dim v = \mathsf{L}\,\mathsf{T}^{-1}$. A unit is upright, as $\unit{m/s}$. The square bracket $[x]$ means the unit of $x$, never its dimension, as in the international standard ISO 80000-1.
- A power law is written $y = C x^\alpha$, with the range of $x$ in which it holds. A fitted exponent comes with its uncertainty and the method of the fit.

The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all. The back of the book also has the dimensions of common quantities, the dimensionless numbers of the book, the ladder of nature in one table and the milestone check.

## The four parts

Part I, Chapters 1 and 2, is estimation. Chapter 1 breaks a question into factors and gives the answer with its factor of uncertainty. Chapter 2 sets the sizes of nature on one ladder of powers of ten, from a proton to the observable universe, and builds the Planck units from the constants of physics. Part II, Chapters 3 to 6, is dimensions. It starts from units and dimensions and finds the form of a law by Rayleigh's method. Then it counts the dimensionless groups of a problem with the Buckingham pi theorem, and uses them to test a ship or an aircraft with a model. Part III, Chapters 7 to 10, is scaling: the square-cube law of Galileo, the scaling of animals from mice to elephants, power laws in data, and solutions that keep their shape while they grow. Part IV, Chapters 11 and 12, puts the methods to work. It estimates the highest mountain on a planet and the largest drop of water, and it checks answers before they cost a spacecraft or a claim.

The milestone of the book starts in Chapter 5 and ends in Chapter 10. G. I. Taylor read the radius of the fireball of the first atomic test against time from its published photographs. From his data you show that the radius grows as the time to the power 2/5, and you estimate the energy of the explosion with the pi theorem (Chapter 5). In Chapter 10 you find the dimensionless constant of the law of the blast wave, correct the estimate, and compare your value with the published yield.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference. The physics in the examples of this book has its home in other books. Forces, drag and orbits are in S15 and M1 Mechanics, and waves are in M2 Oscillations and Waves. Viscosity and surface tension are in M5 Fluid Mechanics, and diffusion is in T1 Thermal Physics. This book states in one or two sentences what each example needs, so you do not need those books first. This book is the home of the ideas that the other books use to reason about numbers. They are the Fermi problem and the factor of uncertainty, the order of magnitude, the dimension and dimensional homogeneity, and dimensional analysis and the dimensionless group. They are also physical similarity, the Reynolds and Froude numbers, the scaling exponent and the power law, the self-similar solution, and the checks of an answer.

## Reading paths

You can read the book in order. After Chapter 4 you can choose a branch, as @fig:f1-chapter-graph shows. Two shorter paths:

- A short path: Chapters 1 to 5 and 12. They cover estimation, units and dimensions, Rayleigh's method, the pi theorem, and the checks of an answer.
- A path for biology and medicine: Chapters 1 to 4, 7, 8 and 9. They cover estimation, dimensions, the square-cube law, the scaling of animals and the fit of power laws to data.
