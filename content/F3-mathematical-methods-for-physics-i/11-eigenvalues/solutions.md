---
title: Solutions
---

## Check yourself

::: answer chk:eig-ready
1. $\mathsf{A}\mathbf{x} = (2 - 1,\ 1 - 2) = (1, -1)$.
2. $(3 - \lambda)(-\lambda) - 4 = \lambda^2 - 3\lambda - 4$.
3. The transpose has the rows $(1, 3)$ and $(2, 4)$. The dot product is $2 - 2 = 0$.
4. $\omega = \sqrt{20/0.50} = \qty{6.32}{rad/s}$ and $T = 2\pi/\omega = \qty{0.993}{s}$.
5. $\ddot{x} = -\omega^2 A\cos(\omega t) = -\omega^2 x$, so $m\ddot{x} = -m\omega^2 x$, which is $-kx$ when $\omega^2 = k/m$.
:::

::: answer chk:eig-directions
1. Yes. $(8 - 2,\ 2 + 1) = (6, 3) = 3\,(2, 1)$, so $\lambda = 3$.
2. 5 and $-2$, the diagonal entries, along the axes. The map stretches the sheet by 5 along $x$, and along $y$ it flips it and stretches it by 2.
3. $\lambda^2 - 7\lambda + 10 = (\lambda - 2)(\lambda - 5) = 0$, so 2 and 5.
:::

::: answer chk:eig-two-masses
1. $\mathsf{M}$ has the diagonal 0.50 and \qty{0.50}{kg}. $\mathsf{K}$ has the rows $(25, -5)$ and $(-5, 25)$ in \unit{N/m}. The eigenvalues are 20 and \qty{30}{N/m}, so $\omega = \qty{6.32}{rad/s}$ (\qty{1.01}{Hz}) for $(1, 1)$ and \qty{7.75}{rad/s} (\qty{1.23}{Hz}) for $(1, -1)$.
2. For a weak coupling $\omega_2 - \omega_1$ grows in proportion to $k_\mathrm{c}$, so $T_\mathrm{b}$ falls to about a quarter, \qty{14}{s}. The exact value is \qty{14.6}{s}, since the coupling is now less weak.
3. In $(1, 1)$ the two bobs move together, the spring keeps its length and pulls on neither bob, so each swings as if the spring were not there.
:::

::: answer chk:eig-symmetric
1. $\lambda = 0 \pm \sqrt{9 + 16} = \pm 5$. For 5 the first row gives $-2x + 4y = 0$, so $(2, 1)$. For $-5$ it gives $8x + 4y = 0$, so $(1, -2)$. The dot product is $2 - 2 = 0$.
2. $(4, -3)$, or any multiple of it.
3. $1 \pm \sqrt{0.0225 + 0.0025} = 1 \pm 0.158$, so 1.158 and 0.842, with the gap 0.316.
:::

::: answer chk:eig-tower
1. $\mathsf{K}/k$ has the rows $(2, -1)$ and $(-1, 1)$. So $\lambda_1 + \lambda_2 = 3$ and $\lambda_1\lambda_2 = 1$.
2. $\mathsf{K}$ doubles, so each eigenvalue doubles, and each frequency grows by $\sqrt{2} = 1.41$. The shapes do not change.
3. $0.445 \times 0.802 + 0.802 \times (-1) + 1 \times 0.445 = 0.357 - 0.802 + 0.445 = 0$.
:::

::: answer chk:eig-molecules
1. The centre of mass moves by $(m_\mathrm{O} \cdot 1 + m_\mathrm{C} \cdot (-2m_\mathrm{O}/m_\mathrm{C}) + m_\mathrm{O} \cdot 1)/M = 0$.
2. A shift of the whole molecule stretches no bond, so it costs no energy. Then each row of $\mathsf{K}$ adds up to zero, and $\mathsf{K}(1, 1, \dots, 1) = \mathbf{0}$.
3. $\mathbf{L} = \omega(-0.0150, 0.0300)$ in \unit{kg m^2}, at $\arctan(0.0150/0.0300) = 26.6^\circ$ to $\boldsymbol{\omega}$.
:::

::: answer chk:eig-checks
1. $\lambda_3 = 10 - 1 - 2 = 7$, and $\det = 1 \times 2 \times 7 = 14$.
2. $R = (1, 0)^\mathsf{T}\mathsf{K}(1, 0)/m = 2k/m$, between $k/m$ and $3k/m$.
3. The trace: $0.198 + 1.555 + 3.427 = 5.18$, not 5. (The product, 1.055, also fails.)
:::

## Directions that do not turn

