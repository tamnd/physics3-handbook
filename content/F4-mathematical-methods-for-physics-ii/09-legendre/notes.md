---
title: Notes
---

## History

::: note {for=history}
The polynomials came from the shape of the Earth. Newton had argued that a spinning Earth bulges at the equator, and the question was how such a body pulls. Legendre took a solid of revolution and a point outside it. He expanded the pull in powers of the ratio of distances, and the coefficients were the polynomials of @eq:lgd-generating [@legendre1785].
:::

::: note {for=history}
Laplace took the next step in the same years. He dropped the axis of symmetry and wrote the potential outside any body as a sum of patterns that also turn round the axis, the spherical harmonics of the second half of this chapter. The closed form of @eq:lgd-rodrigues came later, in the doctoral thesis of Olinde Rodrigues, printed in 1816 [@rodrigues1816]. Rodrigues later worked as a banker, and in 1840 he published the formula for combining rotations that also carries his name.
:::

## Where it goes

Chapter 10 does for a cylinder what this chapter does for a sphere, with Bessel functions in place of powers of $r$. In Q2 the angular part of the hydrogen atom is a spherical harmonic, and the label $\ell$ of this chapter becomes the quantum number of angular momentum. The dipole and the quadrupole moments describe molecules and nuclei. The multipole expansion also splits the far field of an antenna, and the fast multipole method uses it to sum the forces among millions of charges on a computer.

## Data

The coefficients of the opening come from IGRF-14 [@beggan2026], kept in `data/F4/igrf14` with their source, their licence and a checksum. The field of fair weather, about \qty{100}{V/m} near the ground, is a round value; it changes with the weather and the hour, and it can reverse under a storm cloud. The moment of the magnet of @exr:lgd-magnet-phone, \qty{0.1}{A.m^2}, is that of \qty{0.1}{cm^3} of neodymium magnet, magnetized to about \qty{1e6}{A/m}. A rod \qty{2.5}{cm} long and \qty{2.3}{mm} thick has that volume, and its poles sit about \qty{2}{cm} apart, as part (d) assumes. The field of the Earth in Hanoi, \qty{46}{\mu T}, is rounded from the same model.

## Other books

Boas [@boas2006, Chapters 12 and 13] gives the Legendre polynomials, their generating function and the Laplace equation in a sphere, with many worked problems. Riley, Hobson and Bence [@riley2006, Chapters 18 and 21] treat the Legendre functions and the separation of variables in spherical coordinates. Arfken, Weber and Harris [@arfken2013, Chapter 15] give the Legendre functions in full, with their recurrences and norms. Griffiths [@griffiths2017, Chapter 3] solves the sphere in a uniform field and expands a potential in multipoles at the level of this chapter. Jackson [@jackson1999, Chapters 3 and 4] goes further, to the image in a sphere and the multipoles of any charge. math3:N23 gives the proofs.
