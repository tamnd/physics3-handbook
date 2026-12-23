---
title: Notes
---

## History

::: note {for=history}
Jean le Rond d'Alembert wrote the equation of a vibrating string as a partial differential equation in 1747. He solved it as the sum of two shapes that move in opposite directions [@dalembert1747]. That is @eq:pde-dalembert-general. He asked that the starting shape be given by one formula. Euler answered in 1748 that any shape a hand can give is allowed, even one with a corner, such as the pluck of @exr:pde-pluck. Daniel Bernoulli then claimed that every motion of the string is a sum of sines. The quarrel of the three over which functions the solution may contain went on for decades, and it returned when Fourier used his series.
:::

::: note {for=history}
Joseph Fourier sent a memoir on the flow of heat to the Paris Academy in 1807. Lagrange doubted his claim that any starting temperature is a sum of sines, and the memoir was not printed. His book of 1822 [@fourier1822] states the law that heat flows down the gradient of the temperature. It writes the heat equation @eq:pde-heat, and solves it for a ring, a sphere and a cube. His series of sines are the Fourier series of M2, Chapter 9. The transform that grew out of them is the subject of Chapter 3.
:::

::: note {for=history}
Adolf Fick, a young physiologist at Zurich, carried Fourier's law of heat over to salt in water in 1855 [@fick1855]. He took the flux of salt in proportion to the gradient of its concentration, which gives @eq:pde-fick and @eq:pde-diffusion. To test it he kept the bottom of a tube of water saturated with salt and the top fresh. In the steady state the concentration fell in a straight line up the tube. Thomas Graham had measured how salts spread in water a few years before, but he had stated no law.
:::

::: note {for=history}
Pierre-Simon Laplace wrote the equation $\nabla^2 V = 0$ for the gravitational potential in the 1780s. He used it to study the attraction of spheroids and the shape of the planets. Euler had met the same equation in the 1750s, for the flow of a fluid with a velocity potential. Laplace took it to hold everywhere, inside matter as well.
:::

::: note {for=history}
Siméon Denis Poisson showed in 1813 that inside matter the potential obeys $\nabla^2 V = -4\pi G\rho$, so Laplace's equation holds only where there is no mass. The same form with $\rho/\varepsilon_0$ describes the electric potential, which Poisson also studied. Equations with a source on the right now carry his name.
:::

::: note {for=history}
Jacques Hadamard asked in 1902 which problems for partial differential equations have a physical meaning [@hadamard1902]. A measured datum is never exact, so a problem whose answer jumps when the data change a little cannot describe a physical system. He asked that the data fix one answer. He pointed to the problem of Cauchy, with the value and the slope given on a line. It suits the wave equation but not Laplace's equation. In his Yale lectures of 1923 he stressed the third demand of @sec:pde-conditions, that the answer change little when the data change little.
:::

::: note {for=history}
James David Forbes sank thermometers 3, 6, 12 and 24 French feet into the rock at Edinburgh in 1837 and read them for five years. William Thomson, later Lord Kelvin, fitted the yearly wave of @eq:pde-thermal-wave to those readings in 1860. The fall of the swing and the lag gave him two values of the diffusivity of the rock, as @fig:pde-ground-fit does for Lincoln. He then used the same equation for the cooling of the whole Earth. From the rise of temperature with depth he put its age at about a hundred million years. Heat from radioactivity and the slow churning of the mantle, both unknown to him, allow the Earth its age of 4.5 billion years.
:::

::: note {for=history}
Lewis Fry Richardson put Laplace's equation and the equations of elasticity on a grid in 1911 [@richardson1911]. He relaxed the stresses in a masonry dam by sweeps like those of @sec:pde-grids. The people who did the sums were paid by the number of points. He later forecast six hours of the weather of 20 May 1910 by hand on a grid. The sums took him about six weeks, while he served in an ambulance unit in France. Richard Courant, Kurt Friedrichs and Hans Lewy used difference equations in 1928 to prove that the equations of physics have solutions [@courant1928]. Their condition on the step became the rule that every explicit program for waves must obey.
:::

## Where it goes

This chapter wrote the equations of diffusion, waves and steady states, and asked which data fix their answers. It then followed a point release and the yearly wave of heat into the ground, and put the equations on a grid. Chapter 7 solves the heat and wave equations in a box by separation of variables. Chapter 11 builds their solutions from Green's functions, and the spreading Gaussian is the first of them. In T1 the same equation describes heat in walls and in the Earth. A random walk of small steps gives $\sigma^2 = 2Dt$, the law of Brownian motion that Einstein found in 1905. The wave equation returns in M2 for strings, air and water, and in E1 Maxwell's equations give it for light, with the speed $1/\sqrt{\mu_0\varepsilon_0}$. The Schrödinger equation of Q1 looks like a diffusion equation with an imaginary diffusivity, and its wave packets spread too.

## Data

The diffusivities of @fig:pde-diffusivities are rounded values near room temperature from handbooks. Copper has $k = \qty{401}{W/(m.K)}$, $\rho = \qty{8960}{kg/m^3}$ and $c_p = \qty{385}{J/(kg.K)}$, so $D = \qty{1.16e-4}{m^2/s}$. Water at \qty{20}{°C} has \qty{1.43e-7}{m^2/s}, sugar in water \qty{5.2e-10}{m^2/s} and oxygen in water \qty{2.1e-9}{m^2/s}. The drop of the opening is a model with $\sigma_0 = \qty{1.0}{mm}$ and $D = \qty{4.0e-10}{m^2/s}$, typical of a small dye in a gel, and not a measurement. The hot spot on the copper rod is a model with a Gaussian start. The guitar string is a plain steel E string of \qty{0.254}{mm} at the standard pitch of \qty{329.63}{Hz} on a scale of \qty{0.648}{m}. The air is dry air at \qty{20}{°C} and one atmosphere, with $\gamma = 1.400$ and $\rho_0 = \qty{1.204}{kg/m^3}$.

The soil temperatures of @fig:pde-ground are the hourly product of the U.S. Climate Reference Network for the station Lincoln 11 SW in 2024 [@diamond2013], in data set uscrn-soil. The extract keeps the 8778 hours at which all five depths are present, each the mean of the probes at that depth, with no smoothing. The yearly fits use all 8778 hours, and the daily wave of @exr:pde-daily-wave uses those from 1 June to 31 August. The readings of the lab in @sec:pde-dye-lab are simulated, with $\sigma_0 = \qty{1.0}{mm}$ and $D = \qty{4.0e-10}{m^2/s}$. They have \qty{3}{\%} of noise and an error of \qty{1.5}{\%} in the scale of each photo. A real dye in a real gel may differ by a factor of two, with the gel and the room.

## Other books

Boas [@boas2006, Chapter 13] derives the heat and wave equations in a few lines, at the level of this chapter, and solves them by separation. Riley, Hobson and Bence [@riley2006, Chapter 20] derive the equations of physics from conservation and Newton's law. They give d'Alembert's solution and the classes of equations. Arfken, Weber and Harris [@arfken2013, Chapter 9] list the equations of physics, and sort them by type and by the boundary data they need. math3:N9 gives the proofs.