::: answer exr:eig-shear
(a) $(1 - \lambda)^2 = 0$, so $\lambda = 1$ twice. (b) Only the multiples of $(1, 0)$: one direction.
:::

::: solution exr:eig-shear
(a) The trace is 2 and the determinant is 1, so @eq:eig-char2 gives $\lambda^2 - 2\lambda + 1 = (\lambda - 1)^2 = 0$.

(b) $\mathsf{S} - \mathsf{I}$ has the rows $(0, 0.5)$ and $(0, 0)$, so $0.5\,v_y = 0$, and every eigenvector has $v_y = 0$. The only direction that stays on its line is the $x$ axis.

(c) The shear moves each point to the right by half its height and leaves its height. A vector with $v_y \ne 0$ keeps its height and gains length along $x$, so it tilts toward the $x$ axis. Only the vectors with $v_y = 0$ do not tilt. A 2 by 2 matrix with a double eigenvalue and one direction of eigenvectors is not symmetric. @sec:eig-symmetric promises two directions at right angles only for symmetric matrices, and $\mathsf{S}$ is not symmetric.
:::

::: answer exr:eig-rotation-3d
(a) $\mathrm{e}^{\pm i\theta}$. (b) $(1, 1, 1)$. (c) $120^\circ$.
:::

::: solution exr:eig-rotation-3d
(a) $\mathsf{R}_z(\theta)$ leaves the $z$ axis where it is, so $\mathsf{R}_z(0, 0, 1) = (0, 0, 1)$ and $\lambda = 1$. The other two eigenvalues come from the 2 by 2 block of the turn in the $xy$ plane, which is $\mathsf{R}(\theta)$ of @eq:eig-rotation: $\mathrm{e}^{\pm i\theta}$.

(b) The matrix sends $(x, y, z)$ to $(z, x, y)$. For this to equal $(x, y, z)$ we need $x = y = z$, so the axis is along $(1, 1, 1)$.

(c) The trace is $0 + 0 + 0 = 0 = 1 + 2\cos\theta$, so $\cos\theta = -\tfrac{1}{2}$ and $\theta = 120^\circ$. Check: three such turns take each axis back to itself, and $3 \times 120^\circ = 360^\circ$.
:::

## Coupled masses

::: answer exr:eig-three-masses
(b) $2 - \sqrt{2}$, 2 and $2 + \sqrt{2}$, with the shapes $(1, \sqrt{2}, 1)$, $(1, 0, -1)$ and $(1, -\sqrt{2}, 1)$. (c) $0.765$, $1.414$ and $1.848$ times $\sqrt{k/m}$.
:::

::: solution exr:eig-three-masses
(a) $\mathsf{K} = k$ times the matrix with the rows $(2, -1, 0)$, $(-1, 2, -1)$ and $(0, -1, 2)$. Expand along the first row:
$$ (2 - \lambda)\big[(2 - \lambda)^2 - 1\big] + 1 \times \big[-(2 - \lambda)\big] = (2 - \lambda)\big[(2 - \lambda)^2 - 2\big] . $$
(b) The first factor gives $\lambda = 2$, and the second gives $2 - \lambda = \pm\sqrt{2}$. For $\lambda = 2 - \sqrt{2}$ the first row gives $\sqrt{2}\,x_1 = x_2$, and the symmetry gives $x_3 = x_1$: $(1, \sqrt{2}, 1)$. For $\lambda = 2$ the first row gives $x_2 = 0$: $(1, 0, -1)$. For $\lambda = 2 + \sqrt{2}$: $(1, -\sqrt{2}, 1)$.

(c) $\omega = \sqrt{\lambda k/m}$: $\sqrt{0.586} = 0.765$, $\sqrt{2} = 1.414$ and $\sqrt{3.414} = 1.848$. The trace is 6, and $0.586 + 2 + 3.414 = 6$. The determinant is $2(4 - 1) - 2 = 4$, and $(2 - \sqrt{2})(2 + \sqrt{2}) \times 2 = 2 \times 2 = 4$.

(d) In the mode $(1, 0, -1)$. The outer masses move in opposite directions by the same amount, so the two springs at the middle mass are both stretched or both squeezed by the same amount, and their forces on it cancel.
:::

::: answer exr:eig-unequal-carts
(a) $2u^2 - 6u + 3 = 0$, $u = 0.634$ and 2.366, so \qty{5.04}{rad/s} (\qty{0.80}{Hz}) and \qty{9.73}{rad/s} (\qty{1.55}{Hz}). (b) $(1, 1.366)$ and $(1, -0.366)$, not at right angles.
:::

