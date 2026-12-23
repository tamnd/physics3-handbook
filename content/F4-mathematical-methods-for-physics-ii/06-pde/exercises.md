---
title: Exercises
---

## The opening

::: exercise exr:pde-predict-check {level=1 kind=computation}
Go back to @fig:pde-predict and to your prediction. (a) A hot spot on a copper rod, with $D = \qty{1.16e-4}{m^2/s}$, starts as a Gaussian of the width $\sigma_0 = \qty{1.0}{cm}$. Use @eq:pde-width to find its width after \qty{1.0}{s}, and the ratio of its new peak to the old one. (b) A Gaussian bump on a long string with $c = \qty{100}{m/s}$ is held still and let go. Where are the two halves after \qty{1.0}{ms}, and how high are they? (c) Which later shape in @fig:pde-predict belongs to the rod, and which to the string? Does each of them keep the area under the bump? Was your prediction right? (d) What would it take to get shape 1, and why can shape 4 never come from the rod?
:::

## Diffusion

::: exercise exr:pde-scales {level=1 kind=computation}
A cell takes in oxygen by diffusion through water, with $D = \qty{2.1e-9}{m^2/s}$. (a) Use $t = L^2/(2D)$ to find the time to spread over \qty{10}{\mu m}, the size of a cell, over \qty{1}{cm} and over \qty{1}{m}. (b) Read the same times from @fig:pde-exr-scales. (c) Why does an animal larger than a few millimetres need blood that flows? (d) How far does heat spread in still water in one minute?
:::

::: figure fig:pde-exr-scales {fig=f4-06-exr-scales width=0.8}
The time $t = L^2/(2D)$ to spread over the distance $L$, on log scales, for oxygen in water, heat in water and water vapour in air. Each line rises by a factor of $100$ for each factor of $10$ in the distance. The dotted levels mark a second, an hour, a day and a year.
:::

::: exercise exr:pde-spoon {level=1 kind=computation}
A teaspoon stands in hot tea, with \qty{10}{cm} of handle above the tea. Use $t = L^2/(2D)$ to estimate how long the heat takes to reach your fingers. Do it (a) for stainless steel, with the diffusivity of @chk:pde-diffusion, and (b) for silver, with $k = \qty{429}{W/(m.K)}$, $\rho = \qty{10490}{kg/m^3}$ and $c_p = \qty{235}{J/(kg.K)}$. (c) How many times faster is silver? Why are the handles of good pans made of steel?
:::

::: exercise exr:pde-gaussian-solves {level=2 kind=derivation}
Let $u(x, t) = \dfrac{N}{\sqrt{4\pi Dt}}\,\exp\!\left(-\dfrac{x^2}{4Dt}\right)$ for $t > 0$. (a) Show that $u$ solves @eq:pde-diffusion. (b) Show that $\int u\,\mathrm{d}x = N$ for every $t$, and that the width is $\sigma^2 = 2Dt$. (c) Explain why $u(x, t + t_0)$, with $t_0 = \sigma_0^2/(2D)$, is the Gaussian that starts with the width $\sigma_0$. (d) For the hot spot of @fig:pde-profiles, check the peak of \qty{11.3}{K} at \qty{0.2}{s}.
:::

::: exercise exr:pde-travelling-diffusion {level=2 kind=derivation}
Can a shape travel under diffusion, as it does on a string? (a) Put $u = f(x - vt)$ into @eq:pde-diffusion, with $v > 0$, and show that $Df'' + vf' = 0$. (b) Solve it: $f(s) = A + B\,e^{-vs/D}$. (c) Show that no bump, which is zero far away on both sides, has this form. (d) What does the length $D/v$ mean? Compute it for heat in copper with $v = \qty{1}{cm/s}$.
:::

## Waves

