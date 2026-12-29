---
title: The inertia tensor
---

Lagrange's equations need the kinetic energy of a system in its coordinates and their rates. For a turning body the rates of turning are the parts of $\boldsymbol\omega$. So the first task is to write the kinetic energy in terms of $\boldsymbol\omega$. The answer is a table of nine numbers that belongs to the body. It is the same table that F4 found from the angular momentum (@eq:tns-inertia). Seeing it come out of the energy shows why it links the angular momentum to the spin.

## Energy from the spin

Let the body turn about a fixed point $O$, and put the origin there. A bit of mass $m$ at $\mathbf{r}$ moves with $\boldsymbol\omega\times\mathbf{r}$, by @eq:rgd-velocity with $\mathbf{v}_O = \mathbf{0}$. The square of its speed is

$$ \lvert\boldsymbol\omega\times\mathbf{r}\rvert^2 = \omega^2r^2 - (\boldsymbol\omega\cdot\mathbf{r})^2 , $$

since the size of a cross product is $\omega r\sin\theta$ and $\sin^2\theta = 1 - \cos^2\theta$. Write both terms in components, with $\omega^2 = \omega_i\omega_j\delta_{ij}$ and $(\boldsymbol\omega\cdot\mathbf{r})^2 = \omega_ix_i\,x_j\omega_j$, summed over $i$ and $j$. Then add over all the bits of the body. The kinetic energy is

