---
title: Solutions
---

## Check yourself

::: answer chk:cok-ready
1. $q = k\,\Delta T/d = \qty{0.80}{W/(m K)} \times \qty{10}{K}/\qty{0.20}{m} = \qty{40}{W/m^2}$.
2. $e^{-t/\tau} = 0.1$ gives $t = \tau\ln 10 = 2.30\,\tau$.
3. $\ln 8 = 2.079$ and $e^{-2} = 0.1353$.
4. $E = \qty{2000}{W} \times \qty{90}{s} = \qty{1.8e5}{J} = \qty{180}{kJ}$.
5. $R = \bigl(3 \times \qty{0.060}{kg}/(4\pi \times \qty{1000}{kg/m^3})\bigr)^{1/3} = \qty{0.0243}{m} = \qty{2.43}{cm}$.
:::

::: answer chk:cok-heat-flow
1. By @eq:cok-flux, $T_1 - T_2 = qd/k = \qty{5.0e4}{W/m^2} \times \qty{0.0020}{m}/\qty{401}{W/(m K)} = \qty{0.25}{K}$.
2. Air conducts 23 times worse than water. A crust full of air has a small $k$. For the same difference of temperature it lets a small flux through, and the inside warms slowly.
3. $c_p = 0.79 \times \qty{4184}{J/(kg K)} + 0.21 \times \qty{1700}{J/(kg K)} = \qty{3660}{J/(kg K)}$.
:::

::: answer chk:cok-diffusion
1. $\unit{W/(m K)}$ divided by $\unit{kg/m^3} \times \unit{J/(kg K)} = \unit{J/(m^3 K)}$ gives $\unit{W\,m^2/J}$, and $\unit{W/J} = \unit{1/s}$, so the unit is $\unit{m^2/s}$.
2. Half the thickness needs a quarter of the time: $\qty{5}{min}$.
3. $(9/6)^{2/3} = 1.31$, so 31 percent longer.
:::

::: answer chk:cok-egg
1. $\tau \propto R^2 \propto m^{2/3}$, so $\tau = \qty{398}{s} \times 0.5^{2/3} = \qty{251}{s}$.
2. $t = \qty{398.4}{s} \times \ln(2 \times 96/30) = \qty{398.4}{s} \times 1.856 = \qty{740}{s}$, about $\qty{12.3}{min}$. This is more than $\tau$, so the first term is enough.
3. The start enters @eq:cok-egg-time only through the logarithm. From $\qty{4}{°C}$ to $\qty{20}{°C}$ the logarithm falls by $\ln(96/80) = 0.18$, which saves about $0.18\,\tau = \qty{73}{s}$ for any target. The same saving is a larger part of a short time.
:::

::: answer chk:cok-surface
1. $\mathrm{Bi} = \qty{40}{W/(m^2 K)} \times \qty{0.0243}{m}/\qty{0.6}{W/(m K)} = 1.6$. Neither step is small, so both set the pace. The ratio $\pi^2/(3\,\mathrm{Bi}) = 2.1$ of @exr:cok-two-times makes the surface the slower of the two. The model of @sec:cok-egg, with the surface held at the temperature of the air, would give too short a time.
2. By @eq:cok-lumped-tau for a sphere, $\tau = \rho c_p R/(3h)$ grows as $R$, so $\tau = 2 \times \qty{610}{s} = \qty{1220}{s}$.
3. Both have a large $h$, 1500 and $\qty{10000}{W/(m^2 K)}$, so both have a large Biot number. In both the surface is soon near $\qty{100}{°C}$, and the conduction inside sets the time.
:::

::: answer chk:cok-microwave
1. $\lambda = \const[4]{c}/\qty{9.15e8}{Hz} = \qty{0.328}{m} = \qty{32.8}{cm}$.
2. In ice the molecules are held in a crystal and can hardly turn, so $\varepsilon''$ is three to four orders of magnitude smaller than in water. By @eq:cok-dielectric the same field gives far less power.
3. $v = 2 \times \qty{0.064}{m} \times \qty{2.45e9}{Hz} = \qty{3.14e8}{m/s}$.
:::

