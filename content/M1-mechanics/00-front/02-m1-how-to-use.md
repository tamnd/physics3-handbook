---
title: How to use this book
---

The volume has thirteen chapters in four parts: motion and its laws, the conservation laws, rotation, and gravitation with accelerated frames. Most chapters use the chapter before them, and some use earlier ones too. @fig:m1-chapter-graph shows which chapter uses which, and three paths through the volume.

::: figure fig:m1-chapter-graph {fig=m1-00-chapter-graph width=1.0}
The thirteen chapters in four parts. Each chapter uses the chapter before it, apart from Chapters 8, 11 and 13. An arc on the left joins a chapter to a later chapter that also uses it. The three columns on the right are three reading paths: the core, the shortest way to Kepler's laws, and a course of one term. A full dot is a chapter to read. A ring is a chapter to read in part (Section 8.4 and Sections 9.1 and 9.2 on the way to Kepler) or as extra reading.
:::

## Three paths

- The core, for every reader: Chapters 1 to 6, 8, 9 and 11. Later volumes of physics assume all of it.
- The shortest way to Kepler's laws: Chapters 1 to 3, 5 and 6, Section 8.4 (torque), Sections 9.1 and 9.2, and Chapters 11 and 12. The parts of Chapters 5 and 6 that use friction and springs can wait.
- A course of one term: Chapters 1 to 9 and 11, with Chapters 10, 12 and 13 as extra reading.

If you go on to M2 Oscillations and Waves, read Section 6.5 on energy diagrams and small oscillations with the core.

## How a chapter goes

Each chapter has the same parts, in the same order. @fig:m1-chapter-anatomy shows how a chapter of 34 pages shares its pages.

::: figure fig:m1-chapter-anatomy {fig=m1-00-chapter-anatomy width=1.0}
The parts of a chapter of 34 pages. The sections take 19 pages. The opening, the lab, the misconceptions, the summary, the problems, the solutions and the notes take the other 15.
:::

1. The opening. A thing you can see or measure, with a figure, and the question that the chapter answers. Then the goals of the chapter, a short test of what the chapter needs, and a prediction for you to write down. The chapter comes back to your prediction.
2. The sections. Each section has one idea. It goes from what we see to a model, from the model to its mathematics, then to a worked example with numbers and units. Then it tests the model against data and states where the model fails. Short questions to check yourself end each section, with the answers at the end of the chapter.
3. The lab. A home lab with your phone, or a data lab with the data of a real experiment, or both.
4. The misconceptions. The wrong ideas that many readers bring to the subject, each with the evidence that settles it.
5. The summary. The main results, each with its equation, its units and its limits, and the table of the symbols of the chapter.
6. The problems, with answers, solutions and hints.
7. The notes. The history of the ideas, where they are used today, other books, and questions to talk about with friends.

## The blocks of the text

The text puts each statement in a block with a name and a number, as Law 11.1 or Example 12.4. The blocks of one chapter share one counter.

- A law states what experiments show, and names the evidence.
- A model states its assumptions in a list. A later section or a lab tests it.
- A definition gives a symbol and its SI unit.
- A derivation goes from laws and models to a result, step by step.
- An example solves a problem with numbers and units. It gives its inputs, so that you can compute the result again.
- An estimate finds a number to within a factor of about 3, with round inputs.
- An experiment describes a measurement that someone made, with its source.

A misconception box names a wrong idea and the evidence against it. A check box asks a short question; its answer is at the end of the chapter. A note for history tells who found a result and how.

## Problems

Each chapter has at least 15 problems on three steps:

- ★ uses one section directly.
- ★★ needs a choice of method, or two sections together.
- ★★★ needs an idea of your own. Many have a hint.

A problem is also of one of five kinds: an estimate, a derivation, a computation, a problem with real data, or a problem from the world with no numbers given. Every problem has an answer. The problems with one star and with two stars also have a full solution, and the problems with three stars have a hint.

## Labs and safety

A home lab needs only a phone and things from home (@sec:m1-kit). A data lab gives you the data of a real experiment, such as the Apollo 15 hammer and feather, the 29 values of Cavendish, or the orbit of Mars. Each lab has a goal, a list of things, a method, an analysis with uncertainty, and a comparison with an accepted value. @sec:m1-constants gives the rules for numbers and for uncertainty.

Each home lab has a safety box. Read it before you start. The hazards of these labs are a phone that falls, a body that turns, a rubber band that snaps, and a lift. No lab uses mains power, heat, pressure or a laser.

## Programs

Some sections solve a problem with a short program in the language Go. The program is in the folder `examples/M1` or `sims/M1` of the source of the book, with a test that compares it with a known solution. The text prints the part of the program that matters and the result. You can run the program, change a number, and see what happens.

## Moving figures

On the website, some figures move. You can change a speed, an angle or a mass, and the figure draws the new motion. The same Go program as in the text computes it. In the PDF and in the EPUB the figure is still, and its caption says what the moving version shows.

## Lean boxes

Some statements carry a box with the name "In Lean". Lean is a program that checks each step of a proof. The box gives the name of the statement in Lean and its form there. You can skip these boxes. The physics of the volume does not depend on them.

## Notation in short

- Vectors are bold and upright, as $\mathbf{F}$. The size of a vector is the same letter in italic: $v = \lvert\mathbf{v}\rvert$. A unit vector has a hat, as $\hat{\mathbf{x}}$.
- A dot over a symbol is a derivative with respect to time: $\dot{x} = \mathrm{d}x/\mathrm{d}t$.
- $\Delta Q$ is always the final value of $Q$ minus the initial value.
- In one dimension the axis is $x$. In a vertical plane the axis $y$ points up, so $a_y = -g$ in free fall. In space the axis $z$ points up.
- $S$ is an inertial frame. $S'$ is a frame that moves or turns relative to $S$, and a prime marks a quantity measured in $S'$.
- Numbers have SI units, with a space between the number and the unit: 9.81 m/s².

The back matter has the full table of the symbols, with their units and the chapter where each one starts.

## Other books

Four books cover the same ground and are good to read beside this one. Kleppner and Kolenkow [@kleppner2014] has harder problems. Morin [@morin2008] has many problems with full solutions. French [@french1971] gives more history and more experiments. Feynman, Leighton and Sands [@feynman1963] gives another view of the same physics.
