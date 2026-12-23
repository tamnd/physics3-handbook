---
title: Diffusion and heat
---

Why does a hot spot on a rod fade where it is, instead of moving along? Two facts decide it. Heat is conserved, so what leaves one place arrives in the next. It also flows down the slope, from hot to cold, at a rate set by the slope. Put the two facts together, and they give one equation for dye, sugar, oxygen and heat.

## Conservation in a slab

Conservation is easiest to write for a thin slice. Take a tube of cross-section $A$ along $x$, and let $u(x, t)$ be the amount of dye in each cubic metre, its concentration. The flux $J(x, t)$ is the amount that crosses each square metre of a cut at $x$ in each second, counted positive to the right. Look at the thin slab between $x$ and $x + \Delta x$ (@fig:pde-slab). The dye in it is $u\,A\,\Delta x$. It changes only by what enters at the left face and leaves at the right one:
$$ \frac{\partial}{\partial t}\bigl(u\,A\,\Delta x\bigr) = A\,J(x, t) - A\,J(x + \Delta x, t) . $$
Divide by $A\,\Delta x$ and let the slab shrink. The difference of the fluxes becomes a derivative, and
$$ \frac{\partial u}{\partial t} = -\frac{\partial J}{\partial x} . $$ {#eq:pde-conservation}
In space the same count over a small box gives $\partial u/\partial t + \nabla \cdot \mathbf{J} = 0$, the continuity equation of F3, Chapter 8. Where more flows out than in, the concentration falls.

::: figure fig:pde-slab {fig=f4-06-slab width=1}
Conservation in a slab. (a) A slab of a tube between $x$ and $x + \Delta x$, with the flux $J(x)$ in at the left face and $J(x + \Delta x)$ out at the right. (b) A profile of the concentration $u$ (accent). The flux $J = -D\,\partial u/\partial x$ (arrows below the axis) points down the slope, and it is largest where the profile is steepest.
:::

## The flux law

Conservation does not fix $u$ by itself, because it has two unknowns, $u$ and $J$. The second fact closes it. The molecules of dye jostle at random, and more of them cross a cut from the crowded side than from the sparse one. For small slopes the flux is in proportion to the slope:
$$ J = -D\,\frac{\partial u}{\partial x} . $$ {#eq:pde-fick}
This is Fick's law of 1855 [@fick1855], and $D$ is the diffusivity. Its unit follows from @eq:pde-fick: an amount per square metre per second equals $D$ times an amount per $\unit{m^4}$, so $D$ is in \unit{m^2/s}. Put @eq:pde-fick into @eq:pde-conservation. For a constant $D$,
$$ \frac{\partial u}{\partial t} = D\,\frac{\partial^2 u}{\partial x^2} , $$ {#eq:pde-diffusion}
the diffusion equation. In space the flux is $\mathbf{J} = -D\,\nabla u$, and $\partial u/\partial t = D\,\nabla^2 u$.

The equation is a rule about shape. The rate of change at a point is in proportion to the curvature of the profile there (@fig:pde-curvature). At the top of a bump, $\partial^2 u/\partial x^2 < 0$, so the bump falls. At the bottom of a dip the curvature is positive, so the dip fills. Where the profile is straight, as much flows in as out, and nothing changes. So the equation wears off every bump and fills every dip, and a profile only gets smoother.

::: figure fig:pde-curvature {fig=f4-06-curvature width=1}
The diffusion equation reads the curvature. A profile $u(x)$ with a bump and a dip (accent), and the rate $\partial u/\partial t = D\,\partial^2 u/\partial x^2$ at eleven points (arrows). The bump falls, the dip fills, and the straight part between them stays. The dashed curve is the profile a little later.
:::

## Heat

Heat obeys the equation of dye, because it obeys the same two facts. The heat in each cubic metre of a solid is $\rho c_p T$, with the density $\rho$, the specific heat $c_p$ and the temperature $T$. Fourier's law [@fourier1822] gives the heat flux as $q = -k\,\partial T/\partial x$, with the thermal conductivity $k$ of T1, Chapter 5. Conservation of energy then gives
$$ \frac{\partial T}{\partial t} = \frac{k}{\rho c_p}\,\frac{\partial^2 T}{\partial x^2} , $$ {#eq:pde-heat}
the heat equation. It is @eq:pde-diffusion with $u = T$ and the thermal diffusivity $D = k/(\rho c_p)$. In this chapter $T$ is a temperature. For copper, $D = \qty{401}{W/(m.K)}/(\qty{8960}{kg/m^3}\times\qty{385}{J/(kg.K)}) = \qty{1.16e-4}{m^2/s}$, and for water at \qty{20}{°C} it is \qty{1.43e-7}{m^2/s}. Heat spreads about 800 times faster in copper than in water, and sugar in water is 275 times slower again (@fig:pde-diffusivities).

::: figure fig:pde-diffusivities {fig=f4-06-diffusivities width=1}
Diffusivities near room temperature on a log scale, from a dye in gelatine to heat in copper. The upper scale reads the time $L^2/(2D)$ in which a spot spreads to the width $L = \qty{1}{cm}$. Sugar in water takes about a day, and heat in copper less than a second.
:::

## How far in a given time

How long does a spread over a given distance take? The equation has no speed in it. It links a rate in time to a curvature in space, so it links a time to the square of a length. Let a profile have the width $L$ and the height $u$. Then $\partial u/\partial t$ is about $u/t$, and $D\,\partial^2 u/\partial x^2$ is about $Du/L^2$. These match when
$$ L^2 \sim D\,t . $$ {#eq:pde-scaling}
Doubling the width takes four times as long. This **square-root spreading** is the mark of diffusion: no front moves at a speed, and the spread slows as it grows.

The width has an exact law, for any shape of the start. Let $N = \int u\,\mathrm{d}x$ be the whole amount, and measure the width by the mean square distance from the centre, $\sigma^2 = \int x^2 u\,\mathrm{d}x / N$, with the centre at $x = 0$. Differentiate under the integral and use @eq:pde-diffusion. Two integrations by parts, with $u$ and its slope zero far away, give
$$ \frac{\mathrm{d}}{\mathrm{d}t}\int x^2 u\,\mathrm{d}x = D\int x^2\,\frac{\partial^2 u}{\partial x^2}\,\mathrm{d}x = 2D\int u\,\mathrm{d}x = 2DN . $$
The same steps show that $N$ and the centre stay fixed. So
$$ \sigma^2 = \sigma_0^2 + 2Dt , $$ {#eq:pde-width}
the straight line of @fig:pde-opening. In three dimensions each of $x$, $y$ and $z$ spreads in this way.

::: example ex:pde-sugar (Sugar in still water)
A lump of sugar dissolves at the bottom of a cup of still water at \qty{25}{°C}. Sucrose in water has $D = \qty{5.2e-10}{m^2/s}$. How long does the sugar take to spread to the width $\sigma = \qty{1.0}{cm}$ upwards from a thin layer at the bottom?

*Estimate.* By @eq:pde-scaling, $t \sim L^2/D = (\qty{1e-2}{m})^2/(\qty{5.2e-10}{m^2/s}) = \qty{1.9e5}{s}$, about two days.

*Solution.* A thin layer has $\sigma_0 \approx 0$. The bottom reflects the sugar, so its profile is half of a profile centred on the bottom, with the same $\sigma$. By @eq:pde-width,
$$ t = \frac{\sigma^2}{2D} = \frac{(\qty{1.0e-2}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{9.6154e4}{s} = \qty{26.709}{h} . $$
So the sugar needs more than a day to reach \qty{1}{cm}.

*Check.* The unit of $\unit{m^2}/(\unit{m^2/s})$ is the second. The answer is half the estimate, the factor $2$ of @eq:pde-width. A stirred cup is sweet in seconds, so the spoon, and not diffusion, mixes the tea.
:::

## Profiles at four times

The law of the width can be watched on a real rod. @fig:pde-profiles follows a hot spot on a thin copper rod, in which heat flows only along the rod. A short flash of light leaves a bump $\qty{40}{K}$ high and $\sigma_0 = \qty{2.0}{mm}$ wide. The bump stays a Gaussian, with the width of @eq:pde-width, which @exr:pde-gaussian-solves checks. At $\qty{0.05}{s}$, $\qty{0.2}{s}$ and $\qty{0.8}{s}$ its width is $\qty{3.95}{mm}$, $\qty{7.10}{mm}$ and $\qty{13.8}{mm}$. Each time is four times the one before, and each width is at most twice the one before. The ratio nears $2$ as $\sigma_0$ matters less. The area under the bump stays the same, so the height falls as $1/\sigma$, to $\qty{5.81}{K}$ at $\qty{0.8}{s}$.

::: figure fig:pde-profiles {fig=f4-06-profiles width=1 interactive=pde-spreading}
A hot spot spreads along a copper rod, with $D = \qty{1.16e-4}{m^2/s}$. (a) The temperature above the rest of the rod at $t = 0$ (dashed), \qty{0.05}{s}, \qty{0.2}{s} (accent) and \qty{0.8}{s}. The peak falls from \qty{40}{K} to \qty{20.3}{K}, \qty{11.3}{K} and \qty{5.81}{K}, and the area stays. (b) The square of the width against the time, the line $\sigma^2 = \sigma_0^2 + 2Dt$, with the four times as dots. In the moving figure, the slider sets the time from \qty{0}{s} to \qty{1}{s}, and the bump widens as $\sqrt{t}$ with the same area.
:::

::: check chk:pde-diffusion
1. A profile of dye is $u = (\qty{2}{mol/m^4})\,x$ near $x = 0$, with $D = \qty{5e-10}{m^2/s}$. Find the flux at $x = 0$. Does the concentration there change?
2. Heat spreads in a pan of water to the width \qty{1}{cm} in some time. How long does it take to spread to \qty{3}{cm}?
3. Steel has $k = \qty{16}{W/(m.K)}$, $\rho = \qty{8000}{kg/m^3}$ and $c_p = \qty{500}{J/(kg.K)}$. Find its thermal diffusivity, and compare it with that of copper.
:::
