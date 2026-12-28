---
title: Solutions
---

## Check yourself

::: answer chk:sml-ready
1. $\cos\theta \approx 1 - \theta^2/2$, and $1/x \approx 1 - (x - 1) + (x - 1)^2$.
2. $K = \tfrac12 ml^2\dot\theta^2$ and $U = mgl(1 - \cos\theta)$, with $\omega = \sqrt{g/l}$.
3. The matrix with rows $(2, 1)$ and $(1, 4)$.
4. The determinant is $(2 - \lambda)(2 - 2\lambda) - 1 = 2\lambda^2 - 6\lambda + 3$. Its zeros are $\lambda = (3 \mp \sqrt3)/2$, or 0.634 and 2.366.
5. $\sqrt{k/m}$ and $\sqrt{3k/m}$.
:::

::: answer chk:sml-linearize
1. At a balance every first derivative of $U$ is zero. The kinetic energy has no term of first order, because it is a sum of products of two rates.
2. $\mathsf{M} = ml^2/3$ and $\mathsf{K} = mgl/2$, from $K = \tfrac12(ml^2/3)\dot\theta^2$ and $U = \tfrac12 mgl(1 - \cos\theta)$. So $\omega = \sqrt{3g/(2l)}$.
3. No. The matrix $\mathsf{K}$ has rows $(2, 3)$ and $(3, 2)$. Along $x = -y$ the energy is $U = x^2 - 3x^2 + x^2 = -x^2$, so $U$ falls in that direction, and the balance is a saddle.
4. $U''(0) = 0$, so $\mathsf{K} = 0$. The approximation gives no force at all, and a motion at constant speed. The real motion is an oscillation, but its restoring force is of third order in $x$, and the approximation drops every term above the second.
:::

::: answer chk:sml-modes
1. With $\omega^2 = (2 - \sqrt2)\,g/l$, the first row of @eq:sml-mode gives $(3 - 2 + \sqrt2)\,a_1 - a_2 = 0$. So the shape is $(1, 1 + \sqrt2) = (1, 2.414)$: the lower bob moves 2.4 times as far as the upper one, the same way.
2. $\mathbf{a}^\mathsf{T}\mathsf{K}\,\mathbf{a} = \omega^2\,\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a} = (\qty{9}{s^-2})(\qty{2}{kg.m^2}) = \qty{18}{J}$.
3. The reduced mass tends to $m_1$, so $\omega_2^2 \to g/l + k/m_1$. The shape $(m_2, -m_1)$ tends to $(1, 0)$, and the heavy bob stays still. The light bob swings on its string and on a spring fixed at the heavy bob.
4. $\omega_1 \le \sqrt{0.80}\sqrt{g/l} = 0.894\sqrt{g/l}$. The quotient is a weighted mean of $\omega_1^2$ and $\omega_2^2$, so it also gives $\omega_2 \ge 0.894\sqrt{g/l}$.
:::

::: answer chk:sml-normal-coordinates
1. The start $(0.040, 0.040)$ in metres has the shape of the first mode. So $\zeta_1 = (m_1 + m_2)(0.040)/\sqrt{0.50} = \qty{0.0283}{m.kg^{1/2}}$, and $\zeta_2 = (m_1m_2 - m_2m_1)(0.040)/\sqrt{0.030} = 0$.
2. Its time derivative is $\dot\zeta_\alpha(\ddot\zeta_\alpha + \omega_\alpha^2\zeta_\alpha) = 0$.
3. The start is orthogonal to the second shape, with the weight $\mathsf{M}$, both in its shifts and in its rates. The second mode is never excited, and the system moves in the other modes only.
4. The light bob. It starts at zero, so its two cosines cancel at $t = 0$, and it stops at each beat. For a pull of \qty{4.0}{cm}, $x_1 = \qty{2.4}{cm}\,(\cos\omega_1 t - \cos\omega_2 t)$, while $x_2 = \qty{2.4}{cm}\,\cos\omega_1 t + \qty{1.6}{cm}\,\cos\omega_2 t$ never swings less than \qty{0.8}{cm}.
:::

