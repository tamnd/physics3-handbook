---
title: Notes
---

## History

Aristotle taught that a body moves only while a mover acts on it, and that a thrown stone goes on because the air pushes it. In the fourteenth century Jean Buridan replaced the push of the air by an "impetus" that the thrower puts into the stone and that dies away. Galileo, in the *Two New Sciences* of 1638, saw that a ball on a level plane with no obstacle keeps its speed [@galilei1914, Fourth Day]. Descartes stated the law of inertia for straight lines in 1644. Newton put it first among the three laws of the *Principia* in 1687 [@newton1999]. @fig:newton-principia-laws shows the laws in the words of the first edition.

::: figure fig:newton-principia-laws {fig=m1-03-newton-principia-laws width=1 alt="The three laws of motion in the Latin of the Principia of 1687, Lex I, Lex II and Lex III, each with an English translation under it."}
The three laws in the Latin of the *Principia* (1687), with a plain English translation of each. Newton's "change of motion" is our change of momentum, and his "motive force" acts for a time, so Law II is close to $\Delta\mathbf{p} = \mathbf{F}\,\Delta t$.
:::

::: note {for=history}
Newton did not use the equation $\mathbf{F} = m\mathbf{a}$. He wrote in words and in geometry. Leonhard Euler wrote the second law as differential equations in components in 1750, and that is the form of this chapter.
:::

Newton tested the third law himself. In the Scholium after the laws he describes collisions of balls that hang on strings 10 feet long. He also describes a lodestone and a piece of iron that float together on water and do not move off [@newton1999, Scholium to the laws]. In 1927 Furusawa, Hill and Parkinson timed sprinters with coils of wire along the track and a magnet on the runner. They found that the speed rises as $V(1 - e^{-t/k})$, the model that @sec:equations-of-motion fits to the race of 2009 [@furusawa1927].

The kilogram of 1889 was a cylinder of platinum and iridium, the International Prototype. The redefinition of 2019 fixed the Planck constant, and two methods now realise the kilogram: the Kibble balance and the count of atoms in a sphere of silicon 28 [@bipm2019; @robinson2016].

## Uses today

- Every program that moves a body on a screen, from a video game to the simulation of a crash, solves the second law step by step. @sec:equations-of-motion shows the simplest such method.
- A phone has an accelerometer, a small mass on springs. It measures the force that the case must exert on the mass, and the second law turns this force into an acceleration. Chapter 13 explains why such a sensor reads zero in free fall.
- Coaches and sports scientists fit models like @mod:sprinter to the split times of races, to compare the start and the top speed of runners [@graubner2011].
- Engineers size the brakes of cars, lifts and trains from $\mathbf{F}_\text{net} = m\mathbf{a}$, as in @ex:car-braking.

## Where it goes

The second law asks for the forces, and it does not say what they are. Chapter 4 finds the ones that go into $\mathbf{F}_\text{net}$ in daily life: weight, the normal force, friction, springs, tension and drag. Then the same law gives two shortcuts. Chapter 5 adds it over time and the third law over a pair, and finds that momentum is conserved. Chapter 6 adds it over distance, as @eq:force-of-x began to do, and finds the work and the kinetic energy. Chapters 8 and 9 write the laws for a body that turns. Chapter 11 adds the law of gravitation, and Chapter 12 solves the equation of motion of a planet. Chapter 13 returns to the frames that are not inertial, and measures the turning of the Earth. The Euler method of @sec:equations-of-motion comes back in each chapter that solves an equation of motion by computer.

## Other books

- Kleppner and Kolenkow treat the laws and the inertial frames with care, at a level a little above this chapter [@kleppner2014, Chapter 2].
- Feynman's lectures read the second law as a program for prediction, and solve it step by step with a table of numbers [@feynman1963, Chapter 9].
- Morin has many good problems on free-body diagrams and connected bodies [@morin2008, Chapter 3].
- French gives a long account of force, mass and the inertial frames, with their history [@french1971].

## Talk about it

1. A passenger says: "When the bus brakes, a force throws me forward." Which body exerts this force? Give a better account in the frame of the ground.
2. Is the first law a special case of the second law? Give one reason for yes and one for no.
3. Before 2019, how could a lab know that the kilogram itself had not changed? What does a definition from a constant of nature give that a metal cylinder cannot?
