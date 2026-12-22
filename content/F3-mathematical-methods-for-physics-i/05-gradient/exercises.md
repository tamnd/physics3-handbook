---
title: Exercises
---

## Fields and maps

::: exercise exr:grd-predict-check {level=1 kind=computation}
The hill of @fig:grd-predict has the height $h = h_0 e^{-(x^2/a^2 + y^2/b^2)}$, with $h_0 = \qty{100}{m}$, $a = \qty{600}{m}$ and $b = \qty{300}{m}$, $x$ to the east and $y$ to the north. The points are A at $(0, \qty{250}{m})$, B at $(\qty{500}{m}, 0)$ and C at $(\qty{60}{m}, \qty{30}{m})$. (a) Find the height and $\lvert \nabla h \rvert$ at each point. (b) Which point is the steepest, and which the least steep? Compare with your predictions. (c) Find the direction of $-\nabla h$ at A, and say which arrow of the figure the water follows. (d) Find $\nabla h$ at the top, and answer the student who said that the ground is steepest there.
:::

::: exercise exr:grd-plate {level=1 kind=computation}
A thin metal plate is heated at one point, and its temperature is $T = 40 - 50x^2 - 100y^2$, in °C with $x$ and $y$ in metres (@fig:grd-exr-plate). (a) What shape do the isotherms have? (b) Find $\nabla T$ at the point $(\qty{0.10}{m}, \qty{0.10}{m})$, and its length. (c) Find the direction in which the heat flows there, and compare it with the direction straight away from the hot point.
:::

::: figure fig:grd-exr-plate {fig=f3-05-exr-plate width=0.7}
The isotherms of the plate of @exr:grd-plate, every \qty{0.5}{°C}, with the hot point at the centre and the point $(\qty{0.10}{m}, \qty{0.10}{m})$.
:::

::: exercise exr:grd-field-lines {level=2 kind=derivation}
A field in the plane is $\mathbf{F} = x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}}$ (@fig:grd-exr-field-lines). (a) Draw its arrows at the points $(1, 0)$, $(1, 1)$, $(0, 1)$ and $(-1, 1)$. (b) A field line has the slope $\mathrm{d}y/\mathrm{d}x = F_y/F_x$. Show that the field lines are the curves $y = Cx^2$, with $C$ a constant, and the two axes. (c) Show that $\mathbf{F}$ is the gradient of $f = \tfrac12 x^2 + y^2$, and check that the field lines cross the level curves of $f$ at a right angle at the point $(1, 1)$.
:::

::: figure fig:grd-exr-field-lines {fig=f3-05-exr-field-lines width=0.7}
The arrows of the field $\mathbf{F} = x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}}$ of @exr:grd-field-lines on a grid, with the level curves of $f = \tfrac12 x^2 + y^2$ (thin).
:::

## The gradient

::: exercise exr:grd-radial {level=2 kind=derivation}
Let $r = (x^2 + y^2 + z^2)^{1/2}$ be the distance from the origin. (a) Show that $\nabla r = \mathbf{r}/r = \hat{\mathbf{r}}$, and explain this with the level surfaces of $r$. (b) Show that a potential energy $U(r)$ that depends only on $r$ gives the force $\mathbf{F} = -U'(r)\,\hat{\mathbf{r}}$, along the line to the origin. (c) Two atoms of argon have the potential energy $U = 4\varepsilon\bigl[(\sigma/r)^{12} - (\sigma/r)^6\bigr]$, with $\sigma = \qty{0.34}{nm}$. Find the distance at which the force is zero, and say whether the force is a push or a pull at shorter distances.
:::

::: exercise exr:grd-ellipse {level=1 kind=computation}
The point $(2, 1)$ lies on the level curve $f = 2$ of $f = x^2/4 + y^2$, an ellipse. (a) Find $\nabla f$ at the point. (b) Find a unit vector along the ellipse at the point, and check that its dot product with $\nabla f$ is zero. (c) A small ball on a bowl with the height $f$, in metres, starts at rest at the point. Which way does it start to roll?
:::

