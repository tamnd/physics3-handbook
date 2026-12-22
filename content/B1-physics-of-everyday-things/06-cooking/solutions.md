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
