---
title: Misconceptions
---

Six wrong ideas about fields and gradients are common, also among students who can compute a gradient. Each one below comes with the evidence against it.

::: misconception mis:grd-along-contours (The gradient points along the contour lines)
Along a contour line the field does not change, so for a step $\mathrm{d}\mathbf{r}$ along the line $\mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r} = 0$ (@eq:grd-df in @sec:grd-gradient). The gradient is at a right angle to every step along the line: it crosses the contour lines, toward the higher values (@fig:grd-gradient-map). A hiker who walks along a contour line stays at one height, and the steepest way up crosses the lines. The wind on a weather map runs nearly along the isobars, and that can mislead you. The push of the pressure is across them, and the turn of the Earth bends the wind (@exr:grd-weather-map).
:::

::: misconception mis:grd-only-arrows (A field is defined only where arrows are drawn)
The arrows of a field map are samples. The field has a value at every point between them, as the wind blows between the arrows of @fig:grd-wind and a thermometer between two arrows of the room reads a temperature. A field line runs between the arrows, and the gradient at a point uses the field at the points round it. The SRTM grid of @sec:grd-maps gives heights every \qty{30}{m}, but the ground between the grid points also has a height. A ditch \qty{10}{m} wide can fall between two grid points, and the grid misses it.
:::

::: misconception mis:grd-cold-attracts (Heat flows toward the cold because the cold attracts it)
Fourier's law $\mathbf{q} = -\lambda \nabla T$ (@eq:grd-fourier in @sec:grd-gradient) uses only the gradient at the point. The heat does not know where the cold window is. Each small piece of the room hands energy to the colder pieces next to it, and nothing acts from a distance. In the brick wall of @ex:grd-wall the gradient is the same at every depth, and so is the flux. At the point D of @fig:grd-opening, near the door, the heat flows almost along the wall of the door, not straight to the window. Where the temperature is the same in all directions, no heat flows, however cold it is farther away.
:::

::: misconception mis:grd-same-units (The gradient of a field has the units of the field)
The gradient is a change per length, so its unit is the unit of the field per metre. The wall of @ex:grd-wall has \qty{16}{K} across \qty{0.25}{m}, a gradient of \qty{64}{K/m}, not \qty{16}{K}. In @lab:grd-stairwell the pressure is about \qty{101}{kPa} and its gradient is \qty{11.7}{Pa/m}. The gradient of a height is a height per length, a pure number: on the steep side of Núi Bà Đen it is 0.46 (@ex:grd-srtm-slope). A check of the units finds the mistake: $\lambda \nabla T$ must come out in watts per square metre.
:::

::: misconception mis:grd-steep-large (Close contour lines mean a large field)
Close contour lines mean a large gradient, not a large value; the value comes from the labels of the lines (@sec:grd-scalar-fields). In @fig:grd-misc-steep two maps have one scale and lines every \qty{2}{m}. The high ground near \qty{2000}{m} has its lines \qty{40}{m} apart and the gradient 0.05. A dune at most \qty{12}{m} high has its lines 5 to \qty{7}{m} apart and a gradient eight times as large. The top of a hill has the largest height and the gradient zero. In the air the pressure falls by \qty{12}{Pa/m} upward, and only by about \qty{1.6e-3}{Pa/m} across a weather map, at the same pressure (@exr:grd-weather-map).
:::

::: figure fig:grd-misc-steep {fig=f3-05-misc-steep width=1}
Two contour maps at one scale, \qty{100}{m} square, with lines every \qty{2}{m}. (a) High ground on the side of a mountain: the lines 2000, 2002 and \qty{2004}{m} are about \qty{40}{m} apart, and the gradient at A is 0.05. (b) A dune on a beach, at most \qty{12}{m} high: the rings from 2 to \qty{10}{m} are 5 to \qty{7}{m} apart, and the gradient at B is 0.40.
:::

::: misconception mis:grd-lines-paths (Field lines are the paths of bodies)
A field line follows the direction of the field (@sec:grd-vector-fields), and the field of a force gives the direction of the acceleration, not of the velocity. A ball thrown in the room flies on a curve across the vertical field lines of gravity (@fig:grd-misc-paths). A space station circles the Earth across the field lines, which point to the centre (@ex:grd-gravity-orbit). Only when the field is a velocity, as for a river that does not change with time, is a field line the path of a small leaf on it (@fig:grd-river).
:::

::: figure fig:grd-misc-paths {fig=f3-05-misc-paths width=1}
A field line of gravity is not the path of a body. (a) A ball thrown at \qty{7.0}{m/s} and $45^\circ$ from \qty{1.0}{m} above the ground follows a curve (accent) across the vertical field lines (dashed). At each point its velocity $\mathbf{v}$ is along the curve, and the field $\mathbf{g}$ is along the field line. (b) A satellite on a circle of 1.8 times the radius of the Earth (accent): its velocity is at a right angle to the field line through it.
:::
