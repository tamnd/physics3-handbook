---
title: Normal coordinates
---

A real start seldom looks like one mode. A pendulum is pulled aside and let go, a molecule is hit by another, and every mode starts at once. The way through is to split the start into its modes and let each run on its own. That needs a change of coordinates in which the quadratic Lagrangian falls apart into separate oscillators. This section builds it for any $\mathsf{M}$ and $\mathsf{K}$, and uses it on the pendulums of @ex:sml-pendulums.

## Coordinates that do not couple

Scale each shape so that its weighted length is one, $\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\alpha = 1$, and put the shapes side by side as the columns of a matrix $\mathsf{A}$. Orthogonality fills in the rest:

$$ \mathsf{A}^\mathsf{T}\mathsf{M}\,\mathsf{A} = \mathsf{I} , \qquad \mathsf{A}^\mathsf{T}\mathsf{K}\,\mathsf{A} = \mathsf{\Omega}^2 , $$ {#eq:sml-diagonal}

where $\mathsf{\Omega}^2$ is the diagonal matrix of the values $\omega_\alpha^2$. The entry in row $\alpha$ and column $\beta$ of $\mathsf{A}^\mathsf{T}\mathsf{M}\,\mathsf{A}$ is $\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\beta$, which is 1 for $\alpha = \beta$ and 0 otherwise. For $\mathsf{K}$ the same entry is $\omega_\beta^2\,\mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\mathbf{a}_\beta$, by @eq:sml-mode. So one matrix turns both quadratic forms diagonal at once. F3 did this in two steps for masses on the diagonal, with $\mathsf{M}^{-1/2}$ in @eq:eig-mass-weighted. The columns of $\mathsf{A}$ do it in one step, cross terms or not.

Now write the shifts as a sum of the shapes, $\boldsymbol\eta = \mathsf{A}\boldsymbol\zeta$. The new coordinates $\zeta_\alpha$ are the [[normal-coordinate|normal coordinates]].

::: derivation der:sml-normal-lagrangian (The Lagrangian in normal coordinates)
The matrix $\mathsf{A}$ is constant, so $\dot{\boldsymbol\eta} = \mathsf{A}\dot{\boldsymbol\zeta}$. Put both into @eq:sml-quadratic and use @eq:sml-diagonal:
$$ \tfrac12\,\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta} = \tfrac12\,\dot{\boldsymbol\zeta}^\mathsf{T}\mathsf{A}^\mathsf{T}\mathsf{M}\,\mathsf{A}\,\dot{\boldsymbol\zeta} = \tfrac12\,\dot{\boldsymbol\zeta}^\mathsf{T}\dot{\boldsymbol\zeta} , \qquad \tfrac12\,\boldsymbol\eta^\mathsf{T}\mathsf{K}\,\boldsymbol\eta = \tfrac12\,\boldsymbol\zeta^\mathsf{T}\mathsf{\Omega}^2\boldsymbol\zeta . $$
Both are sums of squares, with no cross terms:
$$ \mathcal{L}_2 = \sum_\alpha \left(\tfrac12\dot\zeta_\alpha^2 - \tfrac12\omega_\alpha^2\zeta_\alpha^2\right) . $$ {#eq:sml-normal-lagrangian}
Lagrange's equation for $\zeta_\alpha$ has only the terms of $\zeta_\alpha$: $\ddot\zeta_\alpha + \omega_\alpha^2\zeta_\alpha = 0$.
:::

Each normal coordinate is an oscillator of unit mass on its own. The general motion is

$$ \zeta_\alpha(t) = \zeta_\alpha(0)\cos\omega_\alpha t + \frac{\dot\zeta_\alpha(0)}{\omega_\alpha}\sin\omega_\alpha t , $$

and the energy is the sum $E = \sum_\alpha \tfrac12(\dot\zeta_\alpha^2 + \omega_\alpha^2\zeta_\alpha^2)$. Each term of this sum is constant, by the equation of its own coordinate. M2 found this for two equal blocks, with $x_1 + x_2$ and $x_1 - x_2$ in @eq:cpl-mode-energy. It holds for every system near a stable balance.

The scale of $\mathsf{A}$ sets the units. A shape with $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{a} = 1$ has the units of one over the square root of a mass, if the shifts are lengths. So $\zeta_\alpha$ is a length times the square root of a mass, and $\tfrac12\dot\zeta_\alpha^2$ is an energy.

## Splitting a start

To split a start into its modes we need $\boldsymbol\zeta$ from $\boldsymbol\eta$. That looks like a matrix inverse, but the weight gives it for free. Multiply $\boldsymbol\eta = \mathsf{A}\boldsymbol\zeta$ on the left by $\mathsf{A}^\mathsf{T}\mathsf{M}$, and use @eq:sml-diagonal:

$$ \boldsymbol\zeta = \mathsf{A}^\mathsf{T}\mathsf{M}\,\boldsymbol\eta , \qquad \zeta_\alpha = \mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\boldsymbol\eta . $$ {#eq:sml-project}

Each normal coordinate is the weighted product of the shift with one shape. The same holds for the rates, $\dot\zeta_\alpha = \mathbf{a}_\alpha^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta}$.

::: example ex:sml-start (Starting one pendulum)
*Problem.* Take the two pendulums of @ex:sml-pendulums. Hold the heavy bob at rest, pull the light one $\qty{4.0}{cm}$ aside, and let both go from rest. Find the share of the energy in each mode, and the motion of each bob.

*Solution.* The shapes are $(1, 1)$ and $(m_2, -m_1)$. Their weighted squares are $m_1 + m_2 = \qty{0.50}{kg}$ and $m_1m_2(m_1 + m_2) = \qty{0.030}{kg^3}$, so
$$ \mathbf{a}_1 = \frac{(1, 1)}{\sqrt{\qty{0.50}{kg}}} , \qquad \mathbf{a}_2 = \frac{(0.30, -0.20)\,\mathrm{kg}}{\sqrt{\qty{0.030}{kg^3}}} . $$
The start is $\boldsymbol\eta = (0.040, 0)$ in metres, and @eq:sml-project gives
$$ \zeta_1 = \frac{m_1 \times 0.040}{\sqrt{0.50}} = 0.01131 , \qquad \zeta_2 = \frac{m_1m_2 \times 0.040}{\sqrt{0.030}} = 0.01386 , $$
both in $\mathrm{m\,kg^{1/2}}$. The rates are zero, so the energies of the modes are $\tfrac12\omega_1^2\zeta_1^2 = \qty{1.256}{mJ}$ and $\tfrac12\omega_2^2\zeta_2^2 = \qty{3.484}{mJ}$, or $26.5$ and $73.5$ percent.

Each mode keeps its share and swings at its own frequency. Multiply back, $\boldsymbol\eta = \mathbf{a}_1\zeta_1\cos\omega_1 t + \mathbf{a}_2\zeta_2\cos\omega_2 t$:
$$ x_1 = \qty{1.6}{cm}\,\cos\omega_1 t + \qty{2.4}{cm}\,\cos\omega_2 t , \qquad x_2 = \qty{1.6}{cm}\,\cos\omega_1 t - \qty{1.6}{cm}\,\cos\omega_2 t . $$

*Check.* At the start only the light bob is out and nothing moves. The energy is $\tfrac12(m_1g/l + k)(\qty{0.040}{m})^2 = \qty{4.739}{mJ}$, the sum of the two shares. The positions at $t = 0$ are $x_1 = \qty{4.0}{cm}$ and $x_2 = 0$.
:::

::: figure fig:sml-start {fig=m3-06-start interactive=sml-modes width=1}
The start of @ex:sml-start over \qty{8}{s}. (a) The shift of the light bob: it beats between \qty{0.8}{cm} and \qty{4.0}{cm}, and never stops. (b) The shift of the heavy bob: it beats between zero and \qty{3.2}{cm}. The beat period is \qty{3.94}{s}.
:::

Each bob is a sum of two cosines, so it beats, as in @sec:cpl-beats, with the period $2\pi/(\omega_2 - \omega_1) = \qty{3.94}{s}$. @fig:sml-start shows the new feature. In M2 the two bobs were equal, and the swing passed from one to the other in full. Here the heavy bob starts at zero, so its two cosines cancel at $t = 0$. They have equal sizes, and the heavy bob stops at each beat. The two cosines of the light bob have the sizes 1.6 and \qty{2.4}{cm}, so its swing never falls below \qty{0.8}{cm}. The energy of the modes stays put, while the motion of the bobs trades back and forth, and only in part.

In the moving version of @fig:sml-start, you choose the start and the spring. Start in one mode, and the bobs keep their shape with no beat at all. Pull out only the light bob, and the heavy bob stops at each beat for any spring.

::: check chk:sml-normal-coordinates
1. In @ex:sml-start, both bobs are pulled \qty{4.0}{cm} aside in the same direction and let go. Find $\zeta_1$ and $\zeta_2$.
2. Show that $\tfrac12(\dot\zeta_\alpha^2 + \omega_\alpha^2\zeta_\alpha^2)$ is constant, from the equation of $\zeta_\alpha$ only.
3. A start gives $\zeta_2(0) = 0$ and $\dot\zeta_2(0) = 0$. What does that tell you about the start?
4. Start the pendulums of @ex:sml-start the other way: pull the heavy bob aside, hold the light one at zero, and let go. Which bob stops at each beat?
:::
