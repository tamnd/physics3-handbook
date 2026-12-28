---
title: Tensors of a medium
---

In 1847 Henri de Sénarmont coated thin plates of crystal with wax, pushed a hot wire through a small hole at the middle of each, and watched the wax melt [@senarmont1847]. On a plate of glass the melted patch grows as a circle. On a plate of quartz cut with the axis of the crystal in its face, it grows as an ellipse, longer along the axis than across it. Heat spreads more easily along the axis of quartz: at room temperature its conductivity is about \qty{10.4}{W/(m K)} along the axis and \qty{6.21}{W/(m K)} across it [@powell1966]. Yet a faster spread along the axis does not by itself fix the shape of the patch, or the way the heat flows at each point of its edge. Both follow from one tensor.

## Heat that flows off the slope

In glass, as in any material that is the same in all directions, heat flows straight down the slope of the temperature, $\mathbf{q} = -k\,\nabla T$, with the conductivity $k$. This is Fourier's law, and $\mathbf{q}$ is the heat that crosses a square metre each second. In quartz a slope along the axis drives the flow $k_\parallel$ times as large along it, and a slope across the axis drives $k_\perp$ times as large across it. A slope at a slant has a part along the axis and a part across it, and each part drives its own flow. Written in components, in any set of axes,
$$ q_i = -k_{ij}\,\partial_jT . $$ {#eq:tns-conduction}
The law links two vectors, the flow of heat and the gradient of the temperature, and it holds in every set of axes. So the table $k_{ij}$ is a tensor of rank 2 by the test of @sec:tns-rotations, the conductivity tensor. Measurements on crystals find it symmetric, so it has three principal axes at right angles. In quartz one of them is the axis of the crystal, and every direction at right angles to it is another, with the same $k_\perp$. With $x_1$ along the axis the table is diagonal, with $k_\parallel$, $k_\perp$ and $k_\perp$. A slope along a principal axis drives the heat along that axis. A slope at a slant drives it off the slope, toward the axis that conducts better.

::: example ex:tns-quartz-heat (The heat in a quartz plate)
A plate of quartz has the axis of the crystal in its face. The temperature in the plate falls by \qty{10}{K} for every centimetre in the direction $45^\circ$ from the axis. Find the flow of heat, its size and its direction.

*Estimate.* The gradient is \qty{1000}{K/m}, so the flow lies between \qty{6.2}{kW/m^2} and \qty{10.4}{kW/m^2}. The part along the axis is driven harder, so the flow leans toward the axis, at less than $45^\circ$ from it.

*Solution.* Take $x_1$ along the axis and $x_2$ across it in the face. The temperature falls toward $(\cos 45^\circ, \sin 45^\circ)$, so $-\nabla T = (707, 707)\,\unit{K/m}$. By @eq:tns-conduction
$$ q_1 = \qty{10.4}{W/(m K)}\times\qty{707}{K/m} = \qty{7350}{W/m^2} , \qquad q_2 = \qty{6.21}{W/(m K)}\times\qty{707}{K/m} = \qty{4390}{W/m^2} . $$
The flow is $\sqrt{7350^2 + 4390^2} = \qty{8570}{W/m^2}$, at $\arctan(4390/7350) = 30.8^\circ$ from the axis. It runs $14.2^\circ$ off the slope.

*Check.* Turn the axes by $45^\circ$, so that $x'_1$ runs down the slope. By @eq:tns-tensor-rule, $k'_{11} = (k_\parallel + k_\perp)/2 = \qty{8.31}{W/(m K)}$ and $k'_{21} = (k_\perp - k_\parallel)/2 = \qty{-2.10}{W/(m K)}$. Down the slope the flow is $8.31\times 1000 = \qty{8310}{W/m^2}$, and across it $2.10\times 1000 = \qty{2100}{W/m^2}$, toward the axis. Together they give $\sqrt{8310^2 + 2100^2} = \qty{8570}{W/m^2}$, at $\arctan(2100/8310) = 14.2^\circ$ off the slope, as before. The units are $\unit{W/(m K)}\times\unit{K/m} = \unit{W/m^2}$.
:::

## The shape of the melted wax

Now the ellipse. Once the temperatures are steady, no heat piles up anywhere in the plate away from the wire, so the flow out of each small patch is zero: $\partial_iq_i = 0$. In the principal axes in the face, @eq:tns-conduction gives
$$ k_\parallel\,\frac{\partial^2T}{\partial x_1^2} + k_\perp\,\frac{\partial^2T}{\partial x_2^2} = 0 . $$
Stretch the coordinates, $x_1 = \sqrt{k_\parallel}\,u$ and $x_2 = \sqrt{k_\perp}\,v$. The equation becomes $\partial^2T/\partial u^2 + \partial^2T/\partial v^2 = 0$, the equation of a plate of glass. Round a thin hot wire in glass the temperature depends only on the distance from the wire. So here it depends only on $u^2 + v^2 = x_1^2/k_\parallel + x_2^2/k_\perp$. The lines of equal temperature, and the edge of the melted wax with them, are ellipses with their half axes in the ratio
$$ \sqrt{\frac{k_\parallel}{k_\perp}} = \sqrt{\frac{10.4}{6.21}} = 1.29 , $$
the long one along the axis (@fig:tns-wax). The plate also loses heat to the air from its faces, at a rate that goes as its warmth and is the same in every direction. That adds a term in $T$ itself, with no slope, which the stretch leaves the same in every direction, so the edges stay ellipses. On a plate of quartz cut across the axis, both directions in the face have $k_\perp$, and the wax melts in a circle.

The ellipse also shows where the heat goes. With $T$ a function of $s = x_1^2/k_\parallel + x_2^2/k_\perp$, the gradient is $(2x_1/k_\parallel,\ 2x_2/k_\perp)\,\mathrm{d}T/\mathrm{d}s$, at right angles to the ellipse. Multiply by the table: the flow is $-2(x_1, x_2)\,\mathrm{d}T/\mathrm{d}s$, straight out along the radius from the wire. On the axes of the ellipse the two agree. Between them the heat crosses each ellipse at a slant. At the point whose radius is $30.8^\circ$ from the axis the gradient is at $45^\circ$, the case of @ex:tns-quartz-heat.

::: figure fig:tns-wax {fig=f4-12-wax width=1}
Sénarmont's wax, heated by a hot wire through a hole at the middle of a plate. (a) On glass the melted wax (shaded) and the lines of equal temperature are circles. (b) On a plate of quartz cut along the axis of the crystal (arrow) they are ellipses, $1.29$ times longer along the axis than across it. (c) At a point on the edge of the ellipse, $30.8^\circ$ round from the axis, the slope $-\nabla T$ is at right angles to the ellipse, at $45^\circ$ from the axis. The flow of heat $\mathbf{q}$ (accent) runs along the radius from the wire, $14.2^\circ$ off the slope.
:::

## Current and light in a crystal

The same rule holds for an electric current. In a crystal the current density and the electric field are linked by $j_i = \sigma_{ij}E_j$, with the electrical conductivity tensor $\sigma_{ij}$. In graphite, whose carbon atoms lie in flat sheets, a current flows far more easily along the sheets than across them, and a field at a slant drives a current that leans toward the sheets.

A field also pulls the charges of each atom a little apart. In glass the dipoles line up along $\mathbf{E}$, and the field $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ is along $\mathbf{E}$ too. In a crystal the charges shift more easily in some directions than in others, and
$$ D_i = \varepsilon_0\,\varepsilon_{ij}\,E_j , $$ {#eq:tns-permittivity}
with the relative permittivity tensor $\varepsilon_{ij}$. For light its principal values are the squares of the refractive indices. Calcite, at \qty{589.3}{nm}, has the index $n_\mathrm{o} = 1.65834$ for a field across its axis and $n_\mathrm{e} = 1.48613$ for a field along it [@ghosh1999]. So $\varepsilon_\perp = 1.65834^2 = 2.7501$ and $\varepsilon_\parallel = 1.48613^2 = 2.2086$.

This tensor explains the two images that a crystal of calcite gives of every letter. In a light wave $\mathbf{D}$ is at right angles to the wave vector $\mathbf{k}$, since $\nabla\cdot\mathbf{D} = 0$. The energy flows along $\mathbf{E}\times\mathbf{H}$, at right angles to $\mathbf{E}$. Send a wave with $\mathbf{k}$ at $45^\circ$ to the axis and $\mathbf{D}$ in the plane of $\mathbf{k}$ and the axis, so that $\mathbf{D}$ is at $45^\circ$ to the axis as well. By @eq:tns-permittivity the parts of $\mathbf{E}$ along and across the axis are $D_\parallel/(\varepsilon_0\varepsilon_\parallel)$ and $D_\perp/(\varepsilon_0\varepsilon_\perp)$. So $\mathbf{E}$ makes the angle $\arctan(2.2086/2.7501) = 38.77^\circ$ with the axis, $6.23^\circ$ away from $\mathbf{D}$. The energy flow and $\mathbf{k}$ are at right angles to $\mathbf{E}$ and $\mathbf{D}$, so they too are $6.23^\circ$ apart (@fig:tns-walkoff). This is the walk-off angle that E3, Chapter 5 found from Huygens' wavelets. A crystal \qty{1}{cm} thick shifts this image sideways by $\qty{1}{cm}\times\tan 6.23^\circ = \qty{1.09}{mm}$ from the image that the ordinary wave gives.

::: figure fig:tns-walkoff {fig=f4-12-walkoff width=0.6}
A light wave in calcite, in the plane of the wave vector and the axis of the crystal (dashed). The wave vector $\mathbf{k}$ is at $45^\circ$ to the axis, and $\mathbf{D}$ is at right angles to it. The permittivity across the axis is the larger, so $\mathbf{E}$ leans $6.23^\circ$ from $\mathbf{D}$ toward the axis. The energy flow $\mathbf{S}$ (accent), at right angles to $\mathbf{E}$, leans $6.23^\circ$ from $\mathbf{k}$.
:::

## A molecule

A single molecule has a tensor too. In the field $\mathbf{E}$ it takes the dipole moment $p_i = \alpha_{ij}E_j$, with the polarizability $\alpha_{ij}$ [@feynman1964]. A molecule of carbon dioxide, O=C=O in a straight line, is polarized more easily along its line than across it, so its table has $\alpha_\parallel$ along the line and a smaller $\alpha_\perp$ across it. In a gas the molecules point every way. The mean of $n_in_j$ over all directions $\hat{\mathbf{n}}$ is $\delta_{ij}/3$ (@exr:tns-gas-average), so the gas behaves as if each molecule had the table $\alpha\,\delta_{ij}$ with $\alpha = (\alpha_\parallel + 2\alpha_\perp)/3$, the same in all directions. The tensor of each molecule is hidden by the mean. A strong electric field lines the molecules of a liquid up a little, and the liquid then splits light in two like a weak crystal.

::: check chk:tns-media
1. In a crystal $k_{ij}$ has $10.4$, $6.21$ and $6.21$ on its diagonal, in \unit{W/(m K)}, and zeros off it. The temperature falls along $x_2$. Along which direction does the heat flow?
2. On a plate of quartz cut along its axis, Sénarmont's wax melts in an ellipse \qty{13}{mm} long. How wide is it?
3. Why does a gas of carbon dioxide not split light in two, though each molecule has a tensor that is not the same in all directions?
:::
