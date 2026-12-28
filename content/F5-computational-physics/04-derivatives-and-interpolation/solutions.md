---
title: Solutions
---

## Check yourself

::: answer chk:drv-ready
1. $f(x + h) = f(x) + h f'(x) + \tfrac12 h^2 f''(x) + \tfrac16 h^3 f'''(x) + \dots$
2. At most $\tfrac12\epsilon_\mathrm{m} \times 0.8415 = 9.3 \times 10^{-17}$.
3. The difference can be wrong by up to $2 \times 10^{-16}$, which is $2 \times 10^{-8}$ of $10^{-8}$.
4. $\sqrt{0.02^2 + 0.02^2}$ s $= 0.028$ s.
:::

::: answer chk:drv-differences
1. $D_+ f = (12.25 - 9)/0.5 = 6.5$, $D_- f = (9 - 6.25)/0.5 = 5.5$ and $D_0 f = (12.25 - 6.25)/1 = 6$. The central difference is exact. Its error is $h^2 f'''(\xi)/6$, and $f''' = 0$ for a quadratic.
2. The error falls as $h^2$, so $-9.00 \times 10^{-6}/100 = -9.00 \times 10^{-8}$. The table gives $-9.01 \times 10^{-8}$.
3. The record has no time beyond 100 m. The backward difference gives $10/(9.58 - 8.74) = 11.90$ m/s. It is the mean speed over the last 10 m, with a truncation error of order $h$ and an uncertainty of 0.40 m/s.
:::

::: answer chk:drv-best-step
1. At $h_+$, the first term is $\tfrac12\lvert f'' \rvert\sqrt{2\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'' \rvert} = \sqrt{\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'' \rvert/2}$. The second is $\epsilon_\mathrm{m}\lvert f \rvert/\sqrt{2\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'' \rvert}$, which is the same. Their sum is $E_+(h_+)$ of @eq:drv-forward-best.
2. $h_+ = \sqrt{2 \times 1.19 \times 10^{-7}} = 4.88 \times 10^{-4}$, and the bound is $4.88 \times 10^{-4}\sin 1 = 4.1 \times 10^{-4}$. Relative to $\cos 1$ that is $7.6 \times 10^{-4}$, about three correct digits.
3. The round-off term rules: $E_0 = 9.34 \times 10^{-5}$. The table shows $-3.03 \times 10^{-5}$, inside the bound.
:::

::: answer chk:drv-richardson
1. $0.539402 + (0.539402 - 0.536707)/3 = 0.540300$. From the unrounded differences it is 0.5403005, wrong by $-1.80 \times 10^{-6}$, as in the third row of `ExampleRichardson`.
2. $(1.2346 - 1.2386)/(1.2386 - 1.2396) = 4$, so $p = 2$. The limit is about $1.2396 + (1.2396 - 1.2386)/3 = 1.23993$.
3. $h/2 + (h/2 - h)/3 = h/3$. The error is still of order 1. The function has no third derivative at 0, so @eq:drv-even does not hold, and the error has a term in $h$ rather than $h^2$. The step only changes its constant.
:::

## Difference quotients

::: answer exr:drv-predict-check
(a) $-4.22 \times 10^{-3}$, from $h f''(\xi)/2$. (b) No. (c) Smaller: 0.21 m/s, against 0.29 m/s for independent speeds.
:::

::: solution exr:drv-predict-check
(a) The table of @sec:drv-differences gives $-4.22 \times 10^{-3}$. The law @eq:drv-forward-error predicts $-0.01 \times \sin 1/2 = -4.21 \times 10^{-3}$. The error falls tenfold with the step, as for any method of order 1.

(b) The smallest bounds are $1.77 \times 10^{-8}$ for the forward difference and $1.74 \times 10^{-11}$ for the central one. Both are far above the gap of $1.1 \times 10^{-16}$ between floats near 0.54. A lucky step may come closer than its bound, but no step can be relied on for 16 digits.

(c) The two speeds share $t(50)$, and their correlation is $-1/2$. The mean has the uncertainty 0.21 m/s, the same as the central speed. Ignoring the covariance would give $\sqrt{0.42^2 + 0.41^2}/2 = 0.29$ m/s.
:::

::: answer exr:drv-backward-error
(c) Below about $2.0 \times 10^{-3}$.
:::

::: solution exr:drv-backward-error
(a) Taylor's theorem with the Lagrange remainder gives $f(x - h) = f(x) - h f'(x) + \tfrac12 h^2 f''(\xi)$ for some $\xi$ in $[x - h, x]$. So $f(x) - f(x - h) = h f'(x) - \tfrac12 h^2 f''(\xi)$. Dividing by $h$ gives $D_- f(x) = f'(x) - h f''(\xi)/2$.

