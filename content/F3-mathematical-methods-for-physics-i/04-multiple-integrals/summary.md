---
title: Summary
---

- A double integral adds a quantity over a region of a plane: cut the region into small rectangles of area $\mathrm{d}A = \mathrm{d}x\,\mathrm{d}y$, multiply each by the quantity per area, and add. The mass of a plate is the integral of $\sigma$, its centre of mass is the mean of $x$ and $y$ weighted with $\sigma$, and its moment of inertia is the integral of $(x^2 + y^2)\sigma$.
- An iterated integral does one variable at a time. The inner limits may depend on the outer variable; the outer limits are numbers. When the order changes, the limits must be read again from a picture of the region. A count of squares on a grid does the same integral by hand.
- In polar coordinates the area element is $r\,\mathrm{d}r\,\mathrm{d}\varphi$, a small box whose side along the circle grows with $r$. A disc is a stack of rings of area $2\pi r\,\mathrm{d}r$, and a uniform disc has $I = \tfrac12 MR^2$, half of a ring. The centre of mass of a half disc is at $4R/(3\pi)$. The square of the Gaussian integral is an integral over the plane, which polar coordinates do at once: $Q = \sqrt{\pi}\,a$.
- A triple integral adds over a solid with $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. The rule of the limits is the same, one level deeper. A cone has its centre of mass at a quarter of its height, and a uniform cone has $I = \tfrac{3}{10} MR^2$ about its axis.
- In cylindrical coordinates $\mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$, and in spherical coordinates $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$; a body with spherical symmetry is a stack of shells of volume $4\pi r^2\,\mathrm{d}r$. The factor $\beta = I/(MR^2)$ is 1 for a ring, $\tfrac23$ for a thin shell, $\tfrac12$ for a disc and $\tfrac25$ for a ball.
- A body that rolls without slipping down a slope has $a_\mathrm{cm} = g\sin\alpha/(1 + \beta)$. The mass and the radius cancel, so only the way the mass is spread decides a race. On a slope of $10^\circ$ and \qty{2.00}{m}, the ball takes \qty{1.81}{s}, the disc \qty{1.88}{s}, the shell \qty{1.98}{s} and the ring \qty{2.17}{s}.
- Any change of coordinates multiplies the element by the size of the Jacobian $J$, the area of the image of a unit cell. The factors $r$, $s$ and $r^2\sin\theta$ are Jacobians. A stretch by $a$ and $b$ has $J = ab$, so an ellipse has the area $\pi ab$.
- With a density that depends only on $r$, the mass of the Earth is $\int 4\pi r^2\rho\,\mathrm{d}r$ and its moment of inertia is $\tfrac{8\pi}{3}\int r^4\rho\,\mathrm{d}r$. PREM gives \qty{5.9732e24}{kg} and the factor 0.3308, and the orbits of satellites and the slow turning of the axis give 0.3307. A uniform Earth would have 0.4. Two layers fit both numbers with a core of about \qty{12500}{kg/m^3} inside the radius \qty{3480}{km}.
- In the lab, a notched card hung from three holes. The exact centre of mass treats the notch as a half disc of negative mass. In the simulated readings, the mean of the crossings of the plumb lines fell within \qty{1}{mm} of it, and so did a count of \qty{1}{cm} squares.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{d}A$ | the area element | @sec:mul-double |
| $\sigma$ | the mass per area of a plate | @sec:mul-double |
| $M$ | the mass of a body | @sec:mul-double |
| $x_\mathrm{cm}$ | the $x$ of the centre of mass | @sec:mul-double |
| $I$ | the moment of inertia about an axis | @sec:mul-double |
| $r$ | the distance from the origin, in the plane or in space | @sec:mul-polar |
| $\varphi$ | the angle about the $z$ axis | @sec:mul-polar |
| $\lambda$ | the mass per length of a ring or a wire | @sec:mul-polar |
| $Q$ | the integral of a Gaussian over the whole line | @sec:mul-polar |
| $R$ | the radius of a disc, a ring, a ball or the Earth | @sec:mul-polar |
| $\rho$ | the density, the mass per volume | @sec:mul-triple |
| $\mathrm{d}V$ | the volume element | @sec:mul-triple |
| $V$ | a volume | @sec:mul-triple |
| $s$ | the distance from the $z$ axis | @sec:mul-cylindrical-spherical |
| $\theta$ | the angle from the $+z$ axis | @sec:mul-cylindrical-spherical |
| $\beta$ | the moment of inertia factor, $I/(MR^2)$ | @sec:mul-cylindrical-spherical |
| $a_\mathrm{cm}$ | the acceleration of the centre of a rolling body | @sec:mul-cylindrical-spherical |
| $J$ | the Jacobian of a change of coordinates | @sec:mul-jacobian |
| $u$, $v$ | the coordinates of a map | @sec:mul-jacobian |
| $\xi$, $\eta$ | scaled coordinates without unit, as $x/a$ and $y/b$ | @sec:mul-jacobian |
