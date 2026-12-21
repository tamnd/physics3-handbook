---
title: How to use this book
---

Three kitchen scales weigh one bag of flour and read 497 g, 500 g and 503 g. Is one of them wrong, or do the three agree? A phone swings on a thread as a pendulum and times its own swings: how close to the true acceleration of free fall can it get? Two teams measure the lifetime of the neutron and differ by nine seconds, many times more than each says that it is sure of. Each of these questions has the same answer: a number from a measurement means little until it comes with a statement of how well it is known. This book teaches how to make that statement, in the words and by the method that the laboratories of the world use. @fig:f2-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f2-chapter-graph {fig=f2-front-chapter-graph width=1 alt="Four rounded boxes in two rows, one for each part of the book, with the numbers and titles of its chapters. Part I Measurements and their uncertainty, with Chapters 1 to 4, is at the top left, and Part II The GUM method, with Chapters 5 to 7, at the top right. Part III Data and models, with Chapters 8 to 11, is at the bottom left, and Part IV Results in the world, with Chapters 12 and 13, at the bottom right. Arrows go from Part I to Part II and to Part III, from Part II to Part III and to Part IV, and from Part III to Part IV."}
The thirteen chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Each part uses the parts before it, so the parts are read in order.
:::

## Why read it

A measurement without an uncertainty is not a result. Two values of the same quantity can be compared only when each says how far it may be from the true value, and a law of physics can be tested only when its prediction and the measurement both carry their uncertainties. The method of this book is the method of the *Guide to the Expression of Uncertainty in Measurement*, the GUM [@jcgm2008gum], and its words are those of the *International Vocabulary of Metrology*, the VIM [@jcgm2012vim]. A calibration certificate, a CODATA table of constants and a datasheet of a sensor are written in these words. When you finish the book, you can read them, and you can write your own results in the same way.

When you finish the book, you can:

- name the measurand of a measurement, write a measurement model, and list the inputs with the source of each value;
- evaluate a standard uncertainty from the resolution of a scale, a calibration certificate or a specification, and from repeated readings, and say when each method holds;
- use the Gaussian, rectangular and Poisson distributions, and see where the central limit theorem works and where it fails;
- build an uncertainty budget, find the input that dominates it, and decide what to improve;
- propagate uncertainties through a model with sensitivity coefficients, with the covariance terms when inputs share an error, and say when the linear method fails;
- combine results by a weighted mean and test them for consistency;
- fit a straight line by weighted least squares, give the slope and the intercept with their covariance, and read the residuals and the chi-square;
- propagate distributions by a Monte Carlo method and check the linear method against it;
- find and correct systematic errors, and read the history of the constants of nature as evidence of them;
- report a result with an expanded uncertainty and its coverage factor, and compare it with a reference value.

## Who this book is for

The book is for students in the first year of university who study physics, engineering or another science with a laboratory. It is also for adults who learn on their own, and for anyone who reads a measured number and wants to know what it is worth. You need the school measurement of S23 Experiments and Data: reading a scale, a mean and a range, a graph with a line drawn by eye. You need school mathematics: powers and square roots, percentages, and the derivative of a power and of the sine. The book does not need Math 3.0 first, and it does not need M1 Mechanics or F3 Mathematical Methods for Physics I. Most readers take it in the same year as M1 Mechanics, M2 Oscillations and Waves, E1 Electricity and Magnetism and F3, and the labs of those books use its methods. F6 Data Analysis for Physicists starts from it.

Take the test @sec:f2-are-you-ready first. It takes about 40 minutes. Each answer names the place that teaches the skill, so a wrong answer tells you what to read before you start.

## This book and Math 3.0

Math 3.0 is the series of mathematics books that goes with this series. Under every method of this book lies a result of probability or statistics, and Math 3.0 gives their proofs: P1 Probability, S22 Statistics at school level, P2 Statistics, A1 Linear Algebra for least squares, and C13 Monte Carlo Methods. The two series share the work in this way.

- This book states each result of probability or statistics, shows why it is true with a picture, a simulation or a short derivation, and uses it on a measurement. The full proof stays in Math 3.0, and the text names the book and the chapter where it is.
- Each statistical result gets a check with numbers. A simulation, a figure or a worked example tests it on a case with a known answer: the mean of many simulated means, the variance of a sum, the histogram of many chi-square values.
- A word of probability, such as random variable, variance, covariance or the normal distribution, has its definition in Math 3.0. This book names the book at the first use. The words in bold in this book are the words of measurement: the measurand, the Type A and the Type B evaluation, the sensitivity coefficient, the uncertainty budget, the coverage factor and the others of the VIM and the GUM.

You can read this book without Math 3.0. When a proof interests you, or when a step is not clear, follow the link.

## How a chapter goes

Each chapter has the same parts.