## Problems

::: answer exr:cok-glass-dish
(a) Glass $\qty{4200}{W/m^2}$, steel $\qty{2.2e5}{W/m^2}$. (b) $\qty{0.28}{K}$. (c) By the factor 53.
:::

::: solution exr:cok-glass-dish
(a) By @eq:cok-flux, $q = \qty{1.4}{W/(m K)} \times \qty{15}{K}/\qty{0.0050}{m} = \qty{4200}{W/m^2}$ for the glass, and $q = \qty{14.9}{W/(m K)} \times \qty{15}{K}/\qty{0.0010}{m} = \qty{2.2e5}{W/m^2}$ for the steel.

(b) $\Delta T = qd/k = \qty{4200}{W/m^2} \times \qty{0.0010}{m}/\qty{14.9}{W/(m K)} = \qty{0.28}{K}$.

(c) The flux goes as $k/d$. The ratio is $(14.9/0.0010)/(1.4/0.0050) = 14900/280 = 53$.
:::

::: answer exr:cok-clad-pan
(a) See the solution. (b) $\qty{13.9}{K}$, of which the steel takes $\qty{12.8}{K}$. (c) It spreads the heat sideways and evens out the hot spots.
:::

::: solution exr:cok-clad-pan
(a) By @eq:cok-flux, the difference across each layer is $\Delta T_1 = qd_1/k_1$ and $\Delta T_2 = qd_2/k_2$. The two differences add, so the whole difference is $q\,(d_1/k_1 + d_2/k_2)$.

(b) $\Delta T_1 = \qty{6.37e4}{W/m^2} \times \qty{0.0040}{m}/\qty{237}{W/(m K)} = \qty{1.08}{K}$ and $\Delta T_2 = \qty{6.37e4}{W/m^2} \times \qty{0.0030}{m}/\qty{14.9}{W/(m K)} = \qty{12.8}{K}$. The sum is $\qty{13.9}{K}$. The steel takes most of it, although it is the thinner layer.

(c) A flame heats only a ring under the pan. Heat in the aluminium also flows sideways. The large $k$ lets it spread from the ring to the whole bottom with a small difference of temperature. The food then sees an even bottom with no hot ring.
:::

::: answer exr:cok-kettle
(a) $\qty{5.02e5}{J}$. (b) $\qty{251}{s}$, about $\qty{4.2}{min}$. (c) Into the kettle itself, the air around it and the steam.
:::

::: solution exr:cok-kettle
(a) By @eq:cok-heat, $Q = \qty{1.5}{kg} \times \qty{4184}{J/(kg K)} \times \qty{80}{K} = \qty{5.02e5}{J}$. The value of $c_p$ changes by less than 1 percent between $\qty{20}{°C}$ and $\qty{100}{°C}$.

(b) $t = Q/P = \qty{5.02e5}{J}/\qty{2000}{W} = \qty{251}{s}$.

(c) The extra $\qty{25}{s}$ supply $\qty{50}{kJ}$. It warms the body and the element of the kettle, leaves through its walls to the air, and leaves with the first steam.
:::

::: answer exr:cok-potato-chicken
(a) Potato $\qty{3660}{J/(kg K)}$, chicken $\qty{3510}{J/(kg K)}$. (b) $\qty{64.1}{kJ}$ and $\qty{61.5}{kJ}$. (c) No; the time is set by diffusion.
:::

::: solution exr:cok-potato-chicken
(a) By @eq:cok-mix, $c_p = 0.79 \times 4184 + 0.21 \times 1700 = \qty{3660}{J/(kg K)}$ for the potato and $c_p = 0.73 \times 4184 + 0.27 \times 1700 = \qty{3510}{J/(kg K)}$ for the chicken.

(b) By @eq:cok-heat with $\Delta T = \qty{70}{K}$, $Q = \qty{0.25}{kg} \times \qty{3662}{J/(kg K)} \times \qty{70}{K} = \qty{64.1}{kJ}$ for the potato and $Q = \qty{0.25}{kg} \times \qty{3513}{J/(kg K)} \times \qty{70}{K} = \qty{61.5}{kJ}$ for the chicken.

