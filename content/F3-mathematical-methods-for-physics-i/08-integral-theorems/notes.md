---
title: Notes
---

## History

::: note {for=history}
Lagrange and Gauss turned volume integrals into surface integrals in special cases, Gauss in 1813 for the attraction of an ellipsoid. Mikhail Ostrogradsky proved the divergence theorem in general in 1826 [@katz1979]. George Green used it in his essay of 1828 on electricity and magnetism [@green1828]. William Thomson, the later Lord Kelvin, wrote the theorem that we call Stokes' theorem in a letter to George Gabriel Stokes in July 1850. Stokes set it as a question of the Smith's Prize examination at Cambridge in 1854, and his name stuck to it [@katz1979]. Maxwell sat that examination. He also added to Ampère's law the term of the changing electric field that @exr:ith-capacitor finds, which made the laws agree with the equation of continuity. His paper of 1865 states the laws with that term [@maxwell1865]. The words divergence and curl came later, from Maxwell and Clifford, and the notation $\nabla\cdot$ and $\nabla\times$ from Gibbs; the symbol $\nabla$ itself goes back to Hamilton [@crowe1967]. No magnetic charge has been found since. A superconducting loop recorded one candidate event in 1982 [@cabrera1982], and no later event has been confirmed, as E1 says in @sec:bsv-differential.
:::

## Where it goes

Chapter 9 writes the divergence and the curl in cylindrical and spherical coordinates. It takes the flux out of a curved box and the circulation round a curved loop, the arguments of @sec:ith-gauss-theorem and @sec:ith-stokes-theorem on other shapes. It also shows that $\nabla^2(1/r) = 0$ away from the origin, the field $\mathbf{r}/r^3$ of @sec:ith-gauss-theorem in another form. Outside this volume, E1 uses Gauss's law, Ampère's law and Faraday's law in both forms. Its Chapter 12 adds the displacement current and writes the four laws of the field together.

## Proofs and Lean

Math 3.0 gives the proofs of the theorems that this chapter shows with boxes and loops. Green's theorem is in math3:N2, Chapter 13, and Stokes' theorem and the divergence theorem in space are in math3:N2, Chapter 15. Both are cases of one theorem on differential forms, $\int_{\partial M} \omega = \int_M \mathrm{d}\omega$, in math3:N2, Chapter 16, and in math3:G4 on manifolds.

The plan of the volume names three Lean targets for the chapter. The first is the divergence theorem on a box, which Mathlib has as `integral_divergence_of_hasFDerivWithinAt_off_countable`, with the cube of @sec:ith-gauss-theorem as its check. The second is Green's theorem on a rectangle, the flat case of Stokes' theorem. The third is the equation of continuity from the divergence theorem on boxes, for a smooth density and current. None of the labels of this chapter is tied to a Lean declaration yet. The two theorems on curved surfaces are not in Mathlib at the pin. So @thm:ith-divergence and @thm:ith-stokes carry `lean="none: ..."` with that reason, and their proofs are left to math3:N2.

## A theorem that holds on a grid

The argument of the small boxes is exact for a sum on a grid. Give each cell the flux out of its own faces. The inner faces cancel in pairs, and the sum over the cells equals the flux out of the outer faces to the last digit, as the program of @exr:ith-go-cube shows. Only the step from the flux of a cell to the divergence times its volume is an approximation, with an error that falls as the square of the step. Programs that simulate fluids and fields by the method of finite volumes keep the fluxes through the faces for this reason. What leaves one cell enters the next, so the mass and the charge stay exact on a grid of any size.

## Other books

Schey [@schey2005, Chapters II and III] builds both theorems from small boxes and loops, with the electric field as the example. Feynman, Leighton and Sands [@feynman1964, Chapter 3] give the two theorems in a few pages, with the flow of heat. Purcell and Morin [@purcell2013, Chapter 2] use the divergence theorem for Gauss's law. Griffiths [@griffiths2017, Chapter 1] gives both theorems in outline and works many cases. Boas [@boas2006, Chapter 6] and Riley, Hobson and Bence [@riley2006, Chapter 11] give the theorems with many exercises.
