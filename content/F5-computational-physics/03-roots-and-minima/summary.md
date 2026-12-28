---
title: Summary
---

- Comet 2P/Encke goes round the Sun every 3.30 years on an ellipse with $e = 0.84709$. Its mean anomaly $M = 2\pi(t - t_\mathrm{p})/P$ grows evenly with time, and its position follows from the eccentric anomaly $E$ of Kepler's equation @eq:rts-kepler. No finite formula gives $E$ from $M$, so $E$ is the root of @eq:rts-kepler-f.
- A method for $f(x) = 0$ makes a sequence of guesses. Two questions rank the methods: how sure it is to reach a root, and how many evaluations of $f$ it needs.
- Bisection needs a bracket $[a, b]$ on which $f$ is continuous, with $f(a)$ and $f(b)$ of opposite signs. Then the intermediate value theorem puts a root in it. Each step evaluates $f$ at the midpoint and keeps the half with the sign change.
- The bound @eq:rts-bisect-bound holds for any continuous $f$ with a bracket. Bisection converges linearly, one binary digit a step, and @eq:rts-bisect-steps gives the number of steps in advance.
- `Bisect` compares signs without multiplying, refuses an interval with no sign change, and stops when no float lies between the ends. A tolerance below a few gaps between floats near the root cannot be reached. Bisection cannot find a double root, a complex root or a root of a system.
- Newton's method @eq:rts-newton steps to where the tangent meets the axis, and needs $f'(x_n) \ne 0$. For $x^2 - 2$ it is the Babylonian rule for $\sqrt2$.
- If $f''$ is continuous near the root, the errors obey @eq:rts-newton-error. The factor tends to $C = f''(r)/(2f'(r))$, and the number of correct digits doubles each step. Convergence is guaranteed for a start with $K\lvert e_0 \rvert < 1$, if $f'$ has no zero on an interval that reaches $\lvert e_0 \rvert$ on both sides of $r$.
- Far from the root Newton's method can fail: at a flat tangent, in a cycle, or by running away. For Kepler's equation with a large $e$, the start at $\pm\pi$ of `Kepler` avoids these failures.
- The secant method @eq:rts-secant replaces $f'(x_n)$ by the slope through the last two points, so each step costs one new value of $f$. Under the conditions of Newton's law its errors obey @eq:rts-secant-error. That law gives the order $p = (1 + \sqrt5)/2 = 1.618$.
- A fair race counts evaluations. If $f'$ costs as much as $f$, Newton's order per evaluation is $\sqrt2 = 1.414$, so the secant method is faster per evaluation.
- The secant method keeps no bracket, and its line can turn flat far from the root. `Safe` keeps a bracket and takes a secant step only inside it. It bisects when two steps have not halved the bracket, so it needs at most about three times the steps of bisection. Brent's method adds inverse quadratic interpolation.
- With a bracket and no derivative, use a safe mix. With a good start and a cheap derivative, use Newton's method. Bisection stays the fallback whose cost is known before the start.
- A minimum is bracketed by three points $a < c < b$ with $f(c)$ below $f(a)$ and $f(b)$. The golden section puts its inner points at the fractions $1 - r$ and $r$ of the bracket, with $r = 1/\varphi = 0.618034$ from @eq:rts-golden. Each evaluation keeps the fraction 0.618 of the bracket.
- Near a minimum $f$ changes with the square of the distance. A search that compares values finds the place only to about $\sqrt{\epsilon_\mathrm{m}\lvert f \rvert/f''}$, eight digits rather than sixteen. On the Lennard-Jones potential @eq:rts-lj the golden section stops at the error $1.39 \times 10^{-9}$ of @eq:rts-min-floor.
- Newton's method on $f'$, @eq:rts-newton-min, finds the place of a minimum to full precision when $f''(x_\mathrm{m}) > 0$: seven steps from $r = 1$ reach $r_\mathrm{m} = 2^{1/6}$ within $2.2 \times 10^{-16}$. It seeks any zero of $f'$, so it needs a start where $f'' > 0$. From $r = 1.3$, beyond the inflection, it runs away.
- Wien's constant comes from the root $x = 4.965114231744277$ of @eq:rts-wien, the peak of Planck's law @eq:rts-planck. With $h$, $c$ and $k$ fixed by the SI, $b = hc/(xk) = 2.8977719552 \times 10^{-3}$ m K, with no uncertainty. The fixed-point iteration $x \leftarrow g(x)$ converges near a root when $\lvert g'(x) \rvert < 1$, linearly with the factor $\lvert g'(x) \rvert$, here 0.0349.
- The point L1 of the Sun and the Earth is the root of the balance @eq:rts-l1 in the turning frame. Hill's estimate @eq:rts-hill gives the bracket, and `Safe` gives 1 497 621 km from the Earth, 0.34 percent nearer than the estimate.
- The levels of a finite well are the roots of @eq:rts-well. Multiplying by $\cos\xi$ or $-\sin\xi$ removes the poles, @eq:rts-well-smooth, and puts one level in each quarter period below $z_0$, so the well has $\lceil 2z_0/\pi \rceil$ levels. A well 1.00 nm wide and 2.00 eV deep holds three, lower than those of the infinite well by 39 to 46 percent.
- In the lab, the angle of a weight pulled over a pulley is the root of the balance of torques @eq:rts-hang in $[0, \pi/2]$. The simulated readings follow the root with a root mean square difference of 0.97°, while $\tan\theta = M/m$ misses by up to 18°. A root moves with an input by @eq:rts-root-shift, which gives the uncertainty 0.395° of the predicted angle at $M = 100$ g. Only $M/m$ enters, so a common error of the scale cancels.
- The misconceptions correct four ideas. A change of sign need not mean a root, and Newton's method need not converge fast. A minimum cannot be found as closely as a root, and an answer with no formula need not be an estimate.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M$ | the mean anomaly, $2\pi(t - t_\mathrm{p})/P$ | @sec:rts-bisection |
| $E$ | the eccentric anomaly | @sec:rts-bisection |
| $e$ | the eccentricity of the orbit | @sec:rts-bisection |
| $t_\mathrm{p}$ | the time of perihelion | @sec:rts-bisection |
| $P$ | the period of the orbit | @sec:rts-bisection |
| $r$ | a root of $f$ | @sec:rts-bisection |
| $a$, $b$ | the ends of a bracket | @sec:rts-bisection |
| $\mathrm{tol}$ | the tolerance at which a method stops | @sec:rts-bisection |
| $x_n$ | the guess after $n$ steps | @sec:rts-bisection |
| $e_n$ | the error $x_n - r$ of the guess | @sec:rts-newton |
| $C$ | the constant $f''(r)/(2f'(r))$ of the error law | @sec:rts-newton |
| $K$ | the bound on $\lvert f'' \rvert/(2\lvert f' \rvert)$ near the root | @sec:rts-newton |
| $s_n$ | the slope of the secant through the last two points | @sec:rts-secant |
| $p$ | the order of convergence | @sec:rts-secant |
| $x_\mathrm{m}$ | the place of a minimum | @sec:rts-minima |
| $\varphi$ | the golden ratio, $(1 + \sqrt5)/2$ | @sec:rts-minima |
| $V$ | the potential energy of a pair of atoms | @sec:rts-minima |
| $\varepsilon$, $\sigma$ | the depth and the size of the Lennard-Jones potential | @sec:rts-minima |
| $b$ | Wien's constant, $\lambda_\mathrm{max}T$ | @sec:rts-physics |
| $\mu$ | the mass of the smaller body over the total mass | @sec:rts-physics |
| $z_0$ | the strength $a\sqrt{2mV_0}/\hbar$ of a finite well | @sec:rts-physics |
| $\xi$, $\eta$ | $ka$ and $\kappa a$ in a finite well | @sec:rts-physics |
| $\theta$ | the angle of the string from the vertical | @sec:rts-pendulum-lab |
| $d$ | the distance from the hanging point to the pulley | @sec:rts-pendulum-lab |
