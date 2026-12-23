---
title: Taylor series
---

Many formulas of physics are too hard to use as they stand: the sine in the equation of a pendulum is one. Near one point, though, you can replace the function by something easier. Zoom in on the graph of $\cos x$ near $x = 0.5$, and the curve and its tangent become hard to tell apart. The tangent is the best straight line through the point: it has the value and the slope of the function there,
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ f(x) \approx f(a) + f'(a)\,(x - a) . $$ {#eq:ser-tangent-line}
This is the first idea of the chapter. A line is easy to work with, and near $a$ it is close to the function. How close? And can a better curve do better?

## The best polynomial near a point

A line matches two things at $a$: the value and the slope. A parabola can match three: the value, the slope and the bending, which is the second derivative. Try $p(x) = c_0 + c_1(x - a) + c_2(x - a)^2$. Its value at $a$ is $c_0$, its slope at $a$ is $c_1$, and its second derivative is $2c_2$ everywhere. To match $f$, take $c_0 = f(a)$, $c_1 = f'(a)$ and $c_2 = f''(a)/2$. A cubic matches the third derivative too. Its term $c_3(x - a)^3$ has the third derivative $6c_3 = 3!\,c_3$, so $c_3 = f'''(a)/3!$. The pattern goes on. The polynomial of order $n$ that matches the value and the first $n$ derivatives of $f$ at $a$ is
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ f(x) \approx f(a) + f'(a)\,(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(x - a)^n , $$ {#eq:ser-taylor}
the Taylor polynomial of order $n$. When the terms go on without end and their sum tends to $f(x)$, the sum is the Taylor series of $f$ about $a$. About $a = 0$ it is also called the Maclaurin series. Math 3.0 shows when the series tends to the function, in math3:N1, Chapters 9 and 15; here we use it.

Each new term is a correction to the one before, and near $a$ it is smaller. The powers $(x - a)^n$ shrink fast when $x - a$ is small, and the factorials $n!$ in the denominators grow fast. @fig:ser-best-polynomial shows the cosine with three of its polynomials. The constant is good only at the point, the parabola is good to about $x = \pm 0.5$, and the quartic to about $x = \pm 1$.

::: figure fig:ser-best-polynomial {fig=f3-02-best-polynomial width=0.85}
The function $\cos x$ (solid) and its Taylor polynomials about $x = 0$ of order 0, 2 and 4 (dashed): the constant 1, the parabola $1 - x^2/2$ and the quartic $1 - x^2/2 + x^4/24$. Each polynomial hugs the curve over a wider range than the one before.
:::

## The series of physics

Five series do most of the work in physics. Each follows from @eq:ser-taylor with $a = 0$.

