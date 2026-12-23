---
title: Molecules and rigid bodies
---

Open a bottle of sparkling water, and carbon dioxide hisses out. The atoms in each of its molecules swing against each other, far too fast to film, but the method of the tower finds their modes. The atoms are the masses, and the bonds are the springs. A second case looks different: a wheel that is out of balance shakes its axle. There the matrix is the inertia tensor, and its eigenvectors are the axes about which a body spins without this wobble.

## The stretches of carbon dioxide

A molecule of carbon dioxide is straight, O=C=O, with the carbon in the middle. Let its three atoms move along the line of the molecule, by $x_1$, $x_2$ and $x_3$. Each C=O bond is a spring $k$, and a weaker spring $k'$ stands for the push between the two oxygen atoms. The rule of @sec:eig-two-masses gives
$$ \mathsf{K} = \begin{pmatrix} k + k' & -k & -k' \\ -k & 2k & -k \\ -k' & -k & k + k' \end{pmatrix} , \qquad \mathsf{M} = \begin{pmatrix} m_\mathrm{O} & 0 & 0 \\ 0 & m_\mathrm{C} & 0 \\ 0 & 0 & m_\mathrm{O} \end{pmatrix} . $$ {#eq:eig-co2}
M2 solved this model with $k' = 0$ in @ex:cpl-co2, and the ratio of the two frequencies came out wrong. Here we keep $k'$, and let the data fix it. @fig:eig-co2-modes draws the three modes.

::: figure fig:eig-co2-modes {fig=f3-11-co2-modes width=1}
The three modes of @eq:eig-co2 for a straight molecule of CO$_2$, with the arrows to scale. (a) The zero mode $(1, 1, 1)$: the molecule slides as a whole, and no bond stretches. (b) The symmetric stretch $(1, 0, -1)$: the oxygen atoms move apart and together, and the carbon stays still. (c) The antisymmetric stretch $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$: the carbon moves against both oxygen atoms. (d) The bend, a motion across the line, which the model on the line does not have.
:::

Every row of $\mathsf{K}$ adds up to zero. So $\mathsf{K}(1, 1, 1) = \mathbf{0}$: the shift of the whole molecule is an eigenvector with $\omega = 0$, a **zero mode**. Nothing pulls it back, because moving all the atoms together stretches no bond. Any free body has such modes, one for each way it can move as a whole.

The other two modes follow from the symmetry of the molecule. Look at it in a mirror that swaps the two ends. In the mirror $\mathsf{K}$ and $\mathsf{M}$ are the same, but a shift to the right becomes a shift to the left. So each mode is either even in the mirror, with $x_3 = -x_1$, or odd, with $x_3 = x_1$. The zero mode and the antisymmetric stretch have $x_3 = x_1$, and the symmetric stretch has $x_3 = -x_1$.

::: example ex:eig-co2 (The bonds of carbon dioxide)
The two stretches of CO$_2$ have the measured wave numbers $\tilde\nu_\mathrm{s} = \qty{1333}{cm^-1}$ and $\tilde\nu_\mathrm{a} = \qty{2349}{cm^-1}$ [@herzberg1945; @cccbdb2022]. With $m_\mathrm{O} = \qty{15.995}{u}$ and $m_\mathrm{C} = \qty{12.000}{u}$, find the eigenvalues of @eq:eig-co2, and from them $k$ and $k'$.

*Estimate.* The C=O bond is a double bond, so $k$ should be stiffer than a single bond, of order \qty{1000}{N/m}. The two oxygen atoms are not bonded to each other, so $k'$ should be much smaller than $k$.

*Eigenvalues.* Try $\mathbf{a}_\mathrm{s} = (1, 0, -1)$. Then $\mathsf{K}\mathbf{a}_\mathrm{s} = (k + 2k')(1, 0, -1)$, and the carbon does not move, so $m_\mathrm{O}\,\omega_\mathrm{s}^2 = k + 2k'$. Try $\mathbf{a}_\mathrm{a} = (1, c, 1)$. The first row gives $(k - kc) = \omega^2 m_\mathrm{O}$ and the second gives $2k(c - 1) = \omega^2 m_\mathrm{C}c$. The second over the first gives $c = -2m_\mathrm{O}/m_\mathrm{C}$, the shape that keeps the centre of mass still, and then
$$ \omega_\mathrm{a}^2 = k\Big(\frac{1}{m_\mathrm{O}} + \frac{2}{m_\mathrm{C}}\Big) , \qquad \omega_\mathrm{s}^2 = \frac{k + 2k'}{m_\mathrm{O}} . $$
The spring $k'$ does not stretch in the antisymmetric mode, since both oxygen atoms move the same way.

*Bonds.* $\omega = 2\pi\const{c}\tilde\nu$ gives $\omega_\mathrm{a} = \qty{4.425e14}{rad/s}$ and $\omega_\mathrm{s} = \qty{2.511e14}{rad/s}$. With $\qty{1}{u} = \qty{1.6605e-27}{kg}$, the first equation gives $k = \qty{1418}{N/m}$. The second gives $k + 2k' = \qty{1675}{N/m}$, so $k' = \qty{128}{N/m}$, or $0.090k$.

*Check.* With $k' = 0$ the model gives $\tilde\nu_\mathrm{s} = \tilde\nu_\mathrm{a}/\sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}} = \qty{1227}{cm^-1}$, \qty{8}{\%} below the measured value, as M2 found. A spring of \qty{9}{\%} of the bond closes the gap. The trace of $\mathsf{M}^{-1/2}\mathsf{K}\mathsf{M}^{-1/2}$ is $2(k + k')/m_\mathrm{O} + 2k/m_\mathrm{C}$, and it equals $0 + \omega_\mathrm{s}^2 + \omega_\mathrm{a}^2$, as you can check.
:::

We used two measured numbers to find two springs, so the fit cannot fail, and it tests nothing. A real test needs a number that we did not use. Replace the carbon by carbon-13: the springs do not change, because they come from the electrons, but $m_\mathrm{C}$ does. The model then predicts $\tilde\nu_\mathrm{a}$ for $^{13}$CO$_2$, and @exr:eig-co2-isotope compares it with the measurement of 1938 [@nielsen1938].

@fig:eig-co2-data compares the model with the measured spectrum. The symmetric stretch does not change the dipole of the molecule, so it does not absorb infrared light. It is seen in Raman scattering instead. The antisymmetric stretch does change the dipole, and its strong band at \qty{4.26}{\mu m} is the one that a sensor of CO$_2$ measures. The bend at \qty{667}{cm^-1} is the band by which CO$_2$ in the air holds back the heat that the ground radiates. A model on a line has three coordinates and so three modes. The real molecule has nine coordinates, three for each atom. Three of them go into moving as a whole, two into turning, and four into vibrating. These four are the two stretches and two bends, at right angles to each other and with the same frequency.

::: figure fig:eig-co2-data {fig=f3-11-co2-data width=1}
The vibrations of CO$_2$, measured and modelled, as wave numbers from 0 to \qty{2600}{cm^-1}. Top row: the measured fundamentals, the bend at 667, the symmetric stretch at 1333 and the antisymmetric stretch at \qty{2349}{cm^-1} [@herzberg1945; @cccbdb2022]. Middle row: the line model with $k' = 0$ and $k$ fitted to the antisymmetric stretch, which puts the symmetric stretch at \qty{1227}{cm^-1}. Bottom row: the model with $k$ and $k' = 0.090k$ of @ex:eig-co2, which fits both stretches and has no bend. The zero mode is at 0 in both models.
:::

## The axes of a spinning plate

A rigid body turning with the angular velocity $\boldsymbol{\omega}$ has the angular momentum $\mathbf{L} = \mathsf{I}\boldsymbol{\omega}$, where $\mathsf{I}$ is its [inertia tensor]{.idx}. For a flat plate in the $xy$ plane, turning about an axis in that plane through the origin, $\mathsf{I}$ is the 2 by 2 matrix
$$ \mathsf{I} = \begin{pmatrix} \int y^2\,\mathrm{d}m & -\int xy\,\mathrm{d}m \\ -\int xy\,\mathrm{d}m & \int x^2\,\mathrm{d}m \end{pmatrix} . $$ {#eq:eig-inertia}
The diagonal entries are the moments of inertia about the $x$ and $y$ axes. The other entries, the products of inertia, couple the two, in the way that $k_\mathrm{c}$ couples two pendulums. The matrix is symmetric, so it has two real eigenvalues, the [principal moments]{.idx key="principal moment of inertia"}, and two eigenvectors at right angles, the **principal axes of inertia**. Spun about a principal axis, the body has $\mathbf{L}$ along $\boldsymbol{\omega}$. Spun about any other axis, $\mathbf{L}$ points elsewhere and turns with the body. The bearings must then keep twisting the axle, as M1 shows for a tilted dumbbell in @sec:l-not-parallel-to-omega.

::: example ex:eig-plate (A plate about its corner)
A plate of \qty{1.0}{kg}, \qty{0.30}{m} by \qty{0.20}{m}, turns about axes in its plane through one corner. Put the corner at the origin, the long side along $x$ and the short side along $y$. Find the principal moments and the principal axes.

*Estimate.* The mass lies to the upper right of the corner, so the axis of the least moment should point into the plate, near the diagonal at $\arctan(0.20/0.30) = 33.7^\circ$.

*Matrix.* For a uniform plate of mass $M$ and sides $a = \qty{0.30}{m}$ and $b = \qty{0.20}{m}$, $\int y^2\,\mathrm{d}m = Mb^2/3$, $\int x^2\,\mathrm{d}m = Ma^2/3$ and $\int xy\,\mathrm{d}m = M(a/2)(b/2) = Mab/4$. So, in \unit{kg m^2},
$$ \mathsf{I} = \begin{pmatrix} 0.01333 & -0.01500 \\ -0.01500 & 0.03000 \end{pmatrix} . $$

*Eigenvalues.* By @eq:eig-sym2, $\lambda = 0.02167 \pm \sqrt{0.00833^2 + 0.01500^2} = 0.02167 \pm 0.01716$. The principal moments are \qty{0.00451}{kg m^2} and \qty{0.03883}{kg m^2}.

*Axes.* For the smaller moment, the first row gives $(0.01333 - 0.00451)\,v_x = 0.01500\,v_y$, so $v_y/v_x = 0.588$, and the axis is at $30.5^\circ$ to the long side. The other axis is at right angles to it.

*Check.* The axis is near the diagonal, as estimated, but not on it. The sum of the principal moments, $0.04333$, equals the trace $M(a^2 + b^2)/3$, which is the moment about the $z$ axis through the corner, as the perpendicular-axis theorem @eq:perpendicular-axis says.
:::

@fig:eig-plate-axes shows what goes wrong off the axes. Spin the plate about its long edge, $\boldsymbol{\omega} = \omega(1, 0)$. Then $\mathbf{L} = \omega(0.01333, -0.01500)$, which points $48^\circ$ away from the axle. About the axis at $30.5^\circ$, $\mathbf{L}$ lies along $\boldsymbol{\omega}$, and no twist about the corner is needed. The axle must still pull the centre of the plate round in a circle. A wheel must be free of both loads. It is balanced by adding small masses until its axle goes through the centre of mass and is a principal axis.

::: figure fig:eig-plate-axes {fig=f3-11-plate-axes width=1}
The plate of @ex:eig-plate, \qty{0.30}{m} by \qty{0.20}{m}, about its corner. (a) The two principal axes (accent), at $30.5^\circ$ and $120.5^\circ$ to the long side, with the diagonal (dashed) for comparison. (b) The angular momentum $\mathbf{L}$ for a spin $\boldsymbol{\omega}$ along the long edge: $\mathbf{L}$ points $48^\circ$ away. (c) For a spin along the principal axis, $\mathbf{L}$ lies along $\boldsymbol{\omega}$.
:::

::: check chk:eig-molecules
1. Show that the antisymmetric shape $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$ keeps the centre of mass of CO$_2$ still.
2. Why does the matrix $\mathsf{K}$ of any free molecule have a zero eigenvalue?
3. The plate of @ex:eig-plate spins about its short edge, $\boldsymbol{\omega} = \omega(0, 1)$. Find the angle between $\mathbf{L}$ and $\boldsymbol{\omega}$.
:::
