---
title: Solutions
---

## Check yourself

::: answer chk:ebl-ready
1. $M = \sigma T^4 = \qty{5.670e-8}{W/(m^2 K^4)} \times (\qty{300}{K})^4 = \qty{459}{W/m^2}$, so $\qty{459}{W}$ from one square metre.
2. $T = (\qty{1000}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = (\qty{1.764e10}{K^4})^{1/4} = \qty{364}{K}$.
3. At $\qty{2.0}{m}$, $\qty{60}{W}/(4\pi \times (\qty{2.0}{m})^2) = \qty{1.2}{W/m^2}$. At $\qty{4.0}{m}$ the area is four times larger, and the flux is $\qty{0.30}{W/m^2}$.
4. $4\pi R^2/(\pi R^2) = 4$, for every radius.
:::

::: answer chk:ebl-sunlight
1. $S = \qty{1361}{W/m^2}/0.723^2 = \qty{2604}{W/m^2}$. The mean over the sphere is a quarter of that, $\qty{651}{W/m^2}$.
2. $\qty{1.735e17}{W}/\qty{5.101e14}{m^2} = \qty{340}{W/m^2}$, which is $S_0/4$.
3. With $\delta = 0$ and $\varphi = 0$, $h_0 = \pi/2$, and @eq:ebl-daily gives $\bar Q = S_0/\pi = \qty{433}{W/m^2}$.
4. On 21 December the Sun is overhead at $\qty{23.44}{°}$ S. At the North Pole it then stays $\qty{23.44}{°}$ below the horizon all day, so no sunlight reaches the top of the air there. Clouds cannot change a flux that is zero above them.
:::

::: answer chk:ebl-albedo
1. The roof sends back $\qty{900}{W/m^2} - \qty{180}{W/m^2} = \qty{720}{W/m^2}$, so $\alpha = 720/900 = 0.80$.
2. $\alpha = 96/266 = 0.36$.
3. The open ocean (0.05), a forest (0.13), the Sahara (0.36), the ice sheet of Greenland (0.81).
4. $\qty{340.5}{W/m^2} \times 0.70 = \qty{238}{W/m^2}$, about $\qty{3}{W/m^2}$ less than now.
:::

::: answer chk:ebl-balance
1. $T_\mathrm{e} = [\qty{1361}{W/m^2} \times 0.5/(4 \times \qty{5.670e-8}{W/(m^2 K^4)})]^{1/4} = (\qty{3.000e9}{K^4})^{1/4} = \qty{234.0}{K}$.
2. $T_\mathrm{e} = (\qty{100}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = \qty{204.9}{K}$.
3. By @eq:ebl-sensitivity, $\Delta F/F = 4\,\Delta T_\mathrm{e}/T_\mathrm{e}$, so a rise of 4 percent.
4. The ground stores part of the heat of the day in its top layers. At night this heat flows back up and is radiated, which keeps the surface near $\qty{100}{K}$.
:::

::: answer chk:ebl-planets
1. At the nearest point $S = \qty{1361}{W/m^2} \times (149.6/206.65)^2 = \qty{713.3}{W/m^2}$. At the farthest point $S = \qty{1361}{W/m^2} \times (149.6/249.26)^2 = \qty{490.2}{W/m^2}$.
2. Its clouds send back 77 percent of the sunlight, so it absorbs less on each square metre than the Earth, though it gets almost twice the flux.
3. $T_\mathrm{e} = [\qty{1361}{W/m^2} \times 0.9/(4 \times \qty{5.670e-8}{W/(m^2 K^4)})]^{1/4} = \qty{271.1}{K}$. With no air its days are hot and its nights cold, so its mean temperature is likely below $T_\mathrm{e}$, as on the Moon.
4. $\qty{288}{K} - \qty{255.1}{K} = \qty{32.9}{K}$.
:::

::: answer chk:ebl-imbalance
1. $c_\mathrm{a} = \qty{1000}{kg/m^3} \times \qty{4180}{J/(kg K)} \times \qty{50}{m} = \qty{2.09e8}{J/(m^2 K)}$.
2. $\tau = \qty{2.09e8}{J/(m^2 K)}/\qty{3.78}{W/(m^2 K)} = \qty{5.53e7}{s}$, or 1.75 years.
3. $\tau = \qty{1.0e7}{J/(m^2 K)}/\qty{3.78}{W/(m^2 K)} = \qty{2.6e6}{s}$, or about 30 days.
4. It gained energy, at about $\qty{2.2}{W/m^2}$, the highest 12-month mean of the record.
:::

## Problems

::: answer exr:ebl-mars
(a) $\qty{586.0}{W/m^2}$. (b) $\qty{146.5}{W/m^2}$. (c) $\qty{109.9}{W/m^2}$.
:::

::: solution exr:ebl-mars
(a) By the inverse square, $S = \qty{1361}{W/m^2}/1.524^2 = \qty{586.0}{W/m^2}$, a little less than half of $S_0$. (b) By @eq:ebl-quarter, the mean is $\qty{586.0}{W/m^2}/4 = \qty{146.5}{W/m^2}$. (c) Mars absorbs $1 - 0.25 = 0.75$ of it, $\qty{109.9}{W/m^2}$. @eq:ebl-te then gives $T_\mathrm{e} = \qty{210}{K}$ for Mars.
:::

::: answer exr:ebl-orbit
(a) $\qty{1408}{W/m^2}$ and $\qty{1316}{W/m^2}$. (b) 7.0 percent. (c) $\qty{257.6}{K}$ and $\qty{253.3}{K}$. (d) The tilt of the axis decides the seasons.
:::

::: solution exr:ebl-orbit
(a) $\qty{1361}{W/m^2}/0.983^2 = \qty{1408}{W/m^2}$ and $\qty{1361}{W/m^2}/1.017^2 = \qty{1316}{W/m^2}$. (b) The ratio is $(1.017/0.983)^2 = 1.070$, so the January flux is 7.0 percent larger. (c) In January the Earth absorbs $\qty{1408}{W/m^2} \times 0.709/4 = \qty{249.6}{W/m^2}$, and @eq:ebl-te gives $\qty{257.6}{K}$. In July it absorbs $\qty{233.3}{W/m^2}$, and $T_\mathrm{e} = \qty{253.3}{K}$. The gap is $\qty{4.3}{K}$. The ocean stores heat over many months, so the real swing of the whole Earth is much smaller. (d) In January the north is tilted away from the Sun. In Hanoi the Sun stands lower at noon, and the day is short. @ex:ebl-solstice gives $\qty{288}{W/m^2}$ on 21 December against $\qty{458}{W/m^2}$ on 21 June. The change of 7 percent with the distance is small beside this.
:::

::: answer exr:ebl-roof
(a) White: $\qty{120}{W/m^2}$. Black: $\qty{720}{W/m^2}$. (b) $\qty{60}{kW}$ and $\qty{360}{kW h}$. (c) White: $\qty{4.8}{K}$. Black: $\qty{29}{K}$.
:::

::: solution exr:ebl-roof
(a) The white roof absorbs $(1 - 0.85) \times \qty{800}{W/m^2} = \qty{120}{W/m^2}$, and the black roof $(1 - 0.10) \times \qty{800}{W/m^2} = \qty{720}{W/m^2}$. (b) The difference is $\qty{600}{W/m^2} \times \qty{100}{m^2} = \qty{60}{kW}$. Over 6 hours it is $\qty{60}{kW} \times \qty{6}{h} = \qty{360}{kW h}$. (c) In a steady state the roof loses what it absorbs, so $T - T_\text{air} = F/h$. For the white roof, $\qty{120}{W/m^2}/\qty{25}{W/(m^2 K)} = \qty{4.8}{K}$. For the black roof, $\qty{720}{W/m^2}/\qty{25}{W/(m^2 K)} = \qty{29}{K}$. A real roof also radiates, so both differences come out smaller, but the black roof stays far hotter.
:::

::: answer exr:ebl-years
(a) Lowest 2010, highest 2021, mean $\qty{1.05}{W/m^2}$. (b) $\qty{3.72e23}{J}$. (c) $\qty{0.060}{K}$.
:::

::: solution exr:ebl-years
(a) The lowest bar is 2010, with $\qty{0.24}{W/m^2}$, and the highest 2021, with $\qty{1.73}{W/m^2}$. The dashed line gives the mean, $\qty{1.05}{W/m^2}$. Every year is above zero. (b) The power is $\qty{1.05}{W/m^2} \times \qty{5.101e14}{m^2} = \qty{5.36e14}{W}$. Over $22 \times \qty{3.156e7}{s} = \qty{6.943e8}{s}$ the energy is $\qty{3.72e23}{J}$. (c) The ocean stores $0.9 \times \qty{3.72e23}{J} = \qty{3.35e23}{J}$. Its heat capacity is $\qty{1.4e21}{kg} \times \qty{4.0e3}{J/(kg.K)} = \qty{5.6e24}{J/K}$. The rise is $\qty{3.35e23}{J}/\qty{5.6e24}{J/K} = \qty{0.060}{K}$. The rise is small because the ocean is large. Yet the power, $\qty{5.36e14}{W}$, is some 28 times the primary power of the world in 2025, $\qty{1.9e13}{W}$.
:::

::: answer exr:ebl-quarter
(a) and (b) Take the logarithm of @eq:ebl-te. (c) A rise of 0.0071, to 0.298.
:::

::: solution exr:ebl-quarter
(a) Taking the logarithm of @eq:ebl-te, $\ln T_\mathrm{e} = \tfrac14[\ln S_0 + \ln(1-\alpha) - \ln(4\sigma)]$. A small change of $S_0$ by itself changes the left side by $\Delta T_\mathrm{e}/T_\mathrm{e}$ and the right side by $\tfrac14 \Delta S_0/S_0$. (b) A small change of $\alpha$ changes $\ln(1-\alpha)$ by $-\Delta\alpha/(1-\alpha)$, so $\Delta T_\mathrm{e}/T_\mathrm{e} = -\tfrac14 \Delta\alpha/(1-\alpha)$. (c) The two changes cancel when $\Delta S_0/S_0 = \Delta\alpha/(1-\alpha)$. So $\Delta\alpha = 0.709 \times 0.01 = 0.0071$, and the albedo would have to rise from 0.291 to 0.298. This is a little more than the fall of 0.005 in the albedo from 2001 to 2022.
:::

::: answer exr:ebl-halves
(a) $\qty{250}{K}$. (b) $\qty{459.3}{W/m^2}$ and $\qty{90.7}{W/m^2}$, with the mean $\qty{275.0}{W/m^2}$. (c) $\qty{263.9}{K}$. (d) $\qty{250}{K} < \qty{263.9}{K}$.
:::

::: solution exr:ebl-halves
(a) The halves have equal areas, so $\bar T = (\qty{300}{K} + \qty{200}{K})/2 = \qty{250}{K}$. (b) The day half sends out $\sigma \times (\qty{300}{K})^4 = \qty{459.3}{W/m^2}$, the night half $\sigma \times (\qty{200}{K})^4 = \qty{90.7}{W/m^2}$. The mean is $\qty{275.0}{W/m^2}$. (c) $T = (\qty{275.0}{W/m^2}/\sigma)^{1/4} = \qty{263.9}{K}$. (d) This is $(\overline{T^4})^{1/4}$, and it is larger than $\bar T$ by $\qty{13.9}{K}$, as @eq:ebl-means says. The hot half sends out five times as much as the cold half, so it sets most of the output.
:::

::: answer exr:ebl-snowball
(a) About $\qty{221}{K}$. (b) About 1.8. (c) The white surface sends back most of the extra sunlight.
:::

::: hint exr:ebl-snowball
(a) Put $\alpha = 0.6$ into @eq:ebl-te. (b) $T_\mathrm{e}$ depends only on $S_0(1-\alpha)$, so this product must return to its present value $S_0 \times 0.709$. (c) Use @eq:ebl-sensitivity to find how much $T_\mathrm{e}$ rises for a Sun brighter by a few percent. Compare it with the warming that the ice would need before it melts.
:::

::: answer exr:ebl-depth
(a) $\qty{8.36e6}{J/(m^2 K)}$ and 25.6 days. (b) $\qty{8.36e8}{J/(m^2 K)}$ and 7.00 years. (c) 7.7 days. (d) The land stores heat in a thin layer, so its $c_\mathrm{a}$ is small.
:::

::: solution exr:ebl-depth
(a) $c_\mathrm{a} = \qty{4.18e6}{J/(m^3 K)} \times \qty{2}{m} = \qty{8.36e6}{J/(m^2 K)}$. Then $\tau = \qty{8.36e6}{J/(m^2 K)}/\qty{3.78}{W/(m^2 K)} = \qty{2.21e6}{s}$, or 25.6 days. (b) The layer is 100 times deeper, so $c_\mathrm{a} = \qty{8.36e8}{J/(m^2 K)}$ and $\tau = \qty{2.21e8}{s}$, or 7.00 years. (c) $c_\mathrm{a} = \qty{2.5e6}{J/(m^2 K)}$, and $\tau = \qty{6.61e5}{s}$, or 7.7 days. (d) The soil settles in about a week and the sea in years. A season lasts three months, so the land follows the sunlight of each season, and the sea lags behind and swings less.
:::

::: answer exr:ebl-step-read
(a) About $\qty{1.25}{K}$ and $\qty{5.8}{yr}$. (b) $\qty{1.6}{W/(m^2 K)}$. (c) $\qty{2.9e8}{J/(m^2 K)}$ and $\qty{69}{m}$. (d) A smaller $\lambda_\mathrm{c}$ gives a larger and slower warming.
:::

::: solution exr:ebl-step-read
(a) The curve levels off near $\Delta T_\infty = \qty{1.25}{K}$. It reaches 63 percent of that, $\qty{0.79}{K}$, near $t = \qty{5.8}{yr}$. (b) At the end the gap is closed, so $\lambda_\mathrm{c} = \Delta F/\Delta T_\infty = \qty{2.0}{W/m^2}/\qty{1.25}{K} = \qty{1.6}{W/(m^2 K)}$. (c) $c_\mathrm{a} = \lambda_\mathrm{c}\tau = \qty{1.6}{W/(m^2 K)} \times 5.8 \times \qty{3.156e7}{s} = \qty{2.9e8}{J/(m^2 K)}$. The depth is $\qty{2.9e8}{J/(m^2 K)}/\qty{4.18e6}{J/(m^3 K)} = \qty{69}{m}$. The figure was drawn with $\lambda_\mathrm{c} = \qty{1.6}{W/(m^2 K)}$ and a layer of $\qty{70}{m}$. (d) This planet sends out less than half as much for each kelvin as a black body. The same step then warms it more than twice as much, and $\tau$ is more than twice as long. Chapter 3 shows that the real Earth is like this planet.
:::

::: answer exr:ebl-relax-proof
(a) Put the solution into both sides. (b) $\Delta F/c_\mathrm{a}$. (c) $\qty{1.71}{yr}$.
:::

::: solution exr:ebl-relax-proof
(a) The derivative is $\mathrm{d}\Delta T/\mathrm{d}t = (\Delta F/\lambda_\mathrm{c})\,e^{-t/\tau}/\tau = (\Delta F/c_\mathrm{a})\,e^{-t/\tau}$, so the left side is $\Delta F\,e^{-t/\tau}$. The right side is $\Delta F - \Delta F(1 - e^{-t/\tau}) = \Delta F\,e^{-t/\tau}$, the same. At $t = 0$, $1 - e^0 = 0$, so $\Delta T(0) = 0$. (b) At $t = 0$ the derivative is $\Delta F/c_\mathrm{a}$. At the start $\Delta T = 0$ and the output has not yet changed, so only the heat capacity matters. (c) $1 - e^{-t/\tau} = 1/2$ gives $e^{-t/\tau} = 1/2$ and $t = \tau \ln 2$. For $\tau = \qty{2.46}{yr}$ this is $\qty{1.71}{yr}$.
:::

::: answer exr:ebl-ice
(a) $\qty{15.2}{ZJ}$. (b) $\qty{4.55e16}{kg}$. (c) $\qty{9.1e14}{kg}$ a year. (d) $\qty{0.126}{m}$.
:::

::: solution exr:ebl-ice
(a) $0.04 \times \qty{381}{ZJ} = \qty{15.2}{ZJ}$, or $\qty{1.52e22}{J}$. (b) $\qty{1.52e22}{J}/\qty{3.34e5}{J/kg} = \qty{4.55e16}{kg}$, some $\qty{45000}{Gt}$. (c) Over 50 years this is $\qty{9.1e14}{kg}$ a year. (d) The water fills a volume of $\qty{4.55e16}{kg}/\qty{1000}{kg/m^3} = \qty{4.55e13}{m^3}$. Spread over the ocean it is $\qty{4.55e13}{m^3}/\qty{3.61e14}{m^2} = \qty{0.126}{m}$. Much of this ice was afloat, as sea ice and ice shelves. Floating ice hardly raises the sea when it melts, so the true rise from melting was smaller. The same energy would have warmed the whole air by about $\qty{3}{K}$.
:::

::: answer exr:ebl-hazy
(a) $\qty{685}{W/m^2}$. (b) $k = 0.510$. (c) Lower than 0.72. The haze scatters sunlight into the light of the sky.
:::

::: solution exr:ebl-hazy
(a) $S = \qty{1379}{J/K} \times (\qty{0.260}{K/min} - \qty{0.045}{K/min})/(\qty{60}{s/min} \times 0.95 \times \qty{7.59e-3}{m^2}) = \qty{685}{W/m^2}$. (b) The air mass is $1/\sin\qty{78.5}{°} = 1.02$. From $S = S_\text{top}\,k^{m_\text{air}}$, $k = (685/1361)^{1/1.02} = 0.510$. (c) The haze lets through less of the direct sunlight. Part of what it takes out it scatters, and that light reaches both cans from the sky. So the can in the shade warms faster, and the difference of the two rates is smaller.
:::

::: answer exr:ebl-deep-ocean
(a) About $\qty{1}{K}$. (b) About $\qty{0.1}{K}$. (c) The second; the heat goes deeper than the mixed layer.
:::

::: hint exr:ebl-deep-ocean
(a) Ten years is about $\qty{3.2e8}{s}$. Use @eq:ebl-warming with the gap held at $\qty{1}{W/m^2}$, and @eq:ebl-ca for $c_\mathrm{a}$. (b) The layer is ten times deeper. (c) The ocean covers about 70 percent of the Earth, and the land stores little. Compare both estimates with the measured warming, and think of which layers of the ocean take part in a decade.
:::
