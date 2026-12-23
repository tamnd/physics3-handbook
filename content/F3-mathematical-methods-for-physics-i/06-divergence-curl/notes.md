---
title: Notes
---

## History

::: note {for=history}
The idea of the curl came from the turning of fluids. In 1858 Hermann Helmholtz split the motion of a small parcel of a fluid into a shift, a stretch and a turn. He found that the parcel turns at half of what we now call the curl of the velocity. He also showed that in a fluid without friction the lines of this turning move with the fluid [@helmholtz1858]. The name curl came from James Clerk Maxwell. In a talk to the London Mathematical Society on 9 March 1871 he named three operations on a vector field: the slope, which is the gradient, the convergence, which is minus the divergence of today, and the curl. He stated that a slope has no curl and that a curl has no convergence, the two zeros of @sec:dvc-identities [@maxwell1871]. Maxwell wrote in the language of quaternions. In the 1880s Josiah Willard Gibbs and Oliver Heaviside cut it down to the vector analysis of this book, with the dot and the cross of $\nabla \cdot \mathbf{v}$ and $\nabla \times \mathbf{v}$. Crowe tells the story [@crowe1967].
:::

## Where it goes

Chapter 7 sums a field along a path of any size and through a surface of any size: the circulation round a large loop and the flux through a large surface. Chapter 8 joins them to this chapter. By the theorem of Gauss, the flux out of a closed surface is the sum of the divergence over the volume inside. By the theorem of Stokes, the circulation round a loop is the flux of the curl through a surface that it bounds. Both come from stacking the small boxes and the small loops of @sec:dvc-sources and @sec:dvc-turning. In the same chapter you measure the flux of the field of a magnet through a closed box with the phone. Chapter 9 writes the divergence, the curl and the Laplacian in polar, cylindrical and spherical coordinates, where the fields of a planet, a wire and a dipole take one line each. Outside this volume, E1 writes the laws of the electric and the magnetic field as statements about their divergence and their curl. A course on fluids, or on the ocean and the air, follows the vorticity $\zeta$ as the flow carries, stretches and tilts it.

## Vorticity on a turning Earth

@ex:dvc-eddy compares the curl of an eddy with $f = 2\Omega\sin\varphi$. Seen from space, the water of the eddy turns with the Earth as well as round the eddy, so the vertical component of its curl is $\zeta + f$, the absolute vorticity. For a column of water without friction, the ratio of the absolute vorticity to the height of the column stays the same. Suppose that a column keeps its height and moves north, where $f$ is larger. Then it must lose relative vorticity and turn more clockwise. This rule, the conservation of potential vorticity, steers the eddies and the large currents of the oceans, and a course on the ocean derives it.

## Other books

Boas [@boas2006, Chapter 6] defines the divergence and the curl from the components and works many problems, with the identities in a table. Schey [@schey2005] works with the electric field. He builds the two derivatives from its flux through a small surface and its circulation round a small loop, as this chapter does with a flow. Feynman, Leighton and Sands [@feynman1964, Chapters 2 and 3] explain the divergence and the curl with fields of physics, and return to the curl of a fluid in the chapters on flow at the end of the volume. Purcell and Morin [@purcell2013, Chapter 2] and Griffiths [@griffiths2017, Chapter 1] give the operators as they are used in electricity and magnetism, with the field of a wire and of a dipole. The model behind the ocean currents of @sec:dvc-grids is described by Bonjean and Lagerloef [@bonjean2002].
