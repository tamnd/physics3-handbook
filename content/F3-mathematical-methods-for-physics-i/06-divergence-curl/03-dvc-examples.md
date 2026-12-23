---
title: Five fields
---

A picture of arrows invites guesses. Arrows that spread out seem to need a source, and arrows that run in circles seem to need a turning. You have seen the first guess fail for the jet of water, and the second will fail in this section. The cure is a small collection of flows that you know well. The five flows of @fig:dvc-five-fields hold most of what you need to read the divergence and the curl of any field, and each is simple enough to compute by hand.

::: figure fig:dvc-five-fields {fig=f3-06-five-fields width=1 interactive=flow-builder}
Five flows in a plane, each with a small box and a small paddle wheel. (a) A uniform flow. (b) A source, $\mathbf{v} = c\,\mathbf{r}$. (c) A vortex round a line, with the speed falling as $1/r$. (d) A rigid rotation, with the speed growing as $r$. (e) A shear, with $v_x$ growing in proportion to $y$. Under each panel, the signs of the divergence and of the curl.
:::

| Flow | $\mathbf{v}$ | $\nabla \cdot \mathbf{v}$ | $(\nabla \times \mathbf{v})_z$ |
| --- | --- | --- | --- |
| uniform | $U\,\hat{\mathbf{x}}$ | 0 | 0 |
| source | $c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ | $2c$ | 0 |
| vortex | $\dfrac{\Gamma}{2\pi}\,\dfrac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2}$ | 0 | 0, except on the axis |
| rigid rotation | $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ | 0 | $2\Omega$ |
| shear | $a y\,\hat{\mathbf{x}}$ | 0 | $-a$ |

## Uniform flow and source

A uniform flow has the same arrow at every point, so all its partial derivatives are zero, and so are its divergence and its curl. Every box lets out as much as it takes in, and every wheel feels the same push on all its vanes. A flow can be fast and have neither a divergence nor a curl.

The source $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ of @sec:dvc-sources has the divergence $2c$ at every point. Its curl is $\partial(cy)/\partial x - \partial(cx)/\partial y = 0$: the water pulls each arm of a paddle wheel along its length and does not turn it. The same holds for every field whose arrows point straight away from one point, with a size that depends only on the distance from it. To see this, take a loop of two arcs and two radial pieces. The arcs add nothing, because the field crosses them at right angles, and the two radial pieces cancel. So the curl is zero, however the size depends on the distance.

## Vortex and rigid rotation

