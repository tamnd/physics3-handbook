---
title: Flux
---

Hold a fishing net in a stream. Much water goes through it when it faces the stream, and none when you turn it edge on. Gauss's law asks the same of the electric field: how much of it goes through a surface. This quantity is the flux. The idea comes from a [flow of water]{.idx key="flux!of a flow of water"}, so we start there.

## Water through a loop

Water flows in a wide channel with the same velocity $\mathbf{v}$ everywhere. Hold a wire loop of area $A$ in the flow, with its plane at a right angle to the flow. In a time $\mathrm{d}t$ the water that crosses the loop fills a box of base $A$ and length $v\,\mathrm{d}t$. So the volume that crosses the loop per second is $vA$.

Now tilt the loop, so that its plane is no longer at a right angle to the flow. Less water goes through it. @fig:gau-water-loop shows why: seen along the flow, a tilted loop is narrower, so it blocks a smaller part of the flow. If the normal to the loop makes the angle $\theta$ with the flow, the loop blocks the area $A\cos\theta$, and the volume per second is $vA\cos\theta$. At $\theta = 90°$ the loop lies along the flow and no water crosses it.

::: figure fig:gau-water-loop {fig=e1-03-water-loop width=1}
Water flows to the right through a loop, seen from the side. (a) The loop faces the flow, and 10 of the evenly spaced flow lines go through it. (b) The same loop tilted by $55°$ blocks a smaller part of the flow, and 6 lines go through it. The number of lines falls as $\cos\theta$: $10\cos 55° = 5.7$.
:::

The volume per second is the *flux* of the water through the loop. It depends on three things: how fast the water flows, how large the loop is, and how the loop is turned.

## The flux of the electric field

Nothing flows in an electric field. But the field is a vector at each point, as the velocity of the water is, and we can define the same quantity for it. We need one more tool, a vector that gives both the size of a flat surface and the way that it is turned.

::: definition def:gau-flux (Area vector and electric flux)
The *[area vector]{.idx}* of a flat surface of area $A$ is $\mathbf{A} = A\hat{\mathbf{n}}$, where $\hat{\mathbf{n}}$ is a unit vector at a right angle to the surface. The **electric flux** of a uniform field $\mathbf{E}$ through the surface is
$$ \Phi_E = \mathbf{E}\cdot\mathbf{A} = EA\cos\theta , $$ {#eq:gau-flux-flat}
where $\theta$ is the angle between $\mathbf{E}$ and $\hat{\mathbf{n}}$. For a curved surface, or a field that changes from point to point, cut the surface into small patches $\mathrm{d}A$ with normals $\hat{\mathbf{n}}$, and add their fluxes:
$$ \Phi_E = \int_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:gau-flux}
The SI unit of flux is $\mathrm{N\,m^2/C}$. Chapter 4 shows that it is the same as the volt metre, $\mathrm{V\,m}$.
:::

A surface has two sides, so $\hat{\mathbf{n}}$ can point to either side. For an [open surface]{.idx}, such as a loop or a sheet, you choose one side and say which. With the other choice the flux changes its sign. @fig:gau-area-vector shows a flat patch and the graph of its flux against the angle. The flux is largest when the field crosses the patch at a right angle, zero when the field lies along the patch, and negative when the field crosses it from the other side.

::: figure fig:gau-area-vector {fig=e1-03-area-vector width=1 interactive=flux-tilt}
(a) A flat patch of area $A$ in a uniform field $\mathbf{E}$, with its normal $\hat{\mathbf{n}}$ at the angle $\theta$ to the field. (b) The flux through the patch, as a fraction of $EA$, against $\theta$. It is positive for $\theta < 90°$ and negative for $\theta > 90°$. On the site you can turn the patch and read the flux.
:::

@eq:gau-flux is a [surface integral]{.idx}, as in math3:N2, Chapter 14. Only the part of $\mathbf{E}$ along the normal counts. The part along the surface slides past it and does not cross it. In this chapter you rarely need to compute a hard surface integral. Either the field is constant on the surface and the integral is a product, or a symmetry does the work.

A picture helps to see flux. Draw the field lines so that the number of lines that cross a small area at a right angle to the field is in proportion to $E$, as in Chapter 2. Then the flux through a surface is in proportion to the number of lines that cross it, with lines that cross in the direction of $\hat{\mathbf{n}}$ counted as plus and the others as minus.

## Closed surfaces

