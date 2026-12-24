---
title: How to use this book
---

Seal a glass jar of warm air and let it cool. The pressure inside falls along a straight line as the temperature falls. Follow that line on paper to zero pressure, and it ends near \qty{-273}{°C}, a temperature that no kitchen has seen. A jar, a cheap sensor and a ruler have found the lowest temperature there is. This book starts from experiments like this one, which you can do at home. From them it builds two laws: energy is never lost, and the entropy of everything that takes part never falls. Those two laws tell you why coffee cools, why an engine wastes most of its fuel and why water boils sooner on a mountain. @fig:t1-chapter-graph shows the three parts of the book and how they depend on each other.

::: figure fig:t1-chapter-graph {fig=t1-front-chapter-graph width=1 alt="Three rounded boxes in a row, one for each part of the book, with the numbers and titles of its chapters. Part I Temperature and energy, with Chapters 1 to 5, is on the left, Part II The second law, with Chapters 6 to 9, in the middle, and Part III Thermodynamic potentials, with Chapters 10 to 14, on the right. Arrows go from Part I to Part II, from Part II to Part III, and over the top from Part I to Part III."}
The fourteen chapters of this book in three parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II runs the gas of Part I through engines. Part III builds on the entropy of Part II, and Chapter 14 goes back to the molecules of Chapter 2.
:::

## Why read it

Heat is part of almost everything that we do with energy. A car, a power station, a fridge, a kettle and your own body all turn one form of energy into another. All of them give heat to their surroundings. How much must they give away, and how much could a better machine save? Thermal physics answers this without a picture of the machine inside. It needs only a few numbers that you can measure: the temperature, the pressure, the volume and the heat.

The same few laws work far from the kitchen. They set the efficiency of a power station, the pressure in the middle of a star and the voltage of a battery. They also hold a surprise. The laws of motion run as well backward as forward, but a cup of coffee never warms itself up in a cool room. The last chapter finds the reason by counting the states of molecules.

When you finish the book, you can:

- say what a thermometer measures, and convert between the Celsius, the Fahrenheit and the kelvin scales;
- use the ideal-gas law, and derive the pressure of a gas from the motion of its molecules;
- apply the first law to a process, and find the work from a $p$-$V$ diagram;
- measure a heat capacity and a latent heat with a kettle, a scale and a thermometer;
- compute the heat that flows by conduction, convection and radiation, and fit a cooling curve;
- find the efficiency of an engine and the coefficient of performance of a fridge, and compare each with its Carnot limit;
- compute the change of entropy in a process, and use it to decide whether the process can happen;
- use the free energies and the Maxwell relations on a cell, a gas and a rubber band;
- find the boiling point of water at any height, and explain why most gases cool in a throttle;
- count the microstates of a simple system, and use the distribution of the speeds of molecules.

## Who this book is for

The book is for students in the second year of university, after a course of mechanics with calculus. It is also for adults who learn on their own and want to know how engines, fridges and batteries work. It comes after M1 Mechanics. T2 Statistical Mechanics, A2 Stars, and B2 Energy and Environmental Physics start from it.

You need M1: work (@sec:work), kinetic energy (@sec:kinetic-energy), the conservation of energy (@sec:conservation-of-energy) and momentum (@sec:impulse-and-momentum). You also need the calculus of one variable, above all the exponential and the logarithm (math3:N1). Chapters 10 to 13 lean on functions of two variables and their partial derivatives (math3:N2), and some sections before them use a few. Chapters 2 and 14 use means and probabilities (math3:P1). Each chapter states the mathematics that it takes from these volumes and shows it on a physics problem. The proofs stay in Math 3.0. The labs use the uncertainties and the straight-line fits of F2 Measurement and Uncertainty.

Take the test @sec:t1-are-you-ready first. It takes about 45 minutes. Each answer names the place that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts, in this order:

1. Opening: a large figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. "Are you ready?": short questions on what the chapter uses.
4. "Predict": a question to answer before you read. The chapter comes back to it.
5. Sections: the laws with the experiments that support them, the models, the derivations step by step, and worked examples. Each section ends with "Check yourself" questions.
6. Lab: a home lab with the kit below. Chapter 13 has a data lab with published measurements instead.
7. Misconceptions: wrong ideas that many students have, and the evidence against them.
8. Summary, with a table of the new symbols.
9. Problems on a ladder of three steps. One star (★) uses one section, two stars (★★) need a choice of method, and three stars (★★★) need an idea. Solutions to ★ and ★★ and hints to ★★★ are at the end of the chapter.
10. Notes: the history of the ideas, the uses today and other books.

Some figures have a moving form on the website of the book. There you can mix hot and cold water, run a Carnot engine or stretch a rubber band, and see the numbers change. The printed book shows one state of each moving figure.

## The labs and the kit

You do thirteen labs at home, with kitchen things and a small kit. @fig:t1-kit-map shows which chapter uses which item. The main instrument is a DS18B20, a temperature probe in a steel tip. It plugs into an Arduino or ESP32 board, which sends a reading to your computer each second. The lab of Chapter 1 says how to connect it, and most later labs use it in the same way. The lab of Chapter 13 needs no kit at all: it reads the measurements that Thomas Andrews published in 1869 (@lab:rgs-andrews).

::: figure fig:t1-kit-map {fig=t1-front-kit-map width=1 alt="A grid with the nineteen items of the kit in rows and the fourteen chapters in columns. A dot marks each chapter that uses an item. The Arduino or ESP32 board and the temperature probes are used in Chapters 1 to 8, 11 and 12, and the board also in Chapter 10. The kettle is used in Chapters 1, 4 to 9 and 12. Chapter 13 has a data lab and uses no item."}
The kit of the book and the chapters that use each item. The board, the probes, the kettle and the scale do most of the work.
:::