1. A large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": a few short questions on the earlier chapters that the chapter uses.
4. "Predict": a question to answer before you read. Write your answer down. The chapter comes back to it.
5. The sections. A section starts from a measurement, sets up the method with a figure, works it step by step, and checks the result with the units and with a case whose answer you know. Each rule comes with its conditions in the same paragraph, and one example in each chapter shows what goes wrong when a condition fails. Worked examples give an estimate first, carry the unrounded numbers from step to step, and round only the result that they print. Each section ends with "Check yourself" questions, with answers at the end of the chapter.
6. A lab. Most labs are home labs with the kit below; some are data labs with a published data set. Each home lab has a box with safety rules. When the readings printed in a lab were not measured with the kit, they are simulated from a stated model, and the text and the caption say "simulated".
7. Misconceptions: wrong ideas that many students have about measurement, and the evidence that shows why they are wrong.
8. A summary, with at least one point for each section and the lab, and a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) is a direct use of one section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and most of them have a hint. The problems are of five kinds: estimates, derivations, computations, data problems and problems from daily life and technology. Solutions to the one-star and two-star problems and hints for the three-star problems are at the end of the chapter.
10. Notes: the history of the methods with the original papers, the uses today, other books, and questions to talk about with a friend or a class.

Some figures have a moving form on the website of the book. There you can drag two results along a line and see when they stop agreeing. You can watch a histogram of means grow narrow as the number of readings grows, and turn the bars of an uncertainty budget up and down. You can tilt the cloud of two correlated inputs, move the points of a fit and see the line and its band follow, and run a Monte Carlo propagation one trial at a time. The printed book shows one state of each moving figure.

Boxes with the name "In Lean" connect a mathematical step to a proof that a computer has checked in the program Lean: the variance of a mean of independent readings, the law of propagation as a first-order Taylor expansion, and least squares as an orthogonal projection. You can skip these boxes. The rules of the GUM for a Type B evaluation, the choice of a coverage factor and the rules of reporting are conventions that metrologists agreed on, not theorems, and Lean has nothing to check in them.

## The milestone

One measurement runs through the whole book: the acceleration of free fall $g$, measured with a phone that swings on a thread as a pendulum. @fig:f2-milestone-thread shows what each chapter adds to it. Chapter 1 asks how well a phone can measure $g$, Chapter 5 builds the first uncertainty budget, and Chapter 13 reports the result with its expanded uncertainty and compares it with the normal gravity of the Earth at your latitude and height. The aim is a relative uncertainty near one part in a thousand: small enough that the comparison is a real test, and large enough that the small changes of gravity from place to place do not matter.

::: figure fig:f2-milestone-thread {fig=f2-front-milestone-thread width=1 alt="On the left, a sketch of a phone that hangs from a pivot on a thread and swings as a pendulum, with the length from the pivot to the centre of the phone marked L and the angle of the swing marked theta zero. On the right, a vertical line with eleven dots, each with the number of a chapter and what that chapter adds to the measurement of g, from Chapter 1, the question, at the top, to Chapter 13, the report against normal gravity, at the bottom. Chapters 4 and 10 have no dot."}
The milestone of the book: the acceleration of free fall from a phone pendulum. Each dot is a chapter and the step that it adds, from the question in Chapter 1 to the report in Chapter 13.
:::

## The labs and the kit

You do most labs at home, with a phone and a small kit. @fig:f2-kit-map shows which chapter uses which item. The phone runs the free app phyphox [@staacks2018], which reads the accelerometer and the gyroscope, times sounds with its acoustic stopwatch, records the level of a sound, and uses the camera. The kit, without the phone and a laptop, costs about 37 US dollars in 2026, and many homes have most of it. A Geiger counter kit for the counting lab of Chapter 4 is optional and costs about 40 US dollars more; the lab also has a route with the camera of the phone.

::: figure fig:f2-kit-map {fig=f2-front-kit-map width=1 alt="A grid with the nine items of the kit in rows and the thirteen chapters in columns. A dot marks each chapter that uses an item. The phone with phyphox is used in every chapter, and the laptop in Chapters 3 to 13. The tape measure and ruler are used in Chapters 2, 3, 5, 6 and 9, the thread and hook in Chapters 3, 5, 9, 12 and 13, the caliper in Chapters 2 and 7, the kitchen scale and coins in Chapters 1 and 7, the steel ball in Chapters 8 and 12, the wine glass in Chapter 10, and the optional Geiger counter in Chapter 4."}
The kit of the book and the chapters that use each item. The phone is the main instrument: it times swings and sounds, measures acceleration and angle, and counts the hot pixels of its camera.
:::

The labs of this book use no mains electricity and no radioactive source beyond the potassium in a kitchen salt substitute. These rules hold in every lab:

