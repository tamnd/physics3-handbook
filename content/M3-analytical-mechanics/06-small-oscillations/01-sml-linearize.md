---
title: Near a balance
---

A pendulum, a molecule and a bridge each rest at a balance, and each one shakes when it is disturbed a little. The shaking looks the same in all of them: a few frequencies, each with its own pattern of motion. The reason is that near a balance every potential energy looks like a bowl. Every kinetic energy looks like that of fixed masses. This section makes that precise with the Lagrangian. It gives two matrices, one from each energy, and the equations of motion of every small oscillation.

## Shifts from a balance

Take a system with $n$ generalized coordinates $q_1, \dots, q_n$, and let its constraints be fixed in time. Then each velocity $\dot{\mathbf{r}}_i$ is a sum of terms in the rates $\dot q_j$, by @eq:cns-velocity, and the kinetic energy is a sum of their products,

$$ K = \tfrac12\sum_{j,k} M_{jk}(q)\,\dot q_j\dot q_k , $$ {#eq:sml-kinetic}

with factors $M_{jk}$ that may depend on the coordinates. The double pendulum of @eq:cns-double-pendulum-k has this form, with the factor $\cos(\theta_1 - \theta_2)$ in its cross term. A product $\dot q_j\dot q_k$ appears twice in the sum, once as $M_{jk}$ and once as $M_{kj}$. Split its factor evenly between them, and then $M_{jk} = M_{kj}$.

The potential energy $U(q)$ depends on the coordinates only. A balance is a place $q^0$ where all the generalized forces $Q_j = -\partial U/\partial q_j$ are zero, as in @sec:cns-virtual-work. A system put there at rest stays there. Write the coordinates near it as

$$ q_j = q_j^0 + \eta_j , $$

where the small shifts $\eta_j$ are the new coordinates. Their rates are the old rates, $\dot\eta_j = \dot q_j$.

## The quadratic Lagrangian

Expand the potential energy in a Taylor series about $q^0$ (math3:N2):

$$ U = U(q^0) + \sum_j \frac{\partial U}{\partial q_j}\,\eta_j + \frac12\sum_{j,k}\frac{\partial^2 U}{\partial q_j\,\partial q_k}\,\eta_j\eta_k + \dots $$

The first term is a constant, and a constant in $\mathcal{L}$ changes no equation of motion. The second term is zero, because all the first derivatives vanish at a balance. The third term is the first one that counts. Its factors are

$$ K_{jk} = \left.\frac{\partial^2 U}{\partial q_j\,\partial q_k}\right|_{q^0} , $$ {#eq:sml-stiffness}

the entries of the [[stiffness-matrix]] $\mathsf{K}$. They are numbers, fixed by the shape of $U$ at the balance.

The kinetic energy needs less work. It is already of second order in the small rates. If $M_{jk}(q)$ changes with the shifts, that change multiplies $\dot\eta_j\dot\eta_k$ and makes a term of third order. So to second order the factors are their values at the balance, $M_{jk} = M_{jk}(q^0)$. Keep all terms of second order and drop the rest. The result is the quadratic Lagrangian,

$$ \mathcal{L}_2 = \tfrac12\sum_{j,k} M_{jk}\,\dot\eta_j\dot\eta_k - \tfrac12\sum_{j,k} K_{jk}\,\eta_j\eta_k = \tfrac12\,\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\,\dot{\boldsymbol\eta} - \tfrac12\,\boldsymbol\eta^\mathsf{T}\mathsf{K}\,\boldsymbol\eta . $$ {#eq:sml-quadratic}

The **mass matrix** $\mathsf{M}$ is the matrix of the factors $M_{jk}(q^0)$ of the kinetic energy at the balance. Its entries need not be masses. For an angle they are moments of inertia, and the off-diagonal ones couple two coordinates through the motion. The **small-oscillation approximation** is the step from $\mathcal{L}$ to $\mathcal{L}_2$. It keeps the terms of second order in the shifts and their rates, and drops all higher terms.

::: derivation der:sml-linear (The equations of small oscillations)
Apply Lagrange's equation @eq:lag-euler-lagrange to @eq:sml-quadratic, one coordinate $\eta_j$ at a time. The rate $\dot\eta_j$ appears in the terms with $M_{jk}$ and $M_{kj}$, so with $M_{jk} = M_{kj}$
$$ \frac{\partial\mathcal{L}_2}{\partial\dot\eta_j} = \sum_k M_{jk}\,\dot\eta_k , \qquad \frac{\partial\mathcal{L}_2}{\partial\eta_j} = -\sum_k K_{jk}\,\eta_k . $$
The factors are constants, so the time derivative of the first is $\sum_k M_{jk}\ddot\eta_k$. Lagrange's equation sets it equal to the second:
$$ \mathsf{M}\,\ddot{\boldsymbol\eta} + \mathsf{K}\,\boldsymbol\eta = 0 . $$ {#eq:sml-linear}
These are $n$ linear equations with constant factors. Each force term is linear in the shifts, as for a spring.
:::

@eq:sml-linear has the form of the equations of @eq:cpl-matrix, with the masses and springs of M2 replaced by the two matrices. M2 found the matrices from the forces on each block. Here they come from two energies, in any coordinates that fit the constraints.

Both matrices are symmetric. $\mathsf{M}$ is symmetric because the cross terms were split evenly. $\mathsf{K}$ is symmetric because the order of two partial derivatives does not matter. The mass matrix is also positive: $\dot{\boldsymbol\eta}^\mathsf{T}\mathsf{M}\dot{\boldsymbol\eta}$ is twice a kinetic energy, so it is greater than zero whenever any part moves. If $\boldsymbol\eta^\mathsf{T}\mathsf{K}\boldsymbol\eta > 0$ for every shift, then $U$ rises in every direction away from $q^0$. The balance is a minimum of $U$, and it is a [[stable-equilibrium|stable balance]], as in M1.

## How small is small?

The approximation drops the terms of third and higher order. It is good while they are small beside the quadratic term. A pendulum shows how far that goes. Its potential energy is $U = mgl(1 - \cos\theta)$, and the quadratic Lagrangian keeps $\tfrac12 mgl\theta^2$. The series $1 - \cos\theta = \theta^2/2 - \theta^4/24 + \dots$ shows that the parabola lies above the true curve, by a fraction close to $\theta^2/12$.

::: figure fig:sml-parabola {fig=m3-06-parabola width=0.7}
The potential energy of a pendulum, $mgl(1 - \cos\theta)$, and the parabola $\tfrac12 mgl\theta^2$ of the small-oscillation approximation. The band marks the angles where the two differ by less than one percent.
:::

@fig:sml-parabola compares the two curves. Up to $20^\circ$ they differ by about one percent, and up to $45^\circ$ by five percent. The pendulum is lucky, because its $U$ is even in $\theta$, so it has no cubic term. A molecule pulled apart is less kind. Its bond pulls back more weakly when it is stretched than when it is squeezed, and the cubic term shows first. In every case the shifts must be small beside the distance over which the curvature of $U$ changes. For the pendulum that distance is about one radian.

## The double pendulum again

Chapter 2 found the two modes of the double pendulum of rulers. It first wrote the full equations @eq:lag-rulers, and then dropped the small terms. The quadratic Lagrangian does the same job in fewer steps, because it drops the small terms first.

::: example ex:sml-rulers-matrices (The matrices of the double pendulum of rulers)
*Problem.* Find the mass and stiffness matrices of the double pendulum of rulers at its lowest balance, from its Lagrangian @eq:lag-rulers-lagrangian.

*Solution.* The balance is $\theta_1 = \theta_2 = 0$, so the shifts are the angles themselves. The kinetic part of @eq:lag-rulers-lagrangian is
$$ K = \tfrac23 ml^2\dot\theta_1^2 + \tfrac16 ml^2\dot\theta_2^2 + \tfrac12 ml^2\cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 . $$
At the balance the cosine is 1. Compare with @eq:sml-kinetic: $\tfrac12 M_{11} = \tfrac23 ml^2$, $\tfrac12 M_{22} = \tfrac16 ml^2$, and the cross term is $M_{12}\dot\theta_1\dot\theta_2$. So
$$ \mathsf{M} = ml^2\begin{pmatrix} 4/3 & 1/2 \\ 1/2 & 1/3 \end{pmatrix} . $$
The potential energy is $U = -\tfrac32 mgl\cos\theta_1 - \tfrac12 mgl\cos\theta_2$. Its second derivatives at the balance are $\tfrac32 mgl$ and $\tfrac12 mgl$, and the mixed one is zero:
$$ \mathsf{K} = mgl\begin{pmatrix} 3/2 & 0 \\ 0 & 1/2 \end{pmatrix} . $$
Multiply both by $6/(ml^2)$. Then $\mathsf{M}$ becomes the matrix with rows $(8, 3)$ and $(3, 2)$, and $\mathsf{K}$ becomes $g/l$ times the diagonal matrix of 9 and 3. These are the equations of @ex:lag-ruler-modes.

*Check.* Weld the bolt, so that $\theta_1 = \theta_2 = \theta$. Then $K = \tfrac12(\tfrac43 + 2\cdot\tfrac12 + \tfrac13)\,ml^2\dot\theta^2 = \tfrac43 ml^2\dot\theta^2$, the kinetic energy of one ruler of mass $2m$ and length $2l$ about its end.
:::

In the rulers the mass matrix couples the two angles and the stiffness matrix does not. The weight of each ruler depends on its own angle only. But the upper ruler carries the bolt as it moves, and with it the lower ruler. The coupling is in the kinetic energy.

Whether a coupling sits in $\mathsf{M}$ or in $\mathsf{K}$ depends on the coordinates, not on the system. Take the double pendulum of two equal point masses $m$ on rods of length $l$ (@fig:sml-couplings). In the angles, @eq:cns-double-pendulum-k and @eq:cns-double-pendulum-u give $\mathsf{M} = ml^2$ times the matrix with rows $(2, 1)$ and $(1, 1)$. They also give $\mathsf{K} = mgl$ times the diagonal matrix of 2 and 1. Now use the sideways shifts of the bobs, $x_1 = l\theta_1$ and $x_2 = l(\theta_1 + \theta_2)$ to first order. The kinetic energy is $\tfrac12 m(\dot x_1^2 + \dot x_2^2)$, with no cross term. The potential energy $mgl\theta_1^2 + \tfrac12 mgl\theta_2^2$ becomes

$$ U = \frac{mg}{2l}\left(3x_1^2 - 2x_1x_2 + x_2^2\right) , $$

with a cross term. The coupling has moved from $\mathsf{M}$ to $\mathsf{K}$.

::: figure fig:sml-couplings {fig=m3-06-couplings width=0.8}
One double pendulum of two equal bobs in two sets of coordinates. (a) The angles $\theta_1$ and $\theta_2$ of the rods: the mass matrix couples them. (b) The sideways shifts $x_1$ and $x_2$ of the bobs: the stiffness matrix couples them.
:::

The frequencies do not move. In the shifts, the condition $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ of the next section reads $(3g/l - \omega^2)(g/l - \omega^2) - (g/l)^2 = 0$. Its roots are $\omega^2 = (2 \mp \sqrt2)\,g/l$, the values $0.765$ and $1.848$ times $\sqrt{g/l}$ of @eq:cpl-double-pendulum. Rayleigh put it in 1877: the periods are "quantities intrinsic to the system", the same whatever coordinates are chosen [@rayleigh1877, §87].

::: check chk:sml-linearize
1. Why does the quadratic Lagrangian have no term of first order in the shifts?
2. A uniform ruler of mass $m$ and length $l$ hangs from a nail through one end. Find its $1 \times 1$ mass and stiffness matrices in its angle, and the angular frequency of small swings.
3. Near a balance at the origin, $U = x^2 + 3xy + y^2$, in joules with $x$ and $y$ in metres. Is the balance stable? Try the shift $x = -y$.
4. A particle moves on a line with $U = U_0(x/a)^4$. What does the small-oscillation approximation give for its motion near $x = 0$, and why does it fail there?
:::
