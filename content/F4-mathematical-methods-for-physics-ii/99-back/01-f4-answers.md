---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:f4-are-you-ready at the start of the book. After each answer, the brackets name the chapter of F3 Mathematical Methods for Physics I that teaches the skill, and the book of Math 3.0 with its proof. If you missed a question, read that chapter, and then do the question again.

1. The length is $r = \sqrt{1 + 3} = 2$ and the angle is $\theta = \arctan\sqrt{3} = \pi/3$, so $z = 2e^{i\pi/3}$. Then $z^3 = 8e^{i\pi} = -8$. By multiplying out, $z^2 = 1 - 3 + 2i\sqrt{3} = -2 + 2i\sqrt{3}$ and $z^3 = (-2 + 2i\sqrt{3})(1 + i\sqrt{3}) = -2 - 6 + i(2\sqrt{3} - 2\sqrt{3}) = -8$. (F3, Chapter 1, Complex numbers; math3:S23.)
2. The amplitude is $\lvert\tilde{x}\rvert = \sqrt{3.0^2 + 4.0^2} = \qty{5.0}{mm}$, and the phase is $\arg\tilde{x} = -\arctan(4.0/3.0) = \qty{-0.927}{rad}$, or $-53.1^\circ$. So $x(t) = 5.0\cos(\omega t - 0.927)\,\unit{mm}$. (F3, Chapter 1, Oscillations as turning arrows.)
3. $\ln(1 + x) = x - x^2/2 + x^3/3 - \cdots$, so $\ln 1.1 \approx 0.1 - 0.005 + 0.000333 = 0.095333$. The first term left out is $-x^4/4 = -0.000025$, and the true value is $0.095310$, which differs from the estimate by $0.000023$. (F3, Chapter 2, Taylor series and How good is a truncated series?; math3:N1.)
4. The sum is $1/(1 - w)$. For $w = i/2$ it is $1/(1 - i/2) = (1 + i/2)/(1 + 1/4) = 0.8 + 0.4i$. (F3, Chapter 2, Taylor series; math3:N1.)
5. The integral is $\sigma\sqrt{2\pi} = 0.50 \times 2.5066 = 1.2533$. (F3, Chapter 3, The Gaussian integral.)
6. With $u = t$ and $\mathrm{d}v = e^{-t/\tau}\,\mathrm{d}t$, the integral is $\left[-\tau t\,e^{-t/\tau}\right]_0^\infty + \tau\int_0^\infty e^{-t/\tau}\,\mathrm{d}t = 0 + \tau^2 = \qty{4.0}{s^2}$. (F3, Chapter 3, Substitution and parts.)
7. In polar coordinates the area element is $r\,\mathrm{d}r\,\mathrm{d}\varphi$, so the integral is $2\pi\int_0^\infty e^{-r^2} r\,\mathrm{d}r = 2\pi \times \tfrac12 = \pi = 3.1416$. (F3, Chapter 4, Polar coordinates; math3:N2.)
8. $M = \int_0^R \rho_0 (1 - r/R)\,4\pi r^2\,\mathrm{d}r = 4\pi\rho_0\left(R^3/3 - R^3/4\right) = \pi\rho_0 R^3/3 = \pi \times 3000 \times 0.0010/3 = \qty{3.14}{kg}$. (F3, Chapter 4, Cylindrical and spherical coordinates; math3:N2.)
9. $\nabla\phi = (2x, -2y)$, which is $(2, -4)$ at $(1, 2)$. The Laplacian is $2 - 2 = 0$. (F3, Chapter 5, The gradient, and Chapter 9, The Laplacian.)
10. For $f = r^2$: $r^2\,\mathrm{d}f/\mathrm{d}r = 2r^3$, and $r^{-2}\,\mathrm{d}(2r^3)/\mathrm{d}r = 6$. For $f = 1/r$: $r^2\,\mathrm{d}f/\mathrm{d}r = -1$, a constant, so $\nabla^2(1/r) = 0$ for $r > 0$. (F3, Chapter 9, The Laplacian.)
11. The divergence is $1 + 1 + 1 = 3$ and the volume is $\qty{8}{m^3}$, so the flux is $\qty{24}{m^3}$. Face by face: on each of the six faces the outward normal component of $\mathbf{F}$ is $\qty{1}{m}$ and the area is $\qty{4}{m^2}$, so each face gives $\qty{4}{m^3}$ and the six give $\qty{24}{m^3}$. (F3, Chapter 8, The divergence theorem; math3:N2.)
12. $\det(\mathsf{A} - \lambda\mathsf{I}) = (2 - \lambda)^2 - 1 = 0$ gives $\lambda = 3$ with the eigenvector $(1, 1)$ and $\lambda = 1$ with the eigenvector $(1, -1)$. The two are at a right angle, as for every symmetric matrix. (F3, Chapter 11, Symmetric matrices; math3:A1.)
13. $T = T_\mathrm{room} + (T_0 - T_\mathrm{room})\,e^{-t/\tau} = 20 + 60\,e^{-1} = \qty{42.1}{°C}$. (F3, Chapter 12, Linear equations; math3:N4.)
14. $m s^2 + b s + k = 0$ gives $s = -b/(2m) \pm i\sqrt{k/m - b^2/(4m^2)} = -1.0 \pm i\sqrt{400 - 1}\,\unit{s^{-1}} = (-1.0 \pm 19.97i)\,\unit{s^{-1}}$. The decay has the time constant $2m/b = \qty{1.0}{s}$, and the oscillation has the angular frequency $\qty{19.97}{rad/s}$, a little below $\sqrt{k/m} = \qty{20}{rad/s}$. (F3, Chapter 13, Second-order equations; math3:N4.)
15. The amplitude of the harmonic $n$ is $4/(n\pi)$ for odd $n$: $4/\pi = 1.273$ for the first and $4/(3\pi) = 0.424$ for the third. (F3, Chapter 14, Fourier series; math3:N8.)
