---
title: Summary
---

- In 1759 Clairaut, Lalande and Lepaute predicted the return of Halley's comet by hand, with the pull of Jupiter and Saturn. Comet 2P/Encke, followed for ten years against the ephemeris of JPL Horizons, is the test of the code of this chapter.
- An equation of motion of order $n$ becomes a system of first order, @eq:ode-system, whose state holds the unknown and its first $n - 1$ derivatives. The pendulum @eq:ode-pendulum has a state of 2 numbers, and the comet with the Sun and the eight planets one of 60.
- If $\mathbf{f}$ is continuous and satisfies a Lipschitz condition @eq:ode-lipschitz near the start, the initial value problem has exactly one solution on some interval. Without the condition, $y' = 3y^{2/3}$ has two solutions from 0. With it, the interval may still end, as for $y' = y^2$.
- Euler's method @eq:ode-euler follows the slope at the start of each step. Its local error is $h^2\mathbf{y}''/2$. If $\mathbf{f}$ satisfies @eq:ode-lipschitz and $|\mathbf{y}''|$ is bounded, its global error obeys @eq:ode-euler-bound, of order 1.
- On the oscillator, Euler's method multiplies the energy by $1 + h^2$ at every step, @eq:ode-euler-growth. With steps of one day it carries Encke from perihelion to 12.09 au from the Sun in one period. Even 77,248 steps leave it 0.79 au from the Sun.
- The midpoint method @eq:ode-midpoint takes the slope at a half step. Its result matches the Taylor series through $h^2$, so it has order 2 for two slopes a step.
- RK4, @eq:ode-rk4, takes four slopes with the weights 1, 2, 2 and 1 over 6. When $\mathbf{f}$ depends on $t$ only, it is Simpson's rule. For $y' = \lambda y$ it multiplies $y_n$ by the Taylor series of $e^{h\lambda}$ cut after the fourth power, @eq:ode-rk4-linear.
- Let $\mathbf{f}$ have continuous derivatives up to order 4 and satisfy a Lipschitz condition. Then the error of RK4 at a fixed time is at most $C h^4$. On the oscillator, halving the step divides the errors by about 2, 4 and 16 for the three methods. With $h = 0.1$, RK4 is off by $3.9 \times 10^{-6}$ at $t = 10$, and Euler's method by 0.57.
- At equal cost RK4 wins: on the orbit of Encke, 4828 slopes give $5.4 \times 10^{-4}$ au with RK4 and 0.195 au with the midpoint method. A fixed step for $10^{-8}$ of $a$ needs about 14,200 steps of RK4.
- Encke moves 12 times faster at perihelion than at aphelion, so a fixed step is wasted on most of the orbit. Step doubling estimates the error of a step by @eq:ode-doubling, with the divisor $2^4 - 1 = 15$. On the orbit the estimate agrees with the true error to 0.1 percent.
- The new step @eq:ode-new-step grows or shrinks as the fifth root of $\mathrm{Tol}/\mathrm{err}$, with a safety factor 0.9. A step whose estimate exceeds the tolerance is tried again, shorter.
- With $\mathrm{Tol} = 10^{-10}$ the steps run from 0.374 days at perihelion to 28.4 days at aphelion. For $10^{-8}$ of $a$ the adaptive step uses 12 times fewer slopes than the fixed step. Each tenfold cut of the tolerance adds steps by the factor $10^{1/5} = 1.58$.
- The tolerance bounds the error of each step, not the error at the end. After one orbit that error, as a fraction of $a$, is 650 to 830 times the tolerance. Errors add, and an error in the energy shifts the period. A second run with a tenfold smaller tolerance measures it.
- Library codes estimate the error with an embedded pair of orders 4 and 5, such as that of Dormand and Prince. An adaptive step also shortens near a planet, where the time scale is the distance over the relative speed.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{y}$ | the state, the vector of the unknowns | @sec:ode-first-order |
| $\mathbf{f}(t, \mathbf{y})$ | the slope, the right side of the system | @sec:ode-first-order |
| $t_0$, $\mathbf{y}_0$ | the initial time and state | @sec:ode-first-order |
| $L$ | the Lipschitz constant | @sec:ode-first-order |
| $h$ | the step in time | @sec:ode-first-order |
| $t_n$, $\mathbf{y}_n$ | the time and the computed state after $n$ steps | @sec:ode-first-order |
| $\mu$ | $GM$ of the Sun | @sec:ode-first-order |
| $q$ | the perihelion distance $a(1 - e)$ | @sec:ode-first-order |
| $\mathbf{k}_1, \dots, \mathbf{k}_4$ | the slopes of one step of a Runge-Kutta method | @sec:ode-runge-kutta |
| $\lambda$, $z$ | the rate of $y' = \lambda y$, and $z = h\lambda$ | @sec:ode-runge-kutta |
| $\mathbf{y}_\mathrm{one}$, $\mathbf{y}_\mathrm{two}$ | the results of one step and of two half steps | @sec:ode-adaptive |
| $\mathbf{C}$ | the constant of the leading term of a local error | @sec:ode-adaptive |
| $\mathrm{Tol}$ | the tolerance for the error of one step | @sec:ode-adaptive |
| $\mathrm{err}$ | the estimated error of a step, relative to the state | @sec:ode-adaptive |
