---
title: Summary
---

- In 1758 Clairaut, Lalande and Lepaute predicted the return of Halley's comet by hand, with the pull of Jupiter and Saturn. Comet 2P/Encke, followed for ten years against the ephemeris of JPL Horizons, is the test of the code of this chapter.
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
- The tolerance bounds the error of each step, not the error at the end. After one orbit that error, as a fraction of $a$, is 650 to 830 times the tolerance. In au it is 1440 to 1840 times, since $a = 2.218$ au (@exr:ode-tol-steps). Errors add, and an error in the energy shifts the period. A second run with a tenfold smaller tolerance measures it.
- Library codes estimate the error with an embedded pair of orders 4 and 5, such as that of Dormand and Prince. An adaptive step also shortens near a planet, where the time scale is the distance over the relative speed.
- Bismuth-214 and polonium-214, @eq:ode-bipo, decay at rates $7.30 \times 10^6$ apart. After 5 ms polonium follows bismuth with the fixed ratio @eq:ode-bipo-ratio, and the solution changes on the scale of 1723 s.
- For a linear system, an explicit Runge-Kutta step multiplies each mode by its factor $R(h\lambda)$, and each factor must stay within $[-1, 1]$. Euler's method then needs $h \le 2/\lambda_\mathrm{Po}$, @eq:ode-euler-limit, and RK4 $h \le 2.785/\lambda_\mathrm{Po}$. One hour takes $7.63 \times 10^6$ and $5.48 \times 10^6$ steps. With 0.48 ms in place of 0.46 ms, Euler's method gives a negative polonium.
- An equation is stiff when stability, not accuracy, sets the step of an explicit method. The region of stability of every explicit method is bounded, since its $R(z)$ is a polynomial.
- The implicit Euler step @eq:ode-implicit takes the slope at the end of the step. For $y' = \lambda y$ it multiplies by $1/(1 - z)$, @eq:ode-implicit-factor, at most 1 in size for every $z$ with real part at most 0. It is A-stable, and removes a fast decay in one step. For a linear system each step solves $(I - hA)\mathbf{y}_{n+1} = \mathbf{y}_n$, and for a nonlinear one it needs Newton's method.
- With steps of 600 s, 1.27 million times the limit of Euler's method, the implicit step still decays. It has order 1: bismuth is 3.6 percent off with 60 s and 35 percent with 600 s, and polonium has the same percent error. The comet is not stiff: accuracy sets its steps.
- The comet follows @eq:ode-nbody, with the shares of the planets @eq:ode-planet-pull, the jets @eq:ode-jets and relativity @eq:ode-gr. Near perihelion the Sun pulls 780,000 times harder than Venus, and the jets are $3.55 \times 10^{-7}$ of its pull. In January 2022 Jupiter's share is 1.86 percent.
- After ten years, with the tolerance $10^{-12}$, the error is 42 million km with the Sun by itself. Jupiter and Saturn bring it to 1.45 million km, and all eight planets to 25,741 km. The jets bring it to 1132 km and relativity to 114 km. Most of it lies along the orbit: at the end the computed comet is 3.1 s late. Horizons knows the comet to 96 to 476 km.
- In the lab, leaving out any planet costs at least 2954 km, and the ranking does not follow the sizes of the pulls. With shorter steps the error falls to a floor of 2 to 3 km, the difference between the model and that of Horizons. So the 114 km are almost all the error of the steps.
- For the full model, fixed steps of 0.125 days end 4 km off for 116,800 slopes, against 13 km for 121,968 adaptive ones. The solver measures the error of the whole state, so Mercury holds the step between 0.38 and 0.80 days. The number of steps goes as the length of the state to the power $-1/5$.
- A stiff equation need not change fast, and a force a million times weaker than gravity can matter. An adaptive step can cost more than a fixed one. Agreement with an ephemeris tests the code, not the sky.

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
| $\mathbf{k}_i$ | the slopes of one step of a Runge-Kutta method, $i = 1$ to 4 | @sec:ode-runge-kutta |
| $\lambda$, $z$ | the rate of $y' = \lambda y$, and $z = h\lambda$ | @sec:ode-runge-kutta |
| $\mathbf{y}_\mathrm{one}$, $\mathbf{y}_\mathrm{two}$ | the results of one step and of two half steps | @sec:ode-adaptive |
| $\mathbf{C}$ | the constant of the leading term of a local error | @sec:ode-adaptive |
| $\mathrm{Tol}$ | the tolerance for the error of one step | @sec:ode-adaptive |
| $\mathrm{err}$ | the estimated error of a step, relative to the state | @sec:ode-adaptive |
| $N_\mathrm{Bi}$ | the number of atoms of bismuth-214, as a fraction of the bismuth at the start | @sec:ode-stiff |
| $N_\mathrm{Po}$ | the number of atoms of polonium-214, as a fraction of the bismuth at the start | @sec:ode-stiff |
| $\lambda_\mathrm{Bi}$ | the decay rate of bismuth-214 | @sec:ode-stiff |
| $\lambda_\mathrm{Po}$ | the decay rate of polonium-214 | @sec:ode-stiff |
| $P$ | the value of polonium that one step of Euler's method leaves unchanged | @sec:ode-stiff |
| $R(z)$ | the factor by which a step multiplies $y_n$ for $y' = \lambda y$ | @sec:ode-stiff |
| $GM_j$ | the gravitational parameter of body $j$ | @sec:ode-comet |
| $\mathbf{r}_j$ | the position of body $j$ | @sec:ode-comet |
| $\mathbf{r}_\odot$ | the position of the Sun | @sec:ode-comet |
| $\mathbf{a}_j$ | the share of planet $j$ in the acceleration of the comet relative to the Sun | @sec:ode-comet |
| $A_1$ | the radial strength of the jets at 1 au | @sec:ode-comet |
| $A_2$ | the transverse strength of the jets at 1 au | @sec:ode-comet |
| $g(r)$ | the rate of the jets against the distance from the Sun, 1 at 1 au | @sec:ode-comet |
| $\hat{\mathbf{r}}$ | the unit vector away from the Sun | @sec:ode-comet |
| $\hat{\mathbf{t}}$ | the unit vector at right angles to it in the plane of the orbit, on the side of the motion | @sec:ode-comet |
| $c$ | the speed of light | @sec:ode-comet |
| $\mathbf{a}_\mathrm{jet}$ | the acceleration from the jets | @sec:ode-comet |
| $\mathbf{a}_\mathrm{GR}$ | the acceleration from relativity | @sec:ode-comet |