::: answer chk:sml-molecule
1. $3 \times 3 - 5 = 4$.
2. The matrix $\mathsf{K}$ is $\kappa/l^2$ times the fixed matrix $\mathbf{v}\mathbf{v}^\mathsf{T}$. A change of $\kappa$ scales all of $\mathsf{K}$, and so all the values of $\omega^2$, but not the shapes. The shape of the bend is fixed by its orthogonality to the two zero modes.
3. Yes. Carbon and oxygen share their electrons unevenly, so each atom carries a charge, and the stretch moves charge along the bond.
4. No. The mirror of a bent molecule swaps its two end atoms. It keeps the line from the corner to the middle of the two ends. A dipole along that line is the same in the mirror, so it can change in the stretch.
:::

## Exercises

::: answer exr:sml-lj
(a) $K = 72\,U_0/a^2$. (b) $U'''(a) = -1512\,U_0/a^3$. (c) For $|s| < a/700$.
:::

::: solution exr:sml-lj
(a) $U' = U_0\left[-12a^{12}/r^{13} + 12a^6/r^7\right]$ is zero at $r = a$. Then $U'' = U_0\left[156a^{12}/r^{14} - 84a^6/r^8\right]$, which is $72\,U_0/a^2$ at $r = a$. (b) $U''' = U_0\left[-2184a^{12}/r^{15} + 672a^6/r^9\right]$, which is $-1512\,U_0/a^3$ at $r = a$. The cubic term $\tfrac16U'''(a)\,s^3$ is less than zero for a stretch, $s > 0$, and greater than zero for a squeeze. So $U$ rises more slowly when the pair is stretched, and the pull back is weaker. (c) The ratio of the cubic to the quadratic term is $\tfrac16U'''s^3/(\tfrac12Ks^2) = U'''s/(3K) = -7s/a$. It is less than one percent for $|s| < a/700$.
:::

::: answer exr:sml-third-set
(a) $\mathsf{M} = ml^2$ times the matrix with rows $(5, 2)$ and $(2, 1)$, and $\mathsf{K} = mgl$ times the matrix with rows $(3, 1)$ and $(1, 1)$. Both couple. (b) $\omega^2 = (2 \mp \sqrt2)\,g/l$. (c) $\phi/\theta_1 = \sqrt2 - 1 = 0.414$.
:::

::: solution exr:sml-third-set
(a) Put $\dot\theta_2 = \dot\theta_1 + \dot\phi$ into $K = \tfrac12 ml^2(2\dot\theta_1^2 + \dot\theta_2^2 + 2\dot\theta_1\dot\theta_2)$, the kinetic energy at the balance. This gives $\tfrac12 ml^2(5\dot\theta_1^2 + 4\dot\theta_1\dot\phi + \dot\phi^2)$. Put $\theta_2 = \theta_1 + \phi$ into $U = mgl(\theta_1^2 + \tfrac12\theta_2^2)$. This gives $mgl(\tfrac32\theta_1^2 + \theta_1\phi + \tfrac12\phi^2)$. Both have a cross term, so both matrices couple. (b) With $\beta = \omega^2 l/g$, the determinant is $(3 - 5\beta)(1 - \beta) - (1 - 2\beta)^2 = \beta^2 - 4\beta + 2$, with the roots $2 \mp \sqrt2$, as before. (c) The first row gives $(3 - 5\beta)\,\theta_1 + (1 - 2\beta)\,\phi = 0$. With $\beta = 2 - \sqrt2$ this is $0.0711\,\theta_1 - 0.1716\,\phi = 0$, so $\phi/\theta_1 = 0.414$. This agrees with $\theta_2/\theta_1 = \sqrt2$ in the angles of the rods.
:::

::: answer exr:sml-pendulums-det
(b) $\omega^2 = g/l + k/\mu$.
:::

::: solution exr:sml-pendulums-det
$\mathsf{M}$ has $m_1$ and $m_2$ on its diagonal, and $\mathsf{K}$ has the rows $(m_1g/l + k, -k)$ and $(-k, m_2g/l + k)$. Write $u = g/l - \omega^2$. Then the determinant is $(m_1u + k)(m_2u + k) - k^2 = u\left[m_1m_2u + k(m_1 + m_2)\right]$. (a) It is zero for $u = 0$, or $\omega^2 = g/l$, for any masses and any $k$. (b) The other root is $u = -k(m_1 + m_2)/(m_1m_2) = -k/\mu$, so $\omega^2 = g/l + k/\mu$, as in @eq:sml-pendulums.
:::

::: answer exr:sml-unequal-lengths
(a) \qty{4.67}{rad/s} and \qty{6.51}{rad/s}. (b) $x_2/x_1 = 0.784$ and $-1.275$. (c) $1 + 0.784 \times (-1.275) = 0.000$.
:::

::: solution exr:sml-unequal-lengths
(a) With $g/l_1 = \qty{19.62}{s^-2}$, $g/l_2 = \qty{24.525}{s^-2}$ and $k/m = \qty{10}{s^-2}$, the matrix $\mathsf{M}^{-1}\mathsf{K}$ has the rows $(29.62, -10)$ and $(-10, 34.525)$, in $\mathrm{s^{-2}}$. Its eigenvalues are $32.07 \mp \sqrt{2.4525^2 + 100} = 32.07 \mp 10.30$, or 21.78 and \qty{42.37}{s^-2}. So $\omega = \qty{4.67}{rad/s}$ and \qty{6.51}{rad/s}. (b) The first row gives $x_2/x_1 = (29.62 - \omega^2)/10$, which is 0.784 and $-1.275$. (c) The masses are equal, so the weight is $m$ times the plain product, and $1 + 0.784 \times (-1.275) = 0.000$. A lone pendulum swings at \qty{4.43}{rad/s} on the long string and at \qty{4.95}{rad/s} on the short one. In step the spring would stay slack, and each bob would keep its own frequency, so the bobs would drift apart.
:::

::: answer exr:sml-bounds
(a) $\omega_1 \le 0.775\sqrt{g/l}$. (b) $\omega_1 \le 1.000\sqrt{g/l}$. (c) $\omega_2 \ge 1.732\sqrt{g/l}$.
:::

::: solution exr:sml-bounds
In the shifts, $\mathsf{K} = (mg/l)$ times the matrix with rows $(3, -1)$ and $(-1, 1)$, and $\mathsf{M} = m\mathsf{I}$. (a) For $(1, 2)$ the top is $3 - 4 + 4 = 3$ and the bottom is 5, so $\omega_1^2 \le 0.6\,g/l$, and $\omega_1 \le 0.775\sqrt{g/l}$. The exact value is $0.765\sqrt{g/l}$, so the bound is \qty{1.2}{\%} high. (b) For $(1, 1)$ the top is $3 - 2 + 1 = 2$ and the bottom is 2, so $\omega_1 \le \sqrt{g/l}$. That bound is poorer, because the upright lower rod is further from the true shape. (c) The quotient is never above the greatest $\omega^2$, so $\omega_2^2 \ge 3g/l$, and $\omega_2 \ge 1.732\sqrt{g/l}$. The exact value is $1.848\sqrt{g/l}$.
:::

::: answer exr:sml-least
The quotient is a weighted mean of the values $\omega_\alpha^2$, so its least value is $\omega_1^2$ and its greatest is $\omega_n^2$. With the constraint the least value is taken over fewer shapes, so it cannot be lower.
:::

::: hint exr:sml-least
Write the shape as $\boldsymbol\eta = \sum_\alpha c_\alpha\mathbf{a}_\alpha$, with shapes scaled as in @eq:sml-diagonal. Show that the quotient is $\sum_\alpha c_\alpha^2\omega_\alpha^2 / \sum_\alpha c_\alpha^2$. The least value of a function over a part of its domain is never below its least value over the whole domain.
:::

::: answer exr:sml-tap
(a) $\dot\zeta_1 = 0.0283$ and $\dot\zeta_2 = \qty{0.0346}{m.kg^{1/2}/s}$; 40 percent and 60 percent of \qty{1.00}{mJ}. (b) $x_1 = \qty{0.90}{cm}\,\sin\omega_1 t + \qty{1.00}{cm}\,\sin\omega_2 t$, and $x_2 = \qty{0.90}{cm}\,\sin\omega_1 t - \qty{0.66}{cm}\,\sin\omega_2 t$.
:::

::: solution exr:sml-tap
(a) With the shapes of @ex:sml-start and $\dot{\boldsymbol\eta} = (0.10, 0)$ in metres per second, $\dot\zeta_1 = m_1(0.10)/\sqrt{0.50} = 0.0283$ and $\dot\zeta_2 = m_1m_2(0.10)/\sqrt{0.030} = 0.0346$, in $\mathrm{m\,kg^{1/2}/s}$. The energies are $\tfrac12\dot\zeta_1^2 = \qty{0.40}{mJ}$ and $\tfrac12\dot\zeta_2^2 = \qty{0.60}{mJ}$. They add up to $\tfrac12m_1v^2 = \qty{1.00}{mJ}$. (b) Each $\zeta_\alpha = (\dot\zeta_\alpha(0)/\omega_\alpha)\sin\omega_\alpha t$. Multiply back with $\mathbf{a}_1\dot\zeta_1 = (0.040, 0.040)$ and $\mathbf{a}_2\dot\zeta_2 = (0.060, -0.040)$ in metres per second, and divide by $\omega_1 = \qty{4.43}{rad/s}$ and $\omega_2 = \qty{6.02}{rad/s}$. (c) The tap gives only kinetic energy, and its share in each mode is $\tfrac12(\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta})^2$. That uses the shapes and the masses only, and here the shapes depend only on the masses. The shares are $m_1/(m_1 + m_2)$ and $m_2/(m_1 + m_2)$. A pull gives potential energy, $\tfrac12\omega_\alpha^2\zeta_\alpha^2$, and the factor $\omega_\alpha^2$ shifts the shares towards the faster mode.
:::

::: answer exr:sml-counts
3, 6, 9, 7 and 30.
:::

::: solution exr:sml-counts
Water: $3 \times 3 - 6 = 3$. Ammonia: $3 \times 4 - 6 = 6$. Methane: $3 \times 5 - 6 = 9$. Acetylene is straight: $3 \times 4 - 5 = 7$. Benzene: $3 \times 12 - 6 = 30$.
:::

::: answer exr:sml-isotope-bend
(a) \qty{648.7}{cm^-1}. (b) \qty{648.0}{cm^-1}.
:::

::: solution exr:sml-isotope-bend
(a) The ratio of the bend to the antisymmetric stretch does not depend on the masses, so the bend of $^{13}$CO$_2$ is $667 \times 2284.5/2349 = \qty{648.7}{cm^-1}$. (b) Both frequencies scale as $\sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}}$. The factor is $\sqrt{3.4601/3.6658} = 0.97154$, so the bend is at $667 \times 0.97154 = \qty{648.0}{cm^-1}$. The same factor puts the stretch at \qty{2282.1}{cm^-1}, \qty{2.4}{cm^-1} below Nielsen's value. That gap carries over to the bend as the difference between (a) and (b). (c) It would say that the bend of $^{13}$CO$_2$ has the shape and the stiffness of @der:sml-bend, with the same $\kappa$ as the ordinary molecule. A bend far from \qty{648}{cm^-1} would mean that the model of a single angle spring misses something.
:::

::: answer exr:sml-gases
HCl, N$_2$O and H$_2$O can. N$_2$ and Ar cannot.
:::

::: solution exr:sml-gases
N$_2$ has two equal atoms, so neither carries a charge, and its stretch moves no charge. Ar has no vibration. HCl has two different atoms, which carry charges, so its stretch moves charge along the bond. N$_2$O is straight, but its ends are different, so no mirror swaps them, and its stretches and bends can move charge. H$_2$O is bent, and all three of its vibrations move charge, as in the ozone of @chk:sml-molecule.
:::