The whole kit costs about 130 US dollars in 2026. Three things make half of that: the toy Stirling engine, the energy meter and the infrared thermometer. You can borrow them, or share one kit in a group. If you leave out a lab, its section still gives a set of readings that you can analyse. Those readings are simulated, and the text says so each time.

These are the first labs of the series that work with heat. The rules below hold in every lab, and each home lab adds its own safety box:

- Hot water scalds. Stand a hot jar, mug or pan on a steady table, away from the edge. Keep its cables where no hand or pet can catch them.
- Put cold water into a vessel first, and add the hot water to it. Never put ice into a flask of hot water, because the glass inside may crack.
- Change the temperature of a glass jar by \qty{20}{K} at most in one step. Never move a hot jar straight into ice water.
- Never open a mains device, and never touch the element of a kettle. The energy meter only goes between the wall and the plug of the kettle or the fridge.
- Keep water away from the board, the computer, the multimeter and every plug, and wipe up spilt water at once.
- A closed syringe pushes back. Hold it firmly, point its tip away from people, and let the plunger return slowly.
- Never run a Peltier module without its heat sink in water, and keep it at \qty{5}{V} or less (Chapter 7).
- Never join the two ends of a cell by a bare wire. Use an alkaline cell, never a lithium one (Chapter 10).
- Stretch a rubber band away from your face, and wear glasses (Chapter 11).
- Never heat the toy engine on a flame or a stove (Chapter 6). Never point the laser of an infrared thermometer at an eye (Chapter 5).
- Use steel shot, never lead (Chapter 3). Pick up spilt shot and beads at once: they are easy to slip on, and small children can swallow them.

## Numbers, units and constants

The book uses SI units in every chapter. The constants come from the CODATA 2022 adjustment. Three of them matter most here, and since 2019 all three are exact. They are the Boltzmann constant $k_\mathrm{B} = \const{k_B}$, the Avogadro constant $N_\mathrm{A} = \const{N_A}$, and their product, the molar gas constant $R = \const{R}$.

The density, the heat capacity and the latent heat of a material are not constants. They change with the temperature and the pressure, so each value holds for one state. @sec:t1-water-and-air at the back gives the values for water and air, with their sources and how well they are known. Most values for fluids come from the NIST Chemistry WebBook [@lemmon2026].

## Notation

Thermal physics is short of letters, and other books give some of the same letters another sign. These choices hold in every chapter:

- $T$ is always a temperature in kelvins, and $\theta = T - \qty{273.15}{K}$ is the same temperature in °C (@eq:tem-celsius). A formula takes $T$. A difference of temperature is in kelvins.
- $Q$ is the heat into a system and $W$ is the work done on it, so the first law is $\Delta U = Q + W$. Many books on engines write $\Delta U = Q - W$, where $W$ is the work done by the system.
- In a cycle, $Q_\mathrm{h}$, $Q_\mathrm{c}$ and $W_\mathrm{out}$ are positive numbers, and the arrows of the diagram show their directions.
- $U$ is the internal energy. M1 used $U$ for the potential energy, which this book writes $E_\mathrm{p}$.
- $\mathrm{d}U$ is a small change of a quantity that belongs to the state. $\delta Q$ and $\delta W$ are small amounts of heat and work, which belong to the path.
- A $p$-$V$ diagram has the volume across and the pressure up. The isotherms are thin and grey, and the adiabats are dashed.

## The three parts

Part I, Chapters 1 to 5, asks what temperature is and follows energy as heat and work. It ends with the first law, the heat capacities, the latent heats and the three ways in which heat travels. Part II, Chapters 6 to 9, asks how much work heat can give. It goes from engines to the second law and from there to the entropy. Then it runs the engines backward as fridges and heat pumps. Part III, Chapters 10 to 14, puts the two laws to use on batteries, rubber bands, boiling water and real gases. Its last chapter looks behind the laws and finds the entropy in a count of molecules.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference. M1 is the home of work and energy, and this book does not derive them again. Newton's law of cooling is at home in F3 Mathematical Methods for Physics I, and Chapter 5 tests it on a mug of tea. The black body and the law of Stefan and Boltzmann belong to Q1 Modern Physics. Q1 also gives the reason for the law of Dulong and Petit. B1 Physics of Everyday Things boils and cooks with the ideas of Chapters 4, 5 and 12. This book is the home of the temperature scales, the ideal gas and the two laws. It is also the home of the entropy, the free energies and the Maxwell relations. T2 Statistical Mechanics carries the count of Chapter 14 much further.

## Reading paths

You can read the book in order, or take one of three shorter paths.

- The short path, from the thermometer to the meaning of entropy: Chapters 1 to 4, 6 to 8 and 14. Read @der:mxr-chain of Chapter 11 before the section of Chapter 14 that uses it.
- The path for engineers, on heat flow, engines, fridges and steam: Chapters 1 to 9 and 12. Read @sec:fre-gibbs of Chapter 10 before Chapter 12.
- The path for chemistry, on energy, entropy and the balance of phases: Chapters 1 to 4, 8, 10 and 12. Read @sec:eng-carnot and @sec:sdl-statements before Chapter 8.

The milestone of the book has two labs. In @lab:ent-ice-fusion you measure the entropy that ice gains as it melts, with a scale and one thermometer. In @lab:eng-stirling you run a toy engine on a mug of hot water and compare it with the Carnot limit. @sec:t1-milestone-check puts the two together.
