---
title: Preface
---

Newton drew a cannon on a mountain to show that the Moon falls like a stone (@fig:m1-newtons-cannon).

::: figure fig:m1-newtons-cannon {fig=m1-00-newtons-cannon width=1.0}
Newton's cannon. A stone thrown level from a high mountain falls back to the ground. Thrown faster, it lands further around the Earth. At one speed it never lands: it falls around the Earth on a circle. Faster still, it goes out on an ellipse and comes back to the mountain. The mountain is drawn far too high, as Newton drew it. A program computed each path from the law of gravitation and the second law, in small steps of time.
:::

Throw a stone level, and it curves down to the ground. Newton asked what happens when you throw it faster and faster from the top of a mountain. He drew the answer in *A Treatise of the System of the World*, which appeared in 1728, the year after his death. The stone lands further away each time. Near the ground, at about 7.9 km/s, it never lands. It falls toward the Earth all the time, but the ground curves away from it at the same rate. That is an orbit. One law of force and one law of motion describe the stone and the Moon.

This volume follows that idea from the first step to the last. At school you used Newton's laws for constant forces on straight lines, with algebra. Here you write the same laws with vectors, derivatives and integrals. Then a force can change from point to point and from moment to moment, and a path can curve in three dimensions. The second law becomes a differential equation. You solve it by hand when you can, and with a short Go program when you cannot.

The same laws hold over a wide range. @fig:m1-accelerations shows the accelerations that the volume meets, from the Moon that falls toward the Earth to a car that hits a wall. They cover almost five powers of ten. The volume also says where the laws stop: at speeds near $c$, in atoms, and in the strong gravity near neutron stars and black holes. Later volumes take over there.

::: figure fig:m1-accelerations {fig=m1-00-accelerations width=1.0}
The accelerations that this volume meets, on one logarithmic scale. Each mark comes from a chapter. The Moon and the ISS come from Chapters 11 and 12, and the equator from Chapter 13. The lift and the falling stone come from Chapter 1. The salad spinner comes from the lab of Chapter 2, and the crash from the data lab of Chapter 6. The figure program computes each value from its inputs.
:::

## What you can do at the end

- Describe any motion with vectors, derivatives and integrals, and turn the record of a phone sensor into a path with a stated uncertainty.
- Draw a free-body diagram for any body, write Newton's second law as a differential equation, and solve it by hand or with a program.
- Use the conservation of momentum, of energy and of angular momentum, and say when each one holds.
- Treat rotation about a fixed axis, rolling, and the equilibrium of rigid bodies.
- Derive Kepler's three laws from the law of gravitation, and check them against the measured orbits of Mars and of the ISS.
- Work in accelerated and rotating frames, and say where Newtonian mechanics fails.

## The milestone

At the end of Chapter 12 you derive Kepler's three laws from Newton's second law and the law of gravitation. Then you test them on real data. You use the positions of Mars from the Horizons system of the Jet Propulsion Laboratory, and the orbit of the International Space Station from the elements that CelesTrak publishes. Kepler found his laws in the observations of Tycho Brahe, with no theory of force. You get them as results of one force law, and you check them with your own computer.

## What you need

- School physics up to S15 and S17: Newton's laws for constant forces, energy, momentum, circular motion and the school form of the law of gravitation. The test @sec:m1-are-you-ready tells you if you are ready, and which section to read again if you are not.
- Calculus from math3:N1, before this volume or at the same time: derivatives, integrals, Taylor series and the first differential equations. Vectors and the dot and cross products come from math3:S23 and math3:A1. Each section that uses them gives a link.
- A phone with the free app phyphox, and things from home. @sec:m1-kit lists them, with prices.
- A computer with Go, if you want to run the programs. You can read the volume without it: the text prints each result.

## How the volume was made and checked

The plan of the volume fixed the goals, the sections, the labs and the data of each chapter before the writing started. A program draws each figure, and the program checks the numbers in it. Each Go program has a test that compares it with a known solution. Each worked example gives its inputs, so that a program can compute the result again. Many statements are also proved in Lean, a program that checks each step of a proof. A box in the text names the Lean statement, and you can skip these boxes.

A second reader does each home lab with the kit of the volume before the chapter is released. The data of that run go into the repository, so that a reader without the kit can still do the analysis.

The volume will have errors. Please report each one as an issue at github.com/tamnd/physics3-handbook. The list of changes of the volume names each correction.