(c) Not by itself. An oven supplies either energy in well under a minute. The time is set by how fast heat moves from the surface to the centre. That speed depends on the size and the diffusivity (@sec:cok-diffusion).
:::

::: answer exr:cok-beef-d
(a) $\qty{1.22e-7}{m^2/s}$. (b) 15 percent less than water. (c) The time grows by the factor 1.14, to about $\qty{14.6}{min}$.
:::

::: solution exr:cok-beef-d
(a) $D = \qty{0.45}{W/(m K)}/(\qty{1050}{kg/m^3} \times \qty{3500}{J/(kg K)}) = \qty{1.224e-7}{m^2/s}$.

(b) $1.224/1.43 = 0.86$, so beef has about 15 percent less than water at $\qty{20}{°C}$.

(c) By @eq:cok-slab-time the time is in proportion to $1/D$. The factor is $1.4/1.224 = 1.144$, and $\qty{764}{s} \times 1.144 = \qty{874}{s}$, about $\qty{14.6}{min}$.
:::

::: answer exr:cok-thin-steak
(a) $\qty{191}{s}$, about $\qty{3.2}{min}$. (b) A quarter of $\qty{764}{s}$. (c) Yes.
:::

::: solution exr:cok-thin-steak
(a) $L^2/(\pi^2 D) = (\qty{0.010}{m})^2/(\pi^2 \times \qty{1.4e-7}{m^2/s}) = \qty{72.4}{s}$, and the logarithm is $\ln(4 \times 11/\pi) = 2.640$, so $t = \qty{191}{s}$.

(b) Half the thickness needs a quarter of the time: $\qty{764}{s}/4 = \qty{191}{s}$.

(c) The centre reaches the same $\theta_\mathrm{c} = 5/55 = 0.09$ as in @ex:cok-steak, well below 0.8, so the first term is enough.
:::

::: answer exr:cok-frying
(a) $\qty{3.9}{mm}$. (b) $\qty{785}{s}$, about $\qty{13}{min}$. (c) See the solution.
:::

::: solution exr:cok-frying
(a) Half of the step is at $x = 0.954\sqrt{Dt} = 0.954 \times \sqrt{\qty{1.4e-7}{m^2/s} \times \qty{120}{s}} = \qty{3.9}{mm}$.

(b) $t = (x/0.954)^2/D = (\qty{0.010}{m}/0.954)^2/\qty{1.4e-7}{m^2/s} = \qty{785}{s}$, about $\qty{13}{min}$.

(c) In a few minutes the heat reaches only a few millimetres. Turning the steak heats it from both faces, so each face must reach only half of the thickness, which takes a quarter of the time. The surface of a steak in a hot pan browns and then burns long before the heat reaches the centre of a thick piece. A gentler heat from all sides, such as an oven, lets the inside catch up without burning the outside.
:::

::: answer exr:cok-turkey-predict
(a) $\qty{3.9}{h}$. (b) $\qty{2.2}{h}$. (c) It lies outside the range of the data.
:::

::: solution exr:cok-turkey-predict
(a) $t = \qty{1.04}{h} \times 7.0^{0.68} = \qty{1.04}{h} \times 3.76 = \qty{3.9}{h}$.

(b) $t = \qty{1.04}{h} \times 3.0^{0.68} = \qty{1.04}{h} \times 2.11 = \qty{2.2}{h}$.

(c) The rows of the table run from 8 pounds, $\qty{3.6}{kg}$, to 24 pounds, $\qty{10.9}{kg}$. A mass of $\qty{7.0}{kg}$ lies inside this range, so (a) is an interpolation. A mass of $\qty{3.0}{kg}$ lies outside it, and the fit has not been tested there. In the kitchen, check the inside of the bird with a food thermometer, as the leaflet asks.
:::

::: answer exr:cok-quail-egg
(a) $\qty{121}{s}$. (b) $\qty{308}{s}$, about $\qty{5.1}{min}$. (c) $\qty{16.9}{min} \times (1/6)^{2/3} = \qty{5.1}{min}$.
:::

