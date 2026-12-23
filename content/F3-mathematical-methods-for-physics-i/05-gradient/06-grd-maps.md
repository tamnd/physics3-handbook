---
title: Gradients of real maps
---

A real hill has no formula. What you can get is a table of heights, measured at the points of a grid, and the gradient has to come from these numbers. Here we find the gradient of a real hill from heights that were measured from space.

## The height grid of a hill

Núi Bà Đen in Tây Ninh, in the south of Vietnam, is a hill that rises to about \qty{970}{m} out of a flat plain at about \qty{30}{m}. In February 2000 the Shuttle Radar Topography Mission measured the height of the land of most of the Earth with a radar on the Space Shuttle [@farr2007]. The data set `elevation-hill` is a square of 241 by 241 points of its grid around the hill [@nasajpl2013], from a public copy of the tiles [@tilezen2026]. The points are one second of arc apart, which is \qty{30.887}{m} from south to north and \qty{30.280}{m} from west to east at this latitude. Each height is a whole number of metres. @fig:grd-srtm-hill shows the grid as a map.

::: figure fig:grd-srtm-hill {fig=f3-05-srtm-hill width=1}
Núi Bà Đen from the SRTM height grid (`elevation-hill`). (a) The heights as grey shading, with contour lines every \qty{100}{m}, the gradient $\nabla h$ from central differences on a coarse grid of points (arrows), and fall lines from three points near the top (accent). (b) The height along the line south from the top (dashed in (a)), with the grid points.
:::

The hill is steep. Above \qty{100}{m} the mean of $\lvert \nabla h \rvert$ over the grid points is 0.51, an angle of about $27^\circ$. Going south from the top, the ground falls from \qty{969}{m} to \qty{98}{m} over 60 points, \qty{1.85}{km}.

## Central differences

At a grid point, the partial derivatives come from the four next points, as in @fig:grd-stencil. With the step $\Delta x$ from west to east and $\Delta y$ from south to north, the central differences of @eq:ser-central give
$$ \frac{\partial h}{\partial x} \approx \frac{h_\mathrm{E} - h_\mathrm{W}}{2\,\Delta x} , \qquad \frac{\partial h}{\partial y} \approx \frac{h_\mathrm{N} - h_\mathrm{S}}{2\,\Delta y} , $$ {#eq:grd-central-gradient}
where $h_\mathrm{E}$, $h_\mathrm{W}$, $h_\mathrm{N}$ and $h_\mathrm{S}$ are the heights at the next points to the east, west, north and south. The height at the point itself does not enter. The two partial derivatives then give $\nabla h$ by @eq:grd-gradient. You can also take a step of $k$ points in place of one. Then use the points $k$ away, with $2k\,\Delta x$ and $2k\,\Delta y$ in the denominators.

::: figure fig:grd-stencil {fig=f3-05-stencil width=0.8}
The stencil of central differences on a height grid. The partial derivative along $x$ uses the points W and E, a distance $2\,\Delta x$ apart, and the one along $y$ uses S and N. The point P itself is not used. The heights are those of the point of @ex:grd-srtm-slope, in metres.
:::

::: example ex:grd-srtm-slope (The slope of a real hill)
On the SRTM grid of Núi Bà Đen, the point P is 12 grid points south of the top, at a height of \qty{826}{m}. The next points have the heights $h_\mathrm{N} = \qty{838}{m}$, $h_\mathrm{S} = \qty{815}{m}$, $h_\mathrm{E} = \qty{817}{m}$ and $h_\mathrm{W} = \qty{833}{m}$. The steps are $\Delta x = \qty{30.280}{m}$ and $\Delta y = \qty{30.887}{m}$. Find the gradient, the steepest slope and the direction of the fall line at P.

*Estimate.* The height changes by about \qty{20}{m} over \qty{60}{m} in each direction, so each partial derivative is near 0.3, and the steepest slope near $0.3\sqrt{2} = 0.4$.

*Partial derivatives.* By @eq:grd-central-gradient,
$$ \frac{\partial h}{\partial x} \approx \frac{\qty{817}{m} - \qty{833}{m}}{2\,\Delta x} = -0.2642 , \qquad \frac{\partial h}{\partial y} \approx \frac{\qty{838}{m} - \qty{815}{m}}{2\,\Delta y} = 0.3723 . $$

*Gradient.* The steepest slope is
$$ \lvert \nabla h \rvert = \sqrt{0.2642^2 + 0.3723^2} = 0.4565 , $$
an angle of $24.5^\circ$. The gradient points north and a little west, at $\arctan(0.2642/0.3723) = 35.4^\circ$ west of north, toward the top. The fall line leaves P the other way, $35.4^\circ$ east of south.

*Check.* The top is due north of P, but the gradient points $35^\circ$ away from north. This side of the hill is not round, as the map shows. A step of 2 points in place of 1 gives $\lvert \nabla h \rvert = 0.447$, close to 0.4565.
:::

To draw a fall line on the grid, start at a point, take $-\nabla h$ there, move a short way along it, and repeat. Between the grid points the gradient comes from the four nearest points, with weights that depend on the distance. This is the method of @fig:grd-fall-lines with a grid in the place of a formula. The accent lines of @fig:grd-srtm-hill are drawn this way. Each one crosses the contour lines at a right angle, as in @fig:grd-fall-lines.

## The error of the grid

How far can you trust a slope that comes from a grid? It has three errors, and no step makes all three small.

- The central difference leaves out the term of the third derivative of the Taylor series. By @eq:ser-difference-errors this error grows as the square of the step. A large step smooths over the bends of the ground.
- Each height is rounded to a whole metre, an error of up to \qty{0.5}{m}. Over $2\,\Delta x$ this gives an error of up to $\qty{1}{m}/\qty{60.6}{m} = 0.017$ in a partial derivative.
- The radar heights have errors of their own, from the radar, the plants and the shape of the ground. The mission set a goal of errors under about \qty{10}{m} from point to point [@farr2007]. On the flat plain around the hill, below \qty{40}{m}, the grid gives a mean slope of 0.057 over more than thirty thousand points, where the ground is nearly level. Most of this is noise.

The rounding and the noise both enter as a height error divided by the step, so they fall as the step grows. The truncation grows with the step. The best step lies between, and it depends on the ground. Be careful with a single large value of $\lvert \nabla h \rvert$, because it is often noise. On the grid of Núi Bà Đen the largest slope from steps of one point is 1.74, an angle of $60^\circ$. There, the height drops from \qty{773}{m} at the west neighbour to \qty{668}{m} at the east neighbour. With a step of 2 points the slope at that point is 1.04, and with a step of 4 points it is 0.78. @exr:grd-srtm-step follows this trade with the data.

::: check chk:grd-maps
1. On a grid with a step of \qty{30}{m}, the heights to the east and west of a point are \qty{512}{m} and \qty{488}{m}. The heights to the north and south are \qty{500}{m} and \qty{506}{m}. Find $\nabla h$ and the steepest slope.
2. Why does the slope from central differences on a flat plain come out larger than zero?
3. If you halve the step, what happens to the truncation error and to the error from the rounding of the heights?
:::