::: exercise exr:pde-pluck {level=2 kind=computation}
A long rope with $c = \qty{8.0}{m/s}$ is held still in a triangle \qty{5.0}{cm} high and $2a = \qty{0.80}{m}$ wide, and let go (@fig:pde-exr-pluck). (a) Use @eq:pde-dalembert to draw the shape at $t = a/(2c) = \qty{0.025}{s}$, at $t = a/c$ and at $t = 2a/c$. (b) Show that at $t = a/(2c)$ the middle is flat, \qty{2.5}{cm} high, for $|x| < a/2$. (c) When does the middle of the rope first come to rest at $u = 0$?
:::

::: figure fig:pde-exr-pluck {fig=f4-06-exr-pluck width=0.8}
A rope held still in a triangle \qty{5.0}{cm} high and \qty{0.80}{m} wide (accent). By d'Alembert it is the sum of two triangles of half the height (dashed). They lie on top of each other at the start and run apart at $c = \qty{8.0}{m/s}$.
:::

::: exercise exr:pde-hammer {level=3 kind=derivation}
A piano hammer strikes a string that is straight and at rest. It gives the stretch $|x| < a$ the velocity $v_0$, and the rest none (@fig:pde-exr-hammer). Take $v_0 = \qty{2.0}{m/s}$, $a = \qty{1.0}{cm}$ and $c = \qty{200}{m/s}$. (a) Use @eq:pde-dalembert to find $u(0, t)$ for $t < a/c$ and for $t > a/c$. (b) Find and sketch the shape at $t = \qty{1.0}{ms}$. (c) A pluck leaves the middle at rest once the halves have gone. What does the blow of the hammer leave behind? (d) Show that $\mu\int \partial u/\partial t\,\mathrm{d}x$, the momentum of the string, stays the same.
:::

::: figure fig:pde-exr-hammer {fig=f4-06-exr-hammer width=1}
A blow of a hammer. (a) A straight string at rest gets the velocity $v_0$ on the stretch $|x| < a$ (arrows). (b) By @eq:pde-dalembert, the displacement at the point $(x, t)$ adds up the start velocity over the window from $x - ct$ to $x + ct$ (dashed lines). Only the part of the window inside the stretch of the hammer (accent) counts.
:::

::: exercise exr:pde-helium {level=1 kind=computation}
Fill the pipe of @fig:pde-pipe with helium at \qty{20}{°C}, with $\gamma = 5/3$, $p_0 = \qty{101325}{Pa}$ and $\rho_0 = \qty{0.1664}{kg/m^3}$. (a) Use @eq:pde-sound to find the speed of sound. (b) By what factor does the note of the pipe rise, and what is the new note? (c) Why does a voice sound higher after a breath of helium, though the vocal cords vibrate at the same rate?
:::

## Steady states

::: exercise exr:pde-laplace-test {level=1 kind=computation}
Which of these obey Laplace's equation? (a) $3x - 2y + 7$. (b) $x^3 - 3xy^2$. (c) $x^3 - 3x^2 y$. (d) $e^x\cos y$. (e) $x^2 + y^2 - 2z^2$, in space. For each one that fails, compute $\nabla^2 u$.
:::

::: exercise exr:pde-heated-slab {level=2 kind=computation}
A concrete slab \qty{0.60}{m} thick, with $k = \qty{1.4}{W/(m.K)}$, releases $p = \qty{500}{W/m^3}$ as it sets. Both faces are held at \qty{20}{°C}, and the slab is wide, so heat flows only across it. (a) Solve Poisson's equation $k\,T'' = -p$ for the steady profile. (b) Find the temperature in the middle. (c) Find the flux out of each face. Check that the two fluxes carry away the heat made under each square metre. @fig:pde-exr-heated-slab draws the profile.
:::

::: figure fig:pde-exr-heated-slab {fig=f4-06-exr-heated-slab width=0.8}
The steady temperature in a slab \qty{0.60}{m} thick that releases \qty{500}{W/m^3}, with both faces at \qty{20}{°C} (accent). It is a parabola with its peak of \qty{36.07}{°C} in the middle (dot), and \qty{150}{W/m^2} leaves each face (arrows).
:::

