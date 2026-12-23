---
title: Divergence and curl from data
---

From satellite data you get a long table: for each point of a grid on the ocean, two numbers for the current to the east and to the north. Somewhere in this table are eddies \qty{100}{km} across. You could draw thousands of arrows and look for whirls, or you could compute the curl at each point and let the numbers show them.

But there is no formula to differentiate, only values on a grid. The same is true for the wind at weather stations or the field of a magnet on a sheet of squared paper. @sec:grd-maps estimated the gradient of a grid of heights by central differences, and the same differences give the divergence and the curl of a grid of vectors.

## Central differences

At a point of a grid with the steps $\Delta x$ and $\Delta y$, label the four neighbours E, W, N and S, as in @eq:grd-central-gradient. Each partial derivative in @eq:dvc-div and @eq:dvc-curl-z becomes a central difference of one component between two opposite neighbours:
$$ \nabla \cdot \mathbf{v} \approx \frac{v_{x,\mathrm{E}} - v_{x,\mathrm{W}}}{2\,\Delta x} + \frac{v_{y,\mathrm{N}} - v_{y,\mathrm{S}}}{2\,\Delta y} , \qquad (\nabla \times \mathbf{v})_z \approx \frac{v_{y,\mathrm{E}} - v_{y,\mathrm{W}}}{2\,\Delta x} - \frac{v_{x,\mathrm{N}} - v_{x,\mathrm{S}}}{2\,\Delta y} . $$ {#eq:dvc-central}
The value at the point itself does not enter. The divergence uses the component of each neighbour that points away from the centre, and the curl uses the component that points round it, counterclockwise (@fig:dvc-stencil). With the same step $h$ along both axes, you add the four components and divide by $2h$.

::: figure fig:dvc-stencil {fig=f3-06-stencil width=0.8}
The stencil of five points for the divergence and the curl of a grid of vectors. (a) For the divergence, the components of the four neighbours along the lines to the centre. (b) For the curl, the components across those lines, counterclockwise.
:::

## How big a step

Can you trust such an estimate? Test it on a field whose curl you know. Take a grid of cells that turn, $\mathbf{v} = U\,(-\sin ky\,\hat{\mathbf{x}} + \sin kx\,\hat{\mathbf{y}})$, with the size $2\pi/k$ of a pair of cells. Its curl is $Uk\cos kx + Uk\cos ky$, which is $2Uk$ at the origin. The central difference with the step $h$ along both axes gives
$$ \frac{U\sin kh - U\sin(-kh)}{2h} + \frac{U\sin kh - U\sin(-kh)}{2h} = 2Uk\,\frac{\sin kh}{kh} . $$
By the series of $\sin$, $\sin(kh)/(kh) = 1 - (kh)^2/6 + \dots$, so the estimate is low by the fraction $(kh)^2/6$. The error falls as the square of the step, as @sec:grd-maps found for the gradient.

| Step $kh$ | 1 | 0.5 | 0.25 | 0.1 | 0.05 |
| --- | --- | --- | --- | --- | --- |
| Estimate$/(Uk)$ | 1.6829 | 1.9177 | 1.9792 | 1.99667 | 1.99917 |
| Error | 16 percent | 4.1 percent | 1.0 percent | 0.17 percent | 0.04 percent |

Halve the step, and the error falls by a factor of four (@fig:dvc-grid-error). For an error of 1 percent the step must be a quarter of $1/k$, which is a twenty-fifth of the size $2\pi/k$ of a pair of cells. If a grid has only two or three points across an eddy or a magnet, the curl comes out low by tens of percent, and the estimate grows as the step shrinks.

So why not make the step as small as you can? A measured grid has a second error, from the noise in each value. The difference of two noisy values is divided by $2h$, so this error grows as the step shrinks. The best step is a compromise, which @lab:dvc-magnet-map finds for the phone.

::: figure fig:dvc-grid-error {fig=f3-06-grid-error width=1 interactive=grid-estimate}
(a) The test field of cells that turn, with a grid of step $h$ and the stencil at the origin. (b) The error of the estimate of the curl against the step on logarithmic axes; the dashed line is $(kh)^2/6$.
:::

## The currents of the ocean

The data set `ocean-currents` holds the currents near the surface of the North Atlantic over the Gulf Stream, on 2 July 2012. It comes from OSCAR, a product of Earth and Space Research [@esr2009]. OSCAR computes the current at a depth of \qty{15}{m} on a grid of a third of a degree. It uses three measurements by satellite: the height of the sea surface, the wind and the temperature of the surface [@bonjean2002]. So the map is the output of a model, not the reading of a current meter. Its values are means over about five days and over the size of a grid cell. The grid covers $30^\circ$ to $44^\circ$ north and $76^\circ$ to $56^\circ$ west, 43 by 61 points, with 207 points on land.

The cells of this grid are not square. At $36.3333^\circ$ north, the latitude of the eddy marked in @fig:dvc-ocean, a third of a degree is $\Delta x = \qty{29.859}{km}$ from east to west and $\Delta y = \qty{37.065}{km}$ from south to north, with the mean radius of the Earth. In @eq:dvc-central, $v_x = u$ is the current to the east and $v_y = v$ is the current to the north. A positive curl means that the water turns counterclockwise, seen from above. In the ocean the vertical component of the curl is called the relative vorticity, and written $\zeta$.

::: figure fig:dvc-ocean {fig=f3-06-ocean width=1}
The currents near the surface of the North Atlantic on 2 July 2012, from OSCAR. (a) The current as arrows on every third point of the grid where it is faster than \qty{0.35}{m/s}, with the speed as a grey shading; the Gulf Stream runs from the lower left to the upper right. (b) The vertical component of the curl, the relative vorticity, from @eq:dvc-central, with the counterclockwise turning in the accent colour and the clockwise turning in grey. The box marks the eddy of @ex:dvc-eddy.
:::

The Gulf Stream is a jet about \qty{100}{km} wide that meanders to the east at up to \qty{1.6}{m/s}. On its left side, looking downstream, the curl is positive, and on its right side it is negative, as for the river of @ex:dvc-river. Rings of curl of one sign mark the eddies, the whirls that the meanders pinch off. Over the map the curl runs from \qty{-3.60e-5}{s^{-1}} to \qty{3.60e-5}{s^{-1}}.

::: example ex:dvc-eddy (The turning of an eddy)
South of the Gulf Stream on the OSCAR map of 2 July 2012, an eddy has its centre at the grid point at $36.3333^\circ$ north and $62.3333^\circ$ west. The four neighbours of the point have the currents $v_\mathrm{E} = \qty{0.4374}{m/s}$ and $v_\mathrm{W} = \qty{-0.6325}{m/s}$ to the north, and $u_\mathrm{N} = \qty{-0.4692}{m/s}$ and $u_\mathrm{S} = \qty{0.6535}{m/s}$ to the east. Find the relative vorticity at the centre, and the rate and the period of the turning of the water there. Compare the vorticity with $f = 2\Omega\sin\varphi$, which comes from the turning of the Earth at the latitude $\varphi$.

*Estimate.* The water flows north on the east side and south on the west side, east on the south side and west on the north side: counterclockwise. A change of about \qty{1}{m/s} over about \qty{60}{km} gives about \qty{1.7e-5}{s^{-1}} for each term, and the two terms add, near \qty{3e-5}{s^{-1}}.

*Vorticity.* By @eq:dvc-central, with $2\Delta x = \qty{59.718}{km}$ and $2\Delta y = \qty{74.130}{km}$,
$$ \frac{\partial v}{\partial x} \approx \frac{\qty{0.4374}{m/s} + \qty{0.6325}{m/s}}{\qty{59718}{m}} = \qty{1.7916e-5}{s^{-1}} , \qquad \frac{\partial u}{\partial y} \approx \frac{\qty{-0.4692}{m/s} - \qty{0.6535}{m/s}}{\qty{74130}{m}} = \qty{-1.5145e-5}{s^{-1}} , $$
so $\zeta = \qty{1.7916e-5}{s^{-1}} + \qty{1.5145e-5}{s^{-1}} = \qty{3.306e-5}{s^{-1}}$, counterclockwise.

*Turning.* By @eq:dvc-paddle the water turns at $\zeta/2 = \qty{1.653e-5}{rad/s}$, once in $2\pi/(\qty{1.653e-5}{rad/s}) = \qty{3.80e5}{s}$, or 4.40 days.

*Earth.* At $\varphi = 36.3333^\circ$, with $\Omega = \qty{7.2921e-5}{rad/s}$ from @ex:dvc-rigid, $f = 2\Omega\sin\varphi = \qty{8.641e-5}{s^{-1}}$: the vertical component of the curl that the water has from the turning of the Earth. The ratio $\zeta/f = 0.383$ is the Rossby number of the eddy. It is less than 1, so the turning of the Earth dominates the motion, and the eddy is near the balance between pressure and the Coriolis force.

*Check.* With the neighbours two grid points away, the same formula gives $\zeta = \qty{2.934e-5}{s^{-1}}$, and three points away \qty{1.980e-5}{s^{-1}}. The eddy is only a few cells across, and a wider stencil mixes its core with the slower water round it. The estimate still grows as the step shrinks, so the true vorticity of the core is probably larger. Report it as about \qty{3.3e-5}{s^{-1}} on this grid. As a second check, the circulation round the rectangle through the eight nearest points is \qty{1.441e5}{m^2/s} over the area \qty{4.427e9}{m^2}. It gives a mean vorticity of \qty{3.256e-5}{s^{-1}} inside the rectangle, close to the central difference.
:::

@fig:dvc-eddy shows the grid round the eddy. Four numbers were enough to tell you which way the eddy turns, how fast, and how it compares with the turning of the Earth.

::: figure fig:dvc-eddy {fig=f3-06-eddy width=0.8}
The eddy of @ex:dvc-eddy: the currents on the grid round its centre, with the four neighbours of the stencil marked and the rectangular loop of the check drawn through the eight nearest points.
:::

## Upwelling

Along some coasts, cold water rich in food rises from below. This is called upwelling, and the divergence of the surface current shows it. If the water at the surface spreads out, other water must come up to take its place. Sea water hardly changes its volume, so the full divergence $\partial u/\partial x + \partial v/\partial y + \partial w/\partial z$ is zero, where $w$ is the upward current. A surface flow that spreads out, with $\partial u/\partial x + \partial v/\partial y > 0$, needs $\partial w/\partial z < 0$: the upward current gets weaker toward the surface. Let $w$ be zero at the surface, and let the divergence be the same down to the depth $H$. Then the water at that depth rises at the speed $w = H\,(\partial u/\partial x + \partial v/\partial y)$.

On the OSCAR map, the divergence of the surface current is small. It runs from \qty{-2.11e-6}{s^{-1}} to \qty{1.74e-6}{s^{-1}}, and its root mean square over the map is \qty{2.48e-7}{s^{-1}}, 32 times smaller than that of the curl. At the centre of the eddy, its two terms are \qty{1.48e-6}{s^{-1}} and \qty{-1.48e-6}{s^{-1}}, and they cancel to \qty{1.8e-8}{s^{-1}}. Most of the current in OSCAR is computed from the slope of the sea surface in balance with the Coriolis force [@bonjean2002], and a current in that balance has almost no divergence. So the map shows the eddies well and the upwelling poorly.

The largest value, \qty{1.74e-6}{s^{-1}} at $38.3333^\circ$ north and $66.3333^\circ$ west, would lift the water at \qty{30}{m} at $w = (\qty{30}{m})(\qty{1.74e-6}{s^{-1}}) = \qty{5.2e-5}{m/s}$, or \qty{4.5}{m} a day, if it held over the top \qty{30}{m}. This is an estimate from the model, not a measurement. The vertical current of the ocean is too slow for a satellite to see.

::: check chk:dvc-grids
1. On a grid with $\Delta x = \Delta y = \qty{2.0}{cm}$, the four neighbours of a point have $B_{x,\mathrm{E}} = \qty{30}{\mu T}$, $B_{x,\mathrm{W}} = \qty{26}{\mu T}$, $B_{y,\mathrm{N}} = \qty{14}{\mu T}$ and $B_{y,\mathrm{S}} = \qty{16}{\mu T}$. Estimate the divergence of the field in the plane.
2. By what factor does the error of a central difference fall when the step falls from \qty{2.0}{cm} to \qty{0.50}{cm}?
3. An eddy in the Southern Hemisphere turns clockwise, seen from above. What is the sign of its relative vorticity, and of $f$ there?
:::
