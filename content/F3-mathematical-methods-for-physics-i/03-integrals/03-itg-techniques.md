---
title: Substitution and parts
---

A mass on a spring is fast in the middle of its swing and slow near the ends. The time it takes is a sum of small times $\mathrm{d}x/v$, an integral whose antiderivative you do not see at once. Some you can read from a table of derivatives backwards: $x^3/3$ for $x^2$, $-\cos x$ for $\sin x$, $\ln x$ for $1/x$. Many others need one of two methods first. Substitution comes from the chain rule, and integration by parts comes from the product rule. Each method changes an integral into another one, which you hope is in the table.

## Substitution

The chain rule says that $\frac{\mathrm{d}}{\mathrm{d}x} G(u(x)) = G'(u)\,u'(x)$. Read it backwards. An integrand of the form $f(u(x))\,u'(x)$ has the antiderivative $G(u(x))$, where $G' = f$. In the notation of elements, $u'(x)\,\mathrm{d}x = \mathrm{d}u$, and
$$ \int_a^b f(u(x))\,u'(x)\,\mathrm{d}x = \int_{u(a)}^{u(b)} f(u)\,\mathrm{d}u . $$ {#eq:itg-substitution}
The limits change with the variable: when $x$ runs from $a$ to $b$, $u$ runs from $u(a)$ to $u(b)$. In the picture of strips, a substitution stretches the horizontal axis. A strip of the width $\mathrm{d}x$ becomes a strip of the width $\mathrm{d}u = u'(x)\,\mathrm{d}x$. The height drops by the factor $u'$, so each strip keeps its area.

