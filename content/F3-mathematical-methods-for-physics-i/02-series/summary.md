---
title: Summary
---

- The derivative is a rate: the velocity is $\mathrm{d}x/\mathrm{d}t$, and the acceleration is $\mathrm{d}v/\mathrm{d}t$. On a graph it is the slope of the tangent. The chain rule turns a rate in one variable into a rate in another, as the change of pressure with height into a change with time in a lift.
- From data, the forward difference has an error proportional to the step $h$, and the central difference an error proportional to $h^2$. A reading error $\delta$ adds an error $\delta/h$ to a first derivative and up to $4\delta/h^2$ to a second derivative, so a smaller step is not always better.
- The Taylor series writes a function near a point as a sum of powers, with the derivatives at that point as coefficients. The series of $\sin x$, $\cos x$, $e^x$, $(1 + x)^n$ and $\ln(1 + x)$ are the ones that physics uses most. A series converges inside its radius of convergence and fails outside: the series of $\ln(1 + x)$ fails beyond $x = 1$, and the series of the pendulum period fails at $180^\circ$.
- A small parameter is a pure number, much less than 1, made from the quantities of a problem. Examples are $h/R$ for gravity with height, $d/r$ for a dipole far away, $v^2/c^2$ for the kinetic energy and the amplitude $\theta_0$ for a pendulum. Make the formula dimensionless, find the small parameter, expand, and keep the leading order and the first correction.
- The binomial rule $(1 + x)^n \approx 1 + nx$ turns powers, products, roots and inverses into sums of small changes.
- The remainder of a Taylor series has the form of the next term, with the derivative at an unknown point. It gives a bound on the error: $\lvert \sin\theta - \theta \rvert \le \lvert\theta\rvert^3/6$. In practice the first term left out is about the size of the error, and for an alternating series it is a bound. The rule $\sin\theta \approx \theta$ is good to 1 percent up to $14^\circ$.
- The period of a pendulum is $T = T_0(1 + \theta_0^2/16 + 11\theta_0^4/3072 + \dots)$. It is 0.19 percent longer than $T_0$ at $10^\circ$, 1.7 percent at $30^\circ$, 7.3 percent at $60^\circ$ and 18 percent at $90^\circ$. The exact period is an integral, which the arithmetic-geometric mean computes to full precision in a few steps.
- Near a minimum $x_0$, any smooth potential is a parabola: $U \approx U(x_0) + \tfrac12 k(x - x_0)^2$ with $k = U''(x_0)$. This harmonic approximation gives small oscillations at $\omega = \sqrt{k/m}$, for a pendulum, a marble in a bowl, and two argon atoms at \qty{5.0e12}{rad/s}. It fails for large amplitudes and for a flat bottom.
- In the lab, the periods of a nut on a thread at five amplitudes followed the series to $40^\circ$ and needed the second correction or the exact period at $60^\circ$ and $80^\circ$. A fit in $\theta_0^2$ gave $g = \qty{9.805(25)}{m/s^2}$ and confirmed the coefficient $1/16$ within its uncertainty.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h$ | the step of a finite difference | @sec:ser-rates |
| $\delta$ | the error of one reading | @sec:ser-rates |
| $\varepsilon$ | a small parameter of an expansion | @sec:ser-small-parameter |
| $R_n$ | the remainder of a Taylor series after the term of order $n$ | @sec:ser-error |
| $\xi$ | the unknown point of the remainder, between 0 and $x$ | @sec:ser-error |
| $L$ | the length of a pendulum | @sec:ser-pendulum |
| $\theta_0$ | the amplitude of a pendulum | @sec:ser-pendulum |
| $T_0$ | the period of a pendulum at small amplitude | @sec:ser-pendulum |
| $\kappa$ | the sine of half the amplitude, $\sin(\theta_0/2)$ | @sec:ser-pendulum |
| $U$ | the potential energy | @sec:ser-equilibrium |
| $x_0$ | the position of a stable equilibrium | @sec:ser-equilibrium |
| $k$ | the spring constant of a minimum, $U''(x_0)$ | @sec:ser-equilibrium |
| $\omega$ | the angular frequency | @sec:ser-equilibrium |
| $\mu$ | the reduced mass | @sec:ser-equilibrium |
| $U_0$ | the depth of the Lennard-Jones well | @sec:ser-equilibrium |
| $\sigma$ | the distance at which the Lennard-Jones potential is zero | @sec:ser-equilibrium |
