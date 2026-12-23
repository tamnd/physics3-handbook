---
title: Cauchy's integral formula
---

The potential in a region with no charge is fixed by its values on the edge of the region. For an analytic function this fact has a formula: the value at any point inside a closed path is an integral of the values on the path. This section derives the formula, reads it on a circle as a mean value, and draws two consequences, the derivatives of every order and Liouville's theorem.

## The value inside from the values on the edge

Let $f$ be analytic on and inside a closed path $C$, and let $z_0$ be a point inside. The function $f(z)/(z - z_0)$ is analytic there except at $z_0$, so by @sec:ctr-paths the path can shrink to a small circle of radius $r$ round $z_0$ without a change of the integral. On the small circle write $f(z) = f(z_0) + \bigl(f(z) - f(z_0)\bigr)$. The first part gives $f(z_0)\oint\mathrm{d}z/(z - z_0) = 2\pi i\,f(z_0)$ by @eq:ctr-one-over-z. In the second part, $|f(z) - f(z_0)|$ is at most a number $\varepsilon(r)$ that goes to zero as $r$ shrinks, because $f$ is continuous; the integrand is at most $\varepsilon/r$ in size and the circle has the length $2\pi r$, so this part is at most $2\pi\varepsilon$ and goes to zero. The integral does not depend on $r$, so the second part is zero, and
$$ f(z_0) = \frac{1}{2\pi i}\oint_C \frac{f(z)}{z - z_0}\,\mathrm{d}z . $$ {#eq:ctr-cauchy-formula}
This is *Cauchy's integral formula* (math3:N5). Read backward, it computes integrals. The function $e^z$ is analytic everywhere, so once round the circle $|z| = 2$, which encloses $1$,
$$ \oint\frac{e^z}{z - 1}\,\mathrm{d}z = 2\pi i\,e^1 = 17.0795i . $$

## The mean value on a circle

On a circle of radius $r$ round $z_0$, $z = z_0 + re^{it}$, $\mathrm{d}z = ire^{it}\,\mathrm{d}t$ and $z - z_0 = re^{it}$, so the factors $re^{it}$ cancel and @eq:ctr-cauchy-formula becomes
$$ f(z_0) = \frac{1}{2\pi}\int_0^{2\pi} f\bigl(z_0 + re^{it}\bigr)\,\mathrm{d}t . $$ {#eq:ctr-mean-value}
The value at the centre is the mean of the values on the circle. The real part of an analytic function is a harmonic function, a solution of the Laplace equation (@sec:anf-potentials), and the real part of @eq:ctr-mean-value says the same of it: *the value of a harmonic function at a point is its mean on any circle round the point* that stays in the region where it is harmonic. A potential in the plane, in a region with no charge, has this property, and so has the steady temperature of a thin plate with no source of heat inside, which obeys the same Laplace equation (Chapter 6 derives it).

The rule has a consequence that you can feel. A harmonic function cannot have a maximum or a minimum inside its region: at a maximum, the values on a small circle round it would all be lower than the value at the centre, and their mean could not equal it. The hottest and the coldest points of the plate lie on its edge. A charge in a field of this kind has no point of stable rest, because its potential energy has no minimum.

::: example ex:ctr-disc-centre (The temperature at the centre of a disc)
A thin copper disc of radius \qty{10}{cm} is held at \qty{20}{°C} along its edge, except on an arc of $90^\circ$ of the edge, where a heater holds it at \qty{80}{°C}. No heat is made inside the disc, and its faces lose none. Find the temperature at the centre in the steady state, and say where the hottest point inside the disc is.

*Estimate.* A quarter of the edge is hot. The centre should be warmer than \qty{20}{°C}, but nearer to it than to \qty{80}{°C}: about \qty{35}{°C}.

*Solution.* The steady temperature is harmonic in the disc, so by @eq:ctr-mean-value its value at the centre is its mean on the edge, the circle of radius \qty{10}{cm}:
$$ T_\text{centre} = \frac{90^\circ \times \qty{80}{°C} + 270^\circ \times \qty{20}{°C}}{360^\circ} = \qty{35}{°C} . $$
The radius and the metal play no part. The temperature has no maximum inside the disc, so the hottest points are those of the heated arc itself; inside, the temperature rises toward the arc (@fig:ctr-mean-value).

*Check.* Eight sensors at equal steps round the edge, at $22.5^\circ$, $67.5^\circ$ and so on, with the arc from $0$ to $90^\circ$, read \qty{80}{°C} twice and \qty{20}{°C} six times: the mean is $(2 \times 80 + 6 \times 20)/8 = 35$, in \unit{°C}. The mean on a smaller circle, of radius \qty{5}{cm}, computed in panel (b) of @fig:ctr-mean-value from the temperature inside, is \qty{35}{°C} too, as @eq:ctr-mean-value requires for every circle round the centre.
:::

::: figure fig:ctr-mean-value {fig=f4-02-mean-value width=1 interactive=mean-value}
The disc of @ex:ctr-disc-centre. (a) The heated arc from $0$ to $90^\circ$ (accent) and the isotherms of the steady temperature at 25, 30, 35, 40, 50 and \qty{60}{°C}, computed from the edge values (the isotherm of \qty{35}{°C} passes through the centre); the circle of radius \qty{5}{cm} is dashed. (b) The temperature against the angle on the edge (accent) and on the circle of radius \qty{5}{cm} (ink). Both have the mean \qty{35}{°C} (dashed), the temperature at the centre. In the moving figure, the sliders set where the heated arc starts and how long it is, and the centre stays at the mean of the edge.
:::

## Derivatives and Liouville's theorem

The variable $z_0$ appears in @eq:ctr-cauchy-formula only in the factor $1/(z - z_0)$, which you can differentiate under the integral as many times as you like. Each derivative brings one more power and one more factor:
$$ f^{(n)}(z_0) = \frac{n!}{2\pi i}\oint_C \frac{f(z)}{(z - z_0)^{n + 1}}\,\mathrm{d}z . $$ {#eq:ctr-derivatives}
So a function with one complex derivative in a region has derivatives of every order there, a property that real functions do not share (math3:N5). The formula also bounds them. On a circle of radius $r$ round $z_0$ where $|f| \le M$, the integrand of @eq:ctr-derivatives is at most $M/r^{n + 1}$ and the circle has the length $2\pi r$, so
$$ \bigl|f^{(n)}(z_0)\bigr| \le \frac{n!\,M}{r^n} . $$ {#eq:ctr-cauchy-estimate}

Now let $f$ be analytic in the whole plane and bounded, $|f| \le M$ everywhere. Then @eq:ctr-cauchy-estimate with $n = 1$ holds for every radius $r$, and $|f'(z_0)| \le M/r$ goes to zero as $r$ grows. So $f' = 0$ at every point, and $f$ is a constant. This is *Liouville's theorem* (math3:N5): an analytic function of the whole plane that is not a constant is not bounded. The sine is bounded by $1$ on the real axis, but not in the plane: $\sin(iy) = i\sinh y$, and $|\sin 3i| = \sinh 3 = 10.0179$ (@fig:ctr-sin-growth). The same holds for a bounded harmonic function in the whole plane (math3:N5): a potential that is defined in the whole plane, with no charge anywhere, and that stays bounded is a constant, with no field.

::: figure fig:ctr-sin-growth {fig=f4-02-sin-growth width=0.8}
The sine in the plane. (a) $|\sin z|$ along the real axis (ink), bounded by $1$, and along the imaginary axis, $|\sin iy| = \sinh|y|$ (accent), against $x$ and against $y$ on one axis; it passes $10$ at $|y| = 3$ (dots). (b) The level curves $|\sin z| = 0.5$, $1$, $2$ and $4$ in the strip $-\pi \le x \le \pi$, from $|\sin z|^2 = \sin^2 x + \sinh^2 y$. The level $0.5$ closes round each zero, at $0$ and $\pm\pi$ (dots); the level $1$ (accent) crosses the real axis at $\pm\pi/2$; the levels $2$ and $4$ run across the strip above and below the axis, wavy, and do not come back.
:::

::: check chk:ctr-cauchy-formula
1. Compute $\oint\cos z/z^3\,\mathrm{d}z$ once round the unit circle with @eq:ctr-derivatives.
2. In a region with no charge, the potential on a circle of radius \qty{5}{cm} round a point is $\phi = \qty{3.0}{V} + (\qty{0.5}{V})\cos\theta$. What is the potential at the centre?
3. A harmonic function on the unit disc equals $x^2 - y^2$ on its edge. What is its value at the centre, and where on the closed disc is its maximum?
4. Show that $e^z$ is not bounded in the plane, as Liouville's theorem requires, and find $|e^z|$ on the line $x = 2$.
:::