A *[closed surface]{.idx}* has an inside and an outside, as a sphere, a cube or the skin of a potato has. For a closed surface we always take the outward normal. So the flux is positive where the field goes out and negative where it comes in, and the integral over the whole surface,
$$ \Phi_E = \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$
counts what leaves minus what enters. The circle on the integral sign says that the surface is closed. @fig:gau-closed-sign shows a closed surface in a uniform field. Every line that enters the surface on the left leaves it on the right, so the negative and the positive parts cancel.

::: figure fig:gau-closed-sign {fig=e1-03-closed-sign width=0.9}
A closed surface, seen as a cut, in a uniform field. On the right part the outward normal has a part along the field, and the flux is positive. On the left part the normal has a part against the field, and the flux is negative. Each field line crosses the surface twice, once in and once out, so the net flux is zero.
:::

::: example ex:gau-cube-field (A cube in a uniform field)
A cube with edges $a = \qty{0.10}{m}$ stands in a uniform field $E = \qty{2.0e3}{N/C}$ that points along the $x$ axis, at a right angle to two of its faces, @fig:gau-cube-uniform. Find the flux through each face and through the whole cube.

*Estimate.* The field fills each face of about $\qty{0.01}{m^2}$, so the flux through a face that the field crosses is about $2000 \times 0.01 = 20$ in $\mathrm{N\,m^2/C}$.

*Solution.* On the face at $x = 0$ the outward normal points in the $-x$ direction, against the field, so $\theta = 180°$ and
$$ \Phi_E = -Ea^2 = \qty{-20.0}{N m^2/C} . $$
On the face at $x = a$ the normal points along the field, $\theta = 0$, and
$$ \Phi_E = Ea^2 = \qty{20.0}{N m^2/C} . $$
On the other four faces the normal is at a right angle to the field, $\cos\theta = 0$, and the flux is zero. The net flux through the cube is $-Ea^2 + Ea^2 + 0 = 0$.

*Check.* The cube encloses no charge, and the field lines go straight through it. Each line that enters leaves, so a net flux of zero is what the line picture predicts.
:::

::: figure fig:gau-cube-uniform {fig=e1-03-cube-uniform width=0.8}
A cube with edges $a$ in a uniform field along $x$. The field enters through the left face, at $x = 0$ (flux $-Ea^2$), leaves through the right face, at $x = a$ (flux $+Ea^2$), and runs along the other four faces (flux 0).
:::

::: example ex:gau-hemisphere (The flux through a dome)
A hemisphere of radius $R = \qty{0.20}{m}$, open at the bottom, stands in a uniform vertical field $E = \qty{500}{N/C}$ that points up, @fig:gau-hemisphere. Find the flux through the curved surface, with the normal that points away from the centre.

*Estimate.* The field that crosses the dome is the field that crosses the flat disc under it, about $500 \times 3 \times 0.04 = 60$ in $\mathrm{N\,m^2/C}$.

*Solution.* Use spherical coordinates with the polar angle $\theta$ from the vertical. The outward normal of a patch is $\hat{\mathbf{r}}$, so $\mathbf{E}\cdot\hat{\mathbf{n}} = E\cos\theta$, and the patch has $\mathrm{d}A = R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$. The dome is $0 \le \theta \le \pi/2$:
$$ \Phi_E = \int_0^{2\pi}\!\!\int_0^{\pi/2} E\cos\theta\,R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi = 2\pi R^2 E\cdot\tfrac12 = \pi R^2 E . $$
With the numbers,
$$ \Phi_E = \pi R^2 E = \qty{62.8}{N m^2/C} . $$

*Check.* Close the dome with the flat disc at its base. The closed surface encloses no charge in a uniform field, so its net flux is zero, as for the cube. Through the disc, with the outward normal pointing down, the flux is $-\pi R^2 E$. So the dome must have $+\pi R^2 E$, the result of the integral.
:::

::: figure fig:gau-hemisphere {fig=e1-03-hemisphere width=0.8}
A hemisphere of radius $R$ in a uniform vertical field. Each field line that crosses the flat base also crosses the dome, so both have the flux $\pi R^2 E$. The program of the figure checks the integral with a sum over small patches.
:::

The check of the dome holds a useful trick. When two open surfaces have the same rim, their normals point to the same side, and no charge lies between them, the same flux crosses both. You can replace a hard surface by an easy one with the same rim. @sec:gau-law shows why this works.

::: check chk:gau-flux
1. A flat sheet of $\qty{0.50}{m^2}$ is in a uniform field of $\qty{300}{N/C}$. The field makes the angle $30°$ with the sheet, not with its normal. What is the size of the flux?
2. You turn the normal of an open surface to the other side. What happens to the flux?
3. A closed surface is in a uniform field. Why is its net flux zero, whatever its shape?
:::