- A phone pendulum hangs from a fixed hook or a door frame, over a soft surface, with a knot that you test with a heavier load first. The swing stays clear of faces, glass and walls.
- The free-fall lab drops a ball from at most 2 m onto a hard floor, with your feet and the phone out of its path.
- The lab that measures the height of a tree or a building is done from a pavement or a park, never on a road, and you stand still while you sight.
- A wine glass breaks when it is struck hard. Tap it with a pencil, not a spoon, and hold it by the stem.
- A Geiger counter kit has a high voltage inside its tube circuit. Keep its case closed and run it on batteries. Potassium chloride is a food product; keep the jar closed and away from small children.

## Labs in other books

The labs of the other books of the first year use the methods of this one. Each of those books recalls a rule in one sentence when it uses it, and this table says where the rule is taught.

| Lab | Book | Chapters of this book that it uses |
| --- | --- | --- |
| $g$ from a phone pendulum and from free fall | M1 Mechanics | 2, 3, 5, 6, 8, 13 |
| The constant $G$ from the data of Cavendish | M1 Mechanics | 3, 6, 8 |
| A ball on a ramp, as Galileo timed it | M1 Mechanics | 2, 9, 10 |
| The period of a phone on a spring | M2 Oscillations and Waves | 2, 3, 9 |
| The decay of a swinging pendulum | M2 Oscillations and Waves | 9, 10 |
| The discharge of a capacitor | E1 Electricity and Magnetism | 9, 10 |
| The speed of light from a microwave oven | E1 Electricity and Magnetism | 2, 5, 6 |
| The flux out of a box round a magnet | F3 Mathematical Methods for Physics I | 5, 6, 7 |
| The cooling of a mug of coffee | F3 Mathematical Methods for Physics I | 9, 10, 11 |

## Numbers, units and constants

The book uses SI units in every chapter. The constants come from the CODATA 2022 adjustment of the fundamental constants [@mohr2025], and the seven defining constants of the SI have exact values. A worked example carries all the digits of each step and rounds only the result that it prints. When it prints a rounded value on the way, the next step says that it uses the unrounded one. So when you redo the computation, you get the printed result to its last digit. A result gets as many digits as its uncertainty allows, and Chapter 13 gives the rule.

## Notation

The book uses the words and the symbols of the GUM and the VIM from Chapter 1 to the end.

- A result is a value, an uncertainty and a unit, as $g = \qty{9.806(12)}{m/s^2}$, where the digits in brackets are the standard uncertainty in the last digits of the value. The text always says which uncertainty a number is: a standard uncertainty, a combined standard uncertainty, or an expanded uncertainty with its coverage factor $k$ and its coverage probability $p$.
- An error is the difference between a measured value and the true value, which is not known. An uncertainty is a number that you can state. The book never writes "error" for "uncertainty".
- "Type A" and "Type B" name two ways to evaluate an uncertainty: from the spread of repeated readings, and from other information. "Random" and "systematic" name two kinds of error. The two pairs are not the same.
- A quantity of a measurement model is a capital, as $Y$ and $X_i$, and its estimate is the lower-case letter, as $y$ and $x_i$. The standard uncertainty of an estimate is $u(x)$, always with its argument.
- The letter $g$ is the acceleration of free fall, $h$ the Planck constant, $k$ a coverage factor, and $k_\mathrm{B}$ the Boltzmann constant. A height is $H$.

The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The four parts

Part I, Chapters 1 to 4, is about measurements and their uncertainty. It says what a measurement and its result are, and how the SI of 2019 rests on seven constants with exact values. It shows how to evaluate the uncertainty of one reading of an instrument and of the mean of repeated readings, and where the Gaussian and the Poisson distributions come from. Part II, Chapters 5 to 7, is the method of the GUM: the measurement model and the uncertainty budget, the law of propagation with its sensitivity coefficients, and the covariance of inputs that share an error. Part III, Chapters 8 to 11, is about data and models. It gives the weighted mean of several results and the test of their consistency, the fit of a straight line, and the test of whether a model fits the data. It ends with the Monte Carlo propagation that checks the linear method. Part IV, Chapters 12 and 13, takes the results into the world: the systematic errors that the history of the constants of nature shows, and the way to report a result so that others can use it.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference. This book is the home of the words of measurement and of the methods of uncertainty that every lab of the series uses. The physics in its examples has its home in other books: the pendulum and free fall in M1 Mechanics, the ringing glass in M2 Oscillations and Waves, and the decay of nuclei that makes the clicks of a Geiger counter in later books. This book states in one or two sentences what each example needs, so you do not need those books first. The proofs of probability and statistics have their home in Math 3.0.

## Reading paths

You can read the book in order, and the parts are meant to be read in order. Two shorter paths:

- For a first lab course: Chapters 1 to 3, 5, 6, 9 and 13. They cover the result and its uncertainty, Type A and Type B evaluations, the budget, propagation, the straight-line fit and the report.
- For a reader who knows the basics and wants the methods of research: Chapters 5 to 8, 10, 11 and 12. They cover the full GUM method with covariance, the weighted mean, the chi-square, the Monte Carlo method and the systematic errors.