::: exercise exr:pde-mean-check {level=2 kind=computation}
Take the circle of radius $r$ round the point $(1, 2)$. (a) For $u = x^2 - y^2$, compute the mean of $u$ on the circle, and compare it with $u(1, 2)$. (b) Do the same for $u = x^2 + y^2$. (c) By how much does the mean in (b) exceed the value at the centre? Relate the excess to $\nabla^2 u$.
:::

::: exercise exr:pde-hot-spot {level=3 kind=derivation}
(a) Let $\nabla^2 u = -f$ with a constant $f$ on a disc of radius $R$ round $(x_0, y_0)$. Show that the mean of $u$ on the circle of radius $r \le R$ is $M(r) = u(x_0, y_0) - fr^2/4$. (b) A thin plate with $k = \qty{50}{W/(m.K)}$ has a heated patch, which releases $p$ in each cubic metre at a uniform rate. The centre of the patch is \qty{3}{K} above the mean on the circle of radius \qty{2}{cm} round it. That circle lies inside the patch. Find $p$.
:::

## Conditions

::: exercise exr:pde-count-conditions {level=1 kind=computation}
For each problem, name the equation, say how many initial conditions it needs, and name the kind of boundary condition at each edge. (a) A guitar string fixed at both ends, plucked and let go from rest. (b) A copper rod at room temperature, with one end put into boiling water and the other end wrapped in foam. (c) The steady temperature in a wall between room air and outside air. (d) The potential in a closed metal box whose walls are held at given voltages.
:::

::: exercise exr:pde-wall-air {level=2 kind=computation}
The brick wall of @ex:pde-wall, \qty{0.20}{m} thick with $k = \qty{0.72}{W/(m.K)}$, now has air on both sides. The room air is at \qty{20}{°C} and the outside air at \qty{5}{°C}. Each face obeys @eq:pde-robin, with $h = \qty{8}{W/(m^2 K)}$ inside and $h = \qty{25}{W/(m^2 K)}$ outside. (a) Show that the steady flux is $q = (\qty{15}{K})/R$, with $R = 1/h_\mathrm{in} + L/k + 1/h_\mathrm{out}$. (b) Find $q$ and the temperatures of the two faces. (c) Compare $q$ with the \qty{54}{W/m^2} of @ex:pde-wall, and say why it is smaller. @fig:pde-exr-wall-air draws the profile.
:::

::: figure fig:pde-exr-wall-air {fig=f4-06-exr-wall-air width=0.8}
The wall of @ex:pde-wall between room air at \qty{20}{°C} and outside air at \qty{5}{°C}, with $h = \qty{8}{W/(m^2 K)}$ inside and \qty{25}{W/(m^2 K)} outside. The profile in the wall (accent) runs from \qty{15.8}{°C} to \qty{6.36}{°C} (dots). Its tangent, continued (dashed), reaches the air temperatures (dotted) at $k/h = \qty{9.0}{cm}$ inside and \qty{2.88}{cm} outside.
:::

::: exercise exr:pde-neumann {level=2 kind=computation}
An aluminium plate \qty{10}{cm} by \qty{10}{cm} and \qty{2}{mm} thick has insulated faces. A heater feeds \qty{3}{W} into one edge, and \qty{2}{W} leaves by the opposite edge. Aluminium has $\rho = \qty{2700}{kg/m^3}$ and $c_p = \qty{900}{J/(kg.K)}$. (a) Show that the plate has no steady state. (b) At what rate does its mean temperature rise, in \unit{K/min}? (c) Now let \qty{3}{W} leave by the opposite edge. A steady state exists, but the fluxes do not fix it. What one further fact would?
:::