(b) A polynomial has continuous derivatives of every order, so @eq:drv-central-error and @eq:drv-second hold. For degree 2, $f''' = 0$ everywhere, and the error $h^2 f'''(\xi)/6$ vanishes. For degree 3, $f'''' = 0$, and the error $h^2 f''''(\xi)/12$ of the second difference vanishes.

(c) $(e^h - 1)/h - 1 = h/2 + h^2/6 + \dots$ The first term reaches $10^{-3}$ at $h = 2 \times 10^{-3}$, where the error is $1.0007 \times 10^{-3}$. So the step must be a little below $2.0 \times 10^{-3}$.
:::

::: answer exr:drv-gay
(a) Largest, 12.20 m/s, over 50 to 60 m. (b) $12.20 \pm 0.42$, $11.90 \pm 0.40$ and $12.05 \pm 0.21$ m/s. (c) Yes. (d) No.
:::

::: solution exr:drv-gay
(a) The mean speeds over the ten stretches are 5.66, 9.80, 10.99, 11.63, 11.90, 12.20, 12.05, 12.05, 11.90 and 11.76 m/s. The largest is 12.20 m/s over 50 to 60 m, with the uncertainty 0.42 m/s.

(b) The forward speed is $10/(6.36 - 5.54) = 12.20$ m/s and the backward speed $10/(5.54 - 4.70) = 11.90$ m/s. The central speed is $20/(6.36 - 4.70) = 12.05$ m/s. With $u(\Delta t) = 0.028$ s and $u(v) = v\,u(\Delta t)/\Delta t$, the uncertainties are 0.42, 0.40 and 0.21 m/s.

(c) The laser puts the top speed at 55.23 m, inside the stretch from 50 to 60 m where the mean speed is largest. A mean over 10 m cannot exceed the top speed, and 12.20 m/s equals it to the printed digits. The two agree.

(d) Bolt's largest mean is $12.35 \pm 0.43$ m/s, and Gay's is $12.20 \pm 0.42$ m/s. The times of the two runners are independent, so the difference is $0.15 \pm 0.60$ m/s. It is a quarter of its uncertainty, so the splits cannot tell the two top speeds apart. The laser record gives 12.34 and 12.20 m/s, a difference of 0.14 m/s.
:::

## The best step