The two flows (b) and (c) of @fig:dvc-predict both go round in circles. The flow (c) is a rigid rotation: the plane turns as one body at the angular velocity $\Omega$. Water in a bucket on a turntable does this once it has caught up with the bucket. The velocity of the point $\mathbf{r}$ is $\boldsymbol{\Omega} \times \mathbf{r}$, which for $\boldsymbol{\Omega} = \Omega\,\hat{\mathbf{z}}$ is $\Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, and the speed is $\Omega r$. The flow (b) is a vortex round a line. Its speed falls as $1/r$, as in the swirl round a drain away from the hole:
$$ \mathbf{v} = \frac{\Gamma}{2\pi r}\,\hat{\boldsymbol{\theta}} = \frac{\Gamma}{2\pi}\,\frac{-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}}{x^2 + y^2} , $$ {#eq:dvc-vortex}
where $\hat{\boldsymbol{\theta}}$ is the unit vector along the circle, counterclockwise. The constant $\Gamma$ is the circulation round any circle about the axis: the speed $\Gamma/(2\pi r)$ times the length $2\pi r$.

::: example ex:dvc-rigid (The turning of a body that turns)
A rigid body turns at the constant angular velocity $\boldsymbol{\Omega}$ about an axis through the origin. Find the curl of its velocity $\boldsymbol{\Omega} \times \mathbf{r}$. Apply the result to the air at rest on the ground, which turns with the Earth once in a sidereal day, $T = \qty{86164.09}{s}$.

*Estimate.* A paddle wheel fixed to the body turns with the body, at $\Omega$. By @eq:dvc-paddle the curl is twice the turning of the wheel, so it should be $2\boldsymbol{\Omega}$.

*Curl.* With $\boldsymbol{\Omega} = (\Omega_x, \Omega_y, \Omega_z)$, the components of $\boldsymbol{\Omega} \times \mathbf{r}$ by @eq:vec-cross-components are
$$ v_x = \Omega_y z - \Omega_z y , \qquad v_y = \Omega_z x - \Omega_x z , \qquad v_z = \Omega_x y - \Omega_y x . $$
By @eq:dvc-curl, the $x$ component of the curl is
$$ \frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z} = \Omega_x - (-\Omega_x) = 2\Omega_x , $$
and the other two follow by moving the letters round: $2\Omega_y$ and $2\Omega_z$. So
$$ \nabla \times (\boldsymbol{\Omega} \times \mathbf{r}) = 2\boldsymbol{\Omega} , $$ {#eq:dvc-curl-rotation}
at every point of the body. The divergence is zero, because $v_x$ does not depend on $x$, nor $v_y$ on $y$, nor $v_z$ on $z$.

*Earth.* The angular velocity of the Earth is $\Omega = 2\pi/T = \qty{7.2921e-5}{rad/s}$, so the curl of the velocity of the air at rest on the ground, seen from space, is $2\Omega = \qty{1.4584e-4}{s^{-1}}$, along the axis of the Earth. A turntable at \qty{3.5}{rad/s} has the curl \qty{7.0}{s^{-1}}.

*Check.* Round a circle of radius $r$ about the axis, the speed is $\Omega r$ and the circulation is $2\pi r \cdot \Omega r = 2\Omega \cdot \pi r^2$: the circulation per unit area is $2\Omega$ for a circle of any size.
:::

The curl of the vortex has one term from $v_y = (\Gamma/2\pi)\,x/r^2$ and one from $v_x = -(\Gamma/2\pi)\,y/r^2$. The quotient rule gives
$$ \frac{\partial}{\partial x}\,\frac{x}{x^2 + y^2} + \frac{\partial}{\partial y}\,\frac{y}{x^2 + y^2} = \frac{y^2 - x^2}{r^4} + \frac{x^2 - y^2}{r^4} = 0 , $$
the same two terms that gave the zero divergence of the jet in @sec:dvc-sources. So the vortex has no curl anywhere except on its axis, where the formula has no value. The water goes round in circles, and a small paddle wheel off the axis does not turn.

How can that be? Two effects act on a wheel that the water carries round. The bend of its path turns it forward. But the side of the wheel nearer the centre moves faster than the far side, and this turns it backward by as much. A loop that does not enclose the axis has zero circulation, and every loop that encloses it once has the circulation $\Gamma$. All the curl of the vortex sits on the axis.

@fig:dvc-paddles follows a wheel round both flows. In the rigid rotation, the same vane faces the centre all the way round, as the same side of the Moon faces the Earth. The wheel turns once for each trip round the centre. In the vortex, the mark on the vane keeps pointing the same way, as a compass needle does in a car that drives round a roundabout.

Now compare with your answers to the Predict. In (b), the wheel does not turn. In (c), it turns counterclockwise, with the flow. In (a), where the lines are straight, it turns too, because the flow is faster on one side of the wheel than on the other. The bend of the lines does not decide the curl.

::: figure fig:dvc-paddles {fig=f3-06-paddles width=1}
A paddle wheel carried once round the centre in two flows, drawn at eight moments with a mark on one vane. (a) Rigid rotation: the mark turns once as the wheel goes round once. (b) The vortex of @eq:dvc-vortex: the mark keeps its direction, and the wheel goes round without turning.
:::

No real vortex can have a speed that grows without limit toward its axis. It has a core. Near the axis of the swirl over a drain, friction makes the water turn as a rigid body, and farther out the speed falls as $1/r$. This model is the Rankine vortex (@fig:dvc-rankine). It has the curl $2\Omega$ inside the core of radius $a$ and zero outside it. Its circulation round a circle of radius $r$ grows as $2\Omega \cdot \pi r^2$ inside the core and stays at $\Gamma = 2\pi a^2\Omega$ outside.

A grain of pepper lets you measure $\Gamma$. Suppose that a grain outside the core, \qty{2.0}{cm} from the axis of a drain, circles at \qty{0.10}{m/s}. Then $\Gamma = 2\pi(\qty{0.020}{m})(\qty{0.10}{m/s}) = \qty{0.0126}{m^2/s}$. At \qty{4.0}{cm} the grain circles at half that speed.

::: figure fig:dvc-rankine {fig=f3-06-rankine width=1}
The Rankine vortex, with a core of radius $a$. (a) The speed against the distance from the axis: it grows as $r$ inside the core and falls as $1/r$ outside. (b) The curl against the distance: $2\Omega$ inside the core and zero outside.
:::

## Shear

Push the top card of a pack sideways, and each card slides a little over the one below it. A fluid that moves in this way is in shear. The shear flow $\mathbf{v} = a y\,\hat{\mathbf{x}}$ has straight lines, parallel to $x$, and a speed that grows across them. Its divergence is $\partial(ay)/\partial x = 0$, and its curl is $-\partial(ay)/\partial y = -a$. For $a > 0$ it turns a wheel clockwise, as the river of @ex:dvc-river does near its right bank. A shear flow is half rotation and half stretch. A small square of fluid turns at $-a/2$, and it is also pulled along one diagonal and squeezed along the other, which tilts it into a diamond.

::: example ex:dvc-shear (Honey between two plates)
A layer of honey $d = \qty{2.0}{mm}$ thick lies between two flat plates. The top plate moves at $U = \qty{5.0}{mm/s}$ along $x$, and the bottom plate is at rest. The honey sticks to both plates, and its velocity grows in proportion to the height $y$ above the bottom plate. Find the divergence and the curl of its flow. A small bead floats in the honey. Find the rate and the period of its turning.

*Estimate.* The speed changes by \qty{5}{mm/s} over \qty{2}{mm}, a shear of a few per second. A bead turns at half of it, about once in a few seconds.

*Flow.* The velocity is $\mathbf{v} = (U/d)\,y\,\hat{\mathbf{x}}$, a shear with $a = U/d = \qty{2.5}{s^{-1}}$. Its divergence is zero, and by the table its curl is
$$ (\nabla \times \mathbf{v})_z = -\frac{U}{d} = \qty{-2.5}{s^{-1}} . $$
*Bead.* A small bead turns with the honey round it, at half the curl by @eq:dvc-paddle: $\omega = \qty{-1.25}{rad/s}$, clockwise as seen with $x$ to the right and $y$ up the page. It turns once in
$$ T = \frac{2\pi}{|\omega|} = \frac{2\pi}{\qty{1.25}{rad/s}} = \qty{5.03}{s} . $$
*Check.* The top of the bead moves with the honey above it, faster than the bottom does. With the top plate moving to the right, this turns the bead clockwise, as the sign says. The rate does not depend on where the bead is in the layer, because the curl is the same everywhere.
:::

::: check chk:dvc-examples
1. A flow has $\mathbf{v} = \Omega\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}) + c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. Find its divergence and its curl. Sketch its lines.
2. The swirl round a drain has $\Gamma = \qty{0.0126}{m^2/s}$ outside its core. Find the speed of the water \qty{6.0}{cm} from the axis, and the circulation round a square of side \qty{1.0}{cm} whose centre is \qty{6.0}{cm} from the axis.
3. Which of the five flows has curved lines and no curl, and which has straight lines and a curl?
:::
