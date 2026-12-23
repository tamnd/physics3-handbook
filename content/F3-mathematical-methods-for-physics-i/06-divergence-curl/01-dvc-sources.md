---
title: Sources and sinks
---

Hold a leaking balloon and feel round it with your hand. Air streams away from it, and none streams in. You know that the air comes from inside, even if you never find the hole: more flows out of the region round the balloon than flows in. A physicist uses the same test on any flow, with a small box in the place of the balloon (@fig:dvc-box).

The box is fixed in space. Fluid flows into it through some faces and out through others. If more flows out than in, something inside the box adds fluid, or the fluid inside expands. If more flows in than out, something removes fluid, or the fluid is squeezed. So the balance at the faces tells you what happens inside. This section turns that balance into a derivative.

## The flow out of a small box

::: figure fig:dvc-box {fig=f3-06-box width=1 interactive=small-box}
(a) A small box with its edges along the axes, in a flow $\mathbf{v}$. The flow enters through the face at $x$ and leaves through the face at $x + \Delta x$. (b) The same box seen along $z$: the arrows on the four faces in the plane, each as long as the component of $\mathbf{v}$ across its face.
:::

Let the flow have the velocity $\mathbf{v}(x, y, z)$, a vector field as in @eq:grd-vector-field, with three components. Take a box with one corner at $(x, y, z)$ and the sides $\Delta x$, $\Delta y$ and $\Delta z$ along the axes. How much fluid crosses a face of area $A$? In one second, the fluid moves as far as its speed says, and what has crossed the face fills a slab of that thickness. So the volume that crosses per second is $A$ times the component of $\mathbf{v}$ across the face.

