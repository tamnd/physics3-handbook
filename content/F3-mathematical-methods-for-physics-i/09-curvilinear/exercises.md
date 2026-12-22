---
title: Exercises
---

## Unit vectors and steps

::: exercise exr:crv-predict-check {level=1 kind=computation}
The field of @fig:crv-predict is $\mathbf{E} = E_0\hat{\mathbf{r}}$ in space, with $E_0 = \qty{1.0}{kV/m}$, and $\varepsilon_0 = \const{epsilon_0}$. (a) Find the charge density $\rho = \varepsilon_0\nabla\cdot\mathbf{E}$ at $r = \qty{0.10}{m}$. (b) Integrate $\rho$ over a ball of radius $R = \qty{0.10}{m}$, in shells of area $4\pi r^2$, to find the charge inside. (c) Check (b) against $\varepsilon_0$ times the flux of $\mathbf{E}$ out of the ball. Compare with your prediction.
:::

::: exercise exr:crv-turntable-walk {level=1 kind=computation}
A roundabout turns at the steady $\omega = \qty{1.0}{rad/s}$, and a line is painted on it from the centre outward (@fig:crv-exr-turntable). A student of mass $m = \qty{60}{kg}$ walks out along this line. She walks at $\dot r = \qty{1.2}{m/s}$. At $r = \qty{2.0}{m}$, find (a) the radial and the sideways parts of her acceleration from @eq:crv-polar-acceleration, (b) the force that the floor must give her along the line and across it, and (c) the size of the whole force. Which way does she feel pushed?
:::

::: figure fig:crv-exr-turntable {fig=f3-09-exr-turntable width=0.5}
The roundabout of @exr:crv-turntable-walk seen from above, turning counterclockwise, with the painted line and the student on it at the distance $r$ from the centre.
:::

::: exercise exr:crv-phi-hat {level=1 kind=derivation}
(a) From @eq:crv-polar-unit, show that $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. (b) From @eq:crv-spherical-unit, show that $\partial\hat{\mathbf{r}}/\partial\theta = \hat{\boldsymbol{\theta}}$ and $\partial\hat{\mathbf{r}}/\partial\varphi = \sin\theta\,\hat{\boldsymbol{\varphi}}$. (c) Why is the second derivative in (b) smaller near the poles?
:::

::: exercise exr:crv-spiral {level=2 kind=computation}
A robot vacuum cleaner starts in the middle of a room and follows the spiral $r = b\varphi$ with $b = \qty{0.050}{m}$ per radian. Seen from the start, it goes round at the steady $\dot\varphi = \qty{0.50}{rad/s}$ (@fig:crv-exr-spiral). After two turns, at $\varphi = 4\pi$, find (a) its distance from the start, (b) the two parts of its velocity and its speed, and (c) the two parts of its acceleration. (d) Which part of the acceleration would be missing if the robot moved on a circle of the same radius at the same rate?
:::

::: figure fig:crv-exr-spiral {fig=f3-09-exr-spiral width=0.5}
The spiral path $r = b\varphi$ of @exr:crv-spiral for two turns, with the robot at $\varphi = 4\pi$ and the unit vectors $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\varphi}}$ there.
:::

::: exercise exr:crv-earth-cell {level=1 kind=computation}
A map of data on the Earth uses cells of one degree of latitude by one degree of longitude (@fig:crv-exr-earth-cell). Take the Earth as a ball of radius $R = \const{R_E_mean}$. (a) Find the area of the cell between $60^\circ$ N and $61^\circ$ N from the element $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ at its centre. (b) Find it exactly by integrating $\sin\theta$ over $\theta$. (c) Find the area of a cell at the equator, and the ratio of the two cells.
:::

::: figure fig:crv-exr-earth-cell {fig=f3-09-exr-earth-cell width=0.5}
Two cells like those of @exr:crv-earth-cell, drawn ten degrees on a side so that they show: one from $60^\circ$ N and one from the equator, between the same two meridians. The sides of the northern cell are $R\,\mathrm{d}\theta$ and $R\sin\theta\,\mathrm{d}\varphi$.
:::

