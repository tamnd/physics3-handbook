---
title: Solutions
---

## Check yourself

::: answer chk:ghg-ready
1. The absorbed flux is $\qty{1361}{W/m^2} \times 0.709/4 = \qty{241.2}{W/m^2}$, so $T_\mathrm{e} = (\qty{241.2}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = \qty{255.4}{K}$.
2. $T = (\qty{390}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = \qty{288}{K}$.
3. $\lambda_\text{max} = \qty{2.898e-3}{m.K}/\qty{1000}{K} = \qty{2.898e-6}{m} = \qty{2.90}{µm}$.
4. The first equation gives $y = 2x$. Then $x - 4x = -3$, so $x = 1$ and $y = 2$.
:::

::: answer chk:ghg-spectra
1. $\lambda_\text{max} = \qty{2.898e-3}{m.K}/\qty{3000}{K} = \qty{0.966}{µm}$, in the near infrared.
2. $100 - 99.86 = 0.14$ percent.
3. By Kirchhoff's law a gas emits well only at the wavelengths at which it absorbs well. A gas clear to infrared would send none down. The air sends down $\qty{346.4}{W/m^2}$, so it must absorb strongly in the infrared.
:::

::: answer chk:ghg-layer
1. $T_\mathrm{a} = T_\mathrm{e}$. Only the layer sends infrared to space, so it by itself must send out the absorbed sunlight $F = \sigma T_\mathrm{e}^4$.
2. $T_\mathrm{s} = \qty{255.4}{K} \times (2/1.5)^{1/4} = \qty{274.4}{K}$.
3. In a steady state the planet must send out as much as it absorbs, and the layer does not change the absorbed sunlight. Only the source of the infrared changes, from the ground to the layer.
:::

::: answer chk:ghg-gases
1. Oxygen has two equal atoms, and its only vibration, the stretch, keeps its dipole at zero. Carbon dioxide has a bend and an antisymmetric stretch that move charge to one side and change its dipole.
2. $\lambda = 1/(\qty{667}{cm^-1}) = \qty{1.50e-3}{cm} = \qty{15.0}{µm}$.
3. $e^{-3} = 0.050$, or 5 percent.
4. In the band the air absorbs the infrared of the sea before it reaches space. The infrared that leaves comes from high, cold air, near $\qty{217}{K}$ in the standard atmosphere.
:::

## Problems

::: answer exr:ghg-wien
(a) $\qty{3.93}{µm}$ and $\qty{13.2}{µm}$. (b) On the side of sunlight, a little below $\qty{4}{µm}$.
:::

::: solution exr:ghg-wien
(a) By @eq:ghg-wien, $\lambda_\text{max} = \qty{2.898e-3}{m.K}/\qty{737}{K} = \qty{3.93}{µm}$, and $\qty{2.898e-3}{m.K}/\qty{220}{K} = \qty{13.2}{µm}$. (b) $\qty{3.93}{µm}$ lies a little below the split. The hot surface of Venus sends out much of its power below $\qty{4}{µm}$. So the split of @fig:ghg-two-spectra works only for bodies near the temperature of the Earth.
:::

::: answer exr:ghg-mars
(a) $\qty{249.5}{K}$. (b) $\varepsilon = 0.15$. (c) The air of Mars is so thin that it holds little gas over each square metre.
:::

::: solution exr:ghg-mars
(a) By @eq:ghg-one-layer, $T_\mathrm{s} = 1.1892 \times \qty{209.8}{K} = \qty{249.5}{K}$, far above the measured $\qty{214}{K}$. (b) By @ex:ghg-grey, $\varepsilon = 2 - 2(209.8/214)^4 = 2 - 2 \times 0.9238 = 0.15$. (c) The surface pressure of Mars is $\qty{0.00636}{bar}$ (@tbl:ebl-planets), so the column of gas is small, even though nearly all of it is carbon dioxide. By @eq:ghg-beam a small $\Sigma$ absorbs little away from the centres of the bands. The answer to (b) is rough, since $\varepsilon$ depends on the fourth power of a ratio near 1.
:::

::: answer exr:ghg-half
(a) $T_\mathrm{s} = \qty{274.4}{K}$, $T_\mathrm{a} = \qty{230.8}{K}$. (b) A = $\qty{321.6}{W/m^2}$, B = $\qty{160.8}{W/m^2}$, C = D = $\qty{80.4}{W/m^2}$. (c) B + C = $\qty{241.2}{W/m^2}$.
:::

::: solution exr:ghg-half
(a) By @eq:ghg-grey, $T_\mathrm{s} = \qty{255.4}{K} \times (2/1.5)^{1/4} = \qty{255.4}{K} \times 1.0746 = \qty{274.4}{K}$, and $T_\mathrm{a} = T_\mathrm{s}/2^{1/4} = \qty{230.8}{K}$. (b) A $= \sigma T_\mathrm{s}^4 = 2F/(2-\varepsilon) = \qty{482.5}{W/m^2}/1.5 = \qty{321.6}{W/m^2}$. B $= (1-\varepsilon)$A $= \qty{160.8}{W/m^2}$. The layer has $\sigma T_\mathrm{a}^4 = \text{A}/2 = \qty{160.8}{W/m^2}$, so C = D $= \varepsilon\sigma T_\mathrm{a}^4 = \qty{80.4}{W/m^2}$. (c) B + C $= \qty{160.8}{W/m^2} + \qty{80.4}{W/m^2} = \qty{241.2}{W/m^2} = F$. The surface also balances: it takes in $F$ + D $= \qty{321.6}{W/m^2}$, which is A.
:::

::: answer exr:ghg-slope
(b) $\qty{58}{K}$ per unit of $\varepsilon$. (c) $\qty{0.58}{K}$.
:::

::: solution exr:ghg-slope
(a) Write $T_\mathrm{s} = T_\mathrm{e}\,2^{1/4}(2-\varepsilon)^{-1/4}$. Then $\mathrm{d}T_\mathrm{s}/\mathrm{d}\varepsilon = T_\mathrm{e}\,2^{1/4} \times \tfrac{1}{4}(2-\varepsilon)^{-5/4} = T_\mathrm{s}/[4(2-\varepsilon)]$. (b) $\qty{288}{K}/(4 \times 1.237) = \qty{58.2}{K}$. (c) $0.01 \times \qty{58.2}{K} = \qty{0.58}{K}$. Directly, @eq:ghg-grey with $\varepsilon = 0.773$ gives $\qty{288.6}{K}$, a rise of $\qty{0.6}{K}$. The two agree, since the step is small.
:::

::: answer exr:ghg-venus
(a) About 111 layers. (b) About $\qty{1.0e6}{kg/m^2}$, some $150\,000$ times the column of the Earth. (c) Thick air does not stay in layers: it turns over by convection, and the temperature falls smoothly with height.
:::

::: hint exr:ghg-venus
For (a), solve $(n+1)^{1/4} = 737/226.6$ for $n$. For (b), the column of air is $\Sigma = p/g$ with $p = \qty{9.2e6}{Pa}$; take 96.5 percent of its mass as carbon dioxide. The true share of the mass is a little larger, since a molecule of carbon dioxide is heavier than one of nitrogen.
:::

::: answer exr:ghg-sun-layer
(b) $\qty{290.7}{K}$. (c) It cools the surface, from $\qty{303.7}{K}$ to $\qty{290.7}{K}$.
:::

::: hint exr:ghg-sun-layer
The planet still sends $\sigma T_\mathrm{a}^4 = F$ to space. The layer takes in $A + \sigma T_\mathrm{s}^4$ and sends out $2\sigma T_\mathrm{a}^4$.
:::

::: answer exr:ghg-1959
(a) $\qty{112.7}{mol/m^2}$ and $\qty{4.96}{kg/m^2}$. (b) $\qty{2.66}{m}$. (c) By 34 percent.
:::

::: solution exr:ghg-1959
(a) The column of air is $\qty{3.565e5}{mol/m^2}$ (@ex:ghg-column). The carbon dioxide is $315.98\times10^{-6} \times \qty{3.565e5}{mol/m^2} = \qty{112.7}{mol/m^2}$, with the mass $\qty{112.7}{mol/m^2} \times \qty{0.04401}{kg/mol} = \qty{4.96}{kg/m^2}$. (b) $h = nRT/p = \qty{112.7}{mol/m^2} \times \const{R} \times \qty{288}{K}/\qty{101325}{Pa} = \qty{2.66}{m}$. (c) $424.61/315.98 = 1.344$, a growth of 34 percent, from $\qty{2.66}{m}$ to $\qty{3.58}{m}$.
:::

::: answer exr:ghg-cell
(a) $\kappa = \qty{2.0}{m^2/kg}$. (b) $\qty{0.35}{kg/m^2}$. (c) $1.6 \times 10^{-6}$.
:::

::: solution exr:ghg-cell
(a) The values of $\ln(P/P_0)$ are 0, −0.400, −0.801, −1.20, −1.60 and −2.00. They lie on a straight line through the origin with the slope $-\qty{2.0}{m^2/kg}$, so by @eq:ghg-beam $\kappa = \qty{2.0}{m^2/kg}$. (b) $P/P_0 = 1/2$ when $\kappa\Sigma = \ln 2$, so $\Sigma = 0.693/\qty{2.0}{m^2/kg} = \qty{0.35}{kg/m^2}$, about 5 percent of the column of the Earth. (c) $e^{-2.0 \times 6.66} = e^{-13.3} = 1.6 \times 10^{-6}$. Even in the wing of the band, the carbon dioxide of the air lets almost none of this wavelength through from the ground to space.
:::

::: answer exr:ghg-bt
(a) About $\qty{298}{K}$ and about $\qty{217}{K}$. (b) $\qty{11.0}{km}$. (c) 3.5 times.
:::

::: solution exr:ghg-bt
(a) The window near $\qty{900}{cm^-1}$ reads about $\qty{298}{K}$, close to the warm sea. Near $\qty{680}{cm^-1}$ the curve jumps from line to line between $\qty{213}{K}$ and $\qty{220}{K}$, about $\qty{217}{K}$. (b) $(\qty{288.15}{K} - \qty{216.65}{K})/\qty{6.5}{K/km} = \qty{11.0}{km}$. The infrared near $\qty{680}{cm^-1}$ thus comes from about $\qty{11}{km}$ or higher. (c) At $\qty{667}{cm^-1}$, $hc\tilde\nu/(k_\mathrm{B}T)$ is $1.4388 \times 667/298 = 3.220$ and $1.4388 \times 667/216 = 4.443$. The ratio is $(e^{4.443} - 1)/(e^{3.220} - 1) = 84.0/24.0 = 3.5$. In this band the Earth sends out less than a third of what the sea would send through clear air.
:::
