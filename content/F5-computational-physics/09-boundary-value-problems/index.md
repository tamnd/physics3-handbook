---
title: Boundary-value and eigenvalue problems
---

::: figure fig:bvp-opening {fig=f5-09-opening width=1}
An electron in a quantum well of In$_{0.16}$Ga$_{0.84}$N, 3 nm wide, between layers of GaN. The model well is 0.5 eV deep and the effective mass is 0.18 $m_\mathrm{e}$. The levels come from a grid of 3999 points from $-10$ to 10 nm. (a) The potential energy in a field of 1.2 MV/cm, which tilts the floor of the well by 0.36 eV. The two bound levels lie at $-0.406$ and $-0.095$ eV. Each wave function is drawn about its own level, in arbitrary units. (b) The two levels against the field, from 0 to 2 MV/cm. The lower level falls from $-0.390$ to $-0.433$ eV, and the upper one rises from $-0.105$ to $-0.082$ eV.
:::

A blue LED makes its light in a layer only a few nanometres thick. In 1995 Shuji Nakamura and his group at Nichia described blue and violet LEDs built around a single thin layer of InGaN, an alloy of indium nitride and gallium nitride, between thicker layers of other nitrides [@nakamura1995]. The blue one gave 4.8 mW of light at 450 nm from a current of 20 mA. Such LEDs, behind a yellow phosphor, make the light of most white LED lamps today.

The thin layer is a quantum well. An electron that travels through the crystal has less energy in the InGaN than in the GaN around it, so the layer traps it. A hole, the empty place an electron leaves, is trapped there too. When an electron falls into a hole, the photon carries the band gap of the layer plus the levels of the electron and the hole in their wells. So the levels help to set the colour of the lamp.

For a square well, Chapter 3 found the levels from the matching condition @eq:rts-well. But the layer of an LED is not square. InGaN does not fit the GaN below it: its atoms are about 2 percent farther apart, so the layer grows squeezed. A squeezed nitride crystal is charged on its two faces, and a strong electric field runs across the layer. Takeuchi and his coworkers measured about 1.2 MV/cm in wells of In$_{0.16}$Ga$_{0.84}$N [@takeuchi1998]. Over 3 nm that field lifts the potential energy of an electron by 0.36 eV from one side of the well to the other. The model of this chapter keeps the field inside the layer: the floor of the well tilts about its middle at $-0.5$ eV, and the GaN on either side stays flat at 0. Panel (a) of @fig:bvp-opening shows the tilted well.

Inside a tilted well the wave function is no longer a sine. The matching condition becomes an equation in special functions, and a small change of the shape, a graded edge or a second layer, takes even that away. A computer does not need the formula. It can solve the Schrödinger equation itself,
$$ -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V(x)\,\psi = E\,\psi , $$ {#eq:bvp-schrodinger}
with $\psi$ falling to zero far from the well. Here $\psi$ is the wave function, $V$ the potential energy and $E$ the energy. The band parameters collected by Vurgaftman and Meyer give a depth near 0.5 eV and an effective mass near 0.18 $m_\mathrm{e}$ for this alloy [@vurgaftman2003]. With them the program of this chapter finds two bound levels, at $-0.390$ and $-0.105$ eV without the field. In the field of 1.2 MV/cm the lower level falls by 17 meV, as panel (b) shows. The field pushes the electron to the low side of the well, and pushes the hole the other way. So the light moves to the red. The electron's share by itself would move light of 450 nm by about 3 nm. Takeuchi's group found the field by working against it. A reverse voltage across the diode cancels part of the field in the layer, the light moves back toward the blue, and the shift against the voltage gives the field.

The Schrödinger equation is not an initial-value problem like those of Chapter 6. Nobody gives $\psi$ and its slope at one point. Instead the equation gives one condition at each end, and a number, the energy, that must be found with the solution. So the chapter asks: what are the energy levels of an electron in a well that has no formula?

@sec:bvp-shooting aims a solution from one end and corrects the aim until it hits the other end, for a cable between two towers and then for the energy of a box and of a harmonic well. @sec:bvp-differences writes the equation on a grid as a tridiagonal linear system, for a cooling fin, and measures how its error falls with the step. @sec:bvp-eigen turns the Schrödinger equation into the eigenvalue problem of a tridiagonal matrix, finds its eigenvalues by counting, and computes the levels of @fig:bvp-opening. @sec:bvp-wells tries the program on three wells, a square, a harmonic and a quartic one, and learns from them how the error depends on the wave function and on a jump in the potential. @sec:bvp-beam finds the tones of a vibrating ruler, an eigenvalue problem of fourth order, with two shots and a determinant, and @sec:bvp-ruler-lab measures those tones with a phone.

## Goals

After this chapter you can:

- tell a boundary-value problem from an initial-value problem, and an eigenvalue problem from both;
- solve a boundary-value problem by shooting, with Runge-Kutta steps and the secant method;
- find the levels of a well by shooting on the energy, even where the solution grows without bound;
- write a boundary-value problem as a tridiagonal system by central differences, with a ghost point for a condition on the slope;
- check that the error falls as $h^2$, and say why a step that is too small makes it grow again;
- turn the eigenvalue problem of a differential equation into one of a symmetric tridiagonal matrix;
- say which eigenvalues of the matrix you can trust, from the number of points per wavelength;
- count the eigenvalues below a number from the signs of the pivots, and find any one of them by bisection;
- explain why a jump in the potential makes the grid error fall only as $h$, and restore the order $h^2$;
- estimate the grid error of a level from its wave function, and remove most of it with Richardson's step;
- find the modes of a beam, a problem of fourth order, from two shots and a determinant;
- fit a law with an unknown offset to measured tones, and read a trend in the misses.

## Are you ready?

This chapter uses the secant method of Chapter 3 (@sec:rts-secant), the second difference of Chapter 4 (@sec:drv-differences), the Runge-Kutta method of Chapter 6 (@sec:ode-runge-kutta), and the tridiagonal solver and the eigenvalues of Chapter 8 (@sec:lin-lu, @sec:lin-eigen). Try the questions.

::: check chk:bvp-ready
1. Write $y'' = -y$ as two equations of first order.
2. Find the second difference of $f(x) = x^3$ at $x = 1$ with the step $h = 0.1$. Compare it with $f''(1)$.
3. Take one step of the secant method for $f(s) = s^2 - 2$ from $s_0 = 1$ and $s_1 = 2$.
4. Find the eigenvalues of the matrix with the rows $(2, -1)$ and $(-1, 2)$.
:::

## Predict

Before you read on, write down your answers. (1) A box is put on a grid of 10 points, and the matrix gives 10 eigenvalues. How many of them lie within 10 percent of the true levels: all 10, about 5, or about 3? (2) Halve the step of the grid. Does the error of the lowest level fall by a factor of 2, 4 or 16? (3) A shot for the harmonic well grows to a million at the far end unless the energy is right. Can shooting still find the level to nine digits? @sec:bvp-shooting and @sec:bvp-eigen give the answers, and @exr:bvp-predict-check asks you to check yours.
