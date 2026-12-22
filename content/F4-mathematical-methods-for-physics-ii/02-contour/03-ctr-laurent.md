---
title: Poles and residues
---

Near a point where a function blows up, a Taylor series cannot describe it, because every power $z^n$ with $n \ge 0$ stays finite. A series that also has negative powers can. This section writes such series, sorts the points where a function fails into poles of each order, and finds the one coefficient that a closed integral keeps, the residue.

## Laurent series

Take $f(z) = 1/\bigl(z(z - 2)\bigr)$, which fails at $0$ and at $2$. For $0 < |z| < 2$, write $1/(z - 2) = -\tfrac{1}{2}/(1 - z/2)$ and expand the last factor as a geometric series in $z/2$:
$$ f(z) = -\frac{1}{2z}\Bigl(1 + \frac{z}{2} + \frac{z^2}{4} + \cdots\Bigr) = -\frac{1}{2z} - \frac{1}{4} - \frac{z}{8} - \frac{z^2}{16} - \cdots . $$
For $|z| > 2$ the geometric series in $z/2$ diverges, but one in $2/z$ converges: $1/(z - 2) = (1/z)/(1 - 2/z)$, and
$$ f(z) = \frac{1}{z^2}\Bigl(1 + \frac{2}{z} + \frac{4}{z^2} + \cdots\Bigr) = \frac{1}{z^2} + \frac{2}{z^3} + \frac{4}{z^4} + \cdots . $$
The same function has two different series in two rings round $0$, divided by the circle $|z| = 2$ that passes through the second point where $f$ fails (@fig:ctr-laurent-rings).

