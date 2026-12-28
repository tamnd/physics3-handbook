---
title: Hamiltonian integrators
---

::: figure fig:ham-opening {fig=f5-07-opening width=1}
The Earth about a fixed Sun, started at perihelion with the eccentricity 0.0167 and followed with 32 steps a year. RK4 takes four forces a step and the leapfrog one. (a) The semi-major axis $a$, computed from the energy, against time on a logarithmic scale. The RK4 orbit shrinks until it collapses in the 2140s, where its curve ends. The leapfrog orbit keeps $a$ within 0.1 percent of 1 au. (b) The largest size of $E/E_0 - 1$ in each year, on logarithmic scales. The error of RK4 grows in proportion to time. The error of the leapfrog stays below $10^{-3}$.
:::

In 1989 Jacques Laskar followed the eight planets over 200 million years [@laskar1989]. He found their motion chaotic. Two Solar Systems that start almost alike drift apart by the factor $e$ about every 5 million years. Twenty years later he and Mickaël Gastineau followed 2501 Solar Systems for 5 billion years each [@laskar2009]. The starting orbits of Mercury differed by steps of 0.38 mm. In about 1 percent of the runs, Mercury's orbit became so eccentric that it could collide with Venus or the Sun.

A run of 5 billion years follows the Earth for 5 billion orbits, and Mercury for 20 billion. A method that loses a millionth of the energy on each orbit has lost all of it long before the end. Laskar and Gastineau used a step built for such runs. Its error in the energy stays bounded instead of growing with the run.

The chapter compares two such steps on the Earth, with a fixed Sun and no other planets. RK4, the method of order 4 from Chapter 6 (@sec:ode-runge-kutta), takes 32 steps a year. That is 128 forces a year. The leapfrog takes 32 steps of the same length, at one force a step. It is a method of order 2, and it has none of the care of RK4 for each single step.

@fig:ham-opening shows the result. After 1000 years RK4 has shrunk the orbit to $a = 0.933$ au. The year is shorter there, so each orbit has fewer steps and the loss speeds up. In the 2140s the orbit collapses, and a close pass by the Sun throws the Earth onto a long ellipse. In 2169 a second pass throws it out of the Solar System. The leapfrog, with a quarter of the work, keeps the Earth within 0.1 percent of 1 au for 100,000 years.

So the chapter asks: why does RK4 lose the Earth from its orbit while a simpler method keeps it? The answer is not the size of the error of one step. It lies in what the step does to a whole patch of states. Hamilton's equations, which govern every mechanical system without friction, move a patch of states without changing its area. The leapfrog keeps that area too, and RK4 does not.

@sec:ham-phase-space draws the motion in the plane of position and momentum, and shows that the true motion keeps areas there. @sec:ham-leapfrog builds the leapfrog from kicks and drifts, and computes the matrix of one step. @sec:ham-energy follows the energy over a million periods. It finds a nearby energy that the leapfrog keeps almost exactly, the shadow Hamiltonian. @sec:ham-orbits returns to the orbit of the Earth, measures the turn of a computed perihelion, and tries a step that changes along the orbit. @sec:ham-reversal runs the leapfrog backwards and makes a test of it. In @sec:ham-pendulum-lab a phone swung from 90 degrees tests the leapfrog against its period. The chapter closes with four wrong ideas about long runs.

## Goals

After this chapter you can:

- write the motion of a system without friction as Hamilton's equations, and draw it in phase space;
- state Liouville's theorem, and test whether a step keeps area by the determinant of its matrix;
- build the leapfrog from kicks and drifts, in its three equal forms, and give its order and its cost;
- compute the matrix of one step of a method on the oscillator, and find from it the largest stable step;
- tell a drift of the energy from a bounded error, and predict each over a long run;
- find the shadow Hamiltonian of the leapfrog on the oscillator, and state when a shadow exists for other systems;
- measure the turn of the perihelion of a computed orbit, and choose the step that keeps it below a limit;
- test a code by running it forward and back, and explain why a step chosen from the state breaks the test;
- find the period and the amplitude of a large swing from the record of a gyroscope, and compare them with the leapfrog.

## Are you ready?

This chapter uses RK4 and Euler's method from Chapter 6 (@sec:ode-first-order and @sec:ode-runge-kutta). It also uses the energy of a spring, the area of a parallelogram as a determinant, and the energy of a Kepler orbit. Try the questions.

::: check chk:ham-ready
1. The oscillator $\ddot q = -q$ starts at $q = 1$ with $\dot q = 0$. What is its energy $(\dot q^2 + q^2)/2$? What curve does the point $(q, \dot q)$ trace?
2. Take one Euler step of the same oscillator with $h = 0.1$. By what factor does $q^2 + \dot q^2$ change?
3. The vectors $(1, -0.5)$ and $(0.5, 1)$ span a parallelogram. What is its area?
4. A planet moves on an orbit with the semi-major axis $a = 1$ au about the Sun, with $GM = 4\pi^2\ \mathrm{au^3/yr^2}$. Its energy per unit mass is $E = -GM/(2a)$. What is $E$?
:::

## Predict

Before you read on, write down your answers. (1) Euler's method follows the oscillator for one period in 64 steps. Does the energy at the end come out about the same, 10 percent larger or 85 percent larger? (2) RK4 follows the oscillator for a million periods, with 64 steps a period. What part of the energy is left: nearly all of it, about half, or nearly none? (3) The leapfrog does the same. Does its energy stay within 0.3 percent, drift by 10 percent, or run away? (4) The true motion of a pendulum carries a small disk of states in the plane of $q$ and $p$. The disk is stretched and bent. Does its area grow, shrink or stay the same? @sec:ham-phase-space, @sec:ham-leapfrog and @sec:ham-energy give the answers, and @exr:ham-predict-check asks you to check yours.