::: exercise exr:grd-window {level=2 kind=computation}
A window has two panes of glass, each \qty{4.0}{mm} thick with $\lambda = \qty{1.0}{W/(m K)}$, and a layer of still air \qty{12}{mm} thick between them, with $\lambda = \qty{0.025}{W/(m K)}$. The faces of the window differ by \qty{16}{K}. (a) The same heat flux crosses each layer. Find it, with the films of air on the outer faces left out. (b) Find $\lvert \nabla T \rvert$ in the glass and in the air, and the drop of the temperature across each layer. (c) Compare the flux with that of one pane of \qty{4.0}{mm} with the same difference of \qty{16}{K}, and say why the result for one pane is far too large for a real window.
:::

## Directions, forces and real maps

::: exercise exr:grd-ski {level=1 kind=computation}
On a ski slope the height has the gradient $\nabla h = -0.30\,\hat{\mathbf{x}} - 0.40\,\hat{\mathbf{y}}$, the same at each point (@fig:grd-exr-ski). (a) Find the steepest slope, its angle, and the direction of the fall line. (b) Find the slope of a run toward the east. (c) Find the slope of a run at $30^\circ$ to the fall line. (d) In which two directions is a run level?
:::

::: figure fig:grd-exr-ski {fig=f3-05-exr-ski width=0.7}
The contour lines of the ski slope of @exr:grd-ski, every \qty{10}{m}, with the fall line (accent) and two runs, one toward the east and one at $30^\circ$ to the fall line.
:::

::: exercise exr:grd-trail {level=2 kind=estimation}
A hillside rises \qty{300}{m} at a steepest slope of 0.35. A trail for walkers climbs it with the slope 0.08. (a) Find the angle between the trail and the fall line. (b) Find the length of the trail, and the length of the fall line from the bottom to the top. (c) If each leg of the trail is about \qty{200}{m} long, how many switchbacks does it have?
:::

::: exercise exr:grd-ship {level=1 kind=computation}
A ship crosses a front in the ocean, where the temperature of the water at the surface rises by \qty{2.0}{K} over \qty{10}{km} toward the north. The ship sails toward the north-east at \qty{6.0}{m/s}. Its thermometer is in the water. Find the rate at which the reading changes, in K/s and in K per hour.
:::

::: exercise exr:grd-gravity-height {level=2 kind=computation}
Near the ground we use $U = mgz$, and far from it $U = -GMm/r$. (a) Use @eq:grd-gravity-force to show that the size of the field at the height $z$ is $g(z) = g\,R^2/(R + z)^2$, with $g = GM/R^2$. (b) Find the height at which the field is 1 percent less than at the ground, with $R = \const{R_E_mean}$. (c) An aircraft flies at \qty{11}{km}. Does $U = mgz$ give its potential energy to better than 1 percent?
:::

::: exercise exr:grd-weather-map {level=2 kind=context}
On a weather map the isobars are drawn every \qty{4}{hPa}, and over a sea they are straight and \qty{250}{km} apart (@fig:grd-exr-isobars). (a) Find the size of the horizontal gradient of the pressure, in Pa/m. (b) Find the push of the pressure on each cubic metre of air, and the acceleration of air with the density \qty{1.2}{kg/m^3}. (c) Find the speed after \qty{3}{h} if no other force acts. The wind over the sea is near \qty{10}{m/s} and runs nearly along the isobars. What does this tell you about the other forces?
:::

::: figure fig:grd-exr-isobars {fig=f3-05-exr-isobars width=0.8}
Straight isobars every \qty{4}{hPa} over a sea, with the push of the pressure on a parcel of air (accent) across them and the wind nearly along them.
:::

::: exercise exr:grd-pool {level=1 kind=computation}
A phone in a waterproof bag reads the pressure at the bottom of a swimming pool and \qty{1.0}{m} higher. The difference is \qty{9.79}{kPa}. (a) Find the density of the water. (b) Compare the gradient of the pressure with that of air in @ex:grd-air-density, and say why the ratio is the ratio of the two densities.
:::

::: exercise exr:grd-hill-grid {level=1 kind=computation}
A height grid has a step of \qty{25}{m} in both directions (@fig:grd-exr-grid). The heights in metres, each row from west to east, are 142, 148 and 151 on the north row, 130, 137 and 141 in the middle, and 118, 125 and 131 on the south row. (a) Find $\nabla h$ at the middle point by central differences. (b) Find the steepest slope and the direction of the fall line there. (c) Find the forward and the backward differences along $x$ at the middle point, and compare their mean with the central difference.
:::

