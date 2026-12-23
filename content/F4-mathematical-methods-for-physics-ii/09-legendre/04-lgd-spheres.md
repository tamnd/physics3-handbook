---
title: Spheres in fields
---

A sphere in a problem gives one condition on $r = a$, and @eq:lgd-axial gives one coefficient for each $\ell$ to meet it. So a problem with a sphere becomes a list of separate small problems, one for each $\ell$. This section solves three of them: a sphere with a pattern of potential on it, a metal ball in a uniform field, and a grounded ball near a charge.

## A pattern on a sphere

Let the potential on the sphere $r = a$ be a pattern $f(\theta)$, and let there be no charge off the sphere. Write the pattern as in @eq:lgd-coefficients, $f = \sum c_\ell P_\ell(\cos\theta)$. Each band then carries itself in and out with its own power of $r$:
$$ V = \sum_{\ell=0}^{\infty} c_\ell\left(\frac{r}{a}\right)^\ell P_\ell(\cos\theta) \quad (r < a) , \qquad V = \sum_{\ell=0}^{\infty} c_\ell\left(\frac{a}{r}\right)^{\ell+1} P_\ell(\cos\theta) \quad (r > a) . $$ {#eq:lgd-sphere}
@ex:lgd-cos-sphere was the case with only $c_1$. The fine bands, those of large $\ell$, fade fast on both sides of the sphere. At half the radius the band $\ell = 9$ keeps $0.5^9 = 0.002$ of its weight. So the potential inside is smoother than the pattern on the surface, and far outside only the first terms are left.

Take a ball made of two metal halves, split at the equator by a thin layer of insulator. The northern half is held at $+V_0$ and the southern half at $-V_0$. The pattern is that of @ex:lgd-step times $V_0$, so its weights are those of @eq:lgd-step. At the centre only the term $\ell = 1$ has a slope, and the field there is $1.5\,V_0/a$, pointing from the northern half to the southern half. That is \qty{50}{\%} more than $V_0/a$. Far outside, the ball looks like a dipole with $p = 4\pi\varepsilon_0 a^2 \times 1.5\,V_0$.

@fig:lgd-hemispheres shows the sum of the first five terms on the sphere and along the axis. On the surface the sum is rough. It rises to $1.23\,V_0$ at $\theta = \qty{49}{°}$ and falls back to $0.625\,V_0$ at the pole. Along the axis near the centre it is already close to the full series, since the higher terms fade there.

::: figure fig:lgd-hemispheres {fig=f4-09-hemispheres width=1 interactive=lgd-series}
The ball of two halves at $\pm V_0$, from the first five terms of @eq:lgd-sphere, with $c_1 = 1.5\,V_0$ and $c_3 = -0.875\,V_0$ and the even ones zero. (a) The potential on the sphere against $\theta$ (accent) and the pattern of the two halves (dashed). (b) The potential along the axis against $z/a$, inside the ball and outside it, with the full series (dashed); the sphere is at $z = \pm a$ (thin lines). In the moving figure, you set the five weights $c_0$ to $c_4$ and watch the sum on the sphere and on the axis.
:::

## A metal ball in a uniform field

Now go back to the question of @fig:lgd-predict. An insulated metal ball of radius $a$ sits in a field $E_0$ along $z$. Far away the potential is that of the field by itself, $-E_0 z = -E_0 r\cos\theta$. The ball is a conductor, so its surface is one equipotential, and with no net charge on it we may call that potential $0$.

Far away the potential is a pure $P_1$. So only $\ell = 1$ can appear, and outside the ball
$$ V = -E_0\left(r - \frac{a^3}{r^2}\right)\cos\theta . $$ {#eq:lgd-ball}
The first term is the field that was there; the second is a dipole with $p = 4\pi\varepsilon_0 a^3 E_0$. The sum vanishes at $r = a$ for every $\theta$. The field right outside the surface is radial, as on any conductor:
$$ E_r = -\frac{\partial V}{\partial r}\bigg|_{r=a} = 3E_0\cos\theta , \qquad \sigma = \varepsilon_0 E_r = 3\varepsilon_0 E_0\cos\theta . $$ {#eq:lgd-ball-sigma}
Where the field meets the ball head on, at P, it is three times $E_0$. At Q, on the side, it is zero. The charge $\sigma \propto \cos\theta$ is the charge on the shell of @ex:lgd-cos-sphere, and again it makes a uniform field inside, here $-E_0$, which cancels the field that was there (@fig:lgd-sphere-field).

::: figure fig:lgd-sphere-field {fig=f4-09-sphere-field width=1}
A metal ball in a uniform field $E_0$ along $z$. (a) The field lines bend to meet the surface at right angles, crowded where the field meets the ball head on and missing at the sides; the equipotentials are thin. (b) The field strength against the distance $r$ from the centre. Along the axis (accent) it falls from $3E_0$ at the surface toward $E_0$; along the equator (dashed) it rises from $0$ toward $E_0$.
:::

::: example ex:lgd-ball (A ball in the field of fair weather)
On a fine day the air near the ground carries a field of about \qty{100}{V/m}, pointing down. An insulated metal ball of radius $a = \qty{5}{cm}$ is held in it, far from other objects. Find the largest charge density on the ball, the charge on its lower half and its dipole moment.

*Estimate.* The charge must be of the order $\varepsilon_0E_0 \times \pi a^2 = \qty{7}{pC}$.

*Solution.* With the axis $z$ pointing down along the field, @eq:lgd-ball-sigma gives $\sigma = 3\varepsilon_0E_0\cos\theta$. Its largest value, at the bottom, is
$$ \sigma_\mathrm{max} = 3\varepsilon_0E_0 = \qty{2.66e-9}{C/m^2} . $$
On the lower half, $\int\sigma\,\mathrm{d}A = 3\varepsilon_0E_0\cdot 2\pi a^2\int_0^1 x\,\mathrm{d}x = 3\pi\varepsilon_0 a^2 E_0 = \qty{20.9}{pC}$. The upper half carries $\qty{-20.9}{pC}$. The dipole moment is $p = 4\pi\varepsilon_0 a^3E_0 = \qty{1.39e-12}{C.m}$.

*Check.* The charge on the lower half is three times the estimate, $3\pi\varepsilon_0a^2E_0$ against $\pi\varepsilon_0a^2E_0$. The factor $3$ is the same as in the field at P.
:::

The answer to the question of @fig:lgd-predict is the opposite of the water. For water the flow cannot go through the ball, so its speed is tangential at the surface, fastest at Q and zero at P. For the field the condition is the opposite: the field is normal to the metal, so it is largest at P and zero at Q. The same Laplace equation holds in both, and @exr:lgd-predict-check solves the flow.

## A ball near a charge

A grounded metal ball of radius $a$ sits at the centre, and a charge $q$ is on the axis at $z = d$, with $d > a$. Between the ball and the charge, $a < r < d$, the potential of the charge is the series of @sec:lgd-polynomials, and the ball adds terms that fade outward:
$$ V = \frac{q}{4\pi\varepsilon_0}\sum_{\ell=0}^{\infty}\left(\frac{r^\ell}{d^{\ell+1}} + \frac{B_\ell}{r^{\ell+1}}\right)P_\ell(\cos\theta) . $$
On the ball $V = 0$ for every $\theta$, so each bracket must vanish at $r = a$. That gives $B_\ell = -a^{2\ell+1}/d^{\ell+1}$, and the part added by the ball is
$$ -\frac{q}{4\pi\varepsilon_0}\,\frac{a}{d}\sum_{\ell=0}^{\infty}\frac{(a^2/d)^\ell}{r^{\ell+1}}\,P_\ell(\cos\theta) . $$
By @eq:lgd-inverse this is the potential of one point charge $-qa/d$ at $z = a^2/d$, inside the ball. The series has found the image charge, with no guess. The charge on the ball comes from the jump of the field at its surface:
$$ \sigma(\theta) = -\frac{q}{4\pi a}\,\frac{d^2 - a^2}{\left(a^2 + d^2 - 2ad\cos\theta\right)^{3/2}} . $$ {#eq:lgd-image-sigma}

::: example ex:lgd-image (A grounded ball near a charge)
A grounded metal ball of radius $a = \qty{5}{cm}$ has a charge $q = \qty{1}{nC}$ at $d = \qty{10}{cm}$ from its centre. Find the image, the charge on the ball, and the charge density on the near and the far side.

*Estimate.* The ball must take up a negative charge smaller in size than $q$, since some field lines from $q$ go elsewhere. The density on the near side should be much larger than on the far side.

*Solution.* The image is $-qa/d = \qty{-0.5}{nC}$ at $a^2/d = \qty{2.5}{cm}$ from the centre. Outside the ball the potential is that of $q$ and its image, so by Gauss the ball holds the charge of the image, \qty{-0.5}{nC}. With @eq:lgd-image-sigma, the near side, $\theta = 0$, has
$$ \sigma(0) = -\frac{q\,(d + a)}{4\pi a\,(d - a)^2} = \qty{-9.55e-8}{C/m^2} , $$
and the far side, $\theta = \pi$, has $\sigma(\pi) = -q(d - a)/\bigl(4\pi a(d + a)^2\bigr) = \qty{-3.54e-9}{C/m^2}$. @fig:lgd-image draws the equipotentials and the charge at every angle.

*Check.* The ratio of the two is $\bigl((d + a)/(d - a)\bigr)^3 = 3^3 = 27$. Half of the field lines from $q$ end on the ball, and the rest go to infinity.
:::

::: figure fig:lgd-image {fig=f4-09-image width=1}
A grounded ball of radius \qty{5}{cm} near a charge of \qty{1}{nC} at \qty{10}{cm}, as in @ex:lgd-image. (a) Equipotentials of the charge and its image, \qty{-0.5}{nC} at \qty{2.5}{cm} (open circle), in a plane through the axis, with their values in volts; the ball is the equipotential $0$. (b) The charge density on the ball against $\theta$, from \qty{-9.55e-8}{C/m^2} on the near side to \qty{-3.54e-9}{C/m^2} on the far side.
:::

::: check chk:lgd-spheres
1. The potential on a sphere is $V_0\cos^2\theta$. Which $\ell$ appear in @eq:lgd-sphere?
2. A metal ball sits in a field of \qty{200}{V/m}. How strong is the field right outside it at P? And at Q?
3. In @ex:lgd-image, what charge does the ball hold if $d$ is \qty{1}{m}?
:::
