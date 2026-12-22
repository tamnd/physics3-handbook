---
title: Flux through a surface
---

Hold a net in a river. How much water goes through it each second depends on the speed of the flow, the size of the net and the way you hold it. Turn it edge on, and nothing goes through. Rain on a roof and sunlight on a solar panel follow the same rule. To count what goes through a surface, we add a field over the surface instead of along a path. Here we start with flat surfaces.

## Water through a frame

Water flows with the uniform velocity $\mathbf{v}$ through a flat frame of area $A$. Let the frame face the flow, as in @fig:lsi-frame a. The water that crosses it in a time $\Delta t$ fills a box of the cross-section $A$ and the length $v\,\Delta t$. The volume that crosses each second is $vA$. Now turn the frame, until its normal makes the angle $\theta$ with the flow. The box leans, as in @fig:lsi-frame b. Its length along the flow is still $v\,\Delta t$, but its cross-section at a right angle to the flow is $A\cos\theta$. The volume per second is
$$ \Phi = vA\cos\theta . $$ {#eq:lsi-flux-tilt}

::: figure fig:lsi-frame {fig=f3-07-frame width=1}
Water through a frame. (a) The frame faces the flow, with its normal $\hat{\mathbf{n}}$ along $\mathbf{v}$. The water that crosses it in the time $\Delta t$ fills the box of length $v\,\Delta t$ behind it. (b) The frame turned by $\theta$: the box leans, and its volume is $\cos\theta$ times the volume in (a).
:::

Imagine that you look at the frame along the flow. Face on, you see its whole width. As it turns, it looks narrower, and $\cos\theta$ is the width that you see over the real width. At $\theta = 90^\circ$ you see only an edge, and no water crosses. @fig:lsi-tilted-frame shows the frame at three angles, and the flux against the angle.

::: figure fig:lsi-tilted-frame {fig=f3-07-tilted-frame width=1 interactive=tilted-frame}
A frame at three angles in a uniform flow, seen from above. The lines of the flow that touch the two edges of the frame mark the width $a\cos\theta$ across the flow. (a) $\theta = 0$, the whole width; (b) $\theta = 50^\circ$, 0.643 of it; (c) $\theta = 80^\circ$, 0.174 of it. (d) The flux over its value face on, $\cos\theta$, against $\theta$, with the three frames as dots.
:::

The area and the way that the frame faces fit into one vector. Let $\hat{\mathbf{n}}$ be the unit normal of the frame, and let $\mathbf{A} = A\,\hat{\mathbf{n}}$, the vector area. Then $vA\cos\theta = \mathbf{v} \cdot \mathbf{A}$, and @eq:lsi-flux-tilt becomes $\Phi = \mathbf{v} \cdot \mathbf{A}$.

::: example ex:lsi-water-frame (A net in a stream)
A stream flows at \qty{0.40}{m/s} through a rectangular net of \qty{0.50}{m} by \qty{0.30}{m}. Find the volume of water per second through the net when it faces the flow, and when its normal makes $30^\circ$ and $60^\circ$ with the flow.

*Estimate.* The area is about \qty{0.15}{m^2}, and the flow moves about half a metre each second, so near $\qty{0.06}{m^3/s}$ goes through face on.

*Face on.* $A = \qty{0.15}{m^2}$, so $\Phi = vA = (\qty{0.40}{m/s})(\qty{0.15}{m^2}) = \qty{0.060}{m^3/s}$, which is \qty{60}{L} each second.

*Turned.* By @eq:lsi-flux-tilt, $\Phi = \qty{0.060}{m^3/s} \times \cos 30^\circ = \qty{0.0520}{m^3/s}$, and $\Phi = \qty{0.060}{m^3/s} \times \cos 60^\circ = \qty{0.030}{m^3/s}$.

*Check.* At $60^\circ$ the net is half as wide across the flow, and half the water goes through.
:::

## The sign and the normal

A flat surface has two unit normals, $\hat{\mathbf{n}}$ and $-\hat{\mathbf{n}}$. Your choice fixes the sign of the flux: the same water gives a positive flux with one normal and a negative flux with the other. For an open surface, such as a net, say which normal you chose. For a closed surface, such as a ball or a box, the rule is to take the normal that points out. The flux is then positive where the field goes out and negative where it goes in. @fig:lsi-normal shows both cases.

::: figure fig:lsi-normal {fig=f3-07-normal width=1}
The normal and the sign of the flux. (a) A flat surface, seen edge on, in a uniform field $\mathbf{F}$. With the normal $\hat{\mathbf{n}}_1$ the flux is positive. With $\hat{\mathbf{n}}_2 = -\hat{\mathbf{n}}_1$ it is negative, of the same size. (b) A cut through a closed surface, with the outward normal at eight points: the field goes in on the left part, where $\mathbf{F} \cdot \hat{\mathbf{n}} < 0$, and out on the right part.
:::

## Any field through any surface

A real net bulges, and a real river is faster in the middle. So cut the surface $S$ into small patches, as you cut a path into steps. A small patch is nearly flat, with the area $\mathrm{d}A$ and the unit normal $\hat{\mathbf{n}}$, and the field $\mathbf{F}$ is nearly uniform on it. Its vector area is
$$ \mathrm{d}\mathbf{A} = \hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:lsi-vector-area}
and the flux through it is $\mathbf{F} \cdot \mathrm{d}\mathbf{A}$. The sum over the patches tends to the surface integral
$$ \Phi = \int_S \mathbf{F} \cdot \mathrm{d}\mathbf{A} = \int_S \mathbf{F} \cdot \hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:lsi-flux}
This is the **flux of a field** through the surface. Only the part of the field along the normal counts, because a field that runs along the surface does not go through it. For the velocity of a fluid, $\Phi$ is the volume per second, in $\mathrm{m^3/s}$. For other fields the name stays, though nothing flows: the flux of an electric field has the unit $\mathrm{N\,m^2/C}$.

