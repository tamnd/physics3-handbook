---
title: Summary
---

- At a balance $q^0$ all generalized forces are zero. With the shifts $\eta_j = q_j - q_j^0$, the small-oscillation approximation keeps the terms of second order: $\mathcal{L}_2 = \tfrac12\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta} - \tfrac12\boldsymbol\eta^\mathsf{T}\mathsf{K}\,\boldsymbol\eta$.
- The mass matrix $\mathsf{M}$ holds the factors of the kinetic energy at the balance, and the stiffness matrix holds the second derivatives $K_{jk} = \partial^2U/\partial q_j\partial q_k$. Both are symmetric, $\mathsf{M}$ is positive, and $\mathsf{K}$ is positive at a stable balance.
- Lagrange's equations give $\mathsf{M}\ddot{\boldsymbol\eta} + \mathsf{K}\boldsymbol\eta = 0$ in any coordinates. For a pendulum the parabola is within one percent of $mgl(1 - \cos\theta)$ up to $20^\circ$.
- The double pendulum of rulers has $\mathsf{M} = ml^2$ times the rows $(4/3, 1/2)$ and $(1/2, 1/3)$, and $\mathsf{K} = mgl$ times the diagonal of 3/2 and 1/2. A coupling sits in $\mathsf{M}$ or in $\mathsf{K}$ according to the coordinates, and the frequencies do not change.
- A mode $\boldsymbol\eta = \mathbf{a}\cos(\omega t - \varphi)$ needs $(\mathsf{K} - \omega^2\mathsf{M})\,\mathbf{a} = \mathbf{0}$, so $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$. At a stable balance every $\omega^2 = \mathbf{a}^\mathsf{T}\mathsf{K}\mathbf{a}/\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a}$ is real and positive.
- Two modes with different frequencies are orthogonal with the weight $\mathsf{M}$ and with the weight $\mathsf{K}$. The shapes $(1, 1.43)$ and $(1, -2.10)$ of the rulers meet at $119.6^\circ$ in the plane of the angles. Their product with the weight $\mathsf{M}$ is zero.
- Two pendulums of one length with bobs $m_1$ and $m_2$ and a spring $k$ have the modes $(1, 1)$ at $\sqrt{g/l}$ and $(m_2, -m_1)$ at $\sqrt{g/l + k/\mu}$. For \qty{0.20}{kg}, \qty{0.30}{kg}, \qty{0.50}{m} and \qty{2.0}{N/m} these are 4.43 and \qty{6.02}{rad/s}.
- The quotient of any shape is at least the lowest $\omega^2$. The welded rulers give $\omega_1 \le 0.866\sqrt{g/l}$, against the exact $0.856\sqrt{g/l}$.
- With shapes scaled to $\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\alpha = 1$ as the columns of $\mathsf{A}$, $\mathsf{A}^\mathsf{T}\mathsf{M}\mathsf{A} = \mathsf{I}$ and $\mathsf{A}^\mathsf{T}\mathsf{K}\mathsf{A} = \mathsf{\Omega}^2$. The normal coordinates $\boldsymbol\zeta = \mathsf{A}^\mathsf{T}\mathsf{M}\,\boldsymbol\eta$ give $\mathcal{L}_2 = \sum_\alpha(\tfrac12\dot\zeta_\alpha^2 - \tfrac12\omega_\alpha^2\zeta_\alpha^2)$, and each mode keeps its energy.
- The light bob pulled \qty{4.0}{cm} aside puts 26.5 percent of the energy in the first mode and 73.5 percent in the second. The heavy bob stops at each beat of \qty{3.94}{s}, and the light bob never swings less than \qty{0.8}{cm}.
- A molecule of $N$ atoms has three moves and three turns with $\omega = 0$. Its vibrational mode count is $3N - 6$, or $3N - 5$ if it is straight: four for CO$_2$, three for water, one for nitrogen.
- The bend of CO$_2$, with $U = \tfrac12\kappa\delta^2$, has the shape $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$ across the line and $\omega_\mathrm{b}^2/\omega_\mathrm{a}^2 = 2\kappa/(kl^2)$, with no masses. The measured 667 and \qty{2349}{cm^-1} give $\kappa/l^2 = 0.040k$.
- Carbon-13 leaves the symmetric stretch where it is and lowers the antisymmetric stretch and the bend by the same factor 0.9715.
- A mode takes up infrared light only if it moves charge. The symmetric stretch of CO$_2$ keeps the mirror symmetry and moves none, while the antisymmetric stretch and the bends do. N$_2$, O$_2$ and Ar have no such mode.
- The bend at \qty{667}{cm^-1} sits just above the peak of the emission of the ground at \qty{288}{K}, near \qty{565}{cm^-1}. The band from 600 to \qty{750}{cm^-1} holds \qty{15.6}{\%} of that emission.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q^0$ | the coordinates of a balance | @sec:sml-linearize |
| $\eta_j$ | the shift of the coordinate $q_j$ from its balance | @sec:sml-linearize |
| $\boldsymbol\eta$ | the column of the shifts | @sec:sml-linearize |
| $\mathsf{M}$ | the mass matrix, from the kinetic energy at the balance | @sec:sml-linearize |
| $M_{jk}$ | the entry of $\mathsf{M}$ in row $j$ and column $k$ | @sec:sml-linearize |
| $\mathsf{K}$ | the stiffness matrix, the second derivatives of $U$ at the balance | @sec:sml-linearize |
| $K_{jk}$ | the entry of $\mathsf{K}$ in row $j$ and column $k$ | @sec:sml-linearize |
| $\mathcal{L}_2$ | the quadratic Lagrangian | @sec:sml-linearize |
| $\mathbf{a}$, $\mathbf{b}$ | the shapes of two modes | @sec:sml-modes |
| $\omega_\alpha$ | the angular frequency of mode $\alpha$ | @sec:sml-modes |
| $\mu$ | the reduced mass $m_1m_2/(m_1 + m_2)$ of the two bobs | @sec:sml-modes |
| $\mathsf{A}$ | the matrix whose columns are the scaled shapes | @sec:sml-normal-coordinates |
| $\mathsf{\Omega}^2$ | the diagonal matrix of the values $\omega_\alpha^2$ | @sec:sml-normal-coordinates |
| $\zeta_\alpha$ | the normal coordinate of mode $\alpha$ | @sec:sml-normal-coordinates |
| $N$ | the number of atoms in a molecule | @sec:sml-molecule |
| $\delta$ | the angle by which CO$_2$ bends at the carbon | @sec:sml-molecule |
| $\kappa$ | the stiffness of that angle | @sec:sml-molecule |
| $\omega_\mathrm{a}$, $\omega_\mathrm{b}$ | the angular frequencies of the antisymmetric stretch and of the bend | @sec:sml-molecule |
