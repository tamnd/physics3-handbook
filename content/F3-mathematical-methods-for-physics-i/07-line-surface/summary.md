---
title: Summary
---

- The work of a force along a path is the sum of $\mathbf{F} \cdot \Delta\boldsymbol{\ell}$ over small steps, and in the limit the line integral $\int_C \mathbf{F} \cdot \mathrm{d}\boldsymbol{\ell}$. Only the part of the force along the path counts.
- To compute a line integral, write the path as $\mathbf{r}(t)$. Then $\mathrm{d}\boldsymbol{\ell} = \mathbf{r}'(t)\,\mathrm{d}t$, and the line integral becomes an ordinary integral over $t$. The answer does not depend on the speed at which $\mathbf{r}(t)$ runs along the path, but it changes its sign with the direction.
- Gravity does the work $-mg\,\Delta z$ on any path. On a walker of \qty{70}{kg} who climbs \qty{120}{m}, it does \qty{-82.4}{kJ} on the steep route and on the easy route. The work of friction depends on the path. From a box of \qty{20}{kg}, friction takes \qty{294}{J} on the straight way of \qty{5.0}{m}, and \qty{412}{J} along the walls.
- For a gradient, $\int_C \nabla\varphi \cdot \mathrm{d}\boldsymbol{\ell} = \varphi(\mathrm{B}) - \varphi(\mathrm{A})$. This is path independence, and the line integral round any closed path is zero. A force $\mathbf{F} = -\nabla U$ does the work $U(\mathrm{A}) - U(\mathrm{B})$.
- In the plane a field with continuous derivatives passes the test $\partial F_y/\partial x - \partial F_x/\partial y = 0$ if it is a gradient. On a region with no holes the test is also enough. The field of @eq:lsi-wire-field passes the test at each point but the origin, and still gives $2\pi$ round a loop about the origin.
- The circulation of a field is its line integral round a closed loop. Tea that turns at \qty{3.0}{rad/s} in a cup of radius \qty{4.0}{cm} has the circulation \qty{0.0302}{m^2/s} round the wall. Round a long wire, $\oint \mathbf{B} \cdot \mathrm{d}\boldsymbol{\ell} = \mu_0 I$ for each loop that goes once round it, and \qty{10}{A} gives \qty{4.00e-5}{T} at \qty{5.0}{cm}.
- The flux of a field through a surface is $\int_S \mathbf{F} \cdot \hat{\mathbf{n}}\,\mathrm{d}A$. For a flat surface in a uniform field it is $FA\cos\theta$: a net of \qty{0.15}{m^2} in a stream of \qty{0.40}{m/s} lets through \qty{0.060}{m^3/s} face on and half of it at $60^\circ$. The choice of $\hat{\mathbf{n}}$ sets the sign.
- On a cylinder $\mathrm{d}\mathbf{A} = \hat{\mathbf{s}}\,s\,\mathrm{d}\varphi\,\mathrm{d}z$, and on a sphere $\mathrm{d}\mathbf{A} = \hat{\mathbf{r}}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. The flux of a point charge out of any closed surface round it is $q/\varepsilon_0$, \qty{112.9}{N m^2/C} for \qty{1.0}{nC}, and zero if the charge is outside.
- An umbrella catches the most rain when it faces the rain as you see it. At \qty{2.0}{m/s} in rain that falls at \qty{6.0}{m/s}, the best tilt is $18.4^\circ$ forward.
- A track of fixes gives a length as a sum of steps. In the simulated walk of the chapter, the noise of the fixes makes the length \qty{3.14}{km} in place of \qty{2.98}{km}, 5.2 percent too long, and shorter steps make it worse. In the work of gravity the noise between the two ends cancels, and the true heights and the noisy ones both give \qty{-640}{kJ}.
- In @lab:lsi-two-routes the simulated readings of a phone barometer put the top of a hill \qty{23.96}{m} above the foot by steps \qty{62}{m} long, and \qty{24.03}{m} by a path of \qty{360}{m}. The difference, \qty{0.07(11)}{m}, is within the noise, and the work of gravity on a walker of \qty{60}{kg} is \qty{-14.1}{kJ} on both routes.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C$ | a path, or a curve | @sec:lsi-work |
| $\mathrm{d}\boldsymbol{\ell}$ | a small step along a path | @sec:lsi-work |
| $\mathbf{r}(t)$ | a path written with the parameter $t$ | @sec:lsi-work |
| $\mathbf{r}'(t)$ | the velocity along the path | @sec:lsi-work |
| $W$ | the work of a force | @sec:lsi-work |
| $\mu$ | the friction coefficient | @sec:lsi-work |
| $\varphi$ | a potential, with $\mathbf{F} = \nabla\varphi$ | @sec:lsi-conservative |
| $U$ | a potential energy, with $\mathbf{F} = -\nabla U$ | @sec:lsi-conservative |
| $\oint_C$ | the integral round a closed path | @sec:lsi-conservative |
| $\Gamma$ | the circulation | @sec:lsi-circulation |
| $\omega$ | the angular speed | @sec:lsi-circulation |
| $\mathbf{B}$ | the magnetic field | @sec:lsi-circulation |
| $I$ | the current in a wire | @sec:lsi-circulation |
| $\mu_0$ | the magnetic constant | @sec:lsi-circulation |
| $\Phi$ | the flux through a surface | @sec:lsi-flux |
| $\hat{\mathbf{n}}$ | the unit normal of a surface | @sec:lsi-flux |
| $\mathrm{d}\mathbf{A}$ | the vector area element, $\hat{\mathbf{n}}\,\mathrm{d}A$ | @sec:lsi-flux |
| $S$ | a surface | @sec:lsi-flux |
| $\mathbf{E}$ | the electric field | @sec:lsi-flux |
| $\varepsilon_0$ | the vacuum permittivity | @sec:lsi-curved |
| $Q$ | the charge inside a closed surface | @sec:lsi-curved |
| $c$ | the volume of rain per volume of air | @sec:lsi-curved |
| $\boldsymbol{\delta}$ | the error of a step between two fixes | @sec:lsi-paths-data |
| $\sigma_\delta$ | the standard deviation of each part of $\boldsymbol{\delta}$ | @sec:lsi-paths-data |
