---
title: The diffusion time
---

The heat that crosses the surface of a steak does not reach the centre at once. It warms the outer layer first, and that layer passes part of it on. In this section we follow this slow spread with an energy balance. It gives an equation for the temperature inside food and a single number for each material. It also gives a time that grows as the square of the size.

## The energy balance of a thin slab

Take a slab of food that is wide compared with its thickness, so that heat flows only across it, along $x$. Cut out a thin layer between $x$ and $x + \Delta x$, of area $A$ (@fig:cok-slab-balance). Heat enters it through one face and leaves through the other. What is left over warms the layer.

::: figure fig:cok-slab-balance {fig=b1-06-slab-balance width=0.7}
A thin layer of a slab, between $x$ and $x + \Delta x$, of area $A$. The flux $q(x)$ enters through the left face and $q(x + \Delta x)$ leaves through the right face. The difference stays in the layer and warms it.
:::

::: derivation der:cok-heat-equation (The heat equation)
The layer has the mass $\rho A\,\Delta x$. In the time $\Delta t$ its temperature rises by $\Delta T$, which by @eq:cok-heat takes $\rho A\,\Delta x\,c_p\,\Delta T$. The energy comes from the two faces, $\bigl(q(x) - q(x + \Delta x)\bigr)A\,\Delta t$. Set the two equal and divide by $A\,\Delta x\,\Delta t$:
$$ \rho c_p\,\frac{\Delta T}{\Delta t} = -\frac{q(x + \Delta x) - q(x)}{\Delta x} . $$
In the limit of a thin layer and a short time, the two ratios become derivatives. The temperature depends on $x$ and $t$, so we write them as partial derivatives:
$$ \rho c_p\,\frac{\partial T}{\partial t} = -\frac{\partial q}{\partial x} . $$
Fourier's law along $x$ is $q = -k\,\partial T/\partial x$ (@eq:grd-fourier). With a constant $k$,
$$ \frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2} , $$ {#eq:cok-heat-equation}
$$ D = \frac{k}{\rho c_p} . $$ {#eq:cok-diffusivity}
:::

@eq:cok-heat-equation is the *heat equation* in one dimension. It says that a layer warms when its neighbours are on average warmer than it is. Then the curve of $T$ against $x$ bends upward. The number $D$ is the **thermal diffusivity**. Its unit is $\unit{W/(m K)}$ over $\unit{kg/m^3}$ times $\unit{J/(kg K)}$, which is $\unit{m^2/s}$. The equation holds when $k$, $\rho$ and $c_p$ do not change with the temperature or the place. It also needs that no heat is made inside the food and that nothing flows. In a soup the liquid moves and carries the heat, and the equation of a solid does not apply.

A material with a large $D$ passes heat on fast and needs little to warm. A large $k$ makes $D$ large, and a large $\rho c_p$, the heat capacity of a unit volume, makes it small.

::: example ex:cok-water-d (The thermal diffusivity of water)
Find $D$ for water at $\qty{20}{°C}$ and at $\qty{60}{°C}$. The data set `water-properties` gives, at the pressure of one atmosphere [@lemmon2026]: at $\qty{20}{°C}$, $k = \qty{0.59801}{W/(m K)}$, $\rho = \qty{998.21}{kg/m^3}$ and $c_p = \qty{4184.1}{J/(kg K)}$; at $\qty{60}{°C}$, $k = \qty{0.65100}{W/(m K)}$, $\rho = \qty{983.20}{kg/m^3}$ and $c_p = \qty{4185.0}{J/(kg K)}$.

*Estimate.* $0.6/(1000 \times 4000) = \qty{1.5e-7}{m^2/s}$.

*Solution.* By @eq:cok-diffusivity, at $\qty{20}{°C}$,
$$ D = \frac{\qty{0.59801}{W/(m K)}}{\qty{998.21}{kg/m^3} \times \qty{4184.1}{J/(kg K)}} = \qty{1.432e-7}{m^2/s} , $$
and at $\qty{60}{°C}$, $D = 0.65100/(983.20 \times 4185.0)\ \unit{m^2/s} = \qty{1.582e-7}{m^2/s}$.

*Check.* The unit is $\unit{m^2/s}$, as found above. From $\qty{20}{°C}$ to $\qty{60}{°C}$ the conductivity rises by 9 percent while $\rho c_p$ hardly changes, so $D$ rises by about 10 percent. Food, mostly water, has $D$ near $\qty{1.4e-7}{m^2/s}$.
:::

## The square law

The heat equation holds only one number of the material, $D$, in $\unit{m^2/s}$. A piece of food brings one length, its thickness $L$. From $D$ and $L$ there is only one way to make a time, $L^2/D$. So every time in the problem, the time to warm the centre by a given part of the step, is a pure number times
$$ t \sim \frac{L^2}{D} . $$ {#eq:cok-diffusion-time}
We call $L^2/D$ the **diffusion time**. F1 met this law as an estimate of the time to cool a body (@eq:scl-cooling). For a steak of $\qty{2}{cm}$ with $D = \qty{1.4e-7}{m^2/s}$, $L^2/D = \qty{2860}{s}$, about 48 minutes. The true time is a part of this, which the next subsection finds.

The units only say that a pure number is missing. A change of scale shows the law in the equation itself. Suppose that $T(x, t)$ solves @eq:cok-heat-equation. Make a new temperature field $T_s(x, t) = T(x/s, t/s^2)$ with a number $s > 0$. It describes the same heating on a body $s$ times as thick, watched $s^2$ times as slowly. By the chain rule, each derivative in $t$ brings a factor $1/s^2$, and each derivative in $x$ brings $1/s$. So both sides of @eq:cok-heat-equation get the same factor $1/s^2$, and $T_s$ solves it too. A slab twice as thick, from the same start with the same faces, passes through the same temperatures, but four times as slowly. This answers the first question of the Predict box. If a small egg takes 5 minutes, an egg twice as wide takes 20.

## A slab heated from both faces

A steak in a water bath is a slab of thickness $L$. It starts at $T_0$ everywhere, and from $t = 0$ the water holds both faces at $T_\mathrm{s}$. Write $\theta = (T - T_\mathrm{s})/(T_0 - T_\mathrm{s})$ for the part of the step still to come, 1 at the start and 0 at the end. With $x$ measured from the centre, the solution of @eq:cok-heat-equation is the series
$$ \theta = \sum_{n=0}^{\infty} \frac{4\,(-1)^n}{(2n+1)\pi}\,\cos\frac{(2n+1)\pi x}{L}\,e^{-(2n+1)^2\pi^2 Dt/L^2} . $$ {#eq:cok-slab-series}
We state it without proof; it comes from the separation of variables (math3:N9). Each term solves @eq:cok-heat-equation and is zero at the faces, $x = \pm L/2$, and at $t = 0$ the terms add up to 1 inside the slab. @fig:cok-slab-profiles shows $\theta$ at five times.

::: figure fig:cok-slab-profiles {fig=b1-06-slab-profiles width=0.8 interactive=cok-slab}
The temperature in a slab whose two faces are held at $T_\mathrm{s}$ from $t = 0$, at five times, from @eq:cok-slab-series. The axis across is the place from one face to the other, in units of $L$. The step reaches the centre last, and the curves become arches of the cosine. In the moving figure, sliders set the thickness of the steak of @ex:cok-steak and the time. The temperature across the slab and at the centre changes, with the time at which the centre reaches $\qty{55}{°C}$ (dashed line).
:::

The higher terms die out fast, because their rates grow as $(2n+1)^2$. Once the centre has warmed a little, only the first term is left. At the centre, $x = 0$, it gives $\theta_\mathrm{c} = (4/\pi)\,e^{-\pi^2 Dt/L^2}$. Solve for the time at which the centre reaches $T_\mathrm{c}$:
$$ t = \frac{L^2}{\pi^2 D}\,\ln\!\left(\frac{4}{\pi}\,\frac{T_\mathrm{s} - T_0}{T_\mathrm{s} - T_\mathrm{c}}\right) . $$ {#eq:cok-slab-time}
This form holds when $\theta_\mathrm{c}$ is below about 0.8. The second term is then less than 1 percent of the first. It needs a uniform start, both faces held at the same fixed temperature, and a constant $D$.

::: example ex:cok-steak (A steak in a water bath)
A steak $\qty{2.0}{cm}$ thick comes from the fridge at $\qty{5}{°C}$ into a water bath at $\qty{60}{°C}$. When does its centre reach $\qty{55}{°C}$? Take $D = \qty{1.4e-7}{m^2/s}$, a model value near that of water. How long does a steak $\qty{4.0}{cm}$ thick take?

*Estimate.* $L^2/(\pi^2 D) \approx 4 \times 10^{-4}/(10 \times 1.4 \times 10^{-7})\ \unit{s} \approx \qty{290}{s}$. The logarithm of $1.3 \times 11 \approx 14$ is between 2 and 3, so about 12 minutes.

*Solution.* The ratio is $(60 - 5)/(60 - 55) = 11$. By @eq:cok-slab-time,
$$ t = \frac{(\qty{0.020}{m})^2}{\pi^2 \times \qty{1.4e-7}{m^2/s}}\,\ln\!\left(\frac{4}{\pi} \times 11\right) = \qty{289.5}{s} \times 2.640 = \qty{764}{s} , $$
about $\qty{12.7}{min}$. The thick steak has twice $L$, so by the square law it takes four times as long, $\qty{3060}{s}$ or $\qty{51}{min}$.

*Check.* $\theta_\mathrm{c} = 5/55 = 0.09$ is well below 0.8, so the first term is enough. The units of $L^2/D$ are seconds.
:::

## A step at the surface

Early on, the centre of a thick piece has not yet felt the heat. The heated layer near each face then does not know how thick the piece is. So we can treat the food as a half space, a body that fills $x > 0$. It is at $T_0$ until its face $x = 0$ is held at $T_\mathrm{s}$ from $t = 0$. With $\theta$ as before, the solution of @eq:cok-heat-equation is
$$ \theta = \operatorname{erf}\frac{x}{2\sqrt{Dt}} , $$ {#eq:cok-erf}
where $\operatorname{erf}$ is the error function, $\operatorname{erf} z = (2/\sqrt{\pi})\int_0^z e^{-u^2}\,\mathrm{d}u$. It rises from 0 at $z = 0$ to near 1 above $z = 2$. We state @eq:cok-erf without proof (math3:N9). The change of scale of the square law explains its form. A problem with no length of its own has a solution that depends on $x$ and $t$ only through $x/\sqrt{Dt}$.

@fig:cok-collapse shows the result. Half of the step has arrived where $\operatorname{erf} z = 0.5$, at $z = 0.477$, so at the depth $x = 0.954\sqrt{Dt}$. With $D = \qty{1.4e-7}{m^2/s}$, this depth is $\qty{2.8}{mm}$ after a minute, $\qty{8.7}{mm}$ after ten minutes and $\qty{21}{mm}$ after an hour. To go three times as far in, the heat needs nine times as long. That is why a thin slice fries in a minute while a roast needs hours.

::: figure fig:cok-collapse {fig=b1-06-collapse width=1}
(a) The temperature near a face held at $T_\mathrm{s}$ from $t = 0$, at five times from $\qty{1}{min}$ to $\qty{60}{min}$, from @eq:cok-erf with $D = \qty{1.4e-7}{m^2/s}$. (b) The same values, as dots, against $x/\sqrt{Dt}$ fall onto one curve.
:::

## The turkey data

Is the square law true of real cooking? The data set `usda-roasting` holds the roasting times of whole turkeys at $\qty{163}{°C}$ ($\qty{325}{°F}$). They come from a food safety leaflet of the US Department of Agriculture [@usda2019turkey]. Each row gives a range of mass and a range of time, and we use the middle of each.

A turkey is not a slab, but turkeys of different sizes have about the same shape. For similar shapes the mass grows as $L^3$, so $L \propto m^{1/3}$, and the square law becomes
$$ t \propto L^2 \propto m^{2/3} . $$ {#eq:cok-mass-law}
On logarithmic axes this is a straight line of slope $2/3$. @fig:cok-turkey shows the five rows of whole turkeys without stuffing. A least squares fit of $\ln t$ against $\ln m$ gives the slope $0.68 \pm 0.05$ and $t = \qty{1.04}{h} \times (m/\unit{kg})^{0.68}$.

::: figure fig:cok-turkey {fig=b1-06-turkey width=0.8}
The roasting time of a whole turkey without stuffing at $\qty{163}{°C}$ against its mass, on logarithmic axes. The dots are the middles of the five rows of the USDA table, from 8 to 24 pounds, or $\qty{3.6}{kg}$ to $\qty{10.9}{kg}$ [@usda2019turkey]. The line is the least squares fit, of slope 0.68; the dashed line has the slope $2/3$ of @eq:cok-mass-law.
:::

The slope agrees with $2/3$ within its uncertainty. A turkey twice as heavy needs $2^{2/3} = 1.59$ times as long, not twice as long. The agreement is better than the model has a right to expect. An oven does not hold the surface at a fixed temperature; hot air brings the heat in slowly through a thin layer at the surface. A turkey has bones, skin and a hollow inside, and the table rounds its times to quarter hours. The times are a guide, and the leaflet asks the cook to check the end with a thermometer.

::: check chk:cok-diffusion
1. Show that $k/(\rho c_p)$ has the unit $\unit{m^2/s}$.
2. A slab $\qty{3.0}{cm}$ thick takes $\qty{20}{min}$ to cook in a water bath. How long does a slab $\qty{1.5}{cm}$ thick take, from the same start in the same bath?
3. By @eq:cok-mass-law, how much longer does a turkey of $\qty{9}{kg}$ need than one of $\qty{6}{kg}$?
:::