::: solution exr:cok-quail-egg
(a) $\tau \propto R^2 \propto m^{2/3}$, so $\tau = \qty{398.4}{s} \times (10/60)^{2/3} = \qty{398.4}{s} \times 0.3029 = \qty{121}{s}$.

(b) By @eq:cok-egg-time, $t = \qty{120.7}{s} \times \ln 12.8 = \qty{120.7}{s} \times 2.549 = \qty{308}{s}$. This is more than $\tau$, so the first term is enough.

(c) The logarithm is the same as for the egg of $\qty{60}{g}$, so the time scales as $m^{2/3}$: $\qty{16.93}{min} \times 0.3029 = \qty{5.13}{min}$, the same answer.
:::

::: answer exr:cok-ostrich-egg
(a) About $\qty{2.3}{h}$. (b) Too short, by a few percent.
:::

::: solution exr:cok-ostrich-egg
(a) The mass ratio is $1400/60 = 23.3$, and $(1400/60)^{2/3} = 8.17$. So $t = \qty{16.93}{min} \times 8.17 = \qty{138}{min}$, about $\qty{2.3}{h}$.

(b) The radius of the model ostrich egg is $\qty{2.43}{cm} \times (1400/60)^{1/3} = \qty{6.9}{cm}$. The shell is a layer that the heat must also cross. If it passed heat about as well as the egg, it would act like an egg $\qty{2}{mm}$ larger in radius. The time would then grow by $(7.1/6.9)^2 = 1.06$. So the model time is too short, by a few percent.
:::

::: answer exr:cok-pressure-cooker
(a) $\qty{754}{s}$, about $\qty{12.6}{min}$. (b) Against $\qty{16.9}{min}$ at sea level and $\qty{24.2}{min}$ on Fansipan. (c) The time depends on $\ln\bigl(1/(T_\mathrm{w} - T_\mathrm{c})\bigr)$.
:::

::: solution exr:cok-pressure-cooker
(a) By @eq:cok-egg-time, $t = \qty{398.4}{s} \times \ln\bigl(2 \times 116/35\bigr) = \qty{398.4}{s} \times 1.8914 = \qty{754}{s}$.

(b) The cooker saves $\qty{4.4}{min}$ against sea level, while Fansipan costs $\qty{7.2}{min}$.

(c) The logarithm grows without limit as $T_\mathrm{w}$ comes down to $T_\mathrm{c} = \qty{85}{°C}$. At $\qty{89.5}{°C}$ the water is only $\qty{4.5}{K}$ above the target, and a small change of $T_\mathrm{w}$ changes the logarithm by much. Far above the target, at $\qty{120}{°C}$, the same change of $T_\mathrm{w}$ changes the logarithm much less.
:::

::: answer exr:cok-sphere-mode
(a) See the solution. (b) $\beta = \pi/R$. (c) $e^{-6} = 0.0025$ at $t = 2\tau$.
:::

::: hint exr:cok-sphere-mode
(a) Put $T - T_\mathrm{w} \propto u/r$ into the equation and expand $\partial(u/r)/\partial r$ with the product rule; the terms in $\partial u/\partial r$ cancel. (b) $\sin(\beta R) = 0$, and the first zero of the sine is at $\pi$. (c) The term $n$ has $\beta = n\pi/R$, so it decays at the rate $D\beta^2 = n^2/\tau$.
:::

::: solution exr:cok-sphere-mode
(a) For any function $u(r, t)$ with $T - T_\mathrm{w} \propto u/r$, the product rule gives $\frac{1}{r^2}\frac{\partial}{\partial r}\bigl(r^2\frac{\partial (u/r)}{\partial r}\bigr) = \frac{1}{r}\frac{\partial^2 u}{\partial r^2}$. So the equation of the sphere becomes $\partial u/\partial t = D\,\partial^2 u/\partial r^2$, the heat equation of a slab. Now $u = r\theta_1 = (\sin(\beta r)/\beta)\,e^{-D\beta^2 t}$ has $\partial u/\partial t = -D\beta^2 u$ and $\partial^2 u/\partial r^2 = -\beta^2 u$, so it solves this equation. Hence $\theta_1$ solves the equation of the sphere.

