---
title: Solutions
---

## Check yourself

::: answer chk:srf-ready
1. $W = mg = \qty{4.0e-4}{kg} \times \qty{9.81}{m/s^2} = \qty{3.92e-3}{N}$, or $\qty{3.92}{mN}$.
2. $W = F d = \qty{2.0e-3}{N} \times \qty{0.030}{m} = \qty{6.0e-5}{J}$.
3. $\Delta p = \rho g d = \qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{0.030}{m} = \qty{294}{Pa}$.
4. $A = 4\pi R^2 = \qty{1.26e-5}{m^2}$, or $\qty{12.6}{mm^2}$, and $V = 4\pi R^3/3 = \qty{4.19e-9}{m^3}$, or $\qty{4.19}{mm^3}$.
5. The area grows by the factor 4 and the volume by the factor 8.
:::

::: answer chk:srf-surface-tension
1. By @eq:srf-wire, $F = 2\gamma\ell = 2 \times \qty{0.0370}{N/m} \times \qty{0.080}{m} = \qty{5.92e-3}{N}$, or $\qty{5.92}{mN}$.
2. $W = F\,\Delta x = \qty{5.92e-3}{N} \times \qty{0.020}{m} = \qty{1.18e-4}{J}$. @eq:srf-energy gives the same: the new surface is $2 \times \qty{0.080}{m} \times \qty{0.020}{m} = \qty{3.2e-3}{m^2}$, and $\gamma\,\Delta A = \qty{1.18e-4}{J}$.
3. Nearer to $\qty{0.066}{N/m}$. The curve passes $\qty{0.0662}{N/m}$ at $\qty{60}{°C}$.
:::

::: answer chk:srf-pressure-in-drops
1. By @eq:srf-laplace, $\Delta p = 2 \times \qty{0.0727}{N/m}/\qty{5.0e-4}{m} = \qty{291}{Pa}$.
2. By @eq:srf-bubble the bubble of $\qty{2}{cm}$ has $\qty{7.4}{Pa}$ and the bubble of $\qty{5}{cm}$ has $\qty{2.96}{Pa}$. Air flows from the small bubble to the large one, so the bubble of $\qty{5}{cm}$ grows.
3. Shorter. Hot water has the smaller surface tension, and $\ell_\mathrm{c}$ grows as $\sqrt{\gamma}$. At $\qty{100}{°C}$ the factor is $\sqrt{0.0589/0.0727} = 0.900$, so $\ell_\mathrm{c}$ is 10 percent shorter.
:::

::: answer chk:srf-capillary-rise
1. By @eq:srf-jurin, $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-3}{m}) = \qty{0.0148}{m}$, or $\qty{1.48}{cm}$.
2. The height goes as $1/r$, so it doubles to $\qty{6.0}{cm}$.
3. Neither. Water meets silver at $\qty{90}{°}$, so $\cos\theta_\mathrm{c} = 0$ and $h = 0$. The surface meets the wall flat and pulls neither up nor down.
:::

## Problems

::: answer exr:srf-ring
(a) $\qty{18.3}{mN}$. (b) $\qty{47.7}{mN}$.
:::

::: solution exr:srf-ring
(a) The film clings along two circles, the inside and the outside of the wire, each of length $2\pi R$. On each metre it pulls with $\gamma$, so the largest pull is
$$ F = 2 \times 2\pi R\,\gamma = 4\pi \times \qty{0.020}{m} \times \qty{0.0727}{N/m} = \qty{0.0183}{N} = \qty{18.3}{mN} . $$

(b) The weight of the ring is $\qty{3.0e-3}{kg} \times \qty{9.81}{m/s^2} = \qty{29.4}{mN}$. The balance holds both, so it reads $\qty{29.4}{mN} + \qty{18.3}{mN} = \qty{47.7}{mN}$. A ring of this kind measures $\gamma$ from the difference of the two readings.
:::

::: answer exr:srf-needle
(a) $\qty{1.55}{mN}$. (b) $\qty{5.82}{mN}$. (c) $\qty{1.55}{mm}$.
:::

::: solution exr:srf-needle
(a) The volume is $\pi (\qty{0.40e-3}{m})^2 \times \qty{0.040}{m} = \qty{2.01e-8}{m^3}$, so the mass is $\qty{2.01e-8}{m^3} \times \qty{7850}{kg/m^3} = \qty{1.58e-4}{kg}$ and the weight is $\qty{1.55e-3}{N}$, or $\qty{1.55}{mN}$.