A common case has $u = x^2$. Then $\mathrm{d}u = 2x\,\mathrm{d}x$, and an integrand with a factor $x$ in front of a function of $x^2$ becomes simple:
$$ \int_0^X x\,e^{-ax^2}\,\mathrm{d}x = \frac{1}{2}\int_0^{X^2} e^{-au}\,\mathrm{d}u = \frac{1}{2a}\Bigl( 1 - e^{-aX^2} \Bigr) . $$ {#eq:itg-x-gauss}
Without the factor $x$ this substitution does not help, and $\int e^{-ax^2}\,\mathrm{d}x$ has no formula in the elementary functions. @sec:itg-gaussian finds its value over the whole axis by another route.

::: example ex:itg-quarter-period (The period of a spring from an integral)
A body of mass $m = \qty{0.50}{kg}$ on a spring with $k = \qty{200}{N/m}$ oscillates with the amplitude $A$. Energy conservation gives its speed at the position $x$: $\tfrac12 mv^2 + \tfrac12 kx^2 = \tfrac12 kA^2$, so $v = \omega\sqrt{A^2 - x^2}$, with $\omega = \sqrt{k/m}$. Find the time it takes to move from the middle, $x = 0$, to the end, $x = A$.

*Element.* The body covers the short distance $\mathrm{d}x$ in the time $\mathrm{d}t = \mathrm{d}x/v$. So the time is
$$ t_{1/4} = \int_0^A \frac{\mathrm{d}x}{\omega\sqrt{A^2 - x^2}} . $$
The integrand grows without limit at $x = A$, where the body stops. The area under it is still finite, as the substitution shows.

*Substitution.* Put $x = A\sin\theta$. Then $\mathrm{d}x = A\cos\theta\,\mathrm{d}\theta$ and $\sqrt{A^2 - x^2} = A\cos\theta$. When $x$ runs from 0 to $A$, $\theta$ runs from 0 to $\pi/2$. By @eq:itg-substitution,
$$ t_{1/4} = \int_0^{\pi/2} \frac{A\cos\theta\,\mathrm{d}\theta}{\omega A\cos\theta} = \frac{1}{\omega}\int_0^{\pi/2} \mathrm{d}\theta = \frac{\pi}{2\omega} . $$ {#eq:itg-quarter-period}
*Numbers.* $\omega = \sqrt{(\qty{200}{N/m})/(\qty{0.50}{kg})} = \qty{20}{rad/s}$, and $t_{1/4} = \pi/(\qty{40}{rad/s}) = \qty{0.0785}{s}$.

*Check.* The whole period is four such times, $T = 2\pi/\omega = \qty{0.314}{s}$, the period of school physics for a mass on a spring. The amplitude cancelled: a large swing covers more distance at a higher speed, in the same time. The units work: $\mathrm{d}x/v$ is in seconds. After the substitution, the integral over $\theta$ is a pure number, and $1/\omega$ carries the seconds.
:::

::: figure fig:itg-substitution {fig=f3-03-substitution width=1}
The substitution of @ex:itg-quarter-period. (a) The integrand $1/v$ against $x$, from 0 to $A$. It grows without limit at $x = A$, and the shaded area is the time $t_{1/4}$. (b) The same integral in the variable $\theta$, with $x = A\sin\theta$. The integrand is the constant $1/\omega$, and the area is a rectangle of the width $\pi/2$.
:::

A good substitution often makes the new variable a pure number, as $\theta$ or $x/A$. The scale of the problem, with its units, then moves out in front of the integral, where you can check it. What remains is a number that you compute once for all problems of the kind.

## Integration by parts

The product rule says that $(uv)' = u'v + uv'$. Integrate both sides from $a$ to $b$, and move one term across:
$$ \int_a^b u\,\frac{\mathrm{d}v}{\mathrm{d}x}\,\mathrm{d}x = \Bigl[ uv \Bigr]_a^b - \int_a^b v\,\frac{\mathrm{d}u}{\mathrm{d}x}\,\mathrm{d}x . $$ {#eq:itg-parts}
The method moves the derivative from one factor to the other. It helps when the derivative makes one factor simpler, as $x$ becomes 1. The other factor should have an antiderivative that is no harder, as $e^x$ or $\sin x$ have. @fig:itg-parts shows the rule as two areas that fill a rectangle.

::: figure fig:itg-parts {fig=f3-03-parts width=0.7}
Integration by parts as areas. A curve runs from the point $(u(a), v(a))$ to the point $(u(b), v(b))$. The area $\int v\,\mathrm{d}u$ below the curve and the area $\int u\,\mathrm{d}v$ left of it add to the large rectangle $u(b)v(b)$ minus the small one $u(a)v(a)$.
:::

::: example ex:itg-mean-life (The mean life of a nucleus)
A sample of radioactive nuclei has $N_0$ nuclei at $t = 0$. The number left at the time $t$ is $N_0 e^{-t/\tau}$, so the number that decay between $t$ and $t + \mathrm{d}t$ is $(N_0/\tau)\,e^{-t/\tau}\,\mathrm{d}t$. Find the mean life of a nucleus, the mean of $t$ over all the decays. For a nucleus with a half-life of \qty{10.0}{min}, find $\tau$ and the mean life.

*Element.* Each decay at the time $t$ counts with the weight $t$, as in a centre of mass (@eq:itg-cm). The fraction of the nuclei that decay in $\mathrm{d}t$ is $e^{-t/\tau}\,\mathrm{d}t/\tau$, so the mean life is the integral of $t\,e^{-t/\tau}/\tau$ over all times. Stop first at a time $T$ and let $T$ grow later; @sec:itg-improper treats such limits.

*Parts.* Take $u = t$, which becomes 1 under the derivative, and $\mathrm{d}v/\mathrm{d}t = e^{-t/\tau}/\tau$, so $v = -e^{-t/\tau}$. By @eq:itg-parts,
$$ \int_0^T \frac{t}{\tau}\,e^{-t/\tau}\,\mathrm{d}t = \Bigl[ -t\,e^{-t/\tau} \Bigr]_0^T + \int_0^T e^{-t/\tau}\,\mathrm{d}t = -T e^{-T/\tau} + \tau\bigl( 1 - e^{-T/\tau} \bigr) . $$
As $T$ grows, $e^{-T/\tau}$ falls faster than $T$ grows, both terms with $T$ tend to zero, and the mean life is $\tau$.

*Numbers.* Half of the nuclei are left at the half-life: $e^{-t_{1/2}/\tau} = \tfrac12$, so $\tau = t_{1/2}/\ln 2 = \qty{10.0}{min}/0.6931 = \qty{14.43}{min}$. The mean life is \qty{14.43}{min}, longer than the half-life.

*Check.* The mean is longer than the half-life because the few nuclei that live for many half-lives pull it up, as in @fig:itg-decay. The units: $t/\tau$ and $\mathrm{d}t/\tau$ are pure numbers in the integrand, so the answer is in units of time, $\tau$.
:::

::: figure fig:itg-decay {fig=f3-03-decay width=0.8}
The fraction of the nuclei that decay per unit time, $e^{-t/\tau}/\tau$, against the time. Half of the decays come before the half-life $t_{1/2} = 0.693\tau$. The mean life $\tau$ is later, because the long tail of late decays counts with large weights.
:::

## A table, a computer and a check

The same few integrals come back all over physics. The table below collects the ones that this chapter and the next ones use. Each line is a derivative read backwards, so you can check it by its derivative. Add a constant to each antiderivative.

| Integrand $f(x)$ | Antiderivative $G(x)$ | Where |
| --- | --- | --- |
| $x^n$, $n \ne -1$ | $x^{n+1}/(n+1)$ | the spring, the cone |
| $1/x$ | $\ln\lvert x \rvert$ | the rod of @ex:itg-rod-charge |
| $e^{ax}$ | $e^{ax}/a$ | decay, @sec:itg-improper |
| $x\,e^{ax}$ | $e^{ax}(x/a - 1/a^2)$ | the mean life |
| $\sin ax$, $\cos ax$ | $-\cos(ax)/a$, $\sin(ax)/a$ | oscillations |
| $\sin^2 x$ | $x/2 - \sin(2x)/4$ | the mean power |
| $1/\sqrt{a^2 - x^2}$ | $\arcsin(x/a)$ | the period of a spring |
| $1/(a^2 + x^2)$ | $\arctan(x/a)/a$ | the field of a charged sheet |
| $x\,e^{-ax^2}$ | $-e^{-ax^2}/(2a)$ | the speeds of molecules |
| $1/(x^2 + d^2)^{3/2}$ | $x/\bigl(d^2\sqrt{x^2 + d^2}\bigr)$ | the field of a line, @sec:itg-improper |
| $\ln x$ | $x\ln x - x$ | Stirling's formula, $\ln N! \approx N\ln N - N$ |

A program of computer algebra knows these and many more. In SymPy, `integrate(x*exp(-a*x**2), x)` returns the line of the table. For an integral with no elementary antiderivative, the program names a special function: `integrate(exp(-x**2), (x, 0, 2))` returns $\tfrac{\sqrt{\pi}}{2}\operatorname{erf}(2)$, the error function of @sec:itg-gaussian. Tables and programs rarely get a sign or a factor wrong, but you can when you copy. A program may also take a letter to be complex or negative unless you say otherwise. Then it answers a question different from yours.

So check every antiderivative by its derivative. For the field of a line, the derivative of $x(x^2 + d^2)^{-1/2}$ is $(x^2 + d^2)^{-1/2} - x^2(x^2 + d^2)^{-3/2} = d^2(x^2 + d^2)^{-3/2}$, and the factor $1/d^2$ of the table removes the $d^2$. Then check the units. If $x$ and $d$ are lengths, the integrand is in $\mathrm{m^{-3}}$, and the integral over $\mathrm{d}x$ is in $\mathrm{m^{-2}}$. The antiderivative $x/(d^2\sqrt{x^2 + d^2})$ is in $\mathrm{m^{-2}}$ too. Last, check a limit that you know. For small $a$, the antiderivative $e^{ax}/a$ grows without limit. But the integral from 0 to $X$ is $(e^{aX} - 1)/a$, and it tends to $X$, the integral of 1, as it must.

::: check chk:itg-techniques
1. Find $\int_0^1 x\,e^{-x^2}\,\mathrm{d}x$ with the substitution $u = x^2$.
2. Find $\int_0^\pi x\sin x\,\mathrm{d}x$ by parts. Which factor did you take as $u$, and why?
3. Check the line for $\ln x$ in the table of integrals by its derivative.
:::
