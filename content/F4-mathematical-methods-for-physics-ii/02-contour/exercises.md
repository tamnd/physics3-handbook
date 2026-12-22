---
title: Exercises
---

## Paths and Cauchy's formula

::: exercise exr:ctr-predict-check {level=1 kind=computation}
Go back to @fig:ctr-predict and to your prediction for the square with the corners $2 \pm i$ and $4 \pm i$, which leaves $0$ outside. (a) For each side, find the imaginary part of $\int\mathrm{d}z/z$ along it, the angle that $z$ turns through, run counterclockwise from the lower right corner. (b) Find the real part of each side, the change of $\ln|z|$. (c) Add them up. Was your prediction right?
:::

::: exercise exr:ctr-path-parabola {level=1 kind=computation}
(a) Compute $\int z^2\,\mathrm{d}z$ and $\int\bar{z}\,\mathrm{d}z$ from $0$ to $1 + i$ along the parabola $y = x^2$, with $z(t) = t + it^2$. (b) Compare them with the values of the straight and the bent path of @fig:ctr-paths. (c) Show with @eq:ctr-two-line-integrals and Green's theorem that $\oint\bar{z}\,\mathrm{d}z = 2iA$ round a closed counterclockwise path that encloses the area $A$, and check it on the loop that runs out along the parabola and back along the straight path.
:::

::: exercise exr:ctr-cauchy-integrals {level=1 kind=computation}
Compute each integral, once counterclockwise, with Cauchy's formula @eq:ctr-cauchy-formula or @eq:ctr-derivatives. (a) $\oint z^2/(z - i)\,\mathrm{d}z$ round $|z| = 2$. (b) $\oint\sin z/z^2\,\mathrm{d}z$ round $|z| = 1$. (c) $\oint\mathrm{d}z/(z^2 - 1)$ round $|z - 1| = 1$. (d) The same as (c) round $|z| = 3$.
:::

::: exercise exr:ctr-flow-loops {level=2 kind=derivation}
A plane flow has the complex potential $\Phi = Uz + (m/2\pi)\ln(z - 1) - (i\Gamma/2\pi)\ln(z + 1)$, a stream with a source at $1$ and a vortex at $-1$. (a) Compute $\oint\Phi'\,\mathrm{d}z$ once counterclockwise round each of the circles $|z - 1| = \tfrac{1}{2}$, $|z + 1| = \tfrac{1}{2}$ and $|z| = 2$, and read the circulation and the outward flux of each from @sec:ctr-paths. (b) Show that round $|z| = \tfrac{1}{2}$ both are zero, and say which theorem gives this without a computation.
:::

::: exercise exr:ctr-mean-potential {level=2 kind=data}
Eight probes on a circle of radius \qty{2.00}{cm}, at the angles $\theta = 0$, $45^\circ$, $\ldots$, $315^\circ$ from the $x$ axis, read the potential of a plane field in a region with no charge: 6.35, 5.28, 4.05, 3.59, 3.95, 4.72, 5.65 and 6.41, in \unit{V}. (a) Find the potential at the centre. (b) A harmonic function round the centre has the form $\phi = \phi_0 + \sum_{n \ge 1} r^n(A_n\cos n\theta + B_n\sin n\theta)$, with $A_1 = \partial\phi/\partial x$ and $B_1 = \partial\phi/\partial y$ at the centre. Use the sums $(2/8)\sum\phi\cos\theta$ and $(2/8)\sum\phi\sin\theta$ over the probes to find the field $\mathbf{E} = -\nabla\phi$ at the centre, its size and its direction.
:::

::: exercise exr:ctr-liouville {level=3 kind=derivation}
(a) Let $f$ be analytic in the whole plane with $|f(z)| \le A|z| + B$ for some constants $A$ and $B$. Show that $f(z) = c_0 + c_1 z$. (b) Show that $|\cos(iy)| = \cosh y$, and find the two points of the imaginary axis where $|\cos z| = 10$. Why does Liouville's theorem demand points of this kind?
:::

## Residues and real integrals

::: exercise exr:ctr-residue-practice {level=1 kind=computation}
Find the residues. (a) $z/\bigl((z - 1)(z - 2)\bigr)$ at $1$ and at $2$. (b) $e^z/z^3$ at $0$. (c) $1/(z^4 + 1)$ at $e^{i\pi/4}$. (d) $\cot z = \cos z/\sin z$ at $0$.
:::

::: exercise exr:ctr-arc-estimate {level=1 kind=estimation}
For $\int\mathrm{d}x/(1 + x^2)^2$ of @ex:ctr-lorentz-square, estimate without a calculator the largest size that the part of the half circle of radius $R = 10$ can have. Then compute it from $\int\mathrm{d}x/(1 + x^2)^2 = \tfrac{1}{2}\bigl(\arctan x + x/(1 + x^2)\bigr)$, and compare.
:::

::: exercise exr:ctr-quartic {level=2 kind=computation}
(a) Find the four poles of $1/(1 + z^4)$, and the two in the upper half plane. (b) Compute $\int_{-\infty}^{\infty}\mathrm{d}x/(1 + x^4)$ by residues. (c) Bound the part of the half circle of radius $R = 3$.
:::

::: exercise exr:ctr-read-poles {level=2 kind=data}
@fig:ctr-exr-poles shows a function $f$ that is analytic in the plane except at two poles. (a) Read from panel (a) where the poles are. (b) Read from panel (b) the order of each pole, and the size $|a_{-p}|$ of the lowest coefficient of its Laurent series, from $|f| \approx |a_{-p}|/s^p$ at small $s$. (c) Show that $f = 1/\bigl((z - 1)(z + 1)^2\bigr)$ fits (a) and (b), and find its residues. (d) Compute $\oint f\,\mathrm{d}z$ once counterclockwise round the dashed circle $|z - 1| = 1$ and round $|z| = 3$.
:::

::: figure fig:ctr-exr-poles {fig=f4-02-exr-poles width=1}
The function of @exr:ctr-read-poles. (a) The level curves $|f| = 0.5$, $1$, $2$, $4$ and $8$ in the plane, and the circle $|z - 1| = 1$ (dashed). (b) $|f|$ against the distance $s$ from each pole along the real axis, away from the other pole, on logarithmic scales: from the pole on the right (ink) and from the pole on the left (accent), with a grid at the powers of 10.
:::

::: exercise exr:ctr-shifted-lorentz {level=3 kind=derivation}
A line of half-width $a$ sits at $x = b$. (a) For $k > 0$, show that
$$ \int_{-\infty}^{\infty}\frac{\cos kx}{(x - b)^2 + a^2}\,\mathrm{d}x = \frac{\pi}{a}\,e^{-ka}\cos kb , \qquad \int_{-\infty}^{\infty}\frac{\sin kx}{(x - b)^2 + a^2}\,\mathrm{d}x = \frac{\pi}{a}\,e^{-ka}\sin kb . $$
(b) Compute both for $a = 0.5$, $b = 2$ and $k = 1$. (c) Explain why the first integral is negative although the line is positive everywhere.
:::