::: example ex:lsi-tilted-field (A tilted square in a field)
A uniform electric field of \qty{150}{N/C} points straight down. A square of side \qty{2.0}{m} is tilted by $30^\circ$ from the horizontal. Find the flux through it, with the normal that points up.

*Estimate.* The area is \qty{4}{m^2}, so face on the flux would have the size \qty{600}{N m^2/C}. Tilted, it is a little smaller. It is negative, because the field points down and the normal up.

*Angle.* The normal is tilted by $30^\circ$ from the vertical, so it makes $180^\circ - 30^\circ = 150^\circ$ with the field.

*Flux.* By @eq:lsi-flux with a uniform field,
$$ \Phi = EA\cos 150^\circ = (\qty{150}{N/C})(\qty{4.0}{m^2})(-0.866) = \qty{-519.6}{N m^2/C} . $$

*Check.* The shadow of the square on the ground, along the field, has the area $\qty{4.0}{m^2} \times \cos 30^\circ = \qty{3.464}{m^2}$, and $\qty{150}{N/C} \times \qty{3.464}{m^2} = \qty{519.6}{N m^2/C}$.
:::

## A river through its cross-section

How much water does a river carry? Its speed is not the same everywhere. The water is slow near the banks and the bed, and fastest near the middle of the surface. So cut the cross-section into patches, take the speed at the middle of each patch, and add $v\,\Delta A$, as in @fig:lsi-river. Hydrologists gauge a river in this way: a current meter on a rod reads the speed at the points of a grid across the section.

::: figure fig:lsi-river {fig=f3-07-river width=1}
A model river, \qty{10}{m} wide with a depth of \qty{2.0}{m}, seen along the flow. The grey bands show the speed of the water through the section, every \qty{0.25}{m/s} (darker is faster): zero at the banks and the bed, and \qty{1.5}{m/s} at the middle of the surface. The grid cuts the section into 40 patches of \qty{1.0}{m} by \qty{0.5}{m}.
:::

::: example ex:lsi-river (Gauging a river)
In the model of @fig:lsi-river the speed is $v = v_0\,(1 - 4y^2/w^2)\sqrt{z/d}$, with $v_0 = \qty{1.5}{m/s}$, the width $w = \qty{10}{m}$, the depth $d = \qty{2.0}{m}$, $y$ across from the middle and $z$ up from the bed. Find the volume per second, from the 40 patches and from the integral.

*Estimate.* The mean speed is about half of $v_0$, and the area is \qty{20}{m^2}, so near $\qty{15}{m^3/s}$.

*Patches.* The section is flat and the flow is at a right angle to it, so $\mathbf{v} \cdot \mathrm{d}\mathbf{A} = v\,\mathrm{d}A$. The sum of $v\,\Delta A$ at the middles of the 40 patches is \qty{13.53}{m^3/s}.

*Integral.* The speed is a product of a function of $y$ and a function of $z$, so the integral splits, as in Chapter 4:
$$ \Phi = v_0 \int_{-w/2}^{w/2} \Bigl(1 - \frac{4y^2}{w^2}\Bigr)\mathrm{d}y \int_0^d \sqrt{\frac{z}{d}}\,\mathrm{d}z = v_0 \times \frac{2w}{3} \times \frac{2d}{3} = \frac{4}{9}\,v_0 w d = \qty{13.33}{m^3/s} . $$

*Check.* The mean speed is $\Phi/(wd) = \qty{0.667}{m/s}$, close to half of $v_0$. The sum of the patches is 1.5 percent too high, mostly because the square root is steep near the bed.
:::

::: check chk:lsi-flux
1. Wind at \qty{8.0}{m/s} blows through a window of \qty{1.2}{m^2}, at $40^\circ$ to the normal of the window. Find the volume of air per second through the window.
2. A uniform field $\mathbf{E} = (\qty{200}{N/C})\,\hat{\mathbf{z}}$ goes through a flat surface of \qty{0.50}{m^2} in the $xz$ plane. Find the flux.
3. You change the normal of a surface from $\hat{\mathbf{n}}$ to $-\hat{\mathbf{n}}$. What happens to the flux?
:::
