---
title: Summary
---

- Diffusion follows from two facts: an amount is conserved, $\partial u/\partial t = -\partial J/\partial x$, and it flows down its gradient, $J = -D\,\partial u/\partial x$ (Fick's law). Together they give $\partial u/\partial t = D\,\partial^2 u/\partial x^2$, and in space $\partial u/\partial t = D\,\nabla^2 u$.
- The rate of change at a point is in proportion to the curvature there. A bump falls, a dip fills and a straight profile stays, so a profile only gets smoother.
- Heat obeys the same equation with the thermal diffusivity $D = k/(\rho c_p)$: \qty{1.16e-4}{m^2/s} for copper and \qty{1.43e-7}{m^2/s} for water at \qty{20}{°C}. Sugar in water has \qty{5.2e-10}{m^2/s}, 275 times less than heat in water.
- A spread over the length $L$ takes the time $L^2/D$. Doubling the width takes four times as long. The exact law, for any start, is $\sigma^2 = \sigma_0^2 + 2Dt$, so sugar in still water needs \qty{26.7}{h} to spread \qty{1}{cm}.
- A Gaussian hot spot \qty{40}{K} high and \qty{2.0}{mm} wide on a copper rod stays a Gaussian. Its width is \qty{3.95}{mm}, \qty{7.10}{mm} and \qty{13.8}{mm} at \qty{0.05}{s}, \qty{0.2}{s} and \qty{0.8}{s}, its peak falls to \qty{5.81}{K}, and its area stays.
- Newton's law on a piece of string gives the wave equation $\partial^2 u/\partial t^2 = c^2\,\partial^2 u/\partial x^2$ with $c = \sqrt{F_\mathrm{T}/\mu}$. The curvature now sets an acceleration, not a rate.
- The top string of a guitar, steel \qty{0.254}{mm} across tuned to \qty{329.63}{Hz} on \qty{0.648}{m}, has $c = \qty{427.20}{m/s}$ and the tension \qty{72.592}{N}.
- Every solution of the wave equation is $f(x - ct) + g(x + ct)$, two shapes that run apart at the speed $c$. A bump held still and let go splits into two halves of half the height, \qty{25.6}{cm} apart on the guitar string after \qty{0.3}{ms}.
- Diffusion keeps its centre and spreads as $\sqrt{t}$; a wave keeps its shape and moves at a fixed speed. A wave brings a signal at a definite time, and diffusion brings a little at every distance at once.
- Sound in a pipe obeys the same wave equation, with $c = \sqrt{\gamma p_0/\rho_0} = \qty{343.25}{m/s}$ in dry air at \qty{20}{°C}. A pulse in a pipe \qty{0.50}{m} long and open at both ends changes sign at each end and returns upright every $2L/c = \qty{2.9133}{ms}$.
- A steady state of the diffusion or the wave equation obeys Laplace's equation $\nabla^2 u = 0$. In one dimension the profile is a straight line, and the flux is the same at every depth. A brick wall \qty{0.20}{m} thick between \qty{20}{°C} and \qty{5}{°C} is at \qty{12.5}{°C} in the middle and loses \qty{54}{W/m^2}.
- A source gives Poisson's equation $\nabla^2 u = -f$, with $f = p/k$ for heat and $\rho/\varepsilon_0$ for the potential. A slab \qty{0.60}{m} thick that makes \qty{500}{W/m^3}, with $k = \qty{1.4}{W/(m.K)}$ and cold faces, has a parabola for its profile, its middle \qty{16.071}{K} above the faces.
- A plate whose edge is at \qty{20}{°C} with a heater strip at \qty{60}{°C} has $T = \qty{20}{°C} + \qty{40}{K}\,\varphi/\pi$, with $\varphi$ the angle that the heater subtends. Its isotherms are arcs through the ends of the heater.
- A harmonic function equals its mean on every circle inside its region. At a point of the plate both are \qty{29.02}{°C}, on a circle of \qty{1}{cm}. So it has no maximum or minimum inside, and a steady plate is hottest and coldest on its edge.
- The diffusion equation needs one initial condition and the wave equation two. Laplace's equation needs none, only data on the edge.
- The three kinds of boundary condition give a value, a flux, or a mix $-k\,\partial T/\partial n = h(T - T_\mathrm{a})$. In the mix the tangent reaches the air temperature at $k/h$ beyond the face, \qty{9.0}{cm} for brick in still air.
- The energy $\tfrac{1}{2}\int w^2\,\mathrm{d}x$ of the difference of two solutions never grows, so the data fix one answer. A difference that starts as a block keeps \qty{9.7}{\%} of its energy at $Dt/L^2 = 0.1$. With flux data only, the answer is fixed only up to a constant, and the fluxes must balance.
- A problem is well posed when an answer exists, is unique and depends continuously on the data. The heat equation run backwards is not: a ripple of $10^{-4}$ at $n = 10$ grows $19334$ times in $Dt/L^2 = 0.01$.
- A point release spreads as the heat kernel $G(x, t) = e^{-x^2/(4Dt)}/\sqrt{4\pi Dt}$, of area $1$ and width $\sqrt{2Dt}$. Any start is a sum of kernels, so each point of a later profile is a Gaussian mean of the start. A band of dye \qty{4}{mm} wide keeps \qty{76.141}{\%} at its centre after an hour and \qty{11.046}{\%} after three days.
- The kernel is positive everywhere at once, but its tails are thin: beyond $3\sigma$ lies \qty{0.13499}{\%} of the area. Diffusion reaches a few times $\sqrt{2Dt}$, with no front and no speed.
- A surface that swings as $A_0\cos\omega t$ drives the wave $T = \bar{T} + A_0\,e^{-z/d}\cos(\omega t - z/d)$ into the ground, with the thermal skin depth $d = \sqrt{2D/\omega}$. With each $d$ the swing falls by $e$ and the peak comes one radian later, \qty{58.131}{d} for the yearly wave.
- At Lincoln 11 SW in 2024 the yearly swing falls from \qty{11.594}{K} at \qty{5}{cm} to \qty{8.963}{K} at \qty{1}{m}. The peak moves from day 205.63 to day 220.31. The swing gives $d = \qty{4.1778}{m}$ and the lag \qty{4.2653}{m}, which agree to \qty{2}{\%}. At \qty{3}{m} the swing is half the surface one and comes six weeks late, and at \qty{9.6709}{m} it is a tenth.
- The second difference $(u_{i+1} - 2u_i + u_{i-1})/h^2$ is $u''$ with the error $h^2u''''/12$. On a square grid Laplace's equation makes each value the mean of its four neighbours, and Jacobi sweeps find it. With $n$ intervals the error falls by $\cos(\pi/n)$ in each sweep. A plate with one edge at \qty{60}{°C} and three at \qty{20}{°C} has its centre at \qty{30}{°C}.
- The explicit method for the heat equation is stable only for $r = D\,\Delta t/h^2 \le 1/2$, set by the zigzag with the factor $1 - 4r$. A spike run 50 steps at $r = 0.45$ gives a peak of \qty{2.3677}{K} against \qty{2.3788}{K} for the true Gaussian; at $r = 0.55$ it reaches \qty{21351}{K}. Water on a grid of \qty{1}{mm} allows \qty{3.4965}{s}. The wave equation asks for $c\,\Delta t \le h$.
- The simulated lab with a food dye in gelatine gives $2D = \qty{2.860}{mm^2/h}$ from seven widths. So $D = \qty{3.972e-10}{m^2/s}$ with the uncertainty \qty{0.063e-10}{m^2/s}, and $\chi^2 = 8.76$ for 5 degrees of freedom. The edge read by eye follows no square-root law: it grows fast, then stops and shrinks after about five days.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A$ | the cross-section of a tube, the swing at a depth, an absorbance | @sec:pde-diffusion |
| $u$ | the concentration of a dye, or the displacement of a string | @sec:pde-diffusion |
| $J$ | the flux, the amount that crosses each square metre per second | @sec:pde-diffusion |
| $D$ | the diffusivity, thermal or of a solute | @sec:pde-diffusion |
| $\nabla^2$ | the Laplacian, the sum of the second derivatives in space | @sec:pde-diffusion |
| $\rho$ | the density | @sec:pde-diffusion |
| $c_p$ | the specific heat | @sec:pde-diffusion |
| $T$ | the temperature | @sec:pde-diffusion |
| $q$ | the heat flux $-k\,\partial T/\partial x$ of Fourier's law | @sec:pde-diffusion |
| $k$ | the thermal conductivity | @sec:pde-diffusion |
| $L$ | the size of a spread, or the length of a rod or a pipe | @sec:pde-diffusion |
| $\sigma$ | the width of a profile, from its mean square distance | @sec:pde-diffusion |
| $\mu$ | the mass per length of a string | @sec:pde-wave |
| $F_\mathrm{T}$ | the tension of a string | @sec:pde-wave |
| $c$ | the speed of a wave | @sec:pde-wave |
| $u_0$ | the starting shape of a string, or a starting profile | @sec:pde-wave |
| $u_1$ | the starting velocity of a string | @sec:pde-wave |
| $p$ | the small change of pressure, or the heat released per volume and time | @sec:pde-wave |
| $f$ | the source of Poisson's equation | @sec:pde-laplace |
| $\varphi$ | the angle that the heater strip fills, seen from a point | @sec:pde-laplace |
| $h$ | the heat transfer coefficient, or the spacing of a grid | @sec:pde-conditions |
| $T_\mathrm{a}$ | the temperature of the air | @sec:pde-conditions |
| $G(x, t)$ | the heat kernel, the profile of a unit point release | @sec:pde-spreading |
| $\bar{T}$ | the mean temperature of the ground | @sec:pde-spreading |
| $A_0$ | the swing of the surface temperature | @sec:pde-spreading |
| $\omega$ | the angular frequency of the yearly wave | @sec:pde-spreading |
| $d$ | the thermal skin depth $\sqrt{2D/\omega}$ | @sec:pde-spreading |
| $\Delta t$ | the time step of a grid | @sec:pde-grids |
| $r$ | the ratio $D\,\Delta t/h^2$ of the explicit method | @sec:pde-grids |
| $g$ | the factor $1 - 4r$ of the zigzag in each step | @sec:pde-grids |
