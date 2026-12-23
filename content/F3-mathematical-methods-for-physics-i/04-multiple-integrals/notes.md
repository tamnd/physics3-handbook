---
title: Notes
---

## History

::: note {for=history}
Cavalieri made the comparison of slices a rule in 1635: two solids whose slices at every height have equal areas have equal volumes [@cavalieri1635]. @exr:mul-two-cylinders uses the same idea. Newton proved in the Principia that a uniform shell attracts a body outside it as if all its mass were at the centre, and a body inside it not at all [@newton1687, Book I, Propositions 71 and 70]. That is the result of @exr:mul-shell-potential. Euler named the moment of inertia in 1765 and built his theory of the turning rigid body on it [@euler1765]. Jacobi studied the determinant of the partial derivatives in 1841 [@jacobi1841]. The inside of the Earth came last: in 1981 Dziewonski and Anderson fitted one profile to the waves, to the ringing of the whole Earth, and to its mass and moment of inertia [@dziewonski1981].
:::

## Where it goes

This chapter added a density over a region. Chapter 5 asks a different question: how does a quantity change from place to place? The answer is the gradient. Chapter 7 adds over curves and surfaces, with the elements $\mathrm{d}\boldsymbol{\ell}$ and $\mathrm{d}\mathbf{A}$. Chapter 8 turns a volume integral of a source into a surface integral of a flux, with the volume elements of this chapter. Chapter 9 gives every system of coordinates whose lines meet at right angles its own three scale factors, whose product is the Jacobian of @sec:mul-jacobian. Chapter 11 finds the principal axes of inertia, the axes about which a body turns without wobbling, as the eigenvectors of a matrix of the integrals of this chapter. Outside this volume, M1 uses the moment of inertia for every turning body. E1 adds charge over volumes and surfaces with the same elements, in Gauss's law.

## Grids, random points and many dimensions

A grid of $n$ points along each axis needs $n^d$ points in $d$ dimensions. In two dimensions a grid of $10^6$ points gave the factor of a disc ten times better than as many random points (@exr:mul-go-disc). In many dimensions the grid loses. The error of random points falls as $1/\sqrt{N}$ whatever the number of dimensions, while a grid with ten points per axis needs $10^{30}$ points for 30 dimensions. A gas of ten atoms has 30 coordinates of position, and its averages are integrals over all of them. That is why statistical physics, the paths of particles through a detector and the pricing of options are computed with random points, the method called Monte Carlo. In two and three dimensions, the grids, the rings and the shells of this chapter are faster.

## Other books

Feynman, Leighton and Sands [@feynman1963, Chapter 19] compute the centre of mass and the moment of inertia of simple bodies, with the parallel-axis rule of @exr:mul-parallel-axis. Kleppner and Kolenkow [@kleppner2014] treat the rolling body, the friction it needs and the rotation about a fixed axis at the level of a first course. Yoder [@yoder1995] gives the mass, the shape, the moments of inertia and the rotation of the Earth and the planets in tables, with the factors $C/(Ma^2)$ that @sec:mul-earth compares with PREM. The report of the World Geodetic System [@nima2000] defines the ellipsoid of @exr:mul-ellipsoid.
