---
title: The Buckingham pi theorem
---

::: figure fig:bpi-opening {fig=f1-05-opening width=1}
Four frames of the fireball of the first atomic explosion, the Trinity test of 1945, drawn to one scale from the radii and times that G. I. Taylor measured on its photographs. Find how much the radius grows while the time grows 250 times.
:::

In July 1945 the first atomic bomb exploded in the desert of New Mexico, in the Trinity test. Its energy was secret. After the war, photographs of the fireball were published, each with a scale of length and the time after the explosion. G. I. Taylor measured the radius of the fireball on them [@taylor1950b]. From the radius, the time and the density of the air, and one page of dimensional analysis, he found the energy. How did he do it?

Chapter 4 wrote a law as a product of powers and found the powers from the dimensions. That works when the list has as many quantities as the equations can fix. Most lists have more. The drag on a ball depends on its size, its speed, the density of the air and the viscosity of the air: five quantities in all. Then the method of Chapter 4 leaves a free function, and this chapter gives the rule for it. You group the quantities into products with no dimension. The law is a relation between these products, and the pi theorem counts them. Taylor's problem has one such product with the energy in it, and that product gives the energy.

This chapter uses the rule of homogeneity of Chapter 3 and Rayleigh's method of Chapter 4. Chapter 6 uses the groups to build models, and Chapter 10 finds the full solution of the blast wave. Math 3.0 gives the rank of a matrix, the null space and the rank-nullity theorem in math3:A1, Chapters 4 to 6, and the logarithm of a product of powers in math3:N1.

## Goals

After this chapter you can:

- form the dimensionless groups of a problem, and write any law of the problem as a relation between them;
- write the dimension matrix of a problem, find its rank, and count the groups with the pi theorem, $k = n - r$;
- state the pi theorem with its conditions, and say why the groups of a problem are not unique;
- estimate the energy of the Trinity test from Taylor's radii and times, and compare it with the published yields;
- measure the drain time of a bottle through holes of four sizes, and find the exponent of the diameter of the hole.

## Are you ready?

This chapter uses dimensions, linear equations and the rank of a small matrix. Try the questions. If an answer is wrong, read @sec:dan-rayleigh again, and the part of math3:A1 on the rank of a matrix.

::: check chk:bpi-ready
1. Write the dimension of a viscosity, $\eta$, from $F = \eta A v/y$, where $F$ is a force, $A$ an area, $v$ a speed and $y$ a length.
2. Find the rank of the matrix with the rows $(1, 2, 3)$ and $(2, 4, 6)$.
3. Write $\log(a^{2} b^{-3})$ as a sum of logarithms.
:::

## Predict

In the frames of Taylor, the front of the fireball is at 25 m from the centre at 0.38 ms. At what time is it at 50 m: at 0.76 ms, at 1.5 ms, at 2 ms or at 3 ms? Write your guess. @sec:bpi-trinity gives the answer.
