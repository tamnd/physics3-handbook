---
title: Exercises
---

## The opening

::: exercise exr:pde-predict-check {level=1 kind=computation}
Go back to @fig:pde-predict and to your prediction. (a) A hot spot on a copper rod, with $D = \qty{1.16e-4}{m^2/s}$, starts as a Gaussian of the width $\sigma_0 = \qty{1.0}{cm}$. Use @eq:pde-width to find its width after \qty{1.0}{s}, and the ratio of its new peak to the old one. (b) A Gaussian bump on a long string with $c = \qty{100}{m/s}$ is held still and let go. Where are the two halves after \qty{1.0}{ms}, and how high are they? (c) Which later shape in @fig:pde-predict belongs to the rod, and which to the string? Which of the two keeps the area under the bump? Was your prediction right? (d) What would it take to get shape 1, and why can shape 4 never come from the rod?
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
The brick wall of @ex:pde-wall, \qty{0.20}{m} thick with $k = \qty{0.72}{W/(m.K)}$, now has air on both sides. The room air is at \qty{20}{°C} and the outside air at \qty{5}{°C}. Each face obeys @eq:pde-robin, with $h = \qty{8}{W/(m^2.K)}$ inside and $h = \qty{25}{W/(m^2.K)}$ outside. (a) Show that the steady flux is $q = (\qty{15}{K})/R$, with $R = 1/h_\mathrm{in} + L/k + 1/h_\mathrm{out}$. (b) Find $q$ and the temperatures of the two faces. (c) Compare $q$ with the \qty{54}{W/m^2} of @ex:pde-wall, and say why it is smaller. @fig:pde-exr-wall-air draws the profile.
:::

::: figure fig:pde-exr-wall-air {fig=f4-06-exr-wall-air width=0.8}
The wall of @ex:pde-wall between room air at \qty{20}{°C} and outside air at \qty{5}{°C}, with $h = \qty{8}{W/(m^2.K)}$ inside and \qty{25}{W/(m^2.K)} outside. The profile in the wall (accent) runs from \qty{15.8}{°C} to \qty{6.36}{°C} (dots). Its tangent, continued (dashed), reaches the air temperatures (dotted) at $k/h = \qty{9.0}{cm}$ inside and \qty{2.88}{cm} outside.
:::

::: exercise exr:pde-neumann {level=2 kind=computation}
An aluminium plate \qty{10}{cm} by \qty{10}{cm} and \qty{2}{mm} thick has insulated faces. A heater feeds \qty{3}{W} into one edge, and \qty{2}{W} leaves by the opposite edge. Aluminium has $\rho = \qty{2700}{kg/m^3}$ and $c_p = \qty{900}{J/(kg.K)}$. (a) Show that the plate has no steady state. (b) At what rate does its mean temperature rise, in \unit{K/min}? (c) Now let \qty{3}{W} leave by the opposite edge. A steady state exists, but the fluxes do not fix it. What one further fact would?
:::

::: exercise exr:pde-backward-ripple {level=3 kind=computation}
A profile of dye in a gel, on $0 \le x \le L$ with the ends held at zero, is measured as $\sin(\pi x/L) + 0.001\sin(10\pi x/L)$. It is a smooth hump with a ripple of \qty{0.1}{\%}. (a) Run the diffusion equation backwards. At what $s = Dt/L^2$ does the ripple reach the size of the main mode? (b) For $L = \qty{2}{cm}$ and $D = \qty{5e-10}{m^2/s}$, how far back is that, in hours? (c) What does this say about finding the profile of an hour ago from a measurement of the profile now?
:::
