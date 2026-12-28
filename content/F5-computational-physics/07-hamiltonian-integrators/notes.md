---
title: Notes
---

## History

::: note {for=history}
The leapfrog is older than the computer. In Book I of the Principia, Proposition 1 derives the law of areas from a body that drifts in straight lines. At equal times it gets a kick towards the centre [@newton1687]. That is a chain of kicks and drifts, and each of its triangles has the same area. Hairer, Lubich and Wanner trace the method from Newton to its modern uses [@hairer2003].
:::

::: note {for=history}
From 1907 Carl Størmer used @eq:ham-stormer and variants of higher order to explain the aurora [@hairer2003]. He followed electrons from the Sun in the magnetic field of the Earth. The computations were done by hand. Loup Verlet used the same rule in 1967 for 864 atoms of a model of liquid argon [@verlet1967]. Molecular dynamics still calls it by his name. Richard Feynman taught it to first-year students in 1961, with the velocities at half steps, for a planet about the Sun [@feynman1963].
:::

::: note {for=history}
Joseph Liouville proved in 1838 that the solutions of certain systems of equations keep volumes, and the theorem about phase space bears his name. Symplectic integrators were built on purpose much later. In 1983 Ronald Ruth wrote down methods of orders 2 and 3 as products of canonical maps [@ruth1983]. He used them to follow particles round accelerators for many turns. Haruo Yoshida composed leapfrog steps of chosen lengths, some of them negative, into symplectic methods of orders 4, 6 and 8 [@yoshida1990].
:::

::: note {for=history}
Why a symplectic method keeps its energy over long times was settled in the 1990s. Giancarlo Benettin and Antonio Giorgilli proved that such a step follows the exact motion of a shadow Hamiltonian [@benettin1994]. The error is exponentially small in $1/h$. Hairer, Lubich and Wanner give the theory of these modified equations, with its conditions [@hairer2006].
:::

::: note {for=history}
The perihelion of Mercury turns a little faster than the pulls of the other planets explain. By the end of the nineteenth century, astronomers had put the excess at about 43 arcseconds a century. In 1915 Albert Einstein derived this turn from general relativity [@einstein1915]. A code that tests the effect must keep its own turn far below it, as @ex:ham-mercury-step shows.
:::

::: note {for=history}
Rounding stops a run of many atoms from coming back to its start. In 1993 Dominique Levesque and Loup Verlet removed the rounding [@levesque1993]. They held the positions as integers and rounded the forces to integers too, so that each step can be undone exactly. Their chaotic gas then returned to its start bit for bit.
:::

## Where it goes

Chapter 14 uses velocity Verlet for the motion of many atoms. There the forces are the costly part, so one force a step decides the method. Volume M3 derives Hamilton's equations from the Lagrangian, and gives the canonical transformations behind symplectic maps. Symplectic methods and their order conditions are treated in math3:C10.

## Other books

Hairer, Lubich and Wanner [@hairer2006] is the standard work on geometric integration, with symplectic methods, splitting, reversibility and the theory of the shadow. Their survey of the Störmer-Verlet method [@hairer2003] covers the same ground for the leapfrog in fifty pages, with its history. Newman [@newman2013] treats the leapfrog and the Verlet method in his Chapter 8, with programs in Python.
