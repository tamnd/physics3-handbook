---
title: Flows in the plane
---

The complex potential of @sec:anf-potentials was built for electric fields, but it works for any field that has a potential and no sources in the region. The flow of water past a long pipe or round the corner of a channel is such a field. This section writes the complex potentials of the simplest flows, adds them, and reads the speed and the pressure from the derivative.

## Ideal flow

A flow in the plane has the velocity $\mathbf{v} = (v_x, v_y)$ at each point. Take a steady flow of a liquid that is incompressible and has no whirls: $\nabla \cdot \mathbf{v} = 0$ and $\nabla \times \mathbf{v} = 0$. These are the two conditions of an *ideal flow*. With no curl the velocity is a gradient (F3, Chapter 6), $\mathbf{v} = \nabla\phi$, and with no divergence $\nabla^2\phi = 0$. So $\phi$ is harmonic and is the real part of a complex potential $\Phi = \phi + i\psi$. In a flow the sign is the opposite of the electric one, where $\mathbf{E} = -\nabla\phi$, so @eq:anf-field becomes
$$ v_x - iv_y = \Phi'(z) , \qquad q = |\mathbf{v}| = |\Phi'(z)| , $$ {#eq:anf-velocity}
with the speed $q$. The level curves of the stream function $\psi$ are the streamlines, and the volume of liquid that passes between two streamlines, per unit time and per unit depth, is the difference of their values of $\psi$, as the flux of @sec:anf-potentials. A wall along which the liquid slides is a streamline.

Three flows are the bricks of the rest (@fig:anf-elementary). A *uniform flow* at the speed $U$ along $x$ has $\Phi = Uz$. A *source* that puts out the volume $m$ per unit time and per unit depth has $\Phi = (m/2\pi)\ln z$: the velocity points away from the origin with the speed $m/(2\pi s)$, so the volume $m$ crosses every circle. A *vortex* with the circulation $\Gamma$ has $\Phi = -(i\Gamma/2\pi)\ln z$, with $\phi = \Gamma\theta/2\pi$: the liquid goes round the origin counterclockwise with the speed $\Gamma/(2\pi s)$. The source and the vortex swap the roles of $\phi$ and $\psi$, and in each the cut of the logarithm has a meaning. For the source $\psi$ jumps by $m$, the volume that crosses a closed curve round the source. For the vortex $\phi$ jumps by $\Gamma$, the circulation $\oint \mathbf{v}\cdot\mathrm{d}\mathbf{r}$ round it.

::: figure fig:anf-elementary {fig=f4-01-elementary width=1 interactive=flow-builder}
The three bricks of plane flow: streamlines (ink, arrows in the direction of the flow) and the level curves of $\phi$ (dashed). (a) The uniform flow $\Phi = Uz$. (b) The source $\Phi = (m/2\pi)\ln z$: rays and circles. (c) The vortex $\Phi = -(i\Gamma/2\pi)\ln z$, counterclockwise: circles and rays. In the moving figure, the sliders set $U$, $m$ and $\Gamma$, and the flow of their sum and its stagnation point follow.
:::

## The flow past a cylinder

Add to a uniform flow the complex potential $Ua^2/z$:
$$ \Phi(z) = U\Bigl(z + \frac{a^2}{z}\Bigr) . $$ {#eq:anf-cylinder}
On the circle $z = ae^{i\theta}$ the potential is $\Phi = U(ae^{i\theta} + ae^{-i\theta}) = 2Ua\cos\theta$, which is real, so $\psi = 0$ on the circle. The circle is a streamline, and it can be the wall of a long cylinder of radius $a$ across the stream. Far away $\Phi \approx Uz$, the uniform flow. The velocity follows from @eq:anf-velocity, $v_x - iv_y = U(1 - a^2/z^2)$. It is zero at $z = \pm a$, the *stagnation points* at the front and the back of the cylinder, where the liquid stops. On the wall, $1 - e^{-2i\theta} = 2i e^{-i\theta}\sin\theta$, so the speed is
$$ q = 2U|\sin\theta| , $$ {#eq:anf-cylinder-speed}
twice the speed of the stream at the top and at the bottom (@fig:anf-cylinder).

The pressure follows from Bernoulli's law. In a steady ideal flow with no whirls, $p + \tfrac{1}{2}\rho q^2$ has the same value at every point, so with the pressure $p_\infty$ of the stream far away,
$$ p - p_\infty = \tfrac{1}{2}\rho\,(U^2 - q^2) = \tfrac{1}{2}\rho U^2\,(1 - 4\sin^2\theta) \quad\text{on the wall} . $$ {#eq:anf-pressure}
The pressure is highest at the stagnation points and lowest at the top and the bottom. It has the same value at $\theta$ and at $\pi - \theta$, the front and the back. So the pressure pushes on the front of the cylinder as hard as it pushes on the back, and the net force along the stream is zero. This result of the ideal flow, which d'Alembert found [@dalembert1752], contradicts every real stream, where a cylinder feels a drag (@mis:anf-pushes-cylinder). The ideal flow leaves out the thin layer near the wall where the viscosity acts, and behind a real cylinder the flow separates from the wall and the pressure at the back stays low.

::: figure fig:anf-cylinder {fig=f4-01-cylinder width=1}
The flow past a cylinder, @eq:anf-cylinder. (a) Streamlines $\psi = Uay$ for $y = \pm 0.25a$ to $\pm 2a$ in steps of $0.25a$, and $\psi = 0$, which splits at the stagnation points (dots) and runs round the cylinder. (b) The pressure on the wall, $(p - p_\infty)/\tfrac{1}{2}\rho U^2 = 1 - 4\sin^2\theta$, from @eq:anf-pressure, against the angle $\theta$ from the front of the cylinder; the curve is the same about $\theta = 90^\circ$, front and back, and crosses zero at $30^\circ$ and $150^\circ$.
:::

::: example ex:anf-cylinder-water (A cylinder in a stream)
A stream of water flows at $U = \qty{0.50}{m/s}$ past a long cylinder of radius $a = \qty{2.0}{cm}$ that stands across it. Take the water as an ideal liquid of density $\rho = \qty{1000}{kg/m^3}$. Find the speed and the pressure at the top of the cylinder, the pressure at the front, the points of the wall where the pressure is $p_\infty$, and the speed at the height $2a$ above the centre.

*Estimate.* The liquid that passes over the cylinder must squeeze through a narrower gap, so the speed at the top should be more than \qty{0.5}{m/s}, and the pressure there below $p_\infty$ by a few times $\tfrac{1}{2}\rho U^2 = \qty{125}{Pa}$.

*Solution.* By @eq:anf-cylinder-speed the speed at the top, $\theta = 90^\circ$, is $2U = \qty{1.00}{m/s}$, and by @eq:anf-pressure the pressure there is $p_\infty + \tfrac{1}{2}\rho(U^2 - 4U^2) = p_\infty - \tfrac{3}{2}\rho U^2 = p_\infty - \qty{375.000}{Pa}$. At the front stagnation point $q = 0$ and $p = p_\infty + \tfrac{1}{2}\rho U^2 = p_\infty + \qty{125.000}{Pa}$. The pressure is $p_\infty$ where $4\sin^2\theta = 1$: at $\theta = 30^\circ$, $150^\circ$, $210^\circ$ and $330^\circ$. At $z = 2ai$, $z^2 = -4a^2$ and $v_x - iv_y = U(1 + \tfrac{1}{4}) = 1.25U$, so the liquid moves along $x$ at \qty{0.625}{m/s}.

*Check.* The radius $a$ does not enter the speed and the pressure on the wall: @eq:anf-cylinder depends on $z/a$ only, so a larger cylinder gives the same numbers at the same angles. The speed at $2a$ lies between $2U$ on the wall and $U$ far away, as it should.
:::

## Circulation and lift

A vortex can be added to the cylinder without changing its wall: $\ln z$ has the real part $\ln a$ on the circle, so the vortex term adds a constant to $\psi$ there. With a clockwise circulation $\Gamma$,
$$ \Phi(z) = U\Bigl(z + \frac{a^2}{z}\Bigr) + \frac{i\Gamma}{2\pi}\ln z . $$ {#eq:anf-circulation}
The vortex speeds up the liquid over the top and slows it under the bottom. On the wall the velocity along it, counted counterclockwise, is $-2U\sin\theta - \Gamma/(2\pi a)$, and the stagnation points move to $\sin\theta = -\Gamma/(4\pi U a)$, below the axis while $\Gamma < 4\pi Ua$ (@fig:anf-circulation). Now the pressure is lower on top than below, and the cylinder feels a force across the stream, a lift. Its size per unit length is $\rho U\Gamma$, upward, and the drag is still zero (@exr:anf-lift). A spinning ball that curves in the air and the wing of @sec:anf-conformal both rely on this lift.

::: figure fig:anf-circulation {fig=f4-01-circulation width=0.8}
The flow past a cylinder with the clockwise circulation $\Gamma = 2\pi Ua$, @eq:anf-circulation. The streamlines crowd over the top and spread under the bottom, and the two stagnation points (dots) sit on the wall at $\theta = 210^\circ$ and $330^\circ$, where $\sin\theta = -\tfrac{1}{2}$.
:::

::: check chk:anf-flows
1. Write the complex potential of a sink that takes in \qty{0.010}{m^2/s} at the point $z = 1$, and find its speed at the distance \qty{0.10}{m}.
2. For the flow of @eq:anf-cylinder, find the speed on the wall at $\theta = 45^\circ$, in units of $U$.
3. A vortex has $\Gamma = \qty{0.20}{m^2/s}$. Find the speed of the liquid at \qty{5.0}{cm} from its centre.
:::