(b) Two sides of length $L$ give $2\gamma L = 2 \times \qty{0.0727}{N/m} \times \qty{0.040}{m} = \qty{5.82e-3}{N}$, or $\qty{5.82}{mN}$. This is more than three times the weight, so the needle can float.

(c) The weight of a needle of thickness $d$ is $(\pi d^2/4)\,L\rho_\mathrm{s} g$, and the largest pull is $2\gamma L$. They are equal when
$$ d = \sqrt{\frac{8\gamma}{\pi\rho_\mathrm{s} g}} = \sqrt{\frac{8 \times \qty{0.0727}{N/m}}{\pi \times \qty{7850}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{1.55e-3}{m} = \qty{1.55}{mm} . $$
Both the weight and the pull grow in proportion to $L$, so $L$ cancels. The bound is generous. The surface pulls straight up only when the water under the needle is pressed far down, and a real needle often sinks before that.
:::

::: answer exr:srf-bubble-energy
(a) $\qty{0.0628}{m^2}$. (b) $\qty{2.32}{mJ}$. (c) $\qty{23.6}{cm}$.
:::

::: solution exr:srf-bubble-energy
(a) The film has two sides, so $A = 2 \times 4\pi R^2 = 8\pi \times (\qty{0.050}{m})^2 = \qty{0.0628}{m^2}$.

(b) By @eq:srf-energy, $E = \gamma A = \qty{0.0370}{N/m} \times \qty{0.0628}{m^2} = \qty{2.32e-3}{J}$, or $\qty{2.32}{mJ}$.

(c) $h = E/(mg) = \qty{2.32e-3}{J}/(\qty{1.0e-3}{kg} \times \qty{9.81}{m/s^2}) = \qty{0.236}{m}$, or $\qty{23.6}{cm}$. A bubble the size of a large orange stores enough energy to lift two or three paper clips by about a hand span.
:::

::: answer exr:srf-temperature
(a) At $\qty{20}{°C}$: $\qty{0.0727}{N/m}$ and $\qty{998.2}{kg/m^3}$; at $\qty{60}{°C}$: $\qty{0.0662}{N/m}$ and $\qty{983.2}{kg/m^3}$. (b) $\qty{2.72}{mm}$ and $\qty{2.62}{mm}$. (c) 7.55 percent lower.
:::

::: solution exr:srf-temperature
(a) The extract has rows at $\qty{19.953}{°C}$ and $\qty{20.576}{°C}$. Between them $\gamma$ goes from $\qty{0.072743}{N/m}$ to $\qty{0.072649}{N/m}$, so at $\qty{20}{°C}$ it is $\qty{0.0727}{N/m}$, and the density is $\qty{998.2}{kg/m^3}$. The rows at $\qty{59.840}{°C}$ and $\qty{60.463}{°C}$ give $\qty{0.0662}{N/m}$ and $\qty{983.2}{kg/m^3}$ at $\qty{60}{°C}$.

(b) By @eq:srf-capillary-length,
$$ \ell_\mathrm{c} = \sqrt{\frac{\qty{0.0727}{N/m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{2.72}{mm} , \qquad \ell_\mathrm{c} = \sqrt{\frac{\qty{0.0662}{N/m}}{\qty{983.2}{kg/m^3} \times \qty{9.81}{m/s^2}}} = \qty{2.62}{mm} . $$

(c) By @eq:srf-jurin, $h$ goes as $\gamma/\rho$ when the tube and $\theta_\mathrm{c}$ stay the same. The ratio is
$$ \frac{h_{60}}{h_{20}} = \frac{0.0662/983.2}{0.0727/998.2} = 0.9245 , $$
so the rise at $\qty{60}{°C}$ is 7.55 percent lower. In the tube of $\qty{0.50}{mm}$ the water stands $\qty{2.97}{cm}$ high at $\qty{20}{°C}$ and $\qty{2.75}{cm}$ high at $\qty{60}{°C}$.
:::

::: answer exr:srf-fog
(a) $\qty{14.5}{kPa}$ and $\qty{145}{Pa}$. (b) 0.143.
:::

::: solution exr:srf-fog
(a) By @eq:srf-laplace, the drop of fog has $\Delta p = 2 \times \qty{0.0727}{N/m}/\qty{1.0e-5}{m} = \qty{1.45e4}{Pa}$, or $\qty{14.5}{kPa}$. The raindrop is a hundred times larger, so its step is a hundred times smaller, $\qty{145}{Pa}$.

(b) $\qty{14.5}{kPa}/\qty{101.325}{kPa} = 0.143$, about a seventh of the pressure of the air.
:::

::: answer exr:srf-bubble-pair
(a) $\qty{14.8}{Pa}$ and $\qty{4.93}{Pa}$. (b) From the small bubble to the large one. (c) When the small bubble has become a cap curved like the large bubble.
:::

::: solution exr:srf-bubble-pair
(a) By @eq:srf-bubble, $4 \times \qty{0.0370}{N/m}/\qty{0.010}{m} = \qty{14.8}{Pa}$ in the small bubble and $4 \times \qty{0.0370}{N/m}/\qty{0.030}{m} = \qty{4.93}{Pa}$ in the large one.

(b) The air flows from the higher pressure in the small bubble to the large bubble. As the small bubble loses air, its radius falls and its step $4\gamma/R$ grows. The large bubble grows, and its step falls. So the difference grows, and the flow speeds up.

(c) The small bubble shrinks until it is a cap on the end of its tube, flatter than half a sphere. When the cap curves with the same radius as the large bubble, the two steps are equal, and the flow stops.
:::

::: answer exr:srf-capillary-lengths
(a) $\qty{2.26}{mm}$. (b) $\qty{6.71}{mm}$. (c) It grows without limit, and drops of any size are round.
:::

::: solution exr:srf-capillary-lengths
(a) By @eq:srf-capillary-length, $\ell_\mathrm{c} = \sqrt{\qty{0.0631}{N/m}/(\qty{1260}{kg/m^3} \times \qty{9.81}{m/s^2})} = \qty{2.26e-3}{m}$, or $\qty{2.26}{mm}$.

(b) $\ell_\mathrm{c} = \sqrt{\qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{1.62}{m/s^2})} = \qty{6.71e-3}{m}$, or $\qty{6.71}{mm}$.

(c) In orbit everything falls together, so the water has no weight against the station, and $g$ in @eq:srf-capillary-length is in effect zero. Then $\ell_\mathrm{c}$ has no limit, the surface wins at every size, and a floating drop of any size pulls itself into a ball.
:::

::: hint exr:srf-laplace-energy
The volume of a sphere is $4\pi R^3/3$ and its area is $4\pi R^2$. Take the change of each when $R$ grows by $\mathrm{d}R$. A soap film has two surfaces, and the air inside it is what the pump pushes.
:::

::: answer exr:srf-laplace-energy
(a) $4\pi R^2\,\Delta p\,\mathrm{d}R$. (b) $8\pi R\,\gamma\,\mathrm{d}R$. (c) $\Delta p = 2\gamma/R$. (d) $\Delta p = 4\gamma/R$.
:::

::: solution exr:srf-laplace-energy
(a) The volume grows by $\mathrm{d}V = 4\pi R^2\,\mathrm{d}R$, so the work is $\Delta p\,\mathrm{d}V = 4\pi R^2\,\Delta p\,\mathrm{d}R$.

(b) The area grows by $\mathrm{d}A = 8\pi R\,\mathrm{d}R$, so by @eq:srf-energy the new surface needs $\gamma\,\mathrm{d}A = 8\pi R\,\gamma\,\mathrm{d}R$.

(c) The work goes into the new surface: $4\pi R^2\,\Delta p\,\mathrm{d}R = 8\pi R\,\gamma\,\mathrm{d}R$. Divide by $4\pi R^2\,\mathrm{d}R$, and $\Delta p = 2\gamma/R$, as in @eq:srf-laplace.

(d) A bubble has two surfaces of nearly the same radius, so the new surface is $2 \times 8\pi R\,\mathrm{d}R$. The same steps give $4\pi R^2\,\Delta p\,\mathrm{d}R = 16\pi R\,\gamma\,\mathrm{d}R$, and $\Delta p = 4\gamma/R$, which is @eq:srf-bubble.
:::

::: answer exr:srf-hair-tube
(a) $\qty{14.8}{cm}$. (b) $\qty{7.56}{cm}$.
:::

::: solution exr:srf-hair-tube
(a) By @eq:srf-jurin, $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-4}{m}) = \qty{0.148}{m}$, or $\qty{14.8}{cm}$.

(b) $h = 2 \times \qty{0.0370}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-4}{m}) = \qty{0.0756}{m}$, or $\qty{7.56}{cm}$. Soap halves the pull of the surface, and the rise falls by the same factor.
:::