::: solution exr:eig-unequal-carts
(a) $\mathsf{K} - \omega^2\mathsf{M}$ has the rows $(2k - m\omega^2,\ -k)$ and $(-k,\ 2k - 2m\omega^2)$. Its determinant over $k^2$ is $(2 - u)(2 - 2u) - 1 = 2u^2 - 6u + 3$. The roots are $u = (3 \mp \sqrt{3})/2 = 0.634$ and 2.366. With $k/m = \qty{40}{s^-2}$, $\omega = \sqrt{40u}$ gives \qty{5.04}{rad/s} and \qty{9.73}{rad/s}.

(b) The first row gives $x_2 = (2 - u)\,x_1$: $(1, 1.366)$ and $(1, -0.366)$. In the slow mode the heavy cart moves more. The dot product is $1 - 0.500 = 0.500$, not zero: the shapes are not at right angles.

(c) $\mathbf{a}_1^\mathsf{T}\mathsf{M}\,\mathbf{a}_2 = m \times 1 \times 1 + 2m \times 1.366 \times (-0.366) = m(1 - 1.000) = 0$. Exactly, $1.366 \times 0.366 = (\sqrt{3} + 1)(\sqrt{3} - 1)/4 = \tfrac{1}{2}$.
:::

::: answer exr:eig-two-floor
(a) $0.382$ and $2.618$. (b) \qty{6.22}{Hz} and \qty{16.29}{Hz}. (c) $(1, 1.618)$ and $(1, -0.618)$. The floors move in opposite directions in the fast mode.
:::

::: solution exr:eig-two-floor
(a) $\mathsf{K}/k$ has the rows $(2, -1)$ and $(-1, 1)$, with the trace 3 and the determinant 1. So $\lambda^2 - 3\lambda + 1 = 0$ and $\lambda = (3 \mp \sqrt{5})/2 = 0.382$ and 2.618.

(b) The golden ratio satisfies $\varphi^2 = \varphi + 1 = 2.618$, and $1/\varphi^2 = 0.382$. So $\sqrt{\lambda} = 1/\varphi$ and $\varphi$. With $\sqrt{k/m} = \qty{63.25}{rad/s}$, the frequencies are $63.25/(1.618 \times 2\pi) = \qty{6.22}{Hz}$ and $63.25 \times 1.618/2\pi = \qty{16.29}{Hz}$.

(c) The first row gives $x_2 = (2 - \lambda)\,x_1$: $(1, 1.618)$ and $(1, -0.618)$. In the second, fast mode the floors move in opposite directions.
:::

::: answer exr:eig-beat-design
(a) \qty{0.34}{N/m}. (b) $\delta = 0.0047$ and $c = 0.065$: the swap is nearly complete, \qty{99.5}{\%}. (c) About \qty{16}{cm}.
:::

::: solution exr:eig-beat-design
(a) $\omega_1 = \sqrt{9.81/1.00} = \qty{3.132}{rad/s}$ and $\omega_2 - \omega_1 = 2\pi/30 = \qty{0.209}{rad/s}$, so $\omega_2 = \qty{3.342}{rad/s}$. By @eq:eig-pendulums, $2k_\mathrm{c}/m = \omega_2^2 - \omega_1^2 = \qty{1.356}{s^-2}$, so $k_\mathrm{c} = \qty{0.339}{N/m}$.

(b) The diagonal entries of $\mathsf{K}/m$ are $g/L + k_\mathrm{c}/m$: 10.488 and \qty{10.391}{s^-2}, with the mean $\omega_0^2 = \qty{10.44}{s^-2}$. So $\delta = 0.0485/10.44 = 0.0047$ and $c = 0.678/10.44 = 0.065$. Since $\delta$ is fourteen times smaller than $c$, the modes are still close to $(1, 1)$ and $(1, -1)$, and the share that passes is $c^2/(c^2 + \delta^2) = 0.995$.

(c) Half passes when $\delta = c$. A difference $\Delta L$ changes $g/L$ by about $g\,\Delta L/L^2$, so $\delta \approx g\,\Delta L/(2\omega_0^2L^2) = 0.47\,\Delta L$ per metre, and $\delta = 0.065$ needs $\Delta L \approx \qty{0.14}{m}$. Solved without the approximation, $\Delta L = \qty{0.16}{m}$. A string more than about \qty{15}{cm} too long spoils the demonstration.
:::

## Molecules and bodies

::: answer exr:eig-co2-isotope
(a) \qty{2282}{cm^-1}, \qty{0.1}{\%} below the measured \qty{2284.5}{cm^-1}. (b) \qty{1333}{cm^-1}, no shift.
:::

