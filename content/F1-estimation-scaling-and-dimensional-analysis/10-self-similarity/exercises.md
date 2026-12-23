---
title: Exercises
---

## A problem with no scale

::: exercise exr:ssm-which-scale {level=1 kind=derivation}
Say for each problem whether it has a similarity variable, and give it if it has one. (a) A long cold copper rod, much longer than any spread of the heat, has one end held in boiling water from $t = 0$. (b) A copper rod 10 cm long has one end held in boiling water and the other end in ice. (c) The ground warms and cools with the day, a wave of heat with the period of 24 hours. (d) A drop of dye is put into the middle of a large tank of still water, far from its walls.
:::

::: exercise exr:ssm-level-times {level=1 kind=computation}
A level of a dye stands 2 mm above a layer of the dye after 3 hours. (a) When does it stand 5 mm above the layer? (b) Where does it stand after one day? (c) Another level stands 4 mm above the layer after 3 hours. Where does it stand after 12 hours?
:::

::: exercise exr:ssm-find-exponent {level=2 kind=data}
@fig:ssm-exr-exponent shows the profiles of a quantity that spreads from a point, at $t = \qty{1}{s}$, $\qty{8}{s}$ and $\qty{64}{s}$. (a) Read the half width at half height of each profile, and the height of each peak. (b) The width grows as $t^{\beta}$. Find $\beta$. (c) Find the exponent of the height. (d) Show that the area under each profile stays the same. (e) Which similarity variable makes the three profiles collapse?
:::

::: figure fig:ssm-exr-exponent {fig=f1-10-exr-exponent width=0.8}
The profiles of a made-up quantity that spreads from a point, at three times, for @exr:ssm-find-exponent. The dotted lines mark half of each peak.
:::

## Diffusion and the square root of time

::: exercise exr:ssm-gauss-solves {level=2 kind=derivation}
(a) Show by differentiation that @eq:ssm-gauss satisfies @eq:ssm-diffusion for $t > 0$. (b) Show that if $u(x, t)$ satisfies @eq:ssm-diffusion, then so does $v(x, t) = u(\lambda x, \lambda^{2} t)$ for any $\lambda > 0$. (c) A cloud reaches a width at the time $t$. Use (b) to explain why it needs the extra time $3t$ to double that width.
:::

::: exercise exr:ssm-dye-centimetre {level=1 kind=computation}
A dye has $D = \qty{4e-10}{m^2/s}$ in water. (a) How long does a drop of it take to spread to $\sigma = \qty{1}{cm}$ along one direction? (b) Oxygen in air has $D = \qty{2e-5}{m^2/s}$. How long does it take to spread to $\sigma = \qty{1}{cm}$? (c) Why does a smell cross a room in seconds?
:::

::: exercise exr:ssm-thick-steak {level=2 kind=computation}
Use the two fronts of @ex:ssm-steak. (a) A steak 2 cm thick goes into the bath. How long does its middle take to get half of the step? (b) A roast 10 cm thick goes into an oven whose air keeps its surface at the temperature of the oven. How long does its middle take to get half of the step? (c) A cook says: twice as thick, twice as long. Correct the rule.
:::

::: exercise exr:ssm-walk-numbers {level=2 kind=computation}
A small particle in water makes a random walk with $D = \qty{2e-13}{m^2/s}$. (a) Take a step of $a = \qty{1}{nm}$. Find the time $\tau$ of one step from @eq:ssm-walk-d. (b) Find the root mean square distance after one second and after one hour. (c) A microscope sees the particle move about $\qty{1}{\mu m}$ in one second. Does the walk agree?
:::

## The blast wave

::: exercise exr:ssm-front-numbers {level=1 kind=computation}
The front of the Trinity blast was at 59.0 m after 3.26 ms. Take $\gamma = 1.4$ and $\rho_0 = \qty{1.2}{kg/m^3}$. (a) Find the speed $U$ of the front from the law. (b) Find the density, the speed of the air and the pressure right behind the front. (c) How many times larger than $p_0 = \qty{1e5}{Pa}$ is that pressure?
:::