## The operators

::: exercise exr:crv-cyl-gradient {level=1 kind=computation}
(a) Write $f = 2xy$ in cylindrical coordinates. (b) Find $\nabla f$ with @eq:crv-gradient-cyl. (c) Turn the answer into $x$ and $y$ parts with $\hat{\mathbf{s}} = (\cos\varphi, \sin\varphi, 0)$ and $\hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi, 0)$, and check it against @eq:grd-gradient.
:::

::: exercise exr:crv-dipole-harmonic {level=2 kind=derivation}
(a) Show with @eq:crv-laplacian-sph that the potential $\psi = m\cos\theta/(4\pi r^2)$ of @eq:crv-dipole-potential is harmonic for $r \ne 0$. (b) Show with @eq:crv-div-sph that the field of @eq:crv-dipole-field has no divergence, and compare the work with that of the Cartesian divergence in @ex:dvc-dipole.
:::

::: exercise exr:crv-drain {level=2 kind=derivation}
Water runs out of a bath through a drain on the axis, and turns as it goes. Far from the drain its velocity is $\mathbf{v} = -(k/s)\,\hat{\mathbf{s}} + (\Gamma/(2\pi s))\,\hat{\boldsymbol{\varphi}}$, with constants $k$ and $\Gamma$. (a) Show that $\nabla \cdot \mathbf{v} = 0$ and $\nabla \times \mathbf{v} = \mathbf{0}$ for $s > 0$. (b) Find the volume of water that crosses a circle of radius $s$ per second, for a depth $D$. (c) Find the circulation round the circle. (d) What do (a), (b) and (c) say about where the sources of the flow are?
:::

::: exercise exr:crv-earth-rotation {level=2 kind=computation}
The Earth turns at $\Omega = \qty{7.292e-5}{rad/s}$ about the $z$ axis. A point at rest on the ground moves with $\mathbf{v} = \Omega r\sin\theta\,\hat{\boldsymbol{\varphi}}$. (a) Find the speed of a point on the equator, with $R = \const{R_E_mean}$. (b) Find $\nabla \times \mathbf{v}$ with @eq:crv-curl-sph. (c) Write the answer in terms of $\hat{\mathbf{z}}$ with @eq:crv-spherical-unit, and compare with @ex:dvc-rigid. (d) Find $\nabla \cdot \mathbf{v}$.
:::

::: exercise exr:crv-harmonic-check {level=1 kind=computation}
Show that each field is harmonic, with the Laplacian of its own system: (a) $f = r\cos\theta$, with @eq:crv-laplacian-sph; (b) $f = s^2\cos 2\varphi$, with @eq:crv-laplacian-cyl. (c) Write each in $x$, $y$ and $z$, and check with @eq:dvc-laplacian.
:::

::: exercise exr:crv-coax-potential {level=2 kind=computation}
A coaxial cable has an inner wire of radius $a = \qty{0.50}{mm}$ at \qty{10}{V} and an outer conductor of radius $b = \qty{2.0}{mm}$ at \qty{0}{V}, with no charge between them (@fig:crv-exr-coax). (a) Find the potential $V(s)$ between them with @eq:crv-radial-harmonic. (b) Find the electric field at $s = a$ and $s = b$. (c) Find the potential at $s = \qty{1.5}{mm}$. (d) At which radius is the potential \qty{5}{V}, and why is it not halfway between $a$ and $b$?
:::

::: figure fig:crv-exr-coax {fig=f3-09-exr-coax width=0.5}
The cross-section of the cable of @exr:crv-coax-potential: the inner wire of radius $a$ at \qty{10}{V}, the outer conductor at the radius $b$ at \qty{0}{V}, and the field lines between them.
:::

::: exercise exr:crv-polar-laplacian {level=3 kind=derivation}
Derive the Laplacian in the plane in polar coordinates, $\nabla^2 f = (1/r)\,\partial(r\,\partial f/\partial r)/\partial r + (1/r^2)\,\partial^2 f/\partial\varphi^2$, from $\partial^2 f/\partial x^2 + \partial^2 f/\partial y^2$ with the chain rule, and check that you have @eq:crv-laplacian-cyl without the $z$ term.
:::