(b) $\sin(\beta R) = 0$ with no zero for $0 < r < R$ needs $\beta R = \pi$, so $\beta = \pi/R$. Then $D\beta^2 = \pi^2 D/R^2 = 1/\tau$, and $\theta_1 = \dfrac{\sin(\pi r/R)}{\pi r/R}\,e^{-t/\tau}$. This is the term $n = 1$ of @eq:cok-sphere-series, apart from the factor 2 that the start at a uniform temperature fixes.

(c) The term $n = 2$ has $\beta = 2\pi/R$, so its rate is $4/\tau$. Against the first term it falls by $e^{-4t/\tau}/e^{-t/\tau} = e^{-3t/\tau}$. At $t = 2\tau$ the factor is $e^{-6} = 0.0025$.
:::

::: answer exr:cok-potato-oven
(a) $\mathrm{Bi} = 1.0$. (b) $\mathrm{Bi} = 75$. (c) In boiling water. In the oven both steps set the pace.
:::

::: solution exr:cok-potato-oven
(a) By @eq:cok-biot, $\mathrm{Bi} = \qty{20}{W/(m^2 K)} \times \qty{0.030}{m}/\qty{0.6}{W/(m K)} = 1.0$.

(b) $\mathrm{Bi} = \qty{1500}{W/(m^2 K)} \times \qty{0.030}{m}/\qty{0.6}{W/(m K)} = 75$.

(c) The model of @sec:cok-egg holds the surface at the temperature of the fluid, so it needs a large $\mathrm{Bi}$. It holds in boiling water. In the oven $\mathrm{Bi}$ is near 1: the surface and the inside resist the flow about equally, and neither the model of @sec:cok-egg nor the lumped model of @eq:cok-lumped-tau is enough by itself.
:::

::: answer exr:cok-grape
(a) $\mathrm{Bi} = 0.13$, $\tau = \qty{1542}{s}$, and $t = \qty{1931}{s}$, about 32 minutes. (b) $\mathrm{Bi} = 8.3$, and $t = \qty{102}{s}$; the full series gives about $\qty{125}{s}$. (c) About 19 times faster, or about 15 with the time of the series.
:::

::: solution exr:cok-grape
(a) $\mathrm{Bi} = \qty{8}{W/(m^2 K)} \times \qty{0.010}{m}/\qty{0.6}{W/(m K)} = 0.13$, near 0.1, so the grape cools nearly as a whole. For a sphere, @eq:cok-lumped-tau gives
$$ \tau = \frac{\rho c_p R}{3h} = \frac{\qty{1000}{kg/m^3} \times \qty{3700}{J/(kg K)} \times \qty{0.010}{m}}{3 \times \qty{8}{W/(m^2 K)}} = \qty{1542}{s} . $$
The step to the air must fall from $\qty{21}{K}$ to $\qty{6}{K}$, so $t = \tau\ln(21/6) = \qty{1542}{s} \times 1.253 = \qty{1931}{s}$, about 32 minutes.

(b) $\mathrm{Bi} = \qty{500}{W/(m^2 K)} \times \qty{0.010}{m}/\qty{0.6}{W/(m K)} = 8.3$, so the surface is soon near $\qty{0}{°C}$. The time constant is $\tau = (\qty{0.010}{m})^2/(\pi^2 \times \qty{1.6e-7}{m^2/s}) = \qty{63.3}{s}$. By @eq:cok-egg-time, $t = \qty{63.3}{s} \times \ln\bigl(2 \times 25/10\bigr) = \qty{63.3}{s} \times 1.609 = \qty{102}{s}$. With $\mathrm{Bi} = 8.3$ the surface is not held at $\qty{0}{°C}$ but stays a little above it. The full series for a sphere gives about $\qty{125}{s}$, about a quarter longer.

(c) $\qty{1931}{s}/\qty{102}{s} = 19$. With the time of the series, $\qty{1931}{s}/\qty{125}{s} = 15$.
:::

::: answer exr:cok-tea-60
(a) $\qty{14.0}{min}$. (b) $\qty{12.17}{min}$. (c) At $\qty{65.5}{°C}$, after $\qty{10.77}{min}$.
:::

