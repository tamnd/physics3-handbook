---
title: Solutions
---

## Check yourself

::: answer chk:rts-ready
1. The number 0.84 lies in $[\tfrac12, 1)$, so the gap is $\tfrac12\epsilon_\mathrm{m} = 2^{-53} = 1.11 \times 10^{-16}$.
2. Here $f(1) = -1$ and $f'(1) = 2$, so the tangent is $y = -1 + 2(x - 1)$. It crosses the axis at $x = 1.5$.
3. $\sin E \approx E - E^3/6$.
4. Forty times. $2^{-39} = 1.8 \times 10^{-12}$ is still above $10^{-12}$, and $2^{-40} = 9.1 \times 10^{-13}$ is below it.
:::

::: answer chk:rts-bisection
1. $f(1) = -1$ and $f(2) = 2$. At 1.5, $f = 0.25 > 0$, so the bracket becomes $[1, 1.5]$. At 1.25, $f = -0.4375$, giving $[1.25, 1.5]$. At 1.375, $f = -0.1094$, giving $[1.375, 1.5]$. The midpoints of the three brackets are within 0.25, 0.125 and 0.0625 of $\sqrt2$. The last midpoint, 1.4375, is in fact 0.0233 away.
2. $\log_2 10^6 = 19.93$, so 20 halvings. $\log_2 10^9 = 29.90$, so 30.
3. The signs differ at the ends, so it starts. The midpoints close in on 0, and it returns a point within the tolerance of 0, where $\lvert 1/x \rvert$ is huge. The point is not a root: $1/x$ is not continuous at 0, so the intermediate value theorem does not apply.
:::

::: answer chk:rts-newton
1. $x_{n+1} = x_n - (x_n^3 - a)/(3x_n^2) = (2x_n + a/x_n^2)/3$. From 2 the steps give 2.1666667 and 2.1545036. The root is $10^{1/3} = 2.1544347$, so the errors are 0.0122 and $6.9 \times 10^{-5}$.
2. $0.5 \times (10^{-4})^2 = 5 \times 10^{-9}$, and then $0.5 \times (5 \times 10^{-9})^2 = 1.25 \times 10^{-17}$.
3. $f' = 2(x - 1)$, so the step gives $x_{n+1} = x_n - (x_n - 1)/2$, and $e_{n+1} = e_n/2$. The law of @eq:rts-newton-error needs $f'(r) \ne 0$, and here $f'(1) = 0$.
:::

::: answer chk:rts-secant
1. $x_2 = 2 - 2 \times (2 - 1)/(2 - (-1)) = 4/3 = 1.3333$. It is 0.0809 below $\sqrt2$.
2. $1 \times 10^{-3} \times 10^{-2} = 10^{-5}$, and then $10^{-5} \times 10^{-3} = 10^{-8}$.
3. `Safe` accepts the secant point only if it lies strictly between $a$ and $b$, and takes the midpoint otherwise. After each new point it keeps the half with the sign change. `Secant` takes the crossing of the line wherever it lands and keeps no bracket.
:::

## Bisection

::: answer exr:rts-predict-check
(a) 42. (b) Four steps, from 1 digit to 2, 4, 8 and 16. (c) Yes: $x^3 - 2x + 2$ from 0 jumps between 0 and 1.
:::

::: solution exr:rts-predict-check
(a) @eq:rts-bisect-steps gives $\lceil \log_2(\pi \times 10^{12}) \rceil = \lceil 41.51 \rceil = 42$, about 40. (b) The digits double: 2 after one step, 4 after two, 8 after three and 16 after four. So four steps give 15 digits. The root of $x^2 - 2$ from 1 shows it, with errors $10^{-1}$, $10^{-3}$, $10^{-6}$, $10^{-12}$. (c) Yes. For $x^3 - 2x + 2$ the step from 0 lands on 1, and the step from 1 lands on 0. Starts near 0 are drawn into the same cycle.
:::

::: answer exr:rts-steps
(a) 21 halvings, 23 hours. (b) The gap is $1.16 \times 10^{-10}$; 51 halvings. (c) About 54 halvings, and the answer is right only to about one gap.
:::

