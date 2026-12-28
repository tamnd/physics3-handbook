---
title: Solutions
---

## Check yourself

::: answer chk:qdr-ready
1. $\bigl[-\cos x\bigr]_0^\pi = 1 + 1 = 2$.
2. $T = h\bigl(\tfrac12 f_0 + f_1 + \dots + f_{n-1} + \tfrac12 f_n\bigr)$ with $h = (b - a)/n$ and $f_i = f(a + ih)$.
3. $0.54020 + (0.54020 - 0.53960)/3 = 0.54040$.
4. $\sqrt{N}\,\sigma$.
:::

::: answer chk:qdr-trapezoid
1. $T = 1 \times (0 + 1 + 4) = 5$ and $S = \tfrac13(0 + 4 + 8) = 4$. The exact value is 4. Simpson's rule is exact, because it is exact for every cubic. Its error contains $f''''$, which is 0 here.
2. $(0.742984 - 0.745866)/3 = -0.000961$. The true error is $-0.000959$.
3. The step falls by 3, so the error falls by $3^4 = 81$.
:::

::: answer chk:qdr-romberg
1. $1.974232 + (1.974232 - 1.896119)/3 = 2.000270$. The table gives 2.0002691699, which comes from the unrounded values.
2. $T_{1,1}$ is Simpson's rule with 2 panels, which is exact for every cubic.
3. The values are 1, 0, 1, 0 and 1. So $T = (\pi/2)(\tfrac12 + 0 + 1 + 0 + \tfrac12) = \pi$, which is exact.
:::

::: answer chk:qdr-gauss
1. For $t^2$ it gives $2 \times \tfrac13 = \tfrac23$, which is exact. For $t^4$ it gives $2 \times \tfrac19 = \tfrac29$, against $\tfrac25$.
2. $\tfrac59 \times 2 \times 0.6^2 = 0.4$, which is exact, since 4 is at most $2 \times 3 - 1$.
3. The nodes are $1 \pm 1/\sqrt3$, that is 0.42265 and 1.57735, and both weights are 1.
:::

::: answer chk:qdr-singular
1. $\int_{\theta_0 - h}^{\theta_0} \mathrm{d}\theta/\sqrt{(\theta_0 - \theta)\sin\theta_0} = 2\sqrt{h/\sin\theta_0}$.
2. $\theta_0 = 0.17453$ rad, so $P/P_0 = 1 + 0.030462/16 = 1.001904$.
3. $e^{-u/(1-u)}/(1 - u)^2$. As $u \to 1$ the exponential falls faster than any power grows, so the integrand and all its derivatives tend to 0. It is smooth at $u = 1$.
:::

::: answer chk:qdr-twice
1. From $b t^2/2 = 1$ m, $t = \sqrt{2/0.01}$ s $= 14$ s. For 1 km, $t = 447$ s, about 7.5 min.
2. $\sigma_v = 0.05 \times \sqrt{0.002 \times 10}$ m/s $= 0.0071$ m/s and $\sigma_x = 0.05 \times \sqrt{0.002 \times 1000/3}$ m $= 0.041$ m.
3. By @eq:qdr-drift-ratio the ratio is $(\sqrt3/2)\sqrt{8/2} = 1.73$. The residual offset drifts 1.7 times as far as the noise.
:::

## The trapezoid and Simpson rules

::: answer exr:qdr-predict-check
(a) $-0.0258$, from @eq:qdr-trapezoid-error. (b) The trapezoid rule, by a factor of about 9000. (c) 14 s.
:::

::: solution exr:qdr-predict-check
(a) `ExampleTrapezoid` gives $-2.577 \times 10^{-2}$. The error of order 2 falls by 4 when the panels double, from $-0.1039$ to about $-0.026$. With the mean of $f''$, @eq:qdr-trapezoid-error predicts $-\pi \times (\pi/8)^2/12 \times 2/\pi = -0.0257$.

(b) With 8 panels the trapezoid error is $1.25 \times 10^{-6}$ and the Simpson error $-1.15 \times 10^{-2}$, about 9000 times larger. The integrand is smooth and periodic over the interval.

(c) The drift $b t^2/2$ reaches 1 m at $t = \sqrt{2 \times 1/0.01}$ s $= 14.1$ s.
:::

::: answer exr:qdr-midpoint-simpson
(a) $-h^3 f''(m)/24$. (b) $(2M + T)/3$ has no term in $h^3$. (c) Its weights are $\tfrac{h}{6}(1, 4, 1)$ on each panel.
:::

::: solution exr:qdr-midpoint-simpson
(a) The midpoint rule gives $h f(m)$. The integral of the expansion is $h f(m) + h^3 f''(m)/24 + \dots$. Their difference is $-h^3 f''(m)/24$, up to a term in $h^5$.

(b) One panel of $T$ has the error $+h^3 f''(m)/12$, and one panel of $M$ has $-h^3 f''(m)/24$. In $2M + T$ these give $-h^3 f''/12 + h^3 f''/12 = 0$. Dividing by 3 keeps the right integral, since $2 + 1 = 3$.

(c) On one panel from $x_{i-1}$ to $x_i$, with the middle $m$, $2M + T = 2h f(m) + \tfrac{h}{2}\bigl(f(x_{i-1}) + f(x_i)\bigr)$. Divided by 3 that is $\tfrac{h}{6}\bigl(f(x_{i-1}) + 4f(m) + f(x_i)\bigr)$. With $k = h/2$ this is $\tfrac{k}{3}(f_{i-1} + 4f_m + f_i)$, one pair of panels of Simpson's rule with the step $k$.
:::

::: answer exr:qdr-simpson-estimate
(a) The 3 of @eq:qdr-two-step becomes $2^4 - 1 = 15$. (b) $+2.860 \times 10^{-4}$, against the true $+2.692 \times 10^{-4}$.
:::

::: solution exr:qdr-simpson-estimate
(a) For small $h$, $S(h) \approx I + C h^4$ and $S(h/2) \approx I + C h^4/16$. Their difference is $\tfrac{15}{16} C h^4$, which is 15 times the error of $S(h/2)$. So $S(h/2) - I \approx (S(h) - S(h/2))/15$.

(b) $(2.0045598 - 2.0002692)/15 = 2.860 \times 10^{-4}$. `ExampleTrapezoid` gives the true error $2.692 \times 10^{-4}$. The estimate is 6 percent too large, because with 4 panels the term in $h^6$ still matters.
:::

::: answer exr:qdr-root
(a) 2.74, 2.77 and 2.78, close to $2^{1.5} = 2.83$: the error falls as $h^{3/2}$. (b) $\sqrt{x}$ has no continuous second derivative on $[0, 1]$. (c) $S = \tfrac16(0 + 4 \times \tfrac14 \times 2 + 2) = \tfrac23$.
:::

::: solution exr:qdr-root
(a) The ratios are $2.338/0.8536 = 2.74$, $0.8536/0.3085 = 2.77$ and $0.3085/0.1108 = 2.78$. They approach $2^{3/2} = 2.83$, so the error falls as $h^{3/2}$.

(b) @eq:qdr-trapezoid-error needs $f''$ continuous on $[a, b]$. Here $f'' = -\tfrac14 x^{-3/2}$, which is infinite at $x = 0$. The first panel holds most of the error, and its share falls only as $h^{3/2}$.

(c) With $x = u^2$, $\mathrm{d}x = 2u\,\mathrm{d}u$ and $\sqrt{x} = u$. So the integral is $\int_0^1 2u^2\,\mathrm{d}u$. Simpson's rule with $h = \tfrac12$ uses the values 0, $\tfrac12$ and 2, and gives $\tfrac16(0 + 4 \times \tfrac12 + 2) = \tfrac23$. It is exact for a quadratic.
:::

## Romberg's table and Gauss rules

::: answer exr:qdr-romberg-exp
(a) The rows are 1.8591409; 1.7539311, 1.7188612; and 1.7272219, 1.7183188, 1.7182827. (b) $8.9 \times 10^{-3}$, $3.7 \times 10^{-5}$ and $8.6 \times 10^{-7}$. (c) Five.
:::

::: solution exr:qdr-romberg-exp
(a) Column 1: $1.7539311 + (1.7539311 - 1.8591409)/3 = 1.7188612$, and $1.7272219 + (1.7272219 - 1.7539311)/3 = 1.7183188$. Column 2: $1.7183188 + (1.7183188 - 1.7188612)/15 = 1.7182827$, from the unrounded entries.

(b) With $e - 1 = 1.7182818$, the last row has the errors $8.9 \times 10^{-3}$, $3.7 \times 10^{-5}$ and $8.6 \times 10^{-7}$. Each column gains about two digits.

(c) The trapezoid rule with 4 panels uses $e^x$ at 0, 0.25, 0.5, 0.75 and 1. The rows above reuse these values, so the table needs five values in all.
:::

::: answer exr:qdr-periodic
(a) The sum $\sum_j \cos(2\pi m j/n)$ is 0 unless $n$ divides $m$, and then it is $n$. (b) Only the terms with $m = n, 2n, \dots$ contribute an error. (c) $4\pi I_4(1) = 0.03440$ and $4\pi I_8(1) = 1.252 \times 10^{-6}$, as in the table.
:::

::: hint exr:qdr-periodic
In (a), write $\cos(2\pi m j/n)$ as the real part of $e^{2\pi i m j/n}$ and sum the geometric series. In (b), apply the rule to each term of the series, and use (a) for each.
:::

::: solution exr:qdr-periodic
(a) The rule with $h = 2\pi/n$ gives $h\sum_{j=0}^{n-1}\cos(2\pi m j/n)$; the two half values at 0 and $2\pi$ add to one full value. The sum is the real part of a geometric series with the ratio $e^{2\pi i m/n}$. If $n$ does not divide $m$, that ratio is not 1, and the sum of its $n$ powers is 0, which is the exact integral. If $n$ divides $m$, every term is 1, and the rule gives $hn = 2\pi$.

(b) The rule is linear, so it can be applied to the series term by term. The constant $I_0(1)$ gives $2\pi I_0(1) = Z$ exactly. A term $2I_m(1)\cos m\theta$ gives 0, the exact value, unless $n$ divides $m$. Then it gives $2\pi \times 2I_m(1)$. The error is the sum of these, $4\pi\bigl(I_n(1) + I_{2n}(1) + \dots\bigr)$.

(c) $4\pi \times 0.0027371 = 0.03440$ and $4\pi \times 9.9606 \times 10^{-8} = 1.2517 \times 10^{-6}$. These match the errors with 4 and 8 panels. The terms $I_{2n}(1)$ are far smaller. Since $I_n(1)$ is close to $1/(2^n n!)$, the error falls faster than any power of $1/n$.
:::

::: answer exr:qdr-gauss-three
(a) $t_1 = \sqrt{3/5}$, with the weights $\tfrac59$ at $\pm t_1$ and $\tfrac89$ at 0. (b) $P_3 = t(5t^2 - 3)/2$ vanishes at 0 and at $\pm\sqrt{3/5}$. (c) 0.24, against $\tfrac27 = 0.285714$: the error is $-0.045714$.
:::

::: solution exr:qdr-gauss-three
(a) A symmetric rule is exact for every odd power. It remains to fit $1$, $t^2$ and $t^4$, whose integrals are 2, $\tfrac23$ and $\tfrac25$. With the weight $w_0$ at 0 and $w_1$ at $\pm t_1$:
$$ w_0 + 2w_1 = 2, \qquad 2w_1 t_1^2 = \tfrac23, \qquad 2w_1 t_1^4 = \tfrac25. $$
Divide the third equation by the second: $t_1^2 = \tfrac35$. Then $w_1 = \tfrac13/\tfrac35 = \tfrac59$, and $w_0 = 2 - \tfrac{10}9 = \tfrac89$.

(b) $P_3 = \tfrac12 t(5t^2 - 3)$ is 0 at $t = 0$ and at $t^2 = \tfrac35$.

(c) The rule gives $2 \times \tfrac59 \times \bigl(\tfrac35\bigr)^3 = \tfrac{10}9 \times 0.216 = 0.24$. The integral is $\tfrac27 = 0.285714$. The error is $-0.045714$, since $t^6$ has the degree 6, beyond $2n - 1 = 5$.
:::

::: answer exr:qdr-gauss-exp
(a) 1.7178964, with the error $-3.85 \times 10^{-4}$. (b) The bounds are $-2.3 \times 10^{-4}$ and $-6.3 \times 10^{-4}$. (c) Gauss: Simpson's error is $+5.79 \times 10^{-4}$.
:::

::: solution exr:qdr-gauss-exp
(a) The nodes are $\tfrac12 \pm \tfrac12/\sqrt3$, that is 0.211325 and 0.788675, with the weights $\tfrac12$. The rule gives $\tfrac12(e^{0.211325} + e^{0.788675}) = 1.7178964$. With $e - 1 = 1.7182818$ the error is $-3.85 \times 10^{-4}$.

(b) With $n = 2$ and $b - a = 1$, @eq:qdr-gauss-error gives $-\tfrac{16}{5 \times 24^3} e^\xi = -2.31 \times 10^{-4}\, e^\xi$. For $\xi$ in $[0, 1]$ the error lies between $-2.31 \times 10^{-4}$ and $-6.29 \times 10^{-4}$. The true error is inside.

(c) Simpson's rule gives $\tfrac16(1 + 4e^{0.5} + e) = 1.7188612$, with the error $+5.79 \times 10^{-4}$. The Gauss rule is better with two values than Simpson's with three. Both are exact for cubics, but the Gauss rule gets there with fewer values because it chooses its nodes.
:::

## Infinite integrands and data

::: answer exr:qdr-small-swing
(a) $P/P_0 \approx 1 + k^2/4$. (b) $k = \sin(\theta_0/2) \approx \theta_0/2$. (c) At 30° it gives 1.017135, low by 0.03 percent. At 170° it gives 1.550, low by 36 percent.
:::

::: solution exr:qdr-small-swing
(a) For small $k$, $(1 - k^2\sin^2\varphi)^{-1/2} \approx 1 + \tfrac12 k^2\sin^2\varphi$. The mean of $\sin^2\varphi$ over $[0, \pi/2]$ is $\tfrac12$. So the integral is close to $\tfrac{\pi}{2}(1 + k^2/4)$, and $P/P_0 \approx 1 + k^2/4$.

(b) For small $\theta_0$, $k = \sin(\theta_0/2) \approx \theta_0/2$, so $k^2/4 \approx \theta_0^2/16$.

(c) At 30°, $\theta_0 = 0.5236$ rad, and $1 + \theta_0^2/16 = 1.017135$. That is low by $2.7 \times 10^{-4}$, or 0.03 percent. At 170°, $\theta_0 = 2.967$ rad, and the formula gives 1.550, low by 36 percent. Near the top the pendulum lingers, and no short series in $k$ can follow that.
:::

::: answer exr:qdr-tail
(a) Each step lowers the power of $x$ by one. (b) For large $x$, $e^x - 1$ is close to $e^x$. The formula is smaller than the tail. (c) $L = 21.3$.
:::

::: solution exr:qdr-tail
(a) $\int_L^\infty x^3 e^{-x}\,\mathrm{d}x = L^3 e^{-L} + 3\int_L^\infty x^2 e^{-x}\,\mathrm{d}x$. Two more steps give $3L^2 e^{-L} + 6L e^{-L} + 6e^{-L}$, so the total is $(L^3 + 3L^2 + 6L + 6)e^{-L}$.

(b) $x^3/(e^x - 1) = x^3 e^{-x}/(1 - e^{-x})$. For $x \ge L$ the denominator lies between $1 - e^{-L}$ and 1. So the tail exceeds the formula, by a fraction of about $e^{-L}$.

(c) $10^{-6}$ of the integral is $6.5 \times 10^{-6}$. The formula gives $1.9 \times 10^{-5}$ at $L = 20$ and $2.5 \times 10^{-7}$ at $L = 25$. Bisection gives $L = 21.3$.
:::

::: answer exr:qdr-offset-budget
(a) 0.3673 m, which differs from the ruler by 0.0043 m, 1.8 combined standard uncertainties. (b) 0.56 s. (c) $u(x) = 0.012$ m.
:::

::: solution exr:qdr-offset-budget
(a) The offset adds $\hat b T^2/2 = 0.01626 \times 0.75^2/2 = 0.0046$ m. The window would give 0.3673 m. The difference from 0.363 m is 0.0043 m, against the combined 0.0024 m. That is a discrepancy of 1.8 standard uncertainties, a warning but not proof. The offset is better removed.

(b) The ratio @eq:qdr-drift-ratio is 1 when $t/T_\mathrm{r} = \tfrac43$. So $T_\mathrm{r} = \tfrac34 \times 0.75$ s $= 0.56$ s. The 3.25 s at rest in the record are well above that.

(c) The residual offset gives $0.00174 \times 3^2/2 = 0.0078$ m, and the noise $0.0314 \times \sqrt{0.01 \times 27/3} = 0.0094$ m. In quadrature, $u(x) = 0.012$ m. The ratio @eq:qdr-drift-ratio is $(\sqrt3/2)\sqrt{3/3.25} = 0.83$, so the two drifts are close. A long push needs a longer rest.
:::

::: answer exr:qdr-noise-density
(a) $\sigma_v = \sigma_1\sqrt{t}$ and $\sigma_x = \sigma_1\sqrt{t^3/3}$. (b) $\sigma_1 = 0.00314$ m/s$^{3/2}$. (c) More readings at the same sensor give the same position noise.
:::

::: hint exr:qdr-noise-density
Put $\sigma = \sigma_1/\sqrt{\Delta t}$ into both formulas, and see where $\Delta t$ goes. For (b), the phone reads every 0.01 s.
:::

::: solution exr:qdr-noise-density
(a) Put $\sigma = \sigma_1/\sqrt{\Delta t}$ into @eq:qdr-noise-v: $\sigma_v = \sigma_1\sqrt{t}$. Into @eq:qdr-noise-x: $\sigma_x = \sigma_1\sqrt{t^3/3}$. Neither contains $\Delta t$.

(b) $\sigma_1 = \sigma\sqrt{\Delta t} = 0.0314 \times 0.1 = 0.00314$ m/s$^{3/2}$.

(c) A faster rate gives more readings, but each is noisier, and the integral comes out the same. The offset is untouched too. Only a better sensor, a longer rest, or a known rest during the motion reduces the drift.
:::
