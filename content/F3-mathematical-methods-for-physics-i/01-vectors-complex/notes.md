---
title: Notes
---

## History

::: note {for=history}
Newton added two forces by the parallelogram rule in the *Principia* of 1687, but for two centuries physicists wrote each vector as three separate equations, one for each axis. The complex plane came first. Caspar Wessel, a Norwegian surveyor, read a paper to the Danish Academy in 1797, printed in 1799, that adds directed lines head to tail and multiplies them by adding their angles [@wessel1799]. Few people read it, and Argand in 1806 and Gauss in 1831 found the same picture again. Euler had already written $e^{i\varphi} = \cos\varphi + i\sin\varphi$ in 1748 [@euler1748]. In 1843 Hamilton looked for numbers that do for space what complex numbers do for the plane, and found the quaternions, with four parts. The product of two quaternions with no real part has a real part, minus the dot product, and a vector part, the cross product. In the 1880s Gibbs at Yale and Heaviside in England split the two products apart and dropped the rest of the quaternions. The book of Gibbs's lectures by his student Wilson, in 1901, gave the notation of this chapter, with the dot and the cross [@wilson1901]. Crowe tells the whole story [@crowe1967]. Steinmetz brought the complex amplitude into the design of alternating-current circuits in 1893 [@steinmetz1894], and engineers have used it since.
:::

## Where it goes

Every chapter of this volume uses vectors. Chapter 2 gives the series of $e^x$, $\cos x$ and $\sin x$, and with them a second way to Euler's formula. Chapter 5 turns a hill into a field and defines the gradient, a vector made of three derivatives. Chapter 6 adds the divergence, a dot product with the operator $\nabla$, and the curl, a cross product with it. Chapters 7 and 8 use the dot product for the flux through a surface and the work along a path, and Chapter 9 writes vectors in polar and spherical axes. Chapter 10 writes a set of vectors as the columns of a matrix, and the determinant of three columns is the triple product of @sec:vec-three-dimensions. Chapters 13 and 14 use the complex representation for resonance and for the sum of many oscillations. Outside this volume, M2 uses the turning arrow for damped and driven oscillators and for waves, and E1 uses the cross product for the magnetic force and the complex amplitude for circuits.

## Rotations in space

@sec:vec-complex turns vectors in the plane by multiplication with $e^{i\varphi}$. In space a turn needs an axis as well as an angle, and turns about different axes do not commute, so no single number can do the job. One tool is a matrix of three rows and three columns, as in Chapter 10. Another is the quaternion of Hamilton: a turn by $\varphi$ about the unit vector $\hat{\mathbf{n}}$ is the product $q\mathbf{v}\bar{q}$, with $q = \cos(\varphi/2) + \sin(\varphi/2)\,\hat{\mathbf{n}}$. Programs for games, robots and phones use quaternions, because four numbers store a turn and a product of two quaternions gives two turns in a row. The phone itself uses them: the system of a phone gives its orientation to apps as a quaternion, computed from the accelerometer, the gyroscope and the magnetometer.

## Other books

Feynman, Leighton and Sands [@feynman1963, Chapter 11] introduce vectors from the symmetry of physical laws under a turn of the axes, and [@feynman1963, Chapter 22] gives Euler's formula as "our jewel". Crowe [@crowe1967] is the history of vector analysis. Wilson [@wilson1901] is still a good first course in vectors, more than a century later. Staacks and his colleagues [@staacks2018] describe phyphox, the app of the lab.