For the sine, the derivatives at 0 go round a cycle of four: $\sin 0 = 0$, $\cos 0 = 1$, $-\sin 0 = 0$, $-\cos 0 = -1$, and then again. Only the odd powers survive, with alternating signs:
$$ \sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots $$ {#eq:ser-sin}
The cosine has the same cycle shifted by one, so only the even powers survive:
$$ \cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \dots $$ {#eq:ser-cos}
Here $x$ is an angle in radians. In degrees, every term would carry a factor $\pi/180$, and the series would lose its simple form. This is why physics measures angles in radians: the first term of $\sin x$ is $x$ only in radians. @fig:ser-sin-taylor shows how far the first four polynomials of the sine reach.

::: figure fig:ser-sin-taylor {fig=f3-02-sin-taylor width=1 interactive=taylor-terms}
The function $\sin x$ (solid) and its Taylor polynomials of order 1, 3, 5 and 7 (dashed), for $x$ from $-2\pi$ to $2\pi$. The polynomial of order 1 is the line $x$; each new term bends the polynomial back toward the sine over a wider range. On the site a slider adds terms.
:::

The exponential function is its own derivative, so all its derivatives at 0 are 1:
$$ e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \dots $$ {#eq:ser-exp}
Put $x = i\varphi$ in this series and sort the terms into the real ones and the ones with $i$. The real terms are the series of $\cos\varphi$, and the others are $i$ times the series of $\sin\varphi$. This gives Euler's formula $e^{i\varphi} = \cos\varphi + i\sin\varphi$, the turning arrow of Chapter 1, in a second way (@exr:ser-euler-series).

The binomial series is the series of a power. For $f(x) = (1 + x)^n$, the derivatives at 0 are $n$, $n(n - 1)$, $n(n - 1)(n - 2)$, and so on, so
$$ (1 + x)^n = 1 + nx + \frac{n(n - 1)}{2!}\,x^2 + \frac{n(n - 1)(n - 2)}{3!}\,x^3 + \dots $$ {#eq:ser-binomial}
For a whole number $n$ the series stops after the term $x^n$, and it is the expansion of school algebra. For any other $n$, as $n = \tfrac12$ for a square root or $n = -1$ for $1/(1 + x)$, it goes on without end. @fig:ser-binomial shows three cases.

::: figure fig:ser-binomial {fig=f3-02-binomial width=1}
The binomial rule $(1 + x)^n \approx 1 + nx$ for $n = \tfrac12$, $n = -1$ and $n = -2$, for $x$ from $-0.5$ to $0.5$. The exact curves are solid and the lines are dashed. All three lines go through $(0, 1)$ with the slope $n$, and the gap grows as $x^2$.
:::

The logarithm has the derivative $1/(1 + x) = 1 - x + x^2 - \dots$, and the series of $\ln(1 + x)$ is the sum of the integrals of these terms:
$$ \ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots $$ {#eq:ser-log}

These five series are the toolbox. With them you can expand any formula that is built from powers, roots, sines, exponentials and logarithms.

::: example ex:ser-sqrt (A square root by the binomial series)
Find $\sqrt{1.02}$ to six digits without a calculator.

*Estimate.* $\sqrt{1.02}$ is a little more than 1. The square root halves a small change: the answer is near $1.01$.

*Series.* Write $\sqrt{1.02} = (1 + x)^{1/2}$ with $x = 0.02$. @eq:ser-binomial with $n = \tfrac12$ gives $n(n - 1)/2! = -\tfrac18$ and $n(n - 1)(n - 2)/3! = \tfrac{1}{16}$:
$$ \sqrt{1 + x} = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16} - \dots = 1 + 0.01 - 0.00005 + 0.0000005 - \dots $$
The sum of the first three terms is $1.00995$, and the fourth term adds $0.0000005$, below the sixth digit.

*Check.* A calculator gives $\sqrt{1.02} = 1.0099505$. The three terms agree to $5 \times 10^{-7}$, the size of the first term left out. Square the answer: $1.00995^2 = 1.019999$. Each term is $x/4$ to $x/2$, that is 0.005 to 0.01, times the one before, so each term gains about two digits.
:::

## How many terms?

The terms of a series shrink only when the variable is small enough. For $e^x$, the term of order $n$ is $x/n$ times the term before. At $x = 0.1$ each term is at least ten times smaller than the one before: $1 + 0.1 + 0.005 + 0.000167 = 1.105167$, and the exact value is $1.105171$. Four terms give six digits. At $x = 3$ the terms grow at first, $1$, $3$, $4.5$, $4.5$, $3.375$, and fall only after $n = 3$. Eight terms give $19.85$, still 1.2 percent below $e^3 = 20.09$ (@fig:ser-exp-taylor). The series still works, but it needs many terms.

::: figure fig:ser-exp-taylor {fig=f3-02-exp-taylor width=0.85}
The function $e^x$ (solid) and its Taylor polynomials of order 1, 2, 3 and 5 (dashed), for $x$ from $-3$ to $3$. Near $x = 0$ all of them agree with $e^x$. At $x = 3$ the polynomial of order 5 is still 8 percent low.
:::

So the order you need depends on the size of $x$ and on the accuracy you want. Physics asks for few terms, because it chooses $x$ small: a ratio of two lengths, two speeds or two energies. @sec:ser-small-parameter turns this into a method, and @sec:ser-error says how to bound the error of the terms you leave out.

The Taylor series also explains the errors of the finite differences of @sec:ser-rates. Expand the two readings on each side of $t$:
$$ f(t \pm h) = f(t) \pm h f'(t) + \frac{h^2}{2} f''(t) \pm \frac{h^3}{6} f'''(t) + \dots $$
The forward difference $\bigl(f(t + h) - f(t)\bigr)/h$ is $f'(t) + (h/2)f''(t) + \dots$. In the central difference the terms in $h^2$ cancel, and $\bigl(f(t + h) - f(t - h)\bigr)/(2h) = f'(t) + (h^2/6)f'''(t) + \dots$. These are the errors of @eq:ser-difference-errors.

## Where a series fails

A Taylor series need not tend to the function for all $x$. The series of $\ln(1 + x)$ is the clearest case. At $x = 0.5$ its terms fall by about half each time, and 15 terms give $\ln 1.5 = 0.405465$ with an error below $10^{-6}$. At $x = 1$ the terms $1$, $-\tfrac12$, $\tfrac13$, $-\tfrac14$ fall slowly, and the partial sums creep toward $\ln 2 = 0.693147$. Ten terms give $0.6456$, and a thousand terms give $0.6926$, still wrong in the fourth digit. At $x = 1.5$ the terms grow, $(1.5)^n/n$, and the partial sums swing ever wider. The series fails, although $\ln 2.5$ exists (@fig:ser-log-radius).

::: figure fig:ser-log-radius {fig=f3-02-log-radius width=1}
(a) The function $\ln(1 + x)$ (solid) and its Taylor polynomials of order 1, 2, 5 and 10 (dashed), for $x$ from $-1$ to $2$. Inside $-1 < x < 1$ the polynomials tend to the curve; beyond $x = 1$ they swing away. (b) The partial sums of the series at $x = 0.5$, $x = 1$ and $x = 1.5$, against the number of terms. At $x = 0.5$ they settle fast, at $x = 1$ slowly, and at $x = 1.5$ never.
:::

The series of $\ln(1 + x)$ tends to the function only for $-1 < x \le 1$. The distance from the centre to the edge of this range is the radius of convergence, here 1. The binomial series of $(1 + x)^n$ for a power $n$ that is not a whole number has the radius 1 too. The reason is a point where the function breaks down: $\ln(1 + x)$ and $(1 + x)^{-1}$ are infinite at $x = -1$, and $(1 + x)^{1/2}$ has an infinite slope there. A series about 0 cannot reach past the nearest such point, in either direction.

Sometimes the point is hidden. The function $1/(1 + x^2)$ is smooth for every real $x$, but its series $1 - x^2 + x^4 - \dots$ fails for $\lvert x \rvert \ge 1$. The bad points are at $x = \pm i$, where $1 + x^2 = 0$. They lie off the real line, at the distance 1 from 0 in the complex plane of Chapter 1, and they set the radius. The series of $\sin x$, $\cos x$ and $e^x$ have no such points, and they tend to the function for every $x$. The factorials win in the end.

In physics, the edge of the radius has a meaning. The series of the period of a pendulum in @sec:ser-pendulum is a series in $\sin^2(\theta_0/2)$. It fails at $\theta_0 = 180^\circ$, where the pendulum stands upside down and its period is infinite.

::: check chk:ser-taylor
1. Write the Taylor polynomial of order 3 of $\sin x$ about $x = 0$, and use it to find $\sin 0.2$. Compare with a calculator.
2. Find the first three terms of the series of $1/\sqrt{1 - x}$ about $x = 0$.
3. Why does @eq:ser-log not give $\ln 3$? Write $\ln 3 = \ln 1.5 + \ln 2$, with $\ln 2 = -\ln(1 - \tfrac12)$, and find $\ln 3$ to three digits with the series.
:::