Start with the two faces across the $x$ axis, each of the area $\Delta y\,\Delta z$. Through the face at $x + \Delta x$ the volume $v_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$ leaves each second, and through the face at $x$ the volume $v_x(x, y, z)\,\Delta y\,\Delta z$ enters. The box is small, so $v_x$ changes little over a face, and we use its value at the corner for the whole face. The net flow out through the pair is
$$ \bigl[v_x(x + \Delta x, y, z) - v_x(x, y, z)\bigr]\,\Delta y\,\Delta z \approx \frac{\partial v_x}{\partial x}\,\Delta x\,\Delta y\,\Delta z , $$
by the definition of the partial derivative, @eq:grd-partial. Let $\Delta V = \Delta x\,\Delta y\,\Delta z$ be the volume of the box. The pairs of faces across $y$ and across $z$ give $(\partial v_y/\partial y)\,\Delta V$ and $(\partial v_z/\partial z)\,\Delta V$ in the same way. Add the three pairs, divide by the volume, and let the box shrink to the point. The errors of the approximations shrink faster than $\Delta V$, and the limit is the divergence of $\mathbf{v}$:
$$ \nabla \cdot \mathbf{v} = \lim_{\Delta V \to 0} \frac{\text{net volume out per second}}{\Delta V} = \frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z} . $$ {#eq:dvc-div}
In this notation $\nabla$ is the vector of derivatives $\hat{\mathbf{x}}\,\partial/\partial x + \hat{\mathbf{y}}\,\partial/\partial y + \hat{\mathbf{z}}\,\partial/\partial z$, which gave the gradient in @eq:grd-gradient. Its dot product with $\mathbf{v}$ works as in @eq:vec-dot-components: each derivative acts on its own component, and the results are added. The divergence of a vector field is a scalar field, one number at each point. A field in a plane has two components, and its divergence has two terms.

Each term of @eq:dvc-div checks whether a component grows along its own axis. If $v_x$ is larger on the right face than on the left, more leaves on the right than enters on the left. If $v_x$ grows with $y$ instead, it carries as much out of the box as into it, and it adds nothing.

Water can hardly be squeezed, and we treat its volume as fixed. A net flow of water out of a box then needs a source inside it that adds water, and a net flow in needs a sink that removes it. The divergence of the velocity of water is the **source density**: the volume that the sources add per second, per unit volume. Where there is no source or sink, $\nabla \cdot \mathbf{v} = 0$. The divergence of the velocity has the unit $\mathrm{m/s}$ per metre, which is $\mathrm{s^{-1}}$. For any vector field, the divergence has the unit of the field per metre.

@fig:dvc-source-sink shows three flows in a plane. The first is $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, with $c > 0$. Here $\partial v_x/\partial x = c$ and $\partial v_y/\partial y = c$, so $\nabla \cdot \mathbf{v} = 2c$. This holds at every point, not only at the centre: every box, wherever it sits, loses more than it gains. The arrows of (a) point away from the centre, but that is not what makes the divergence. It is the growth of the arrows from one side of a box to the other. The flow with the opposite sign has the divergence $-2c$ everywhere, and a uniform flow has zero.

::: figure fig:dvc-source-sink {fig=f3-06-source-sink width=1}
Three flows in a plane and a small square box in each. (a) The source $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$: more leaves each box than enters. (b) The sink $\mathbf{v} = -c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. (c) A uniform flow: what enters each box leaves it.
:::

## A cloud that expands

::: example ex:dvc-cloud (A cloud of gas that expands)
A puff of gas expands into an empty chamber. At one moment, the velocity of the gas at the position $\mathbf{r}$ from the centre of the puff is $\mathbf{v} = c\,\mathbf{r}$, with $c = \qty{0.50}{s^{-1}}$. Find the divergence of the velocity at that moment. Also find the rate at which the density of the gas falls, as a fraction of the density.

*Estimate.* Each small parcel of gas is stretched along all three axes at once. Along one axis its length grows at $c$ of itself per second, so its volume should grow at about three times that rate.

*Divergence.* The components are $v_x = cx$, $v_y = cy$ and $v_z = cz$. By @eq:dvc-div,
$$ \nabla \cdot \mathbf{v} = c + c + c = 3c = \qty{1.5}{s^{-1}} , $$
at every point of the puff. At this rate, a small box loses 1.5 times its own volume of gas each second.

*Density.* No gas is made inside the puff, so the mass in a parcel of gas stays the same while its volume $V$ grows at the rate $(\nabla \cdot \mathbf{v})\,V$. The density $\rho = m/V$ then falls at the rate
$$ \frac{\mathrm{d}\rho}{\mathrm{d}t} = -\frac{m}{V^2}\,\frac{\mathrm{d}V}{\mathrm{d}t} = -\rho\,(\nabla \cdot \mathbf{v}) , $$ {#eq:dvc-density-rate}
so at this moment the density falls at 1.5 times itself per second, or 15 percent of itself in the first \qty{0.10}{s}, if the rate holds that long.

*Check.* The surface of a ball of gas of radius $R$ round the centre moves out at $\dot R = cR$, and its volume $V = \tfrac43\pi R^3$ grows at $4\pi R^2 \dot R = 3c\,V$: the same rate, from the ball as a whole.
:::

So a divergence does not always mean a source. A gas that expands has a positive divergence, and a gas that is squeezed has a negative one, though no gas is added or removed. In water, which does not change its volume, only a source or a sink can make the divergence differ from zero. @eq:dvc-density-rate holds when the density is the same all through the gas. Chapter 8 gives the general law of the conservation of mass, the equation of continuity, and derives it from the divergence theorem.

## A tap and a drain

Return to the sink of @fig:dvc-opening. Treat the water as a thin sheet of the depth $h$ that flows along the surface, at the same speed at every depth. The jet adds the volume $Q$ each second at one point, and the water spreads out from it equally in all directions. Now draw a circle of radius $r$ round the jet. The whole of $Q$ must cross it each second, through the side of a cylinder of the area $2\pi r h$. So the speed of the water is
$$ v = \frac{Q}{2\pi h r} , $$ {#eq:dvc-sheet-source}
directed away from the jet. The speed falls as $1/r$, because the same water spreads over longer and longer circles. Take $Q = \qty{0.10}{L/s}$, which is \qty{1.0e-4}{m^3/s}, and $h = \qty{5.0}{mm}$. The water then moves at \qty{0.064}{m/s} at \qty{5.0}{cm} from the jet, and at \qty{0.032}{m/s} at \qty{10}{cm}.

What is the divergence of this flow? The arrows spread out, so a first guess is that it is positive. Compute it. With the jet at the origin, $\mathbf{v} = (Q/2\pi h)\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})/r^2$, and $r^2 = x^2 + y^2$. The quotient rule gives
$$ \frac{\partial}{\partial x}\,\frac{x}{x^2 + y^2} = \frac{(x^2 + y^2) - x \cdot 2x}{(x^2 + y^2)^2} = \frac{y^2 - x^2}{r^4} , \qquad \frac{\partial}{\partial y}\,\frac{y}{x^2 + y^2} = \frac{x^2 - y^2}{r^4} . $$
The two terms cancel, and $\nabla \cdot \mathbf{v} = 0$ at every point except the jet itself, where the formula has no value. The guess was wrong: the arrows spread out, but they also get shorter. @fig:dvc-point-source b shows the balance for a small box between two circles. What enters through its inner side leaves through its outer side, and no water is added on the way. The whole source of this flow sits at one point. In a real sink it sits in the small patch where the jet lands, and the divergence there is large.

::: figure fig:dvc-point-source {fig=f3-06-point-source width=1}
(a) The flow of a sheet of water away from a jet, with the speed of @eq:dvc-sheet-source, and two circles round the jet: the same volume crosses each one per second. (b) A small box between two circles, away from the jet. The flow in through the inner side is faster, but the outer side is longer, and the two flows are equal.
:::

The drain is the same flow backward. Water runs toward the hole at the speed $Q/(2\pi h r)$, where $Q$ is now the volume that leaves each second. The divergence is again zero everywhere except at the hole. The swirl round the drain does not change this, because a flow round a circle carries as much into each box as out of it. The divergence does not see the swirl at all, and @sec:dvc-turning finds the derivative that does.

## A gas that is squeezed

::: example ex:dvc-pump (The gas in a closed pump)
A bicycle pump has its outlet closed (@fig:dvc-pump). The column of air in it is $L = \qty{0.30}{m}$ long, and the piston moves in at $u = \qty{0.40}{m/s}$. The air has the density $\rho = \qty{1.20}{kg/m^3}$ at this moment. Take $x$ along the pump from the closed end, and assume that the air stays uniform as it is squeezed. Its velocity then grows in proportion to $x$, from zero at the closed end to $-u$ at the piston. Find the divergence of the velocity of the air, and the rate at which its density grows.

*Estimate.* The column shortens at the rate $u$ out of a length $L$, a fraction $u/L$ of about 1.3 per second. The density should grow at about 1.3 times itself per second.

*Divergence.* The velocity is $v_x = -ux/L$, with $v_y = v_z = 0$. By @eq:dvc-div,
$$ \nabla \cdot \mathbf{v} = \frac{\partial v_x}{\partial x} = -\frac{u}{L} = -\frac{\qty{0.40}{m/s}}{\qty{0.30}{m}} = \qty{-1.333}{s^{-1}} . $$
It is negative and the same at every point: each small box of air shrinks.

*Density.* By @eq:dvc-density-rate,
$$ \frac{\mathrm{d}\rho}{\mathrm{d}t} = -\rho\,(\nabla \cdot \mathbf{v}) = (\qty{1.20}{kg/m^3})(\qty{1.333}{s^{-1}}) = \qty{1.60}{kg/(m^3 s)} . $$
*Check.* The mass of the air is $\rho A L$, with $A$ the cross-section of the pump, and it stays the same. So $\rho L$ is constant, and $\mathrm{d}\rho/\mathrm{d}t = -(\rho/L)\,\mathrm{d}L/\mathrm{d}t = \rho u/L$. The column as a whole gives the same result.
:::

::: figure fig:dvc-pump {fig=f3-06-pump width=1}
A bicycle pump with its outlet closed. The piston moves in at the speed $u$, and the gas moves at a speed that grows from zero at the closed end to $u$ at the piston, in proportion to the distance from the closed end.
:::

The air stays uniform only if the piston moves much slower than sound, which crosses the pump in about a thousandth of a second. Hit the piston with a hammer instead, and a wave of squeezed air runs along the pump. The divergence is then large near the front of the wave and zero ahead of it.

::: check chk:dvc-sources
1. Find the divergence of $\mathbf{v} = 2x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}} + 3z\,\hat{\mathbf{z}}$. Is it a flow of water with no sources?
2. Find the divergence of $\mathbf{v} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ at the point $(1, 2, 3)$.
3. For the jet of the sink in the text, find the speed of the water \qty{20}{cm} from the jet, and the volume that crosses a circle of that radius each second.
4. Show that the flow $\mathbf{v} = ky\,\hat{\mathbf{x}}$, with $k$ a constant, has no divergence, although its speed changes from place to place.
:::
