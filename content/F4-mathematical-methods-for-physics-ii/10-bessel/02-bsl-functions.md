---
title: The Bessel functions
---

Chapter 8 found the modes of the hanging chain as a power series, and their zeros by summing it. Bessel's equation yields to the same tool. A series gives one solution that is finite at the centre, and a second solution blows up there. This section builds them, and then asks what they do far from the centre. That is where a drum and a lens need their zeros.

## A series that is finite at the centre

Try a power series that starts with some power $x^s$, $y = \sum_m a_m x^{m+s}$, in @eq:bsl-bessel. The terms $x^2y'' + xy' - n^2y$ give $\sum a_m\bigl((m + s)^2 - n^2\bigr)x^{m+s}$, and the term $x^2y$ shifts every power up by two. The lowest power, $x^s$, appears only once, so $a_0(s^2 - n^2) = 0$. Then $s = n$ or $s = -n$. Take $s = n$, the solution that stays finite at the centre. The power $x^{m+n}$ then gives $a_m\,m(m + 2n) = -a_{m-2}$. The odd terms are all zero, and each even term is $-(x/2)^2/\bigl(j(j + n)\bigr)$ times the one before it. With the usual choice $a_0 = 1/(2^n n!)$,
$$ J_n(x) = \sum_{j=0}^{\infty}\frac{(-1)^j}{j!\,(j + n)!}\left(\frac{x}{2}\right)^{2j+n} . $$ {#eq:bsl-series}
This is the Bessel function of order $n$. For $n = 0$ the series is $J_0 = 1 - x^2/4 + x^4/64 - x^6/2304 + \dots$, and it converges for every $x$. The ratio of two terms falls as $1/j^2$, so the factorials win in the end. For a large $x$ they win late, and the partial sums follow $J_0$ for a while and then run off (@fig:bsl-series).

::: figure fig:bsl-series {fig=f4-10-series width=1}
The series of @eq:bsl-series for $J_0$. (a) $J_0$ from $x = 0$ to $12$ (accent) and the sums of its first two, four and eight terms (dashed). Each sum follows $J_0$ and then runs off to $\pm\infty$; more terms hold on longer. (b) The size of the terms $(x/2)^{2j}/(j!)^2$ at $x = 1$ and at $x = 8$ on a log scale. At $x = 1$ they fall from the start. At $x = 8$ they first grow to about 110 and fall only after $j = 4$.
:::

Put $x = 2\sqrt{z}$ in the series for $J_0$. Each term $(-1)^j(x/2)^{2j}/(j!)^2$ becomes $(-z)^j/(j!)^2$, so $J_0(2\sqrt{z}) = S(z)$, the series of the hanging chain in @eq:stl-chain-series. Chapter 8 had met $J_0$ without its name. Its zeros $1.4458$, $7.6178$ and $18.7218$ are $j^2/4$ for the zeros $j$ of $J_0$ below.

Two rules follow from the series term by term:
$$ J_0' = -J_1 , \qquad \bigl(xJ_1\bigr)' = xJ_0 . $$ {#eq:bsl-derivatives}
They play the part of $(\cos x)' = -\sin x$ and $(\sin x)' = \cos x$.

::: example ex:bsl-j0-one (J0(1) from the series)
Find $J_0(1)$ to six digits from @eq:bsl-series.

*Estimate.* The first two terms give $1 - 1/4 = 0.75$, and the third adds $1/64$. The answer is near $0.77$.

*Solution.* With $x = 1$ the terms are $(-1)^j/\bigl(4^j(j!)^2\bigr)$:
$$ J_0(1) = 1 - 0.25 + 0.015625 - 0.000434028 + 0.000006782 - 0.000000068 + \dots = 0.765198 . $$
The sum of the first five terms is $0.76519775$. The sixth term changes it by $6.8\times10^{-8}$, which leaves the sixth digit as it is.

*Check.* The terms alternate in sign and shrink, so the error of a partial sum is smaller than the first term left out. After five terms that is $6.8\times10^{-8}$, so six digits are safe. The same number is $S(\tfrac{1}{4})$ of the hanging chain.
:::

## Orders that are not whole

The factorial $(j + n)!$ needs a whole $n$. A sector of a drum and the spherical problems of the second half need orders such as $\tfrac{3}{2}$ and $\tfrac{1}{2}$. The gamma function carries the factorial to any positive number:
$$ \Gamma(s) = \int_0^{\infty} t^{s-1}e^{-t}\,\mathrm{d}t , \qquad \Gamma(s + 1) = s\,\Gamma(s) , \qquad \Gamma(n + 1) = n! . $$ {#eq:bsl-gamma}
The middle rule comes from one integration by parts, and with $\Gamma(1) = 1$ it gives the last. Another value is $\Gamma(\tfrac{1}{2}) = \sqrt{\pi}$, from the Gaussian integral. Replace $(j + n)!$ by $\Gamma(j + \nu + 1)$, and @eq:bsl-series defines $J_\nu$ for any order $\nu \ge 0$. For $\nu = \tfrac{1}{2}$ the series sums to $J_{1/2}(x) = \sqrt{2/(\pi x)}\,\sin x$, a sine that fades exactly as $1/\sqrt{x}$.

## The second solution

For a whole $n$ the other root, $s = -n$, gives nothing new: the series turns out to be $(-1)^nJ_n$. The second solution is the Bessel function of the second kind, $Y_n$, and it contains a logarithm. Near the centre $Y_0$ behaves as $(2/\pi)\ln(x/2)$, and $Y_n$ for $n \ge 1$ grows as $x^{-n}$ (@fig:bsl-functions). Like $\ln r$ for the pressed head, it is infinite at $r = 0$. A drum head with no hole in it therefore uses only $J_n$. A head with a hole in the middle, or the space between two pipes, needs both.

::: figure fig:bsl-functions {fig=f4-10-functions width=1}
The Bessel functions $J_0$ (accent), $J_1$ and $J_2$ (thinner), and $Y_0$ (dashed), from $x = 0$ to $20$. $J_0$ starts at $1$ and the others at $0$; all of them swing with a slowly falling height. $Y_0$ comes up from $-\infty$ at the centre. The dots are the zeros of $J_0$.
:::

## Far from the centre

For a large $x$ the terms $xy'$ and $n^2y$ in @eq:bsl-bessel are small next to $x^2y''$ and $x^2y$. Put $y = v/\sqrt{x}$. A short calculation turns @eq:bsl-bessel into
$$ v'' + \left(1 - \frac{n^2 - \tfrac{1}{4}}{x^2}\right)v = 0 . $$
For a large $x$ the fraction is small, so $v$ is close to a cosine of $x$. Matching the phase and the height to the series is harder, and math3:N23 does it. The result is
$$ J_n(x) \approx \sqrt{\frac{2}{\pi x}}\,\cos\left(x - \frac{n\pi}{2} - \frac{\pi}{4}\right) , \qquad x \gg 1 . $$ {#eq:bsl-large}
For $n = \tfrac{1}{2}$ the fraction is zero, and the form is exact, as the sine above showed.

The height falls as $1/\sqrt{x}$ for a reason. A ripple that spreads out from a stone in a pond carries its energy round a ring of length $2\pi r$. The energy is fixed, so the square of the height falls as $1/r$. A mode is two such ripples, one running out and one running in, and $J_n$ is their sum.

How large must $x$ be? At $x = 1$ the form gives $0.780$ against $J_0(1) = 0.765$, already within \qty{2}{\%}. At $x = 10$ it gives $-0.2468$ against $-0.2459$ (@fig:bsl-tail). For a larger order the form needs a larger $x$, since the fraction grows as $n^2$.

::: figure fig:bsl-tail {fig=f4-10-tail width=1 interactive=bsl-tail}
$J_0$ (accent) and its form far from the centre, @eq:bsl-large (dashed), from $x = 0$ to $30$. Near the centre the form runs off to infinity, while $J_0$ stays at $1$. Beyond the first zero the two curves are hard to tell apart. The dots at $x = 5$ mark $J_0(5) = -0.1776$ and the form, $-0.1704$. In the moving figure, set the order $n$ from $0$ to $3$ and move the point $x$, and read the two values and their difference.
:::

## The zeros

A drum needs the zeros of $J_n$, the places where it crosses the axis. The $k$th positive zero of $J_n$ is written $j_{n,k}$. The first few are in @tbl:bsl-zeros, computed from the functions and checked against [@olver2026].

| $n$ | $j_{n,1}$ | $j_{n,2}$ | $j_{n,3}$ | $j_{n,4}$ |
| --- | --- | --- | --- | --- |
| 0 | 2.4048 | 5.5201 | 8.6537 | 11.7915 |
| 1 | 3.8317 | 7.0156 | 10.1735 | 13.3237 |
| 2 | 5.1356 | 8.4172 | 11.6198 | 14.7960 |
| 3 | 6.3802 | 9.7610 | 13.0152 | 16.2235 |

: The first four zeros of $J_0$ to $J_3$. {#tbl:bsl-zeros}

Far out, @eq:bsl-large puts the zeros where the cosine is zero:
$$ j_{n,k} \approx \left(k + \frac{n}{2} - \frac{1}{4}\right)\pi . $$ {#eq:bsl-zeros-large}
For $J_0$ this gives $2.356$ for the first zero, \qty{2}{\%} low, and $11.781$ for the fourth, within $0.01$. The gaps between the zeros of $J_0$ are $3.115$, $3.134$, $3.138$ and $3.139$. They are not equal, but they grow toward $\pi$ (@fig:bsl-zeros). Between two zeros of $J_n$ there is always one zero of $J_{n+1}$.

::: figure fig:bsl-zeros {fig=f4-10-zeros width=1}
The zeros of the Bessel functions. (a) The zeros $j_{n,k}$ of $J_0$ to $J_3$ as dots on four lines, with the zeros of $J_0$ in accent. The dots of each line sit between the dots of the line below. (b) The gap between successive zeros of $J_0$ (accent) and of $J_1$, against $k$, closing in on $\pi$ (dashed). The gaps of $J_0$ grow toward it, and those of $J_1$ shrink.
:::

The radial equation @eq:bsl-sl has the weight $r$, and its modes on a disc of radius $a$ are $J_n(j_{n,k}r/a)$. By Chapter 8 two of them with the same $n$ and different $k$ are orthogonal with that weight. Their norm needs @eq:bsl-derivatives and some work (math3:N23):
$$ \int_0^a J_n\!\left(\frac{j_{n,k}\,r}{a}\right)J_n\!\left(\frac{j_{n,l}\,r}{a}\right)r\,\mathrm{d}r = \begin{cases} \tfrac{1}{2}a^2J_{n+1}(j_{n,k})^2 , & k = l , \\ 0 , & k \ne l . \end{cases} $$ {#eq:bsl-orthogonality}
With these integrals a shape on the disc splits into Bessel modes, as a shape on a string splits into sines.

::: check chk:bsl-functions
1. Write the first three terms of $J_1$ from @eq:bsl-series, and check $J_0' = -J_1$ on them.
2. Use @eq:bsl-large to estimate $J_0(20)$, and @eq:bsl-zeros-large to estimate $j_{1,3}$. Compare with $J_0(20) = 0.1670$ and @tbl:bsl-zeros.
3. Why can a drum head with no hole in it use only $J_n$, and not $Y_n$?
:::