::: figure fig:grd-exr-grid {fig=f3-05-exr-grid width=0.6}
The grid of heights of @exr:grd-hill-grid, in metres, with a step of \qty{25}{m}. The middle point and its four neighbours are marked.
:::

::: exercise exr:grd-saddle {level=3 kind=derivation}
Between two tops, a pass has the height $h = h_0 + c(x^2 - y^2)$ near its middle, with $h_0 = \qty{500}{m}$ and $c = \qty{2.0e-4}{1/m}$ (@fig:grd-exr-saddle). (a) Show that $\nabla h = 0$ at the middle, but that the middle is neither a top nor a bottom. (b) Find the contour lines through the middle. (c) Find the fall lines, and show that water put down at $(\qty{100}{m}, \qty{1}{m})$ runs first toward the pass and then away from it. Where along $y$ is the water when $x$ has fallen to \qty{10}{m}?
:::

::: figure fig:grd-exr-saddle {fig=f3-05-exr-saddle width=0.7}
The contour lines of the pass of @exr:grd-saddle, with the two tops along $x$ and the two valleys along $y$. The point $(\qty{100}{m}, \qty{1}{m})$ is marked.
:::

::: exercise exr:grd-srtm-step {level=3 kind=data}
Use the file `extract/hill.csv` of the data set `elevation-hill`, with row 0 at the north edge and column 0 at the west edge, counting from 0, and the steps of @sec:grd-maps. (a) At the point of row 142 and column 120, the point of @ex:grd-srtm-slope, compute $\lvert \nabla h \rvert$ by central differences with steps of 1, 2, 4, 8 and 16 grid points. (b) Do the same at the point of row 137 and column 142, where the steepest slope of the grid with a step of one point lies. (c) Explain the trend at each point with the errors of @sec:grd-maps, and choose a step for each. (d) Print the heights around the second point. What do you see to the west of it? @fig:grd-exr-step shows the heights near the two points.
:::

::: figure fig:grd-exr-step {fig=f3-05-exr-step width=0.8}
The heights of `elevation-hill` around the two points of @exr:grd-srtm-step, as grey shading with contour lines every \qty{20}{m}. The marks show the points that the central differences use for steps of 1, 2 and 4 grid points.
:::

## The stairwell lab

::: exercise exr:grd-lab-fit {level=2 kind=data}
Use the simulated readings of @lab:grd-stairwell, or your own. (a) Find the drift of the weather from the two readings on the ground floor, and take it away from each reading. (b) Fit a straight line $p = p_0 + Sz$ to the six corrected readings by least squares, and find $S$ with its standard uncertainty. (c) Find $\rho = -S/g$ with its uncertainty, with the height of a step known to \qty{1}{mm}. (d) Fit the line to the readings without the correction. By how much does $\rho$ change, and why in that direction?
:::

::: exercise exr:grd-lab-floors {level=1 kind=estimation}
A phone barometer gives the mean pressure of a stop of \qty{30}{s} with an error $\sigma$ of about \qty{1}{Pa}. For a fit to readings at the heights $z_i$, the slope has the uncertainty $\sigma/\sqrt{\sum (z_i - \bar{z})^2}$, with $\bar{z}$ the mean height. (a) You read the pressure only on the ground floor and on the first floor, \qty{3.0}{m} higher. Find the uncertainty of the slope, and compare it with $\rho g = \qty{11.8}{Pa/m}$. (b) How many floors above the ground floor do you need for an uncertainty of 1 percent? (c) Why do more floors not make the result better than about 0.6 percent?
:::

::: exercise exr:grd-lab-elevator {level=2 kind=context}
You take the phone into the lift of a tall building, where the air is still and $\rho = \qty{1.194}{kg/m^3}$. (a) The lift rises at a steady \qty{1.5}{m/s}. At what rate does the reading of the phone fall? Use @eq:grd-rate-path. (b) The phone gives one reading each second, each with an error of \qty{1}{Pa}. You fit a straight line to the 11 readings of \qty{10}{s} of steady motion. Find the uncertainty of the speed of the lift from the noise of the barometer. (c) In air at one temperature the pressure is $p = p_0 e^{-z/H}$, with $H = \qty{8.58}{km}$ at \qty{20}{°C}. In a tower \qty{90}{m} tall, how far is the pressure at half the height from the straight line between the readings at the bottom and the top? Could the lab of \qty{15}{m} see this curve?
:::