::: exercise exr:pde-backward-ripple {level=3 kind=computation}
A profile of dye in a gel, on $0 \le x \le L$ with the ends held at zero, is measured as $\sin(\pi x/L) + 0.001\sin(10\pi x/L)$. It is a smooth hump with a ripple of \qty{0.1}{\%}. (a) Run the diffusion equation backwards. At what $s = Dt/L^2$ does the ripple reach the size of the main mode? (b) For $L = \qty{2}{cm}$ and $D = \qty{5e-10}{m^2/s}$, how far back is that, in hours? (c) What does this say about finding the profile of an hour ago from a measurement of the profile now?
:::

## Spreading and thermal waves

::: exercise exr:pde-daily-wave {level=2 kind=data}
The same station also records a daily wave. @fig:pde-exr-daily shows the summer of 2024 at Lincoln, from 1 June to 31 August, with the mean of each day taken away. A fit of a daily cosine gives the swings \qty{2.62}{K}, \qty{1.045}{K} and \qty{0.69}{K} at \qty{5}{cm}, \qty{10}{cm} and \qty{20}{cm}, with the peaks at 16.0, 19.0 and 20.6 hours local time. (a) Between \qty{10}{cm} and \qty{20}{cm}, find the skin depth of the daily wave from the fall of the swing and again from the lag. Find $D$ from each. (b) Do the same between \qty{5}{cm} and \qty{10}{cm}. (c) The yearly fit gave $d = \qty{4.2}{m}$. What daily skin depth does it predict? Which layer of soil agrees with it, and why might the top layer not?
:::

::: figure fig:pde-exr-daily {fig=f4-06-exr-daily width=1}
The daily wave at Lincoln in the summer of 2024, the hourly soil temperature less the mean of each day. Dots give the mean for each hour of local time at \qty{5}{cm}, \qty{10}{cm} and \qty{20}{cm}, and the curves are the fitted daily cosines. The swing shrinks and the peak comes later with depth, as in the yearly wave, but over centimetres instead of metres.
:::

::: exercise exr:pde-point-release {level=1 kind=computation}
A short pulse of heat is put into a thin copper rod at $x = 0$, with $D = \qty{1.16e-4}{m^2/s}$. (a) Use @eq:pde-kernel to show that at a fixed point $x$ the temperature is largest at the time $t^* = x^2/(2D)$. (b) Find $t^*$ at \qty{10}{cm}. (c) At \qty{1}{ms} and at \qty{1}{s}, compare the temperature at \qty{10}{cm} with the one at the centre. Does the infinite speed of @sec:pde-spreading matter in practice?
:::

::: exercise exr:pde-cold-snap {level=2 kind=computation}
Ground at \qty{5}{°C} all through has its surface held at \qty{-5}{°C} by a cold snap from $t = 0$. With $D = \qty{5e-7}{m^2/s}$ the temperature is $T = \qty{-5}{°C} + (\qty{10}{K})\,\mathrm{erf}\bigl(z/(2\sqrt{Dt})\bigr)$, drawn in @fig:pde-exr-cold-snap. (a) Check that $T$ meets the surface condition and the start. (b) Use $\mathrm{erf}(0.476936) = 0.5$ to find the depth of \qty{0}{°C} after a day, a week and four weeks. (c) How long does the frost take to reach \qty{1}{m}? (d) Why does twice the depth take four times as long?
:::

::: figure fig:pde-exr-cold-snap {fig=f4-06-exr-cold-snap width=1}
A cold snap goes down into the ground, with $D = \qty{5e-7}{m^2/s}$. The profiles after a day, a week and four weeks (accent) all start at \qty{-5}{°C} at the surface. Dots mark the depth of \qty{0}{°C}, at \qty{0.20}{m}, \qty{0.52}{m} and \qty{1.05}{m}.
:::

::: exercise exr:pde-pipe-depth {level=2 kind=computation}
Use the model of Lincoln in @fig:pde-ground-wave, with $\bar{T} = \qty{12.9}{°C}$, $A_0 = \qty{11.3}{K}$, $d = \qty{4.2}{m}$ and the surface peak on day 207. (a) At what depth does the yearly peak come three months late, and what is the swing there? (b) Find the lowest temperature at \qty{1}{m} and the day it comes. (c) Is a water pipe at \qty{1}{m} safe from frost in this model? What does the model leave out?
:::