## The field of the Earth and the lab

::: exercise exr:crv-dip-angles {level=1 kind=computation}
Use the dipole field at the ground, @eq:crv-inclination, with the magnetic latitude in place of $\lambda$. (a) At which magnetic latitude does the field point $45^\circ$ below the horizontal? (b) At which magnetic latitude is the field 1.5 times as strong as on the magnetic equator, and what is its inclination there? (c) At which magnetic latitude is $H$ half its value on the magnetic equator, and what is the inclination there?
:::

::: exercise exr:crv-orbit-field {level=2 kind=computation}
The International Space Station flies about \qty{420}{km} above the ground. Take the Earth as a sphere of radius $a = \qty{6371.2}{km}$ and the dipole of @sec:crv-earth-field with $B_0 = \qty{29704.0}{nT}$. (a) Find the field of the dipole at the height of the station above the magnetic equator. (b) The term of degree $n$ in $\mathbf{B}$ falls as $(a/r)^{n+2}$. By what factor does the term of degree 4 shrink against the dipole from the ground to the station? (c) The liquid core has the radius \qty{3480}{km}. Find the field of the dipole at the top of the core, on its magnetic equator. By what factor does the term of degree 12 grow against the dipole from the ground down to the core? What does this say about the field at the core?
:::

::: exercise exr:crv-dip-go {level=3 kind=computation}
Write a short program, in Go or in any language, that reads the three coefficients of degree 1 from the file `wmm2025-coefficients.csv` of the data set `wmm2025` and takes them to the start of 2027 with their rates. (a) Find the pole and $B_0$ of the tilted dipole, and the inclination of the dipole rule, @eq:crv-magnetic-latitude and @eq:crv-inclination, at the centres of the cells of a grid of 5 degrees, with the latitude of the map as $\lambda$. Show that the equator of the dipole reaches its northmost point at $90^\circ - \lambda_\mathrm{p}$ and the longitude $\varphi_\mathrm{p} + 180^\circ$. (b) Compute the inclination of the whole model at the same points, with the function `geodetic` of `fetch.py` or with your own sum to degree 12. Find the cell where the two differ most. (c) Weight each cell by the cosine of its latitude, and find the share of the globe where the rule gives the wrong sign of $I$, and where it is off by more than $10^\circ$. (d) Plot the line $I = 0$ of both and compare with @fig:crv-dip-map.
:::

::: exercise exr:crv-lab-offset {level=2 kind=data}
A student in London does @lab:crv-field-here at the start of 2027. The means of the readings, in \unit{\mu T}, are $B_y = 23.1$ in A and $-15.9$ in B, and $B_z = -42.3$ in A and $47.9$ in C, each with the error \qty{0.2}{\mu T}. (a) Find $H$, $Z$ and $I$. (b) Find the offsets $o_y$ and $o_z$ of the phone. (c) The model gives $H = \qty{19.55}{\mu T}$, $Z = \qty{45.08}{\mu T}$ and $I = 66.55^\circ$ there. Does the spot agree with it? (d) A compass app reads the phone in position A only. Which inclination would it give, and why?
:::

::: exercise exr:crv-lab-iron {level=2 kind=data}
At spot 1 of @lab:crv-field-here, $H$ came out \qty{0.68}{\mu T} above the model and $Z$ \qty{0.97}{\mu T} below it. (a) Find the size and the direction of the extra field in the plane of the magnetic meridian. (b) A steel leg of a table, magnetised by the field of the Earth, acts as a small magnet and gives \qty{4.0}{\mu T} at \qty{0.50}{m}. Its field falls as $1/r^3$ (@eq:crv-dipole-field). How far from it must the phone be for less than \qty{0.3}{\mu T}, and what does it give at \qty{2.5}{m}? (c) If the extra field of spot 1 came from such a leg, how far away was it? (d) Could the field of the crust, which the model leaves out, explain the difference between the two spots?
:::