::: exercise exr:ssm-gamma-energy {level=2 kind=computation}
With $\xi_0 = 1$, the fit of @ex:ssm-trinity-energy gives 19.5 kt, and the energy goes as $\xi_0^{-5}$. (a) Use the table of @sec:ssm-blast to find the energy for $\gamma = 1.2$, 1.3, 1.4 and $5/3$. (b) Which $\gamma$ gives the yield of 24.8 kt of Selby and colleagues? Interpolate in the table. (c) Suppose that the density of the air at the site was 10 % lower than $\qty{1.2}{kg/m^3}$. How does the energy change?
:::

::: exercise exr:ssm-small-blast {level=2 kind=data}
A small charge explodes in air with $\rho_0 = \qty{1.2}{kg/m^3}$ and $\gamma = 1.4$. @fig:ssm-exr-small-blast gives made-up readings of the radius of its front. They are 0.53 m at 0.1 ms, 0.70 m at 0.2 ms, 1.00 m at 0.5 ms and 1.33 m at 1.0 ms. (a) Find the exponent from the first and the last point. (b) Fit @eq:ssm-blast with the exponent $\frac{2}{5}$, and find $E$ in kilograms of TNT, with $\qty{4.184}{MJ}$ for each kilogram. (c) Find the pressure right behind the front at each point, with $p_0 = \qty{1e5}{Pa}$. Which points can test the law?
:::

::: figure fig:ssm-exr-small-blast {fig=f1-10-exr-small-blast width=0.7}
Made-up radii of the front of a small explosion in air against the time, on log-log axes, for @exr:ssm-small-blast.
:::

::: exercise exr:ssm-energy-shell {level=3 kind=derivation}
Take a cruder model of the blast. All the air that the front has swept up moves with the front, in a thin shell of radius $R$ and speed $U = \mathrm{d}R/\mathrm{d}t$. The energy $E$ is the kinetic energy of the shell only. (a) Write $E$ in terms of $\rho_0$, $R$ and $U$. (b) Try $R = K t^{\beta}$ and find $\beta$ and $K$. (c) Write $K$ as a number times $(E/\rho_0)^{1/5}$, and compare the number with $\xi_0 = 1.033$. Why is it different?
:::

## Rising liquids and spreading drops

::: exercise exr:ssm-strip-time {level=1 kind=computation}
The wet front in a strip of filter paper is 2 cm above the water after 30 s. (a) Use @eq:ssm-washburn to find when it is 4 cm and when it is 6 cm above the water. (b) The height of Jurin of this paper is 15 cm. Which of your two times is more reliable, and is the true time longer or shorter than the time of the root law?
:::

::: exercise exr:ssm-tanner-wait {level=1 kind=computation}
A drop of silicone oil on glass has a radius of 3.0 mm after 10 minutes. (a) Use @eq:ssm-tanner to find when its radius is 4.0 mm. (b) What was its radius after 1 minute? (c) By what factor must the time grow for the radius to double?
:::

::: exercise exr:ssm-tube-data {level=2 kind=data}
@fig:ssm-exr-tube gives made-up readings of water that rises in a clean glass tube, in the first half second. (a) Find the slope of $h^{2}$ against $t$ in square metres per second. (b) Use @eq:ssm-washburn with $\gamma_\mathrm{s} = \qty{0.072}{N/m}$, $\mu = \qty{1.0e-3}{Pa.s}$ and $\theta = 0$ to find the inner radius of the tube. (c) Find the height of Jurin and $\tau_\text{J}$ of this tube. (d) Are the readings inside the window of the root law?
:::

::: figure fig:ssm-exr-tube {fig=f1-10-exr-tube width=0.6}
Made-up readings of the height of water in a clean glass tube, plotted as $h^{2}$ against the time, for @exr:ssm-tube-data.
:::