::: solution exr:eig-co2-isotope
(a) The springs stay, so $\tilde\nu_\mathrm{a}$ goes as $\sqrt{1/m_\mathrm{O} + 2/m_\mathrm{C}}$:
$$ \tilde\nu_\mathrm{a}' = \qty{2349}{cm^-1}\times\sqrt{\frac{1/15.995 + 2/13.003}{1/15.995 + 2/12.000}} = \qty{2349}{cm^-1} \times 0.9715 = \qty{2282}{cm^-1} . $$
The measured band is at \qty{2284.5}{cm^-1}, \qty{2.5}{cm^-1} or \qty{0.1}{\%} higher. The model predicts a shift of \qty{67}{cm^-1}, and the measured shift is \qty{64.5}{cm^-1}.

(b) In the symmetric stretch the carbon atom does not move, so its mass does not enter: $\omega_\mathrm{s}^2 = (k + 2k')/m_\mathrm{O}$, and the model gives \qty{1333}{cm^-1} again.

(c) The shift is predicted to within about \qty{4}{\%} of its size, with no new number fitted. So the springs, set by the electrons, are the same for both kinds of carbon, as the model assumes.
:::

::: answer exr:eig-plate-square
(b) \qty{0.00333}{kg m^2} about the diagonal and \qty{0.0233}{kg m^2} about the line at right angles to it.
:::

::: solution exr:eig-plate-square
(a) With $a = \qty{0.20}{m}$, $\int x^2\,\mathrm{d}m = \int y^2\,\mathrm{d}m = Ma^2/3 = \qty{0.01333}{kg m^2}$ and $\int xy\,\mathrm{d}m = Ma^2/4 = \qty{0.0100}{kg m^2}$. So $\mathsf{I}$ has the rows $(0.01333, -0.0100)$ and $(-0.0100, 0.01333)$.

(b) This has the form of the cart matrix: $\lambda = 0.01333 \mp 0.0100$, that is \qty{0.00333}{kg m^2} along $(1, 1)$, the diagonal, and \qty{0.0233}{kg m^2} along $(1, -1)$.

(c) The diagonal goes through the centre and lies in the plane, so its moment is $Ma^2/12 = 0.04/12 = \qty{0.00333}{kg m^2}$, as found.
:::

## Computation

::: answer exr:eig-go-tower
(a) 4.48, 12.55 and \qty{18.14}{Hz}. (b) $f_2/f_1 = 2.98$ and $f_3/f_1 = 4.89$.
:::

::: solution exr:eig-go-tower
The function `Jacobi` of `examples/F3/towermodes` sweeps over the entries off the diagonal. For each entry $b_{pq}$ it turns the plane of the axes $p$ and $q$ by the angle that sets the entry to zero, with the step below, and it stops when every entry off the diagonal is below $10^{-14}$ of the largest entry. A turn spoils the zeros made before, but each sweep makes them smaller, and a few sweeps are enough: four for the tower of three floors, six for ten. The columns of `v` collect the turns, so they end up as the mode shapes.

```go file=examples/F3/towermodes/towermodes.go region=rotate
// The angle that sets b[p][q] to zero: tan 2t = 2 b_pq / (b_qq - b_pp).
t := 0.5 * math.Atan2(2*b[p][q], b[q][q]-b[p][p])
c, s := math.Cos(t), math.Sin(t)
for k := 0; k < n; k++ { // the columns p and q
    bp, bq := b[k][p], b[k][q]
    b[k][p], b[k][q] = c*bp-s*bq, s*bp+c*bq
}
for k := 0; k < n; k++ { // the rows p and q
    bp, bq := b[p][k], b[q][k]
    b[p][k], b[q][k] = c*bp-s*bq, s*bp+c*bq
}
for k := 0; k < n; k++ {
    vp, vq := v[k][p], v[k][q]
    v[k][p], v[k][q] = c*vp-s*vq, s*vp+c*vq
}
```

(a) The program gives the eigenvalues 0.198, 1.555 and 3.247 of @ex:eig-tower, and the frequencies 4.48, 12.55 and \qty{18.14}{Hz}.

(b) For ten floors the lowest three frequencies are 1.50, 4.48 and \qty{7.35}{Hz}, so $f_2/f_1 = 2.98$ and $f_3/f_1 = 4.89$.

(c) The ratios of the ten floors are close to $3$ and $5$. A wall that bends by shear is the limit of a tower of many thin floors. The lowest modes of a tower with many floors vary slowly from floor to floor, so they do not feel that the mass is in lumps. With three floors, the second and third modes change sign from one floor to the next, the lumps matter, and the ratios fall to 2.80 and 4.05.
:::