::: solution exr:cok-tea-60
By Newton's law of cooling, the step to the room falls from $\Delta T_0$ to $\Delta T$ in the time $t = \tau\ln(\Delta T_0/\Delta T)$.

(a) The step falls from $\qty{70}{K}$ to $\qty{40}{K}$, so $t = \qty{25}{min} \times \ln(70/40) = \qty{25}{min} \times 0.5596 = \qty{14.0}{min}$.

(b) The mixture has $\tau = \qty{27.5}{min}$, so $t = \qty{27.5}{min} \times \ln(62.27/40) = \qty{27.5}{min} \times 0.4426 = \qty{12.17}{min}$.

(c) The mixture is at $\qty{60}{°C}$ when $(0.25\,T + 0.025 \times 5)/0.275 = 60$, which gives $T = \qty{65.5}{°C}$. The tea reaches it after $\qty{25}{min} \times \ln(70/45.5) = \qty{25}{min} \times 0.4308 = \qty{10.77}{min}$. Milk last again wins, by $\qty{1.40}{min}$, about 84 seconds.
:::

::: answer exr:cok-two-times
(a) See the solution. (b) $\mathrm{Bi} = \pi^2/3 = 3.29$. (c) The ratio is 61.7, and the pea follows $\tau_\mathrm{l}$.
:::

::: hint exr:cok-two-times
(a) Write $\rho c_p = k/D$ in $\tau_\mathrm{l}$, divide, and use @eq:cok-biot. (b) Set the ratio to 1. (c) The pea has $\mathrm{Bi} = 0.053$ in the air.
:::

::: solution exr:cok-two-times
(a) With $\rho c_p = k/D$,
$$ \frac{\tau_\mathrm{l}}{\tau_\mathrm{d}} = \frac{kR}{3hD} \times \frac{\pi^2 D}{R^2} = \frac{\pi^2 k}{3hR} = \frac{\pi^2}{3\,\mathrm{Bi}} . $$

(b) The two times are equal when $\mathrm{Bi} = \pi^2/3 = 3.29$. Below it the surface is the slower step, and above it the inside.

(c) In the air the pea has $\mathrm{Bi} = \qty{8}{W/(m^2 K)} \times \qty{0.004}{m}/\qty{0.6}{W/(m K)} = 0.0533$, so the ratio is $\pi^2/(3 \times 0.0533) = 61.7$. The slower step sets the time, so the pea follows $\tau_\mathrm{l}$, as in @ex:cok-pea. There $\tau_\mathrm{d}$ came from the rounded $D = \qty{1.5e-7}{m^2/s}$, so $\qty{610}{s}/\qty{10.8}{s}$ is a little smaller than 61.7.
:::

::: answer exr:cok-ready-meal
(a) $c_p = \qty{3660}{J/(kg K)}$ and $\qty{1.025e5}{J}$. (b) $\qty{183}{s}$, about 3 minutes. (c) Stirring mixes hot and cold spots, and standing lets conduction even out the inside.
:::

::: solution exr:cok-ready-meal
(a) By @eq:cok-mix, $c_p = 0.79 \times \qty{4184}{J/(kg K)} + 0.21 \times \qty{1700}{J/(kg K)} = \qty{3660}{J/(kg K)}$. By @eq:cok-heat the energy is $\qty{0.40}{kg} \times \qty{3660}{J/(kg K)} \times \qty{70}{K} = \qty{1.025e5}{J}$.

(b) The food takes up $0.70 \times \qty{800}{W} = \qty{560}{W}$, so $t = \qty{1.025e5}{J}/\qty{560}{W} = \qty{183}{s}$.

(c) The heating is uneven across the plate, with hot spots and a cold middle, and stirring mixes the hot parts with the cold ones. The waves heat only a layer a few centimetres thick, and in the minute of standing conduction carries heat from that layer to the centre.
:::

::: answer exr:cok-defrost
(a) $\qty{903}{W/m^3}$. (b) By the factor 3100. (c) Into the melted spots; the pauses let their heat melt the ice next to them.
:::

