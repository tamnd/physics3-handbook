---
title: Are you ready?
---

This test checks the skills that this book uses from F3 Mathematical Methods for Physics I. It has 15 questions. Do them with a pencil, a calculator and no other help. Most people need about 45 minutes. The answers are at the back of the book, in @sec:f4-answers, and each answer names the chapter of F3 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the chapter of F3 that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 4 and 9 are needed from Chapter 1 on. Questions 3 and 14 are needed for Chapter 2, Questions 5, 6, 7 and 15 for Chapter 3, Question 13 for Chapter 5, Questions 10 and 11 for Chapter 6, Question 12 for Chapters 8 and 12, and Question 8 for Chapter 9.

## Complex numbers and series

1. Write $z = 1 + i\sqrt{3}$ in polar form, as $r e^{i\theta}$. Then compute $z^3$, first in polar form and then by multiplying out.
2. A displacement is $x(t) = \operatorname{Re}\left(\tilde{x}\,e^{i\omega t}\right)$ with $\tilde{x} = (3.0 - 4.0i)\,\unit{mm}$. Find the amplitude and the phase of the oscillation, and write $x(t)$ with a cosine.
3. Write the Taylor series of $\ln(1 + x)$ about $x = 0$ up to the term in $x^3$. Use it to estimate $\ln 1.1$, and say how large the first term that you left out is.
4. Find the sum of the geometric series $1 + w + w^2 + w^3 + \cdots$ for $\lvert w \rvert < 1$. Compute the sum for $w = i/2$, and write it as $a + ib$.

## Integrals

5. Compute $\int_{-\infty}^{\infty} e^{-x^2/(2\sigma^2)}\,\mathrm{d}x$ for $\sigma = 0.50$.
6. A quantity falls as $e^{-t/\tau}$ with $\tau = \qty{2.0}{s}$. Compute $\int_0^\infty t\,e^{-t/\tau}\,\mathrm{d}t$ by parts.
7. Compute $\iint e^{-(x^2 + y^2)}\,\mathrm{d}x\,\mathrm{d}y$ over the whole plane, in polar coordinates.
8. A ball of radius $R = \qty{0.10}{m}$ has the density $\rho(r) = \rho_0 (1 - r/R)$ with $\rho_0 = \qty{3000}{kg/m^3}$. Find its mass with the volume element of spherical coordinates.

## Fields

9. Find the gradient of $\phi(x, y) = x^2 - y^2$ at the point $(1, 2)$, and the Laplacian $\nabla^2\phi$.
10. Use the Laplacian of a function of $r$ only in spherical coordinates, $\nabla^2 f = r^{-2}\,\mathrm{d}(r^2\,\mathrm{d}f/\mathrm{d}r)/\mathrm{d}r$, to compute $\nabla^2 (r^2)$ and $\nabla^2 (1/r)$ for $r > 0$.
11. The field $\mathbf{F} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ fills space. Find the flux of $\mathbf{F}$ out of a cube of side $\qty{2}{m}$ with its centre at the origin, first with the divergence theorem and then face by face.

## Matrices and differential equations

12. Find the eigenvalues and the eigenvectors of the matrix $\mathsf{A}$ with rows $(2, 1)$ and $(1, 2)$. What angle do the two eigenvectors make?
13. A mug of coffee cools as $\mathrm{d}T/\mathrm{d}t = -(T - T_\mathrm{room})/\tau$, with $T_\mathrm{room} = \qty{20}{°C}$, $\tau = \qty{600}{s}$ and $T = \qty{80}{°C}$ at $t = 0$. Find $T$ at $t = \qty{600}{s}$.
14. A mass of $\qty{0.10}{kg}$ on a spring of spring constant $\qty{40}{N/m}$ moves in a fluid with the damping constant $b = \qty{0.20}{kg/s}$, so that $m\ddot{x} + b\dot{x} + kx = 0$. Put $x = e^{st}$ into the equation and find the two values of $s$. What are the time constant of the decay and the angular frequency of the oscillation?
15. A square wave is $+1$ for $0 < t < T/2$ and $-1$ for $T/2 < t < T$, and repeats with the period $T$. Its Fourier series has only sines of odd multiples of $\omega = 2\pi/T$. Find the amplitudes of the first and the third harmonics.
