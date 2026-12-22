---
title: Harmonic pairs and the complex potential
---

The opening of the chapter claimed that one analytic function gives a potential and its field lines at once. This section shows that the claim holds from the Cauchy-Riemann equations and puts it to work. The two parts of an analytic function solve the Laplace equation, and their level curves cross at right angles. For a field in the plane that is all a potential and its field lines need, and the result is the complex potential, a single function from which the potential, the field lines and the field all follow.

## Two harmonic functions

Take an analytic function $f = u + iv$. Its derivative is again analytic (math3:N5), so $u$ and $v$ have continuous partial derivatives of every order. Differentiate the first equation of @eq:anf-cr by $x$ and the second by $y$:
$$ \frac{\partial^2 u}{\partial x^2} = \frac{\partial^2 v}{\partial x \partial y} , \qquad \frac{\partial^2 u}{\partial y^2} = -\frac{\partial^2 v}{\partial y \partial x} . $$
The mixed derivatives are equal, so the sum is zero:
$$ \nabla^2 u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0 , \qquad \nabla^2 v = 0 , $$ {#eq:anf-laplace}
the second in the same way. A function that solves the Laplace equation in a region is a *harmonic function* (math3:N9). So the real part and the imaginary part of every analytic function are harmonic.

The level curves of the two parts cross at right angles. By the Cauchy-Riemann equations the gradients are $\nabla u = (u_x, u_y)$ and $\nabla v = (v_x, v_y) = (-u_y, u_x)$: the second is the first turned a quarter turn counterclockwise. So
$$ \nabla u \cdot \nabla v = 0 , \qquad |\nabla u| = |\nabla v| = |f'(z)| . $$ {#eq:anf-orthogonal}
Each gradient is at right angles to its own level curve, so the level curve $u = \text{const}$ runs along $\nabla v$, at right angles to the level curve $v = \text{const}$ through the same point. This fails only where $f' = 0$ and both gradients vanish (@fig:anf-harmonic-pair).

::: figure fig:anf-harmonic-pair {fig=f4-01-harmonic-pair width=1}
The two parts of $z^2$. (a) The level curves $u = x^2 - y^2 = -3$ to $3$ (ink) and $v = 2xy = -3$ to $3$ (accent), and the point $Q$ where $u = 1$ and $v = 1$. At the origin, where the derivative $2z$ is zero, the level curves $u = 0$ and $v = 0$ cross at $45^\circ$. (b) Near $Q$: the gradients of $u$ and $v$, drawn at a tenth of their size, have the same length $2|z| = 2.3784$ and are at right angles.
:::

::: example ex:anf-orthogonal (A harmonic pair from the cube)
The function $u = x^3 - 3xy^2$ is the real part of $z^3$. Check that it is harmonic, find a $v$ with $u + iv$ analytic, and check @eq:anf-orthogonal at the point $(1, 2)$.

*Estimate.* The partner of $\operatorname{Re} z^3$ should be $\operatorname{Im} z^3$, and the gradients at $(1, 2)$ should have the length $|3z^2| = 3 \times 5 = 15$.

*Solution.* $u_{xx} = 6x$ and $u_{yy} = -6x$, so $\nabla^2 u = 0$. For the partner, the first Cauchy-Riemann equation asks $v_y = u_x = 3x^2 - 3y^2$, so $v = 3x^2 y - y^3 + g(x)$ with some function $g$. The second asks $v_x = -u_y$: $6xy + g'(x) = 6xy$, so $g$ is a constant, and with $g = 0$, $v = 3x^2 y - y^3$. Indeed $(x + iy)^3 = x^3 - 3xy^2 + i(3x^2 y - y^3)$. At $(1, 2)$: $\nabla u = (3x^2 - 3y^2, -6xy) = (-9, -12)$ and $\nabla v = (6xy, 3x^2 - 3y^2) = (12, -9)$. The dot product is $-108 + 108 = 0$, and both lengths are $\sqrt{81 + 144} = 15$.

*Check.* The derivative is $3z^2 = 3(1 + 2i)^2 = 3(-3 + 4i) = -9 + 12i$, and $u_x + iv_x = -9 + 12i$, the same; its size is $15$.
:::

## The complex potential

Many fields of physics do not change along one direction: the field of a long wire, of a long charged plate, of the flow along a long channel or round a long pipe. Such a field is a field in the plane of a cross section. In a region with no charge its potential $\phi(x, y)$ solves the Laplace equation of F3, so it can be the real part of an analytic function. Call that function
$$ \Phi(z) = \phi(x, y) + i\psi(x, y) . $$ {#eq:anf-complex-potential}
This is the **complex potential**. Its imaginary part $\psi$ is the partner of $\phi$, found as in @ex:anf-orthogonal. By @eq:anf-orthogonal the field $\mathbf{E} = -\nabla\phi$ runs along the level curves of $\psi$: the curves $\psi = \text{const}$ are the field lines. In a flow the same function is called the **stream function**, and its level curves are the streamlines.

The field comes from the derivative. By the Cauchy-Riemann equations $\Phi' = \phi_x + i\psi_x = \phi_x - i\phi_y$, and with $E_x = -\phi_x$ and $E_y = -\phi_y$,
$$ E_x - iE_y = -\Phi'(z) , \qquad E_x + iE_y = -\overline{\Phi'(z)} , \qquad |\mathbf{E}| = |\Phi'(z)| . $$ {#eq:anf-field}
The derivative gives the field turned into its mirror image. To read the field, take the conjugate of $-\Phi'$ (@fig:anf-conjugate-field). The size needs no conjugate: the field is strong where the map $\Phi$ stretches most.

The function $\psi$ also counts field lines. Along a short step $(\mathrm{d}x, \mathrm{d}y)$ of a curve, the field that crosses the step to its right, per unit length of the third direction, is $E_x\,\mathrm{d}y - E_y\,\mathrm{d}x = -\psi_y\,\mathrm{d}y - \psi_x\,\mathrm{d}x = -\mathrm{d}\psi$. So the flux of $\mathbf{E}$ across a curve from $A$ to $B$ is $\psi(A) - \psi(B)$, and it does not depend on the curve between them.

## A line charge

A long straight line with the charge $\lambda$ per unit length has, by Gauss's law, a field that points away from the line with the size $\lambda/(2\pi\varepsilon_0 s)$ at the distance $s$. Its potential is $\phi = -(\lambda/2\pi\varepsilon_0)\ln s$, plus a constant. Since $\ln s = \operatorname{Re} \ln z$, the complex potential of a line charge at the origin is
$$ \Phi(z) = -\frac{\lambda}{2\pi\varepsilon_0} \ln z , \qquad \phi = -\frac{\lambda}{2\pi\varepsilon_0} \ln s , \quad \psi = -\frac{\lambda}{2\pi\varepsilon_0}\,\theta . $$ {#eq:anf-line}
The equipotentials are the circles $s = \text{const}$, and the field lines $\psi = \text{const}$ are the rays $\theta = \text{const}$ (@fig:anf-line-charge). The field from @eq:anf-field is $E_x + iE_y = (\lambda/2\pi\varepsilon_0)\,\overline{1/z} = (\lambda/2\pi\varepsilon_0)\,z/s^2$, of size $\lambda/(2\pi\varepsilon_0 s)$ and pointing away from the line, as it should. For $\lambda = \qty{1.0}{nC/m}$ the constant is $\lambda/(2\pi\varepsilon_0) = \qty{17.9751}{V}$ with $\varepsilon_0 = \const{epsilon_0}$, and at $s = \qty{0.100}{m}$ the field is \qty{179.751}{V/m}.

::: figure fig:anf-line-charge {fig=f4-01-line-charge width=0.5}
The complex potential $-(\lambda/2\pi\varepsilon_0)\ln z$ of a positive line charge at right angles to the page. The equipotentials are circles (dashed), here $s = 0.2$, $0.4$, $0.8$ and $1.6$ in any unit, equal steps of the potential apart; the field lines are rays. Across the cut (accent) the angle and with it $\psi$ jump: $\psi$ tends to $-\lambda/2\varepsilon_0$ above the cut and to $\lambda/2\varepsilon_0$ below it.
:::

The cut of the logarithm now has a meaning. Walk once round the line, counterclockwise from close below the cut to close above it. The angle grows by $2\pi$, so $\psi$ falls by $2\pi \times \lambda/(2\pi\varepsilon_0) = \lambda/\varepsilon_0$, and the flux of $\mathbf{E}$ out through the closed walk is $\lambda/\varepsilon_0$. That is Gauss's law for the line, recovered from the jump of $\psi$: the cut is where the count of field lines starts again. For $\lambda = \qty{1.0}{nC/m}$ the flux is $\qty{112.941}{V}$ per unit length, $2\pi$ times \qty{17.9751}{V}.

## Two line charges

Laplace's equation is linear, so complex potentials add. A line charge $+\lambda$ at $z = -a$ and a line charge $-\lambda$ at $z = +a$ have
$$ \Phi(z) = -\frac{\lambda}{2\pi\varepsilon_0} \ln(z + a) + \frac{\lambda}{2\pi\varepsilon_0} \ln(z - a) = \frac{\lambda}{2\pi\varepsilon_0} \ln \frac{z - a}{z + a} . $$ {#eq:anf-pair}
The real part is $\phi = (\lambda/2\pi\varepsilon_0)\ln m$ with $m = |z - a|/|z + a|$. The equipotentials are the curves of constant $m$, which are circles round each charge, the circles of Apollonius, and $m = 1$ is the line $x = 0$ midway, where $\phi = 0$. The imaginary part is $\psi = (\lambda/2\pi\varepsilon_0)\bigl(\arg(z - a) - \arg(z + a)\bigr)$, the angle that the segment between the charges subtends at $z$, with a sign. A curve on which this angle is constant is an arc of a circle through both charges, so the field lines are such arcs (@fig:anf-charge-pair).

::: figure fig:anf-charge-pair {fig=f4-01-charge-pair width=1 interactive=line-charge-pair}
The field of the line charges $+\lambda$ at $z = -a$ and $-\lambda$ at $z = +a$, with $a = \qty{5.0}{cm}$, from @eq:anf-pair. The equipotentials $m = \tfrac{1}{8}$, $\tfrac{1}{4}$, $\tfrac{1}{2}$, $1$, $2$, $4$ and $8$ are circles (dashed), equal steps of the potential apart, and $m = 1$ is the line midway. The field lines are arcs of circles through both charges. At $P = (3, 4)\,\unit{cm}$ the field $\mathbf{E}$ of @ex:anf-line-pair (accent) is tangent to the field line through $P$. In the moving figure, the sliders set the sign of the right charge and the distance $a$ of each charge from the origin.
:::

::: example ex:anf-line-pair (The field of a pair of lines)
Two long parallel wires carry $\lambda = \qty{2.0}{nC/m}$ and $-\lambda$, at $z = -a$ and $z = +a$ with $a = \qty{5.0}{cm}$. Find the potential and the field at $P = (3.0, 4.0)\,\unit{cm}$ from @eq:anf-pair.

*Estimate.* $P$ is \qty{4.5}{cm} from the negative wire and \qty{8.9}{cm} from the positive one, so the negative wire dominates: the potential is negative and the field points down and to the right, toward the negative wire. The constant is $\lambda/(2\pi\varepsilon_0) \approx 36$ V, and a single wire gives $36/0.045 \approx \qty{800}{V/m}$ at \qty{4.5}{cm}.

*Solution.* Call $K = \lambda/(2\pi\varepsilon_0) = \qty{2.0e-9}{C/m}/(2\pi \times \const{epsilon_0}) = \qty{35.9502}{V}$. In metres, $|P - a| = |-0.02 + 0.04i| = \qty{0.044721}{m}$ and $|P + a| = |0.08 + 0.04i| = \qty{0.089443}{m}$, so $m = \tfrac{1}{2}$ and $\phi(P) = K \ln \tfrac{1}{2} = \qty{-24.9188}{V}$. The derivative of @eq:anf-pair is
$$ \Phi'(z) = K\Bigl(\frac{1}{z - a} - \frac{1}{z + a}\Bigr) = \frac{2aK}{z^2 - a^2} . $$
At $P$, $P^2 = (0.03 + 0.04i)^2 = -0.0007 + 0.0024i$ in \unit{m^2}, and $P^2 - a^2 = -0.0032 + 0.0024i$. So $\Phi'(P) = 0.1K/(-0.0032 + 0.0024i) = K(-20 - 15i)$ per metre. By @eq:anf-field, $E_x + iE_y = -\overline{\Phi'(P)} = K(20 - 15i)$ per metre (@fig:anf-conjugate-field): $\mathbf{E} = (719.004, -539.253)\,\unit{V/m}$, of size $25K$ per metre $= \qty{898.755}{V/m}$, at $36.87^\circ$ below the $x$ axis.

*Check.* Add the fields of the two wires, one at a time. The positive wire gives $K(P + a)/|P + a|^2 = K(0.08 + 0.04i)/0.008 = K(10 + 5i)$ per metre, away from it. The negative wire gives $-K(P - a)/|P - a|^2 = -K(-0.02 + 0.04i)/0.002 = K(10 - 20i)$ per metre, toward it. The sum is $K(20 - 15i)$ per metre, as found. The estimate of a field near \qty{800}{V/m}, down and to the right, fits.
:::

::: figure fig:anf-conjugate-field {fig=f4-01-conjugate-field width=0.5}
The field from the derivative of the complex potential, at the point $P$ of @ex:anf-line-pair, in units of $K = \lambda/2\pi\varepsilon_0$ per metre. The derivative $\Phi'(P) = -20 - 15i$, its conjugate $-20 + 15i$ (the mirror image in the real axis, dashed), and the field $E_x + iE_y = 20 - 15i$ (accent), the conjugate turned half round. The length of $\mathbf{E}$ is $25$, or \qty{898.76}{V/m}.
:::

The point $P$ lies on the equipotential $m = \tfrac{1}{2}$, the circle with the centre $\tfrac{5}{3}a$ and the radius $\tfrac{4}{3}a$ on the side of the negative wire. It also lies on the circle $|z| = a$, the field line that leaves the positive wire straight up, and the field found is tangent to that circle: $(20, -15)$ is at right angles to the radius $(3, 4)$.

::: check chk:anf-potentials
1. Is $u = x^2 + y^2$ harmonic? Is $u = e^{-y}\cos x$?
2. Write the complex potential of a line charge $\lambda$ at the point $z = 2i$.
3. A complex potential is $\Phi = -E_0 z$ with a real constant $E_0$. Find the field, the equipotentials and the field lines.
4. For the line charge of @eq:anf-line with $\lambda = \qty{1.0}{nC/m}$, find the flux of $\mathbf{E}$, per unit length, across the quarter circle from $\theta = 0$ to $\theta = \pi/2$.
:::