::: solution exr:cok-defrost
(a) By @eq:cok-dielectric, $p = \qty{1.539e10}{s^{-1}} \times \const[4]{epsilon_0} \times 0.003 \times \qty{2.21e6}{V^2/m^2} = \qty{903}{W/m^3}$.

(b) The power goes as $\varepsilon''$, so the ratio is $9.3/0.003 = 3100$; water at the same field takes up $\qty{2.8e6}{W/m^3}$.

(c) The melted water takes up thousands of times more power than the ice, so it warms fast while the ice next to it hardly warms. Left on, the water spots would boil while the rest stays frozen. In the pauses conduction carries their heat into the ice, which melts it more evenly.
:::

::: answer exr:cok-depth
(a) 0.409. (b) 0.651. (c) 0.156; hot water lets the waves through to the inside.
:::

::: solution exr:cok-depth
The share taken up between the surface and the depth $z$ is $1 - e^{-z/\delta}$.

(a) $1 - e^{-10/19} = 1 - 0.591 = 0.409$.

(b) $1 - e^{-20/19} = 1 - 0.349 = 0.651$.

(c) $1 - e^{-20/118} = 1 - 0.844 = 0.156$. In cold water two thirds of the power stays in the first $\qty{2}{cm}$, while in hot water most of it goes deeper. As a thick dish warms, the waves reach further into it.
:::

::: answer exr:cok-lab-predict
(a) $\qty{4.7}{min}$ and $\qty{996}{s}$, or $\qty{16.6}{min}$. (b) About $\qty{0.5}{min}$. (c) The large egg after $\qty{4}{min}$, $\qty{2.0}{mm}$ off, twice the reading error.
:::

::: solution exr:cok-lab-predict
(a) For a fixed egg and fixed temperatures, every time of the model goes as $1/D$, by @eq:cok-egg-time. So the soft time is $\qty{4.8}{min} \times 1.5/1.53 = \qty{4.7}{min}$, and the hard time is $\qty{1016}{s} \times 1.5/1.53 = \qty{996}{s} = \qty{16.6}{min}$.

(b) The uncertainty of $D$ is $0.05/1.53 = 3.3$ percent, and the time has the same share: $0.033 \times \qty{996}{s} = \qty{33}{s}$, about $\qty{0.5}{min}$.

(c) The large egg after $\qty{4}{min}$ reads $\qty{37}{mm}$ against $\qty{39.0}{mm}$ for the model, $\qty{2.0}{mm}$ off. That is twice the reading error. Among nine readings one so far off is expected now and then.
:::

::: answer exr:cok-other-chocolate
(a) Mean $\qty{5.80}{cm}$, standard deviation $\qty{0.16}{cm}$, standard error $\qty{0.07}{cm}$. (b) $v = \qty{2.84(7)e8}{m/s}$. (c) About 2.3 uncertainties below; the spots were closer than $\lambda/2$.
:::

::: solution exr:cok-other-chocolate
(a) The mean is $\qty{29.0}{cm}/5 = \qty{5.80}{cm}$. The deviations are 0, 0.2, $-0.2$, 0.1 and $\qty{-0.1}{cm}$, their squares add to $\qty{0.10}{cm^2}$, and the standard deviation is $\sqrt{0.10/4}\ \unit{cm} = \qty{0.16}{cm}$. The standard error is $\qty{0.16}{cm}/\sqrt{5} = \qty{0.07}{cm}$, or 1.2 percent.

(b) $v = 2 \times \qty{0.0580}{m} \times \qty{2.45e9}{Hz} = \qty{2.84e8}{m/s}$. The two parts combine as $\sqrt{1.2^2 + 2.0^2} = 2.3$ percent, so $v = \qty{2.84(7)e8}{m/s}$.

(c) The speed of light is $\const[4]{c}$, and $(2.998 - 2.84)/0.07 = 2.3$. A result so far off happens by chance only about once in fifty. The model oven of @sec:cok-microwave suggests a cause: in a box the closest spots can be nearer than $\lambda/2$, as the $\qty{5.7}{cm}$ of @fig:cok-hotspots.
:::