## Grids

::: exercise exr:pde-quadratic-exact {level=1 kind=derivation}
(a) Show that the second difference of $u = ax^2 + bx + c$ is $2a$ for every $h$. (b) Show that it is also exact for $u = x^3$. (c) For $u = x^4$ at $x = 0$, find the second difference and compare its error with the term $\tfrac{1}{12}h^2u''''$ of @eq:pde-second-difference.
:::

::: exercise exr:pde-jacobi-hand {level=2 kind=computation}
A square plate has its top edge at \qty{100}{°C} and the other three at \qty{0}{°C}. Put it on a grid of four intervals, as in @fig:pde-exr-jacobi. (a) Start from \qty{0}{°C} inside and make two Jacobi sweeps by hand. (b) The mirror symmetry leaves six unknowns. Write the six equations of the five-point rule and solve them. (c) Show that the centre is at \qty{25}{°C} without solving, by the argument of @sec:pde-grids.
:::

::: figure fig:pde-exr-jacobi {fig=f4-06-exr-jacobi width=0.6}
A square plate on a grid of four intervals, with the top edge at \qty{100}{°C} and the other three at \qty{0}{°C}. The five-point rule never uses the corners (hollow). By the mirror symmetry the nine inner points carry only six values, $a$ to $f$.
:::

::: exercise exr:pde-halve-cost {level=2 kind=computation}
A steel rod \qty{10}{cm} long, with $D = \qty{4e-6}{m^2/s}$, is run for \qty{100}{s} by the explicit method at the largest stable step. (a) Find the step, the number of steps and the number of inner points for $h = \qty{1}{mm}$ and for $h = \qty{0.5}{mm}$. (b) By what factor does the work grow, and by what factor does the error of @eq:pde-second-difference fall? (c) What is the factor for a plate, and for a block?
:::

::: exercise exr:pde-stability-2d {level=3 kind=derivation}
The explicit method on a square grid uses the five-point Laplacian @eq:pde-five-point: $u_\mathrm{P}^{n+1} = u_\mathrm{P}^n + r\,(u_\mathrm{E}^n + u_\mathrm{W}^n + u_\mathrm{N}^n + u_\mathrm{S}^n - 4u_\mathrm{P}^n)$. (a) Find the factor $g$ for the checkerboard $u_{ij} = (-1)^{i+j}$, the worst shape on the grid. (b) Show that the method is stable only for $r \le 1/4$. (c) Find the largest step for heat in water, $D = \qty{1.43e-7}{m^2/s}$, on a grid of \qty{1}{mm}, and compare it with @ex:pde-grid-step.
:::

::: exercise exr:pde-wave-cfl {level=2 kind=computation}
A guitar string \qty{0.648}{m} long sounds E at \qty{329.63}{Hz}. (a) Find the wave speed $c$ from $f = c/(2L)$. (b) Put the string on a grid of 100 intervals. Find the largest step allowed by $c\,\Delta t \le h$, and the number of steps in one second. (c) How many steps make one period of the note? (d) Halve $h$. How does the step change here, and how for the heat equation?
:::

## The lab

::: exercise exr:pde-lab-edge {level=3 kind=data}
Use the result of @lab:pde-dye-spread, $\sigma^2 = \qty{1.14}{mm^2} + (\qty{2.860}{mm^2/h})\,t$. The peak $A_\mathrm{p}$ falls as $1/\sigma^2$, so the edge of @sec:pde-dye-lab is $r_\mathrm{e}^2 = 2\sigma^2\ln(\sigma_*^2/\sigma^2)$. The faint level $A_*$ fixes $\sigma_*$, which is about \qty{30}{mm} here. (a) Find the width $\sigma$ at which the edge is largest, and the largest $r_\mathrm{e}$. (b) When is that? (c) When does the edge vanish, though the dye is still there?
:::