::: solution exr:rts-steps
(a) $\log_2(100/(5 \times 10^{-5})) = \log_2(2 \times 10^6) = 20.93$, so 21 halvings. With the two ends that is 23 evaluations, or 23 hours. If you need only the midpoint within $5 \times 10^{-5}$, one halving fewer is enough. By @eq:rts-bisect-bound, the midpoint after 20 halvings is within $100/2^{21} = 4.8 \times 10^{-5}$ of the root. (b) $2^{19} = 524\,288 \le 10^6 < 2^{20}$, so the gap is $2^{19 - 52} = 2^{-33} = 1.164 \times 10^{-10}$. The tolerance is $4 \times 2^{-52} \times 10^6 = 8.88 \times 10^{-10}$. Then $(2 \times 10^6)/(8.88 \times 10^{-10}) = 2^{51}$, so 51 halvings. (c) A bracket cannot be shorter than one gap, so $10^{-12}$ is never reached. `Bisect` stops when no float lies between the ends, after $\log_2((2 \times 10^6)/(1.164 \times 10^{-10})) = 53.93$, so about 54 halvings. That is three more than in (b). The answer is then right to about one gap, $1.2 \times 10^{-10}$, not to $10^{-12}$; the tolerance no longer says how good it is.
:::

## Newton's method

::: answer exr:rts-reciprocal
(b) $r_{n+1} = r_n^2$. (c) $0 < x_0 < 2/a$. (d) $r_n = 0.1$, 0.01, $10^{-4}$, $10^{-8}$, $10^{-16}$; the fifth step gives the float nearest 1/3.
:::

::: solution exr:rts-reciprocal
(a) $f'(x) = -1/x^2$. The step is $x_n - (1/x_n - a)/(-1/x_n^2) = x_n + x_n^2(1/x_n - a)$. That is $x_n + x_n - a x_n^2 = x_n(2 - a x_n)$. (b) $1 - a x_{n+1} = 1 - 2a x_n + a^2 x_n^2 = (1 - a x_n)^2$. (c) From (b), $r_n = r_0^{2^n}$. This tends to 0 exactly when $\lvert r_0 \rvert < 1$, that is, when $0 < x_0 < 2/a$. Then $x_n = (1 - r_n)/a$ tends to $1/a$. At $x_0 = 0$ or $2/a$, $r_n = 1$ from the first step on, and $x_n$ stays at 0. For other starts $r_n$ grows without bound and $x_n$ runs off to $-\infty$. (d) $r_0 = 1 - 0.9 = 0.1$, and then $r_n = 0.01$, $10^{-4}$, $10^{-8}$ and $10^{-16}$. After four steps the exact $r_4 = 10^{-16}$ is half a gap at 1, and the rounded $x_4 = 0.33333333333333326$ is one gap below the float nearest 1/3. The fifth step gives 0.3333333333333333, the float nearest 1/3, and further steps leave it there.
:::

::: answer exr:rts-kepler-july
(a) $293.091°$ and $M = -1.167784$. (b) $E = -1.953568843453$, or $248.069°$; $e_3/e_2^2 = -0.2975$ against $C = -0.2985$. (c) $r = 2.9200$ au and $\nu = 201.99°$. The comet is moving towards the Sun, 224 days before perihelion.
:::

::: solution exr:rts-kepler-july
(a) $t - t_\mathrm{p} = 2461222.5 - 2460240.0676 = 982.4324$ days, so $M = 2\pi \times 982.4324/1206.7099 = 5.115401$ rad, or $293.091°$. Taking off $360°$ gives $-66.909°$, which is $M = -1.167784$ rad. (b) $f(-\pi) = -1.974$ and $f(0) = 1.168$, so the root lies in $[-\pi, 0]$. The guesses and their errors are as follows.

| $n$ | $E_n$ | $e_n$ |
| --- | --- | --- |
| 1 | $-2.072985938257$ | $-1.194 \times 10^{-1}$ |
| 2 | $-1.957407276851$ | $-3.838 \times 10^{-3}$ |
| 3 | $-1.953573226310$ | $-4.383 \times 10^{-6}$ |
| 4 | $-1.953568843458$ | $-5.733 \times 10^{-12}$ |
| 5 | $-1.953568843453$ | 0 |

At the root $\cos E = -0.37349$ and $\sin E = -0.92763$. So $f' = 1 - e\cos E = 1.31638$ and $f'' = e\sin E = -0.78578$, which give $C = -0.29846$. The ratio $e_3/e_2^2 = -4.3829 \times 10^{-6}/(3.8384 \times 10^{-3})^2 = -0.2975$, and $e_4/e_3^2 = -0.298$. The root is $-1.953569$ rad, which is $-111.931°$ or $248.069°$. (c) $r = 2.218212 \times (1 + 0.84709 \times 0.37349) = 2.9200$ au. Next, $\tan(E/2) = -1.48064$ and $\sqrt{(1 + e)/(1 - e)} = 3.47552$, so $\tan(\nu/2) = -5.14601$. That gives $\nu/2 = -79.003°$ and $\nu = -158.006°$, which is $201.994°$. Since $M$ lies between $180°$ and $360°$, the comet has passed aphelion and is falling towards the Sun. The next perihelion comes at $t_\mathrm{p} + P$, which is $2460240.0676 + 1206.7099 - 2461222.5 = 224.28$ days later, on 10 February 2027.
:::