::: answer exr:drv-second-best
(b) $h = (24\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'''' \rvert)^{1/4}$, with the bound $2\sqrt{\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'''' \rvert/6}$. (c) $2.70 \times 10^{-4}$ and $1.02 \times 10^{-8}$; about eight digits.
:::

::: solution exr:drv-second-best
(a) The three values carry errors of at most $\tfrac12\epsilon_\mathrm{m}$ times $\lvert f(x + h) \rvert$, $\lvert f(x) \rvert$ and $\lvert f(x - h) \rvert$. Doubling $f(x)$ is exact, so the middle term carries twice its error. For a small $h$ all three values are close to $f(x)$, and the errors add up to at most $\tfrac12\epsilon_\mathrm{m}(1 + 2 + 1)\lvert f \rvert = 2\epsilon_\mathrm{m}\lvert f \rvert$. Division by $h^2$ gives the bound.

(b) The total bound is $E(h) = h^2\lvert f'''' \rvert/12 + 2\epsilon_\mathrm{m}\lvert f \rvert/h^2$. Its derivative $h\lvert f'''' \rvert/6 - 4\epsilon_\mathrm{m}\lvert f \rvert/h^3$ is zero at $h^4 = 24\epsilon_\mathrm{m}\lvert f \rvert/\lvert f'''' \rvert$. There the two terms are equal, and their sum is $2\sqrt{\epsilon_\mathrm{m}\lvert f \rvert\,\lvert f'''' \rvert/6}$.

(c) For the sine at 1, $\lvert f \rvert = \lvert f'''' \rvert = \sin 1$. The best step is $(24\epsilon_\mathrm{m})^{1/4} = 2.70 \times 10^{-4}$, and the bound is $2\sin 1\sqrt{\epsilon_\mathrm{m}/6} = 1.02 \times 10^{-8}$. The printed errors at $10^{-3}$ and $10^{-4}$, $7.01 \times 10^{-8}$ and $3.03 \times 10^{-9}$, lie inside the bounds at those steps, $7.05 \times 10^{-8}$ and $3.8 \times 10^{-8}$. Relative to $\sin 1$ the best bound is $1.22 \times 10^{-8}$, about eight correct digits.
:::

::: answer exr:drv-large-x
(a) $2^{-33} = 1.16 \times 10^{-10}$; the step is $1.00117 \times 10^{-8}$. (b) $1.17 \times 10^{-3}$. (c) 6.5 percent, inside the 31 percent of the bound. (d) $h_+ = 0.078$, against 0.015 from the rule.
:::

::: solution exr:drv-large-x
(a) $10^6$ lies between $2^{19}$ and $2^{20}$, so the gap is $2^{19}\epsilon_\mathrm{m} = 2^{-33} = 1.16 \times 10^{-10}$. The step $10^{-8}$ is 85.9 gaps, so $x + h$ rounds to 86 gaps above $x$. The step taken is $86 \times 2^{-33} = 1.00117 \times 10^{-8}$.

(b) Dividing by $h$ would make the quotient too large by the ratio of the two steps, a relative error of $1.17 \times 10^{-3}$.

(c) The error is $6.46 \times 10^{-8}$, or 6.5 percent of $f' = 10^{-6}$. The round-off term is $\epsilon_\mathrm{m}\lvert f \rvert/h = 2.22 \times 10^{-16} \times 13.8/(1.00117 \times 10^{-8}) = 3.06 \times 10^{-7}$, 31 percent of $f'$. The truncation term $h\lvert f'' \rvert/2 = 5 \times 10^{-21}$ is negligible. The error lies well inside the bound.

(d) With $\lvert f \rvert = 13.8$ and $\lvert f'' \rvert = 10^{-12}$, @eq:drv-forward-best gives $h_+ = 0.0783$ and the bound $7.8 \times 10^{-14}$, a relative error of $7.8 \times 10^{-8}$. The rule gives $\sqrt{\epsilon_\mathrm{m}} \times 10^6 = 0.0149$, where the bound is $2.1 \times 10^{-7}$ of $f'$. The rule assumes that $\lvert f \rvert$ is about $\lvert x f' \rvert$, which is 1 here, while $\ln 10^6 = 13.8$. Either step is millions of times larger than $10^{-8}$.
:::

## Richardson extrapolation

::: answer exr:drv-five-point
(c) $-(0.2)^4\cos 1/30 = -2.88 \times 10^{-5}$.
:::

::: solution exr:drv-five-point
(a) With $h = 2k$, the two central differences are $D_0 f(x; 2k) = (f(x + 2k) - f(x - 2k))/(4k)$ and $D_0 f(x; k) = (f(x + k) - f(x - k))/(2k)$. @eq:drv-richardson-step is $(4D_0 f(x; k) - D_0 f(x; 2k))/3$. Over the common denominator $12k$, the numerator is $8(f(x + k) - f(x - k)) - (f(x + 2k) - f(x - 2k))$. That is the five-point formula.

(b) By @eq:drv-richardson-step the error is $-c_2 h^4/4$ to leading order, with $c_2 = f^{(5)}(x)/120$. With $h = 2k$ this is $-16k^4 f^{(5)}(x)/480 = -k^4 f^{(5)}(x)/30$.

(c) The second row uses $h = 0.4$ and $0.2$, so $k = 0.2$. With $f^{(5)} = \cos$, the error is $-0.0016 \times 0.5403/30 = -2.88 \times 10^{-5}$, against the printed $-2.87 \times 10^{-5}$.
:::

::: answer exr:drv-order-exp
(a) 2.000. (b) $2.83 \times 10^{-4}$; 2.7182818, wrong by $-3.5 \times 10^{-8}$. (c) 1.036; it computes a forward difference.
:::

::: solution exr:drv-order-exp
(a) $(2.722815 - 2.719415)/(2.719415 - 2.718565) = 0.003400/0.000850 = 4.000$, so $p = 2.000$. The unrounded values give 2.0007.

(b) The error of the last value is about $(b - c)/(2^p - 1) = 0.000850/3 = 2.83 \times 10^{-4}$. The improved value is $2.718565 - 0.000283 = 2.718282$. From the unrounded differences it is 2.7182818, which differs from $e$ by $-3.5 \times 10^{-8}$.

(c) $(2.858842 - 2.787386)/(2.787386 - 2.752545) = 2.051$, so $p = 1.036$. A central difference has order 2, so the program is wrong. Its values are those of the forward difference $(e^{1 + h} - e)/h$. It likely uses $f(x)$ where it should use $f(x - h)$, and divides by $h$ rather than $2h$.
:::