::: exercise exr:ssm-drop-data {level=2 kind=data}
@fig:ssm-exr-drop gives made-up readings of the radius of a drop of silicone oil of $\qty{2}{mm^3}$ on glass. (a) Use the first and the last point to find the exponent $n$ of $R \propto t^{n}$. (b) Compare it with @eq:ssm-tanner. (c) By @sec:ssm-rising-liquids, $R^{10}$ is proportional to $V^{3} t$. Find the radius of a drop of $\qty{1}{mm^3}$ of the same oil after 1000 s, and compare it with @fig:ssm-tanner.
:::

::: figure fig:ssm-exr-drop {fig=f1-10-exr-drop width=0.6}
Made-up readings of the radius of a spreading drop of silicone oil against the time, on log axes, for @exr:ssm-drop-data.
:::

::: exercise exr:ssm-chromatography {level=1 kind=context}
In paper chromatography, a strip of paper stands with its end in a solvent. The solvent rises up the strip and carries the parts of a dot of ink with it, each at its own rate. A solvent front reaches 2 cm in 1 minute. (a) If the root law holds, when does it reach 10 cm? (b) Why do the instructions of such a test often say to stop at about 10 cm, and not wait for the front to stop?
:::

## Where self-similarity ends

::: exercise exr:ssm-blast-window {level=2 kind=estimation}
A charge of 1 kg of TNT, which releases $\qty{4.2e6}{J}$, goes off in air with $\rho_0 = \qty{1.2}{kg/m^3}$ and $p_0 = \qty{1e5}{Pa}$. (a) Find the radius of the ball of air whose mass equals the mass of the charge. (b) Find $R_0$ of @eq:ssm-r0. (c) Take the window of the strong blast as the range from (a) to $R_0/2$. Find the factor between its ends, and compare it with the factor of about 40 for Trinity. (d) Use @eq:ssm-blast with $\xi_0 = 1.033$ to find the times of the two ends. What does a camera need to film this window?
:::

::: exercise exr:ssm-guderley-data {level=2 kind=data}
@fig:ssm-exr-guderley gives made-up radii of a shock that runs inward through a ball of gas. They are plotted against the time $t_\text{c} - t$ that is left before the shock reaches the centre. (a) Find the exponent $\beta$ of @eq:ssm-guderley from the points at $\qty{1}{\mu s}$ and at $\qty{50}{\mu s}$. (b) Compare it with 0.717. (c) Show that the speed of the front is $\beta R/(t_\text{c} - t)$, and find it at $\qty{10}{\mu s}$. (d) The speed grows without a limit as $R$ goes to zero. Show that it grows as $R^{1 - 1/\beta}$.
:::

::: figure fig:ssm-exr-guderley {fig=f1-10-exr-guderley width=0.6}
Made-up radii of a shock that runs inward, against the time before it reaches the centre, on log axes, for @exr:ssm-guderley-data.
:::

::: exercise exr:ssm-rise-full {level=3 kind=derivation}
The flow of Poiseuille gives $(8 \mu h/r_\text{t}^{2})\, \mathrm{d}h/\mathrm{d}t = \Delta p - w h$ for a column that also has a weight. (a) Write it with $x = h/h_\text{J}$ and $s = t/\tau_\text{J}$, with $h_\text{J}$ and $\tau_\text{J}$ of @eq:ssm-jurin and @eq:ssm-tau-jurin. Show that it becomes $x\, \mathrm{d}x/\mathrm{d}s = 1 - x$. (b) Separate the variables and integrate from $x = 0$ at $s = 0$ to find @eq:ssm-rise-full. (c) Expand the logarithm for small $x$ and find @eq:ssm-washburn again. (d) Find the time, in units of $\tau_\text{J}$, for the column to reach 90 % and 99 % of $h_\text{J}$.
:::
