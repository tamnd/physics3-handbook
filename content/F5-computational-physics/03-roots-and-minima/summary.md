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
