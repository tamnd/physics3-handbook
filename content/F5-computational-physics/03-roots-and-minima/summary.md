---
title: Summary
---

- Comet 2P/Encke goes round the Sun every 3.30 years on an ellipse with $e = 0.84709$ and $a = 2.2182$ au. Its mean anomaly $M = 2\pi(t - t_\mathrm{p})/P$ grows evenly with time. Its position follows from the eccentric anomaly $E$, which obeys Kepler's equation $M = E - e\sin E$. Given $M$, no finite formula gives $E$. On 1 January 2027 the mean anomaly is $347.98°$, 40 days before perihelion. A method for $f(x) = 0$ makes a sequence of guesses, and two questions rank the methods. How sure is it to reach a root, and how many evaluations of $f$ does it need?
- Bisection needs a bracket $a < b$ with $f(a)$ and $f(b)$ of opposite signs. If $f$ is continuous on $[a, b]$, the intermediate value theorem puts a root in it. For Kepler's equation $f(-\pi) = -2.932$ and $f(0) = 0.2097$, and $f' = 1 - e\cos E > 0$ makes the root unique. Each step evaluates $f$ at the midpoint and keeps the half with the sign change. After $n$ halvings the midpoint is within $(b - a)/2^{n+1}$ of the root, for any continuous $f$. The convergence is linear, one binary digit a step, and $\lceil \log_2((b - a)/\mathrm{tol}) \rceil$ steps reach the tolerance. On $[-\pi, 0]$ with $\mathrm{tol} = 10^{-12}$ that is 42 halvings, giving $E = -0.841141184491$, or $311.81°$. `Bisect` compares signs without multiplying and refuses an interval with no sign change. It also stops when no float lies between the ends. A tolerance below a few gaps between floats, about $4\epsilon_\mathrm{m}\lvert r \rvert$, cannot be reached. Bisection cannot find a double root, a complex root or a root of a system.
- Newton's method steps to where the tangent meets the axis, $x_{n+1} = x_n - f(x_n)/f'(x_n)$, if $f'(x_n) \ne 0$. For $x^2 - 2$ it is the Babylonian rule, and the errors from 1 run $10^{-1}$, $10^{-3}$, $10^{-6}$, $10^{-12}$ and 0. With $f''$ continuous, Taylor's theorem gives $e_{n+1} = f''(\xi_n) e_n^2/(2f'(x_n))$. Near the root the factor tends to $C = f''(r)/(2f'(r))$, and the digits double each step. Let $f'$ have no zero on an interval around $r$, and let $K$ bound $\lvert f'' \rvert/(2\lvert f' \rvert)$ there. Then a start with $K\lvert e_0 \rvert < 1$ converges with $\lvert e_n \rvert \le (K\lvert e_0 \rvert)^{2^n}/K$. On Kepler's equation from $-\pi$, $C = -0.7253$ and seven steps reach the root to the last bit. Newton fails at a flat tangent, in a cycle such as 0 and 1 for $x^3 - 2x + 2$, and from a start too far away. The start $E_0 = M$ with $e = 0.99$ fails for 18 of a thousand values of $M$. `Kepler` starts at $\pm\pi$ for $e \ge 0.8$ and needs at most 8 steps for Encke. On 1 January 2027 the comet is $r = 0.9656$ au from the Sun.
- The secant method replaces $f'(x_n)$ by the slope through the last two points, so each step costs one new value of $f$. Its errors obey $e_{n+1} \approx C e_n e_{n-1}$ under the conditions of Newton's law, which gives the order $p = (1 + \sqrt5)/2 = 1.618$. Per evaluation, Newton's order is $\sqrt2 = 1.414$ when $f'$ costs as much as $f$. To $10^{-12}$ on Kepler's equation, bisection needs 42 evaluations, Newton 14 and the secant 10. The secant method keeps no bracket; on $x^9 - 10^{-9}$ from 0 and 2 its line turns flat after two steps. `Safe` keeps a bracket and accepts a secant step only inside it, while the bracket halves at least every three steps. A least step of $\mathrm{tol}/2$ closes the bracket. It solves the ninth power in 23 evaluations, against 41 for bisection. Brent's method adds inverse quadratic interpolation, with the order about 1.84. Use a safe mix with a bracket and no derivative, and Newton with a good start and a cheap derivative.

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