::: answer exr:srf-mercury
(a) $\qty{8.68}{mm}$ below the outside level. (b) $\qty{5.34}{mm}$ below it.
:::

::: solution exr:srf-mercury
(a) Water meets wax at $\qty{107}{°}$, and $\cos\qty{107}{°} = -0.2924$. By @eq:srf-jurin,
$$ h = \frac{2 \times \qty{0.0727}{N/m} \times (-0.2924)}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{5.0e-4}{m}} = \qty{-8.68e-3}{m} , $$
so the water inside stands $\qty{8.68}{mm}$ below the level outside.

(b) $\cos\qty{140}{°} = -0.766$, and
$$ h = \frac{2 \times \qty{0.465}{N/m} \times (-0.766)}{\qty{13600}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.0e-3}{m}} = \qty{-5.34e-3}{m} . $$
The mercury stands $\qty{5.34}{mm}$ below the level outside. The tube is about half of $\ell_\mathrm{c} = \qty{1.87}{mm}$ for mercury, so this value is only a guide.

(c) In both tubes the liquid does not wet the wall, so the meniscus bulges up in the middle and turns down at the wall.
:::

::: answer exr:srf-plates
(a) $\qty{7.42}{cm}$. (b) $\qty{8.91}{cm^2}$. (c) $\qty{2.97}{cm}$ and $\qty{1.48}{cm}$.
:::

