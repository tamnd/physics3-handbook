---
title: Legendre polynomials and spherical harmonics
---

A compass points north because the Earth is a magnet, but not a simple one. A small magnet at the centre would make the field at its poles twice as strong as at its equator. The real field at the ground is weakest over South America, at \qty{22.1}{\mu T}, and strongest in the ocean south of Australia, at \qty{66.6}{\mu T}. That is three times, not two (@fig:lgd-opening). The International Geomagnetic Reference Field describes this field for 2025 with 195 numbers [@beggan2026]. How can a few hundred numbers describe the field over the whole planet? And how does the bulge of the Earth show in the orbit of a satellite?

::: figure fig:lgd-opening {fig=f4-09-opening width=1}
The strength of the magnetic field of the Earth at the ground in 2025, on a map of longitude across and latitude up, from the 195 coefficients of IGRF-14 (`igrf14`). The grey shading steps every \qty{5}{\mu T}, and the lines are the field strengths 30, 40, 50 and \qty{60}{\mu T}. (a) The whole model, from \qty{22.1}{\mu T} over South America to \qty{66.6}{\mu T} south of Australia (dots). (b) Only the first three coefficients, a tilted magnet at the centre. Its field runs from \qty{29.7}{\mu T} on its equator to \qty{59.5}{\mu T} at its poles (crosses).
:::

The answer starts with the Laplace equation. Above the ground there are no currents to speak of, so the field is the gradient of a potential that solves $\nabla^2 V = 0$. On a sphere the equation separates in spherical coordinates. Each separated solution is a power of the distance times a pattern on the sphere. The patterns with an axis of symmetry are the Legendre polynomials, which Chapter 8 met as the modes of one Sturm-Liouville problem.

The chapter first separates the equation (@sec:lgd-spherical) and builds the polynomials from one generating function (@sec:lgd-polynomials). That function also expands $1/\lvert\mathbf{r} - \mathbf{r}'\rvert$. Any group of charges then looks, from far away, like a sum of a monopole, a dipole and a quadrupole, each falling faster with distance (@sec:lgd-multipoles). Spheres at a fixed potential, in a uniform field and near a charge come next (@sec:lgd-spheres). Spherical harmonics add the turn round the axis (@sec:lgd-harmonics), and with them come the field and the shape of the Earth (@sec:lgd-earth). A phone lab compares the field where you live with the model (@sec:lgd-compass-lab), and @sec:lgd-misconceptions collects six common mistakes.

Math 3.0 gives the proofs. Legendre functions and spherical harmonics are in math3:N23, and the Laplace equation in a ball in math3:N9. Here each result ends with a potential, a charge or a field that you can measure.

## Goals

After this chapter you can:

- separate the Laplace equation in spherical coordinates, and solve problems with an axis of symmetry with Legendre polynomials;
- use the generating function of $1/\lvert\mathbf{r} - \mathbf{r}'\rvert$ and the orthogonality of the $P_\ell$;
- expand a potential in multipoles, and read the monopole, the dipole and the quadrupole;
- find the potential near a sphere at a given potential, in a uniform field and near a charge;
- use spherical harmonics, and say how the normalizations of geomagnetism and quantum mechanics differ;
- compute the field of the Earth from IGRF coefficients, compare it with a phone at home, and read $J_2$ in the turning of an orbit.

## Are you ready?

This chapter builds on five earlier tools. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:lgd-ready
1. Use the Laplacian in spherical coordinates to show that $f = r\cos\theta$ and $f = \cos\theta/r^2$ both have $\nabla^2 f = 0$ for $r > 0$. (F3, Chapter 9, The Laplacian)
2. Check that $P_3 = \tfrac{1}{2}(5x^3 - 3x)$ solves $\bigl((1 - x^2)X'\bigr)' + 12X = 0$. (Chapter 8, Polynomial modes)
3. Expand $(1 + u)^{-1/2}$ in powers of $u$ up to $u^2$. (F3, Chapter 2, Taylor series)
4. A charge of \qty{1.0}{nC} sits at the origin, and a charge of \qty{-1.0}{nC} at \qty{1.0}{cm} from it. Find the potential on the line through them, \qty{20}{cm} from the point midway between them on the side of the positive charge, exactly and from the dipole formula. (E1, Chapter 4, Electric potential)
5. A shape $f(x)$ on $-1 < x < 1$ is a sum of modes $X_n$ that are orthogonal with the weight $1$. Write the coefficient $c_n$ as a ratio of two integrals. (Chapter 8, Expanding in modes)
:::

## Predict

Before you read on, write down your answer to this question about @fig:lgd-predict. The ball bends the field near it. Right outside its surface, is the field at P larger than $E_0$, equal to it or smaller? And at Q? Water that flows past a ball runs fastest over its top, at 1.5 times its far speed. Does the electric field do the same? @exr:lgd-predict-check answers it with numbers.

::: figure fig:lgd-predict {fig=f4-09-predict width=0.8}
A metal ball in a uniform electric field $E_0$ that points to the right, drawn as the field lines before the ball was put in. The point P is on the surface where the field meets it head on, and Q is on the surface at the top, a quarter of the way round.
:::