::: answer exr:rts-multiple
(a) $e_{n+1}/e_n \to 1 - 1/m$. (b) The ratio tends to 0, and $e_{n+1} \approx g'(r)\, e_n^2/(m\, g(r))$. (c) Odd $m$: $(x - 1)^3$ changes sign at 1, and $(x - 1)^2$ does not.
:::

::: solution exr:rts-multiple
(a) $f'(x) = (x - r)^{m - 1}[m g(x) + (x - r) g'(x)]$. So $f(x_n)/f'(x_n) = e_n g(x_n)/(m g(x_n) + e_n g'(x_n))$. The Newton step then gives
$$ e_{n+1} = e_n - \frac{e_n g(x_n)}{m g(x_n) + e_n g'(x_n)} = e_n\, \frac{(m - 1) g(x_n) + e_n g'(x_n)}{m g(x_n) + e_n g'(x_n)}. $$
As $e_n \to 0$, $g(x_n) \to g(r) \ne 0$ and $e_n g'(x_n) \to 0$, so the fraction tends to $(m - 1)/m = 1 - 1/m$. The error shrinks by a fixed factor, so the convergence is linear: by 1/2 for $m = 2$ and by 2/3 for $m = 3$. (b) With the factor $m$,
$$ e_{n+1} = e_n - \frac{m e_n g(x_n)}{m g(x_n) + e_n g'(x_n)} = \frac{e_n^2 g'(x_n)}{m g(x_n) + e_n g'(x_n)}. $$
So $e_{n+1}/e_n \to 0$, and in fact $e_{n+1} \approx g'(r) e_n^2/(m g(r))$, which is quadratic again. The rule needs $m$ to be known. (c) Near $r$, $g$ keeps the sign of $g(r)$, so $f$ changes sign at $r$ exactly when $(x - r)^m$ does, that is, for odd $m$. $(x - 1)^3$ is $-1$ at 0 and 1 at 2, and bisection finds 1. $(x - 1)^2$ is positive on both sides, so no bracket exists.
:::

## The secant method

::: answer exr:rts-orders
(a) Secant: 1.630 and 1.610. Newton: 2.000. (b) Newton wins per evaluation when $w < 0.440$.
:::

::: solution exr:rts-orders
(a) For the secant method, $\ln(1.46 \times 10^{-9}/3.97 \times 10^{-6})/\ln(3.97 \times 10^{-6}/5.08 \times 10^{-4}) = -7.908/-4.852 = 1.630$. The next three errors give $-12.735/-7.908 = 1.610$. Both are close to 1.618. For Newton, $\ln(2.276 \times 10^{-14}/1.774 \times 10^{-7})/\ln(1.774 \times 10^{-7}/4.947 \times 10^{-4}) = -15.869/-7.933 = 2.000$. (b) One Newton step costs $1 + w$ evaluations and raises the error to the power 2. With $k$ evaluations it takes $k/(1 + w)$ steps, so the error is raised to the power $2^{k/(1 + w)} = (2^{1/(1 + w)})^k$. That is the order $2^{1/(1 + w)}$ per evaluation. It beats 1.618 when $1/(1 + w) > \ln 1.618/\ln 2 = 0.6942$, which is $w < 0.440$. So the derivative must cost less than 44 percent of $f$.
:::

::: answer exr:rts-secant-law
(c) $e_{n+1} = \dfrac{f[r, x_n, x_{n-1}]}{f[x_{n-1}, x_n]}\, e_n e_{n-1}$. (d) The numerator tends to $f''(r)/2$ and the denominator to $f'(r)$.
:::

::: hint exr:rts-secant-law
In (c), use the definition of $f[a, b, c]$ with $a = r$, $b = x_n$ and $c = x_{n-1}$, and note that $f[a, b] = f[b, a]$. In (d), the quadratic $p$ through the three points $(a, f(a))$, $(b, f(b))$ and $(c, f(c))$ has $p'' = 2f[a, b, c]$. Apply Rolle's theorem twice to $f - p$, which is zero at $a$, $b$ and $c$.
:::

::: solution exr:rts-secant-law
(a) Since $f(r) = 0$, the definition gives $f[x_n, r] = (f(r) - f(x_n))/(r - x_n) = f(x_n)/(x_n - r)$. Multiplying by $e_n = x_n - r$ gives $f(x_n) = f[x_n, r]\, e_n$.

(b) The fraction $(x_n - x_{n-1})/(f(x_n) - f(x_{n-1}))$ in @eq:rts-secant is $1/f[x_{n-1}, x_n]$. So the step is $x_{n+1} = x_n - f(x_n)/f[x_{n-1}, x_n]$. Subtracting $r$ from both sides gives $e_{n+1} = e_n - f(x_n)/f[x_{n-1}, x_n]$. By (a) the last term is $e_n f[x_n, r]/f[x_{n-1}, x_n]$. Taking $e_n$ out gives $e_{n+1} = e_n\,(f[x_{n-1}, x_n] - f[x_n, r])/f[x_{n-1}, x_n]$.

(c) With $a = r$, $b = x_n$ and $c = x_{n-1}$ the definition reads $f[r, x_n, x_{n-1}] = (f[x_n, x_{n-1}] - f[r, x_n])/(x_{n-1} - r)$. The two-point differences do not depend on the order of their points, so $f[x_n, x_{n-1}] = f[x_{n-1}, x_n]$ and $f[r, x_n] = f[x_n, r]$. The denominator $x_{n-1} - r$ is $e_{n-1}$. Hence $f[x_{n-1}, x_n] - f[x_n, r] = f[r, x_n, x_{n-1}]\, e_{n-1}$. Putting this into (b) gives the law of (c). No step used an approximation, so the law is exact.

(d) Let $p$ be the quadratic through $(a, f(a))$, $(b, f(b))$ and $(c, f(c))$. In Newton's form, $p(x) = f(a) + f[a, b](x - a) + f[a, b, c](x - a)(x - b)$. It matches $f$ at $a$ and $b$ by its first two terms, and at $c$ by the definition of $f[a, b, c]$. Its second derivative is the constant $2f[a, b, c]$. The function $g = f - p$ is zero at the three points. By Rolle's theorem $g'$ is zero at two points between them, and $g''$ at one point $\eta$ between those. So $f''(\eta) = p'' = 2f[a, b, c]$. By the mean value theorem $f[x_{n-1}, x_n] = f'(\zeta)$ for some $\zeta$ between $x_{n-1}$ and $x_n$. As $x_{n-1}$ and $x_n$ approach $r$, so do $\eta$ and $\zeta$. Since $f''$ and $f'$ are continuous, the factor tends to $f''(r)/(2f'(r)) = C$. The condition $f'(r) \ne 0$ keeps the denominator away from 0 near the root. This is @eq:rts-secant-error, with the same conditions as the Newton law @eq:rts-newton-error.
:::

::: answer exr:rts-beam
(a) 1.875104, 4.694091, 7.854757 and 10.995541. (c) 6.267.
:::

::: solution exr:rts-beam
(a) $f(0) = 2$, and the signs change in $[1.5, 2]$, $[4.5, 5]$, $[7.5, 8]$ and $[10.5, 11]$. `Safe` gives $x_1 = 1.875104$, $x_2 = 4.694091$, $x_3 = 7.854757$ and $x_4 = 10.995541$. (b) Write the equation as $\cos x = -1/\cosh x$. For large $x$ the right side tends to 0, so $\cos x$ does too, and the roots approach the zeros $(2n - 1)\pi/2$ of $\cos x$. These are 1.570796, 4.712389, 7.853982 and 10.995574. The differences are 0.3043, $-0.0183$, $7.8 \times 10^{-4}$ and $-3.4 \times 10^{-5}$. The last three shrink by a factor of about $e^{\pi} = 23$ each, since $\cosh x$ grows by that factor from one zero of $\cos x$ to the next. (c) $(4.694091/1.875104)^2 = 6.267$, so the second mode is not a harmonic of the first. (d) Between two samples $f$ can cross the axis twice and end with the same sign it began with. Then the scan sees no change. With the step 4 the samples 0, 4, 8, 12 give $f = 2$, $-16.8$, $-215.9$ and $6.9 \times 10^4$. The roots 4.694 and 7.855 both lie in $[4, 8]$, and both are missed. Choose the step below the smallest spacing of the roots. Here that is $4.694 - 1.875 = 2.8$, between the first two roots; the later spacings are near $\pi$. An estimate such as (b) gives these spacings before any search.
:::