$$ K = \tfrac12\,\omega_iI_{ij}\,\omega_j = \tfrac12\,\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega , \qquad I_{ij} = \sum m\,(r^2\delta_{ij} - x_ix_j) . $$ {#eq:rgd-energy}

The **inertia tensor** $\mathsf{I}$ depends on how the mass of the body is spread about $O$ and on nothing else. For a body with smoothly spread mass the sum is an integral over $\mathrm{d}m$. The kinetic energy is a quadratic in the rates $\omega_i$, as for any system with fixed constraints (@eq:sml-kinetic). $\mathsf{I}$ plays the part of the mass matrix.

The angular momentum follows from the energy in the same way as the momentum of a particle, $p = \partial K/\partial v$. Take the rate $\omega_k$ in @eq:rgd-energy. It appears once as $\omega_i$ and once as $\omega_j$, and $\mathsf{I}$ is symmetric, so

$$ L_k = \frac{\partial K}{\partial\omega_k} = I_{kj}\,\omega_j , \qquad \mathbf{L} = \mathsf{I}\boldsymbol\omega . $$ {#eq:rgd-momentum}

F4 found the same result directly from $\mathbf{L} = \sum m\,\mathbf{r}\times(\boldsymbol\omega\times\mathbf{r})$. Here it follows from the energy, so $K = \tfrac12\boldsymbol\omega\cdot\mathbf{L}$, the turning form of $K = \tfrac12\mathbf{p}\cdot\mathbf{v}$.

## What the entries mean

The diagonal entries are moments of inertia. $I_{11} = \sum m\,(x_2^2 + x_3^2)$ adds each mass times the square of its distance from the axis $x_1$. It is the moment about that axis, as in M1 (@eq:moment-of-inertia). The entries off the diagonal, such as $I_{12} = -\sum m\,x_1x_2$, are the products of inertia with a minus sign. They are zero when the mass is spread evenly on both sides of the plane $x_1 = 0$ or of the plane $x_2 = 0$. They are what turns $\mathbf{L}$ away from $\boldsymbol\omega$: a spin $\boldsymbol\omega = (0, 0, \omega)$ gives $\mathbf{L} = (I_{13}, I_{23}, I_{33})\,\omega$, which leans off the axis unless $I_{13}$ and $I_{23}$ are zero.

The tensor is positive. By its definition, $\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega$ is twice the kinetic energy, which is a sum of squares. It can be zero only if every bit of mass lies on the line through $O$ along $\boldsymbol\omega$. A thin rod spun about its own length is such a case.

## Body axes and room axes

The entries of $\mathsf{I}$ depend on the axes in which you write them. Which axes should you use? In axes fixed in the body they stay the same as the body turns, because the mass does not move in those axes. In the axes of the room they change. If $\mathsf{I}_\mathrm{b}$ is the table in body axes, the table in room axes is

$$ \mathsf{I}(t) = \mathsf{R}(t)\,\mathsf{I}_\mathrm{b}\,\mathsf{R}(t)^\mathsf{T} , $$ {#eq:rgd-room}

which is the tensor rule of F4 (@eq:tns-tensor-rule) with the turn of the body as the change of axes. This is why we will work in body axes from now on. The price is that the body axes turn, and Euler's equations of @sec:rgd-euler-equations deal with that.

The tilted dumbbell of M1 (@ex:tilted-dumbbell) shows the rule at work. The rod turns round a fixed axle, so in room axes the table turns with it, and so does $\mathbf{L}$. The bearings must give the torque $\mathrm{d}\mathbf{L}/\mathrm{d}t$ that turns it. A body set a little crooked on its axle does the same, and the push can be large (@fig:rgd-disc).

::: figure fig:rgd-disc {fig=m3-07-disc width=0.8}
A thin disc on a shaft, mounted $1.0^\circ$ crooked (the angle is drawn larger). The spin $\boldsymbol\omega$ lies along the shaft. The angular momentum $\mathbf{L}$ lies halfway between the shaft and the axis of the disc. It sweeps round a cone about the shaft as the disc turns. The bearings must give the torque that turns it.
:::

::: example ex:rgd-crooked-disc (A crooked disc)
*Problem.* Take the disc of an angle grinder as a thin uniform disc of $M = \qty{0.10}{kg}$ and radius $R = \qty{62.5}{mm}$. It is mounted on the shaft with its axis $\alpha = 1.0^\circ$ off the shaft, and turns at 11 000 turns per minute. Find the angle between $\mathbf{L}$ and the shaft, and the torque that the bearings must give.

*Estimate.* Across the shaft, the disc behaves like a tilted dumbbell with the difference of its two moments, $(I_3 - I_1)\,\omega\alpha$, of angular momentum. This turns at the rate $\omega$. So the torque is about $(I_3 - I_1)\,\omega^2\alpha$.

*Solution.* In body axes, with $x_3$ along the axis of the disc, the moments are $I_3 = \tfrac12MR^2 = \qty{1.95e-4}{kg m^2}$ and, by the perpendicular-axis theorem, $I_1 = I_2 = \tfrac14MR^2 = \qty{9.77e-5}{kg m^2}$. The products are zero by symmetry. The rate is $\omega = 11\,000\times2\pi/\qty{60}{s} = \qty{1152}{rad/s}$, along the shaft. In body axes $\boldsymbol\omega = \omega(\sin\alpha, 0, \cos\alpha)$, so by @eq:rgd-momentum
$$ \mathbf{L} = \omega\,(I_1\sin\alpha, 0, I_3\cos\alpha) = (1.96\times10^{-3}, 0, 0.225)\,\unit{kg m^2/s} . $$
It leans from the axis of the disc by $\arctan(1.96\times10^{-3}/0.225) = 0.50^\circ$, toward the shaft. Since the shaft is $1.0^\circ$ from that axis, $\mathbf{L}$ lies $0.50^\circ$ from the shaft too, halfway. Its part across the shaft is
$$ L_\perp = (I_3 - I_1)\,\omega\sin\alpha\cos\alpha = \qty{1.96e-3}{kg m^2/s} , $$
and it turns round the shaft at the rate $\omega$. The bearings must give the torque $\omega L_\perp = \qty{2.26}{N m}$, whose direction turns round 183 times a second.

*Check.* For a thin disc $I_3 = 2I_1$, so the angle of $\mathbf{L}$ from the axis of the disc obeys $\tan\beta = \tfrac12\tan\alpha$, and for small angles $\beta = \alpha/2$, as found. The estimate gives $(I_3 - I_1)\,\omega^2\alpha = \qty{9.77e-5}{kg m^2}\times(\qty{1152}{rad/s})^2\times0.0175 = \qty{2.27}{N m}$, which agrees to within half a percent. The units: $\unit{kg m^2}\,\unit{s^{-2}} = \unit{N m}$.
:::

A torque of \qty{2.26}{N m} that swings round 183 times a second shakes a tool held in the hand hard. That is one reason why a disc must sit flat against its flange. The same effect makes a car wheel with a crooked tyre shake at speed. This is the dynamic imbalance of M1 (@sec:l-not-parallel-to-omega).

::: check chk:rgd-inertia-tensor
1. Show from @eq:rgd-energy that the trace $I_{11} + I_{22} + I_{33}$ is $2\sum m\,r^2$.
2. A thin rod lies along $x_1$, with its centre at the origin. Which entries of its inertia tensor are zero?
3. Take a solid cylinder as long as it is wide, with the mass and radius of the disc of @ex:rgd-crooked-disc. Mounted $1^\circ$ crooked, would it need a larger or a smaller torque?
:::