::: solution exr:srf-plates
(a) By @eq:srf-plates, $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.0e-4}{m}) = \qty{0.0742}{m}$, or $\qty{7.42}{cm}$.

(b) By @eq:srf-wedge,
$$ h x = \frac{2 \times \qty{0.0727}{N/m} \times \qty{0.12}{m}}{\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.0e-3}{m}} = \qty{8.91e-4}{m^2} = \qty{8.91}{cm^2} . $$

(c) $h = \qty{8.91}{cm^2}/\qty{3.0}{cm} = \qty{2.97}{cm}$ and $h = \qty{8.91}{cm^2}/\qty{6.0}{cm} = \qty{1.48}{cm}$. The gaps there are $\qty{0.50}{mm}$ and $\qty{1.0}{mm}$, both well below $\ell_\mathrm{c}$.
:::

::: answer exr:srf-tree
(a) $\qty{0.495}{µm}$. (b) $\qty{0.59}{m}$. (c) $\qty{294}{kPa}$.
:::

::: solution exr:srf-tree
(a) $r = 2\gamma/(\rho g h) = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{30}{m}) = \qty{4.95e-7}{m}$, or $\qty{0.495}{µm}$.

(b) $h = 2 \times \qty{0.0727}{N/m}/(\qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{2.5e-5}{m}) = \qty{0.59}{m}$, a fiftieth of the height of the tree.

(c) $\rho g h = \qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{30}{m} = \qty{2.94e5}{Pa}$, or $\qty{294}{kPa}$. That is nearly three times the pressure of the air. If the foot is at $\qty{101}{kPa}$, the water at the top is at about $\qty{-193}{kPa}$. It is pulled, not pushed.
:::

::: answer exr:srf-puddle
(a) $\qty{3.51}{mm}$. (b) $\qty{3.85}{mm}$. (c) $\qty{137}{mL}$.
:::

::: solution exr:srf-puddle
(a) $e = 2 \times \qty{1.87}{mm} \times \sin\qty{70}{°} = \qty{3.51}{mm}$.

(b) $e = 2 \times \qty{2.72}{mm} \times \sin\qty{45}{°} = \qty{3.85}{mm}$.

(c) The area is $\pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$, so the volume is $\qty{0.0314}{m^2} \times \qty{4.37e-3}{m} = \qty{1.37e-4}{m^3}$, or $\qty{137}{mL}$. This leaves out the rounded edge, which holds a little less water.
:::
