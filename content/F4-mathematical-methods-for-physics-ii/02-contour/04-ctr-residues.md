---
title: Real integrals by residues
---

Many integrals of physics run along the whole real axis: the area under a line shape, the strength of a response summed over all frequencies, the signal at a time from its spectrum. When the integrand is the value on the real axis of a function with poles, the integral along the axis can be closed into a loop by a large arc in the complex plane. The loop integral is a sum of residues, and the arc often adds nothing. This section states the residue theorem and uses it to compute three real integrals.

## The residue theorem

Let $f$ be analytic on and inside a closed path $C$, except at a finite number of poles $z_1$, $z_2$, $\ldots$, $z_N$ inside $C$. Deform $C$, as in @sec:ctr-paths, into small circles round each pole, joined by pairs of cuts that are run once in each direction and cancel. Each small circle gives $2\pi i$ times its residue by @eq:ctr-residue, so
$$ \oint_C f(z)\,\mathrm{d}z = 2\pi i\sum_{k = 1}^{N}\operatorname{Res}_{z_k} f . $$ {#eq:ctr-residue-theorem}
This is the *residue theorem* (math3:N5). Cauchy's theorem is the case with no pole inside, and Cauchy's formula the case of one simple pole, of $f(z)/(z - z_0)$, with the residue $f(z_0)$.

## Closing the path at infinity

The integral $\int_{-\infty}^{\infty}\mathrm{d}x/(1 + x^2) = \pi$ is known from F3, through the arctangent. Here it serves as the test. Take the path along the real axis from $-R$ to $R$ and back along the half circle $C_R$ of radius $R$ in the upper half plane (@fig:ctr-closing). For $R > 1$ the path encloses the pole at $i$, with the residue $-i/2$ (@ex:ctr-residues), and
$$ \int_{-R}^{R}\frac{\mathrm{d}x}{1 + x^2} + \int_{C_R}\frac{\mathrm{d}z}{1 + z^2} = 2\pi i\Bigl(-\frac{i}{2}\Bigr) = \pi . $$
On the arc $|z| = R$, so $|1 + z^2| \ge |z|^2 - 1 = R^2 - 1$, and the arc has the length $\pi R$. Its part is at most $\pi R/(R^2 - 1)$ in size, which goes to zero as $R$ grows. So the integral along the whole axis is $\pi$.

The rule behind the bound is general. If $|z f(z)|$ goes to zero on the arc as $R$ grows, the part of the arc goes to zero, since its length grows only as $R$. A ratio of two polynomials $P/Q$ passes this test when the degree of $Q$ is at least that of $P$ plus 2, and with no pole on the real axis
$$ \int_{-\infty}^{\infty}\frac{P(x)}{Q(x)}\,\mathrm{d}x = 2\pi i\sum_{\operatorname{Im} z_k > 0}\operatorname{Res}_{z_k}\frac{P}{Q} . $$ {#eq:ctr-rational}
The lower half plane gives the same result, with the minus sign of a clockwise loop.

::: figure fig:ctr-closing {fig=f4-02-closing width=1 interactive=closing-arc}
Closing the path. (a) The segment from $-R$ to $R$ and the half circle $C_R$ of radius $R = 2$ (accent), round the pole of $1/(1 + z^2)$ at $i$ (dot); the pole at $-i$ (hollow) stays outside; the half circle of radius $5$ is dashed. (b) The part of the half circle, $\pi - 2\arctan R$ (accent), and its bound $\pi R/(R^2 - 1)$ (dashed), against $R$ from $1.2$ to $10$. At $R = 2$, $5$ and $10$ the part is $0.927$, $0.395$ and $0.199$ (dots). In the moving figure, the slider sets $R$: once $R > 1$ the closed path gives $\pi$, and the part of the half circle dies away as $R$ grows.
:::

The arc of @fig:ctr-closing can be computed in full: the segment gives $2\arctan R$, so the arc gives $\pi - 2\arctan R$. At $R = 10$ this is $0.199$, under the bound $0.317$, and both shrink as $1/R$.

::: example ex:ctr-lorentz-square (The square of a Lorentzian)
Compute $\int_{-\infty}^{\infty}\mathrm{d}x/(1 + x^2)^2$.

*Estimate.* The integrand is $1$ at $x = 0$ and $\tfrac{1}{4}$ at $x = \pm 1$, and it falls as $1/x^4$ far out. It is narrower than $1/(1 + x^2)$, whose area is $\pi$: at $\pm 1$ it has fallen to a quarter of its peak, where $1/(1 + x^2)$ has fallen to a half. Expect about half of $\pi$, close to $1.6$.

*Solution.* The function $1/(1 + z^2)^2 = 1/\bigl((z - i)^2(z + i)^2\bigr)$ has a double pole at $i$ in the upper half plane. By @eq:ctr-residue-order with $p = 2$,
$$ \operatorname{Res}_{i} = \frac{\mathrm{d}}{\mathrm{d}z}\frac{1}{(z + i)^2}\bigg|_{z = i} = -\frac{2}{(2i)^3} = -\frac{2}{-8i} = \frac{1}{4i} = -\frac{i}{4} . $$
The arc passes the test of @eq:ctr-rational, with a bound $\pi R/(R^2 - 1)^2$, so
$$ \int_{-\infty}^{\infty}\frac{\mathrm{d}x}{(1 + x^2)^2} = 2\pi i\Bigl(-\frac{i}{4}\Bigr) = \frac{\pi}{2} = 1.570796 . $$

*Check.* With $x = \tan u$, $\mathrm{d}x = \mathrm{d}u/\cos^2 u$ and $1 + x^2 = 1/\cos^2 u$, the integral becomes $\int_{-\pi/2}^{\pi/2}\cos^2 u\,\mathrm{d}u = \pi/2$, the same.
:::

## Jordan's lemma

An integral with an oscillating factor needs one more step. Take
$$ I(k) = \int_{-\infty}^{\infty}\frac{\cos kx}{x^2 + a^2}\,\mathrm{d}x , \qquad a > 0 , $$
a Lorentzian line of half-width $a$ multiplied by a cosine; Chapter 3 reads it as the Fourier transform of the line. The cosine $\cos kz$ grows in both half planes, as the sine of @sec:ctr-cauchy-formula does, so the arc cannot be closed with it. Write $\cos kx = \operatorname{Re} e^{ikx}$ and integrate $e^{ikz}/(z^2 + a^2)$ instead. For $k > 0$, on the upper half circle $z = Re^{i\theta}$,
$$ \bigl|e^{ikz}\bigr| = e^{-kR\sin\theta} \le 1 , $$
so the factor is small in the upper half plane, and the arc bound $\pi R/(R^2 - a^2)$ sends its part to zero. The pole inside is $ia$, with the residue $-ie^{-ka}/(2a)$ of @ex:ctr-residues with $e^{ikz}$ in place of $e^{iz}$. So the integral of $e^{ikx}/(x^2 + a^2)$ along the axis is $2\pi i \times (-ie^{-ka}/2a) = (\pi/a)e^{-ka}$. It is real, so it is $I(k)$. For $k < 0$ the factor $e^{ikz}$ is small in the lower half plane, and the path closes there. Both cases together give
$$ \int_{-\infty}^{\infty}\frac{\cos kx}{x^2 + a^2}\,\mathrm{d}x = \frac{\pi}{a}\,e^{-|k|a} . $$ {#eq:ctr-cos-integral}

For $a = 1$ and $k = 2$ the integral is $\pi e^{-2} = 0.425168$, and a numerical sum of the integrand from $-2000$ to $2000$ gives $0.425168$ too (@fig:ctr-cos-integral). The wider the line, the faster $I(k)$ falls with $k$.

When the rest of the integrand falls only as $1/R$, as for $x\,e^{ikx}/(x^2 + a^2)$, the simple bound fails: it gives $\pi R \times 1/R$, which does not shrink. *Jordan's lemma* (math3:N5) rescues the case. The factor $e^{-kR\sin\theta}$ is close to $1$ only near the two ends of the arc, and
$$ \int_0^{\pi} e^{-kR\sin\theta}\,\mathrm{d}\theta < \frac{\pi}{kR} . $$ {#eq:ctr-jordan}
So for $k > 0$ the part of the upper arc of $e^{ikz}g(z)$ is at most $\pi M_R/k$, with $M_R$ the largest value of $|g|$ on the arc, and it goes to zero whenever $M_R$ does.

::: figure fig:ctr-cos-integral {fig=f4-02-cos-integral width=1}
The integral @eq:ctr-cos-integral. (a) The integrand $\cos 2x/(x^2 + 1)$ (accent) inside its envelope $\pm 1/(x^2 + 1)$ (dashed) for $-6 \le x \le 6$; the area of the positive lobes beats that of the negative ones by $\pi e^{-2} = 0.425$. (b) $I(k) = \pi e^{-|k|}$ for $a = 1$ against $k$ (ink), and the values of numerical sums at $k = 0$, $0.5$, $1$, $\ldots$, $3$ (dots).
:::

::: check chk:ctr-residues
1. Compute $\int_{-\infty}^{\infty}\mathrm{d}x/(x^2 + 4)$ by residues.
2. Compute $\int_{-\infty}^{\infty}\mathrm{d}x/(x^2 + 2x + 2)$ by residues.
3. For which of $1/(1 + x^2)$, $x/(1 + x^2)$ and $x^2/(1 + x^4)$ does the simple bound send the part of the arc to zero?
4. Compute $\int_{-\infty}^{\infty}\cos x/(x^2 + 1)\,\mathrm{d}x$.
:::
