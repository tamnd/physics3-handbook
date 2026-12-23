---
title: The Fourier series
---

A guitarist pulls the string aside with a pick and lets it go. Before the release the string is two straight pieces with a corner at the pick, a triangle. The triangle is not the shape of any one mode. But the wave equation is linear. If we can write the triangle as a sum of mode shapes,
$$ y(x, 0) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L} , $$
then each term moves as its own mode, with its own frequency, and the motion of the string is
$$ y(x, t) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L}\cos\omega_n t . $$ {#eq:stw-motion-sum}
The cosine in time starts each mode at its largest displacement and at rest, as the string is at rest at the release. Two questions remain. Can every shape of the string be written as a sum of sines? And how do we find the numbers $b_n$? This section answers both.

## The series {#sec:stw-sine-series}

::: definition def:stw-fourier-series (Fourier sine series)
The **Fourier series** of a function $y_0$ on the interval $0 \le x \le L$ is the sum
$$ y_0(x) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L} . $$ {#eq:stw-sine-series}
The numbers $b_n$ are the **Fourier coefficients** of $y_0$. They have the units of $y_0$.
:::

Each term is zero at $x = 0$ and at $x = L$, so the sum fits a string with fixed ends. [Daniel Bernoulli]{.idx key="Bernoulli, Daniel"} wrote the motion of a string as a sum of modes in 1753, and [Euler]{.idx key="Euler, Leonhard"} did not believe that a sum of smooth sines could make a shape with a corner. [Fourier]{.idx key="Fourier, Joseph"} showed in his work on heat, sent to the [Paris Academy]{.idx} in 1807 and printed in 1822, how to compute the coefficients of any shape [@fourier1822]. The proof that the sum gives back the shape came later; the statement is at the end of this section.

## Orthogonality {#sec:stw-orthogonality}

The series mixes all the coefficients in one sum, and we want them one at a time. One property of the mode shapes separates them. The integral of the product of two different mode shapes over the string is zero.

::: derivation der:stw-orthogonality (The mode shapes are orthogonal)
Take two whole numbers $n \ge 1$ and $n' \ge 1$. The formula $\sin\alpha\,\sin\beta = \tfrac12\left[\cos(\alpha - \beta) - \cos(\alpha + \beta)\right]$ gives
$$ \int_0^L \sin\frac{n\pi x}{L}\,\sin\frac{n'\pi x}{L}\,\mathrm{d}x = \frac12\int_0^L \cos\frac{(n - n')\pi x}{L}\,\mathrm{d}x - \frac12\int_0^L \cos\frac{(n + n')\pi x}{L}\,\mathrm{d}x . $$
For a whole number $j \ne 0$, the integral of $\cos(j\pi x/L)$ from $0$ to $L$ is $\frac{L}{j\pi}\sin(j\pi) = 0$: the cosine makes whole half turns, and its positive and negative parts cancel (math3:N1). When $n \ne n'$, both $n - n'$ and $n + n'$ are not zero, and both integrals vanish. When $n = n'$, the first integral is $\int_0^L 1\,\mathrm{d}x = L$ and the second vanishes. So
$$ \int_0^L \sin\frac{n\pi x}{L}\,\sin\frac{n'\pi x}{L}\,\mathrm{d}x = \begin{cases} L/2 & n = n' , \\ 0 & n \ne n' . \end{cases} $$ {#eq:stw-orthogonality}
:::

Functions whose product has the integral zero are called orthogonal. The word comes from vectors. Two perpendicular vectors have the dot product zero, and the integral of a product acts as a dot product for functions (math3:A1). @fig:stw-orthogonality shows the two cases: the product of two different modes is positive in some places and negative in others, and the areas cancel exactly. The product of a mode with itself is never negative, and its area is half the length of the string times one.

::: figure fig:stw-orthogonality {fig=m2-08-orthogonality width=1}
(a) The modes 1 and 2 of a string (thin curves) and their product (thick curve), with the area under the product shaded: the parts above and below the axis are equal. (b) The mode 2 and its square, whose area is $L/2$. Compare the shaded areas above and below the axis in each panel.
:::

## The coefficients {#sec:stw-coefficients}

Now multiply both sides of @eq:stw-sine-series by $\sin(n'\pi x/L)$ and integrate from $0$ to $L$. On the right, each term of the sum gives an integral of @eq:stw-orthogonality. All of them vanish except the term $n = n'$, which gives $b_{n'} L/2$. So the coefficient of the mode $n$ is
$$ b_n = \frac{2}{L}\int_0^L y_0(x)\sin\frac{n\pi x}{L}\,\mathrm{d}x . $$ {#eq:stw-coefficients}
The integral measures how much the shape looks like the mode $n$. It is the same step as finding the component of a vector along an axis: take the dot product with the unit vector of that axis. Each coefficient comes from its own integral, so adding more terms later does not change the coefficients already found.

::: derivation der:stw-pluck-coefficients (The coefficients of a plucked string)
A string is pulled aside at $x = d$ to the height $h$ and held at rest. Its shape is two straight lines:
$$ y_0(x) = \begin{cases} hx/d & 0 \le x \le d , \\ h(L - x)/(L - d) & d \le x \le L . \end{cases} $$
Write $k_n = n\pi/L$. Integration by parts gives, on the first piece,
$$ \int_0^d x\sin k_n x\,\mathrm{d}x = -d\,\frac{\cos k_n d}{k_n} + \frac{\sin k_n d}{k_n^2} , $$
and on the second piece, where $\sin k_n L = 0$,
$$ \int_d^L (L - x)\sin k_n x\,\mathrm{d}x = \frac{(L - d)\cos k_n d}{k_n} + \frac{\sin k_n d}{k_n^2} . $$
Multiply the first by $h/d$ and the second by $h/(L - d)$, and add. The cosine terms cancel, and the sum is $(h/d)\sin(k_n d)/k_n^2 + (h/(L - d))\sin(k_n d)/k_n^2 = hL\sin(k_n d)/(k_n^2 d(L - d))$. By @eq:stw-coefficients,
$$ b_n = \frac{2hL^2}{n^2\pi^2 d(L - d)}\sin\frac{n\pi d}{L} . $$ {#eq:stw-pluck-coefficients}
:::

Two facts stand out in @eq:stw-pluck-coefficients. The coefficients fall like $1/n^2$, so the high modes are weak. And the factor $\sin(n\pi d/L)$ is zero for each mode that has a node at the pluck point. @sec:stw-timbre uses both facts.

::: example ex:stw-pluck-middle (A pluck at the middle)
A string is plucked at its middle, $d = L/2$, to the height $h = \qty{5.0}{mm}$. Then $d(L - d) = L^2/4$ and @eq:stw-pluck-coefficients becomes $b_n = (8h/(n^2\pi^2))\sin(n\pi/2)$. The sine is $1, 0, -1, 0, 1, \dots$, so the even modes are missing. Estimate first: $8/\pi^2$ is about $0.8$, so the fundamental has about $\qty{4}{mm}$. In detail,
$$ b_1 = \frac{8h}{\pi^2} = \qty{4.05}{mm}, \qquad b_3 = -\frac{8h}{9\pi^2} = \qty{-0.450}{mm}, \qquad b_5 = \frac{8h}{25\pi^2} = \qty{0.162}{mm} . $$
At the middle of the string $\sin(n\pi/2)$ is $1$, $-1$, $1$ for these three modes, so the three terms add to $\qty{4.05}{mm} + \qty{0.450}{mm} + \qty{0.162}{mm} = \qty{4.66}{mm}$, already 93 percent of the height. The remaining 7 percent comes slowly from the many small terms of the higher modes.
:::

@fig:stw-pluck-terms builds the triangle from its modes, and @fig:stw-pluck-partial shows the partial sums of a pluck at a fifth of the length. Far from the corner the sum is close to the shape after a few terms. At the corner it needs many more, because a corner needs short waves.

::: figure fig:stw-pluck-terms {fig=m2-08-pluck-terms width=1}
(a) The modes 1, 3, 5 and 7 of a string plucked at its middle, each with the height $b_n$ of @ex:stw-pluck-middle. (b) Their sum (accent) on the triangle of the pluck (grey dashed). Look at where the sum of four terms differs most from the triangle.
:::

::: figure fig:stw-pluck-partial {fig=m2-08-pluck-partial width=1}
The partial sums of the series of a string plucked at one fifth of its length (accent), with the modes up to $N = 1$, $3$, $9$ and $27$, on the shape of the pluck (grey dashed). Watch the corner become sharp as $N$ grows.
:::

## A jump and the Gibbs overshoot {#sec:stw-gibbs}

A string cannot have a jump, but a signal can, and Chapter 9 needs such signals. The simplest one is a constant, $y_0(x) = h$ for $0 < x < L$. The series of @eq:stw-sine-series is zero at both ends, so near each end it must climb from $0$ to $h$ in a short distance. @eq:stw-coefficients gives
$$ b_n = \frac{2h}{L}\int_0^L \sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{2h}{n\pi}\left(1 - \cos n\pi\right) = \begin{cases} 4h/(n\pi) & n \text{ odd} , \\ 0 & n \text{ even} . \end{cases} $$ {#eq:stw-square-coefficients}
Outside the interval, the series repeats the shape upside down: it is $-h$ for $-L < x < 0$, and so on. So the series is a [square wave]{.idx}, which jumps from $-h$ to $h$ at each end of the string. Its coefficients fall only like $1/n$, more slowly than those of the pluck.

@fig:stw-square-partial shows the partial sums $S_N(x) = \sum_{n=1}^{N} b_n\sin(n\pi x/L)$ for $N = 1, 3, 9, 27$. In the middle they settle on $h$. Near each jump they overshoot. As $N$ grows, the overshoot moves closer to the jump and gets narrower, but it does not get lower. Its height tends to about 9 percent of the jump, $0.179h$ above $h$ for the jump of $2h$. This is the **Gibbs phenomenon**. [Wilbraham]{.idx key="Wilbraham, Henry"} found it in 1848 [@wilbraham1848], and [Gibbs]{.idx key="Gibbs, J. Willard"} described it again in 1899 [@gibbs1899]. @fig:stw-gibbs-zoom looks at the jump through a magnifying glass.

::: figure fig:stw-square-partial {fig=m2-08-square-partial width=1 interactive=stw-fourier-partial}
The partial sums $S_N$ of the series of the constant $h$ on $[0, L]$, for $N = 1$, $3$, $9$ and $27$ (accent), on the square wave that the series repeats (grey dashed). Look at the height of the first peak next to each jump.
:::

::: figure fig:stw-gibbs-zoom {fig=m2-08-gibbs-zoom width=0.9}
The part $0 \le x \le 0.15L$ of the string near the jump at $x = 0$, for $N = 9$, $27$ and $81$. The dotted line is at $1.179h$. Compare the heights of the three first peaks and their distances from the jump.
:::

The overshoot does not mean that the series fails. At each fixed point $x$ inside the string, $S_N(x)$ tends to $h$ as $N$ grows: the peak moves past the point toward the jump. But the largest error over the whole interval does not tend to zero. A sum of smooth sines can come as close as we like to a jump at each point, but not at all points at once.

## When the series works {#sec:stw-convergence}

The theorem that settles the question is proved in Math 3.0 (math3:N8). We state it for the shapes of this volume.

::: remark rem:stw-convergence (Convergence of the Fourier series)
Let $y_0$ be piecewise smooth on $[0, L]$: $y_0$ and $y_0'$ are continuous except at a finite number of points, where they have finite limits from each side.

- At each point $x$ with $0 < x < L$ where $y_0$ is continuous, the series @eq:stw-sine-series converges to $y_0(x)$. At a jump it converges to the mean of the two limits, $\tfrac12\left[y_0(x^-) + y_0(x^+)\right]$.
- When $y_0$ is also continuous on $[0, L]$ and $y_0(0) = y_0(L) = 0$, the convergence is [uniform]{.idx key="convergence!uniform"}: the largest error over the whole interval tends to zero, and there is no overshoot.
- The coefficients fall like $1/n$ when the shape (or its repeated, upside-down copy) has a jump, like $1/n^2$ when it has a corner, and faster when it is smoother.
:::

Every shape that a real string can take is continuous and zero at the ends, so its series converges everywhere with no overshoot. The square wave has a jump, and its series meets the Gibbs overshoot. @fig:stw-coefficient-decay shows the two rates of fall.

::: figure fig:stw-coefficient-decay {fig=m2-08-coefficient-decay width=0.8}
The size of the Fourier coefficients $\lvert b_n\rvert / h$ against $n$, on logarithmic axes, for the square wave (accent) and for the pluck at the middle (ink), with the lines $1/n$ and $1/n^2$ (dashed). Compare the slopes.
:::

::: simulation sim:stw-series (Partial sums and the overshoot) {sim=series}
The program `sims/M2/series` adds up the sine series of the square wave and of the pluck on a string of length 1 with fixed ends, and compares the partial sums with the shapes. For the square wave the first peak of the sum up to the harmonic $n$ is at $x = 1/(n + 1)$. Its overshoot is $0.137$ of the jump for $n = 1$, $0.0912$ for $n = 9$ and $0.0895$ for $n = 199$ and $n = 999$. The limit is $(2\,\mathrm{Si}(\pi)/\pi - 1)/2 = 0.0895$, where $\mathrm{Si}(\pi) = 1.8519$ is the sine integral. The root mean square error over the string still falls: it is $0.0450$ at $n = 199$ and $0.0201$ at $n = 999$, a factor $2.24 = \sqrt{999/199}$. So the series converges in the mean, as $n^{-1/2}$, but not uniformly near the jump. On $0.1 \le x \le 0.9$, away from the jumps, the largest error falls about as $1/n$, from $0.0989$ at $n = 20$ to $0.00206$ at $n = 1000$. For the pluck at $x = 0.2$ the largest error is at the corner, $0.0316$ at $n = 20$ and $0.000633$ at $n = 1000$. With $10^6$ harmonics, @eq:stw-parseval gives $1.999999189$ for the square wave against the exact $2$, and the missing tail is about $8/(\pi^2 n) = 8.1 \times 10^{-7}$. Change the harmonics of the sums with the flag `-square` and the pluck point with `-p`.
:::

## Parseval's identity {#sec:stw-parseval}

Square the series and integrate it over the string. By @eq:stw-orthogonality each product of two different modes gives zero, and each square gives $L/2$. So
$$ \frac{2}{L}\int_0^L y_0(x)^2\,\mathrm{d}x = \sum_{n=1}^{\infty} b_n^2 . $$ {#eq:stw-parseval}
This is Parseval's identity. The mean square of the shape is shared out among the modes, with no cross terms. For the square wave the left side is $2h^2$, and with @eq:stw-square-coefficients the right side is $(16h^2/\pi^2)(1 + 1/9 + 1/25 + \dots)$. So the identity also gives us the sum $1 + 1/3^2 + 1/5^2 + \dots = \pi^2/8$. @sec:stw-timbre uses @eq:stw-parseval to share the energy of a string among its modes.

::: check chk:stw-fourier-series
1. Find the Fourier coefficients of $y_0(x) = \qty{2.0}{mm}\,\sin(3\pi x/L) + \qty{0.5}{mm}\,\sin(7\pi x/L)$ on $[0, L]$ without an integral.
2. What value does the series of the constant $h$ give at $x = 0$, and at $x = L/2$? Use the sum $1 - 1/3 + 1/5 - \dots = \pi/4$.
3. A shape has a corner but no jump. About how much smaller is $b_{30}$ than $b_{10}$?
:::
