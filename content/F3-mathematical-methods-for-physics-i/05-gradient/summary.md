---
title: Summary
---

- A scalar field gives one number at each point, as the temperature of a room, the pressure of the air or the height of the ground. Draw it as a contour map: the lines join points of equal value, and they are close together where the field changes fast. In space the lines become level surfaces.
- A partial derivative is the slope of a field along one axis, with the other coordinates held fixed. Its unit is the unit of the field per metre.
- A vector field gives an arrow at each point, as the wind, the current of a river or the field of gravity. Draw it as arrows on a grid, or as field lines that run along the arrows. A field line is not the path of a body: the field of gravity gives an acceleration, not a velocity.
- The gradient $\nabla f = (\partial f/\partial x)\,\hat{\mathbf{x}} + (\partial f/\partial y)\,\hat{\mathbf{y}} + (\partial f/\partial z)\,\hat{\mathbf{z}}$ gives the change over a small step, $\mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r}$. It points the way of the steepest rise, its length is the rate of that rise, and it crosses the contour lines at a right angle. On the round hill of @sec:grd-gradient, at a point \qty{361}{m} from the top, the steepest slope is 0.24, straight toward the top.
- Heat flows down the gradient of the temperature: $\mathbf{q} = -\lambda \nabla T$. A brick wall \qty{0.25}{m} thick with \qty{16}{K} across it loses \qty{44.8}{W} through each square metre.
- The directional derivative $D_{\hat{\mathbf{u}}} f = \hat{\mathbf{u}} \cdot \nabla f = \lvert \nabla f \rvert \cos\theta$ is the slope of the field in the direction $\hat{\mathbf{u}}$. A trail with the slope $G$ crosses a hillside at the angle $\theta$ to the fall line with $\cos\theta = G/\lvert \nabla h \rvert$. A probe that moves with the velocity $\mathbf{v}$ reads a change at the rate $\nabla f \cdot \mathbf{v}$.
- A force from a potential is minus the gradient of its potential energy, $\mathbf{F} = -\nabla U$. From $U = mgz$ it gives the weight, from $U = -GMm/r$ the law of gravity, and from $U = \tfrac12 k(x^2 + y^2)$ the law of Hooke in two directions. The pressure of a fluid pushes each small volume with $-\nabla p\,\mathrm{d}V$, so in still air $\partial p/\partial z = -\rho g$.
- The gradient of a grid of heights comes from central differences of the next points. With a longer step the truncation error grows, and the errors of the heights count for less. A single steep value is often noise. On the SRTM grid of Núi Bà Đen, a point \qty{371}{m} south of the top has a steepest slope of 0.457, an angle of $24.5^\circ$.
- In still air the pressure falls upward as $\mathrm{d}p/\mathrm{d}z = -\rho g$. In @lab:grd-stairwell the simulated readings of a phone barometer on six landings give the slope \qty{-11.71(3)}{Pa/m} and the density of the air \qty{1.194(8)}{kg/m^3}. The result is limited by the height of the steps, not by the barometer.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T$ | the temperature | @sec:grd-scalar-fields |
| $p$ | the pressure | @sec:grd-scalar-fields |
| $h$ | the height of the ground | @sec:grd-scalar-fields |
| $w$ | the width of a hill | @sec:grd-scalar-fields |
| $\partial f/\partial x$ | the partial derivative of $f$ along $x$ | @sec:grd-scalar-fields |
| $\mathbf{v}(x, y)$ | a vector field, as the velocity of a flow | @sec:grd-vector-fields |
| $\mathbf{g}$ | the field of gravity | @sec:grd-vector-fields |
| $\nabla f$ | the gradient of $f$ | @sec:grd-gradient |
| $\mathrm{d}\mathbf{r}$ | a small step | @sec:grd-gradient |
| $\mathbf{q}$ | the heat flux density | @sec:grd-gradient |
| $\lambda$ | the thermal conductivity | @sec:grd-gradient |
| $\hat{\mathbf{u}}$ | a unit vector of a direction | @sec:grd-directional |
| $D_{\hat{\mathbf{u}}} f$ | the directional derivative of $f$ along $\hat{\mathbf{u}}$ | @sec:grd-directional |
| $G$ | the slope of a trail | @sec:grd-directional |
| $U$ | the potential energy | @sec:grd-force-potential |
| $k$ | the spring constant | @sec:grd-force-potential |
| $\rho$ | the density | @sec:grd-force-potential |
| $\Delta x$ | the step of a grid from west to east | @sec:grd-maps |
| $\Delta y$ | the step of a grid from south to north | @sec:grd-maps |