In general, a function that is analytic in a ring $r_1 < |z - z_0| < r_2$ has there one series in the powers of $z - z_0$, positive and negative,
$$ f(z) = \sum_{n = -\infty}^{\infty} a_n (z - z_0)^n , \qquad a_n = \frac{1}{2\pi i}\oint\frac{f(z)}{(z - z_0)^{n + 1}}\,\mathrm{d}z , $$ {#eq:ctr-laurent}
with the integral once round any circle about $z_0$ in the ring. This is the *Laurent series* of $f$ in the ring (math3:N5). The coefficients come from the same integrals as the derivatives in @eq:ctr-derivatives; when $f$ is analytic in the whole disc, the negative powers vanish and the series is the Taylor series.

::: figure fig:ctr-laurent-rings {fig=f4-02-laurent-rings width=1}
The two Laurent series of $1/\bigl(z(z - 2)\bigr)$. (a) The points $0$ and $2$ where the function fails (dots), the inner ring $0 < |z| < 2$ (shaded) and the outer ring $|z| > 2$, divided by the circle $|z| = 2$ (dashed). (b) The function on the real axis (ink) and the sums of the first 2, 4 and 8 terms of the inner series for $0 < x < 2$ and of the outer series for $x > 2$ (accent, dashed); the sums close in on the function in each ring and fail near $x = 2$.
:::

## Poles and their order

If the Laurent series round $z_0$, in a ring $0 < |z - z_0| < r$, has only a finite number of negative powers, the lowest one $(z - z_0)^{-p}$ sets the order: $z_0$ is a *pole of order* $p$, a simple pole for $p = 1$ and a double pole for $p = 2$. Near the pole the lowest power wins (@fig:ctr-poles), and $|f| \approx |a_{-p}|/s^p$ at the small distance $s$ from it. The point $0$ is a simple pole of $1/\bigl(z(z - 2)\bigr)$, with $a_{-1} = -\tfrac{1}{2}$, and so is the point $2$. A series with an infinite number of negative powers marks an *essential singularity*, as at $0$ for $e^{1/z} = 1 + 1/z + 1/(2z^2) + \cdots$, near which the function comes as close as you like to every complex value.

::: figure fig:ctr-poles {fig=f4-02-poles width=1}
Simple and double poles. (a) The level curves $|f| = 0.5$, $1$, $2$ and $4$ of $f = 1/(z^2 + 1)$, round its simple poles at $\pm i$ (dots). The levels $2$ and $4$ close round each pole, the level $1$ is a figure eight through $0$, and the level $0.5$, farther out, is one oval round both. (b) $|f|$ against the distance $s$ from the pole at $i$, along the imaginary axis upward, on logarithmic scales, for $1/(z^2 + 1)$ (ink) and for $1/(z^2 + 1)^2$ (accent). Close to the pole the graphs are straight lines with the slopes $-1$ and $-2$, the order of the pole.
:::

## The residue

Integrate the Laurent series once round a small circle about $z_0$, term by term. By @eq:ctr-one-over-z every power gives zero but $(z - z_0)^{-1}$, which gives $2\pi i$. So
$$ \oint f(z)\,\mathrm{d}z = 2\pi i\,a_{-1} , \qquad \operatorname{Res}_{z_0} f = a_{-1} . $$ {#eq:ctr-residue}
The coefficient $a_{-1}$ is the *residue* of $f$ at $z_0$, the one number of the series that a closed integral keeps. It is not the value of $f$ at $z_0$, which does not exist. Three rules find it without the whole series:

- at a simple pole, $\operatorname{Res}_{z_0} f = \lim_{z \to z_0}(z - z_0)\,f(z)$;
- if $f = g/h$ with $g(z_0) \ne 0$, $h(z_0) = 0$ and $h'(z_0) \ne 0$, the pole is simple and $\operatorname{Res}_{z_0} f = g(z_0)/h'(z_0)$;
- at a pole of order $p$,
$$ \operatorname{Res}_{z_0} f = \frac{1}{(p - 1)!}\,\lim_{z \to z_0}\frac{\mathrm{d}^{p - 1}}{\mathrm{d}z^{p - 1}}\Bigl((z - z_0)^p f(z)\Bigr) . $$ {#eq:ctr-residue-order}

The first rule follows from the series: $(z - z_0)f = a_{-1} + a_0(z - z_0) + \cdots$. The second follows from the first, because $h(z)/(z - z_0) \to h'(z_0)$. The third multiplies the series by $(z - z_0)^p$, which moves $a_{-1}$ to the power $p - 1$, where $p - 1$ derivatives pick it out. The residue of $1/\bigl(z(z - 2)\bigr)$ at $0$ is $1/(0 - 2) = -\tfrac{1}{2}$ by the first rule, as the inner series showed, and at $2$ it is $1/2$. The outer series has no power $1/z$, so the integral round the circle $|z| = 3$ is zero: it encloses both poles, and their residues cancel.

::: example ex:ctr-residues (The residues of two functions)
Find the residues of $1/(z^2 + 1)$ and of $e^{iz}/(z^2 + a^2)$, with $a > 0$, at each of their poles. Give the numbers for $a = 1$.

*Estimate.* Near $i$, $z^2 + 1 = (z - i)(z + i) \approx 2i(z - i)$, so $1/(z^2 + 1) \approx (1/2i)/(z - i)$: a simple pole with the residue $1/(2i) = -i/2$. Near $ia$, $e^{iz} \approx e^{i \cdot ia} = e^{-a}$, so the second residue should be close to $e^{-a}/(2ia)$.

*Solution.* Both functions have the form $g/h$ with $h = z^2 + a^2$, $h' = 2z$, and simple poles at $\pm ia$. For $1/(z^2 + 1)$, $g = 1$: the residue at $i$ is $1/(2i) = -0.5i$, and at $-i$ it is $1/(-2i) = 0.5i$. For $e^{iz}/(z^2 + a^2)$, $g = e^{iz}$:
$$ \operatorname{Res}_{ia} = \frac{e^{i \cdot ia}}{2ia} = -\frac{i\,e^{-a}}{2a} , \qquad \operatorname{Res}_{-ia} = \frac{e^{i \cdot (-ia)}}{-2ia} = \frac{i\,e^{a}}{2a} . $$
For $a = 1$ they are $-0.183940i$ and $1.359141i$. The factor $e^{iz}$ is small in the upper half plane and large in the lower one, which makes the two residues so different.

*Check.* By @eq:ctr-residue, the integral of $e^{iz}/(z^2 + 1)$ once round the circle of radius $0.5$ about $i$ is $2\pi i \times (-0.183940i) = \pi/e = 1.155727$. Summed numerically over 2000 equal steps of the circle, @eq:ctr-path-integral gives $1.155727$ as well. For $1/(z^2 + 1)$ the two residues add to zero, and so does the integral round a large circle, where $f \approx 1/z^2$.
:::

::: check chk:ctr-laurent
1. Write the first three terms of the Laurent series of $e^z/z^2$ round $0$, and give the residue.
2. Find the residue of $z/(z^2 - 4)$ at $z = 2$.
3. Find the residue of $1/(z - 1)^2$ at $z = 1$.
4. The function $1/(z\sin z)$ has a double pole at $0$. Find its residue there.
:::
