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

::: answer chk:ghg-forcing
1. By @eq:ghg-emission-height, $z_\mathrm{e} = (\qty{290}{K} - \qty{255.4}{K})/\qty{6.5}{K/km} = \qty{5.32}{km}$.
2. $\Delta F = \qty{5.35}{W/m^2} \times \ln 4 = \qty{5.35}{W/m^2} \times 1.386 = \qty{7.42}{W/m^2}$, twice the forcing of one doubling.
3. The wings. The centre is black before and after, and the black part grows at its two edges.
4. Before. The forcing is the push with the surface still at its old temperature.
:::

::: answer chk:ghg-warming
1. By @eq:ghg-equilibrium, $\Delta T_\infty = \qty{2.0}{W/m^2}/\qty{1.0}{W/(m^2 K)} = \qty{2.0}{K}$.
2. Smaller. It is a positive feedback, so its $\qty{1.30}{W/(m^2 K)}$ is taken from the Planck response in @eq:ghg-feedback-sum.
3. The ocean was still taking up heat, so the planet was not yet in balance. About $\qty{1}{W/m^2}$ still flowed in.
4. The ECS goes from $\qty{3.39}{K}$ to $\qty{3.93}{W/m^2}/\qty{1.00}{W/(m^2 K)} = \qty{3.93}{K}$. Since it grows as $1/\lambda_\mathrm{c}$, the share is $1.16/1.00 = 1.16$, a rise of 16 percent.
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

::: answer exr:ghg-dry-lapse
(a) $\qty{304.4}{K}$. (b) $\qty{255.4}{K}$, the emission temperature. (c) $\qty{3.34}{km}$.
:::

::: solution exr:ghg-dry-lapse
(a) $T_\mathrm{s} = \qty{255.4}{K} + \qty{9.76}{K/km} \times \qty{5.02}{km} = \qty{255.4}{K} + \qty{49.0}{K} = \qty{304.4}{K}$. (b) With $\Gamma = 0$, @eq:ghg-emission-height gives $T_\mathrm{s} = T_\mathrm{e} = \qty{255.4}{K}$. The gases still absorb, but the infrared that leaves is as warm as the ground, so there is no greenhouse effect. (c) $z_\mathrm{e} = (\qty{288}{K} - \qty{255.4}{K})/\qty{9.76}{K/km} = \qty{3.34}{km}$. A steeper fall needs a lower emission height for the same warm surface.
:::

::: answer exr:ghg-doublings
(a) $\qty{-2.33}{W/m^2}$. (b) $\qty{335.1}{µmol/mol}$. (c) $\qty{0.0238}{W/m^2}$ and $\qty{0.0155}{W/m^2}$ for each $\mathrm{µmol/mol}$, a ratio of 1.54.
:::

::: solution exr:ghg-doublings
(a) $\Delta F = \qty{5.35}{W/m^2} \times \ln(180/278) = \qty{5.35}{W/m^2} \times (-0.4347) = \qty{-2.33}{W/m^2}$. Less gas than in 1750 gives a negative forcing. (b) Solve $\ln(C/C_0) = 1.00/5.35 = 0.1869$. Then $C = \qty{278}{µmol/mol} \times e^{0.1869} = \qty{278}{µmol/mol} \times 1.2055 = \qty{335.1}{µmol/mol}$. (c) The first rise is $\qty{98}{µmol/mol}$ and gives $\qty{2.33}{W/m^2}$, so $\qty{0.0238}{W/m^2}$ for each $\mathrm{µmol/mol}$. The second is $\qty{146.61}{µmol/mol}$ and gives the $\qty{2.27}{W/m^2}$ of @ex:ghg-forcing-2024, so $\qty{0.0155}{W/m^2}$ for each. The ratio is $0.0238/0.0155 = 1.54$. The slope of @eq:ghg-forcing-log is $\qty{5.35}{W/m^2}/C$, so each molecule counts less when there are more.
:::

::: answer exr:ghg-keeling-future
(a) In 2067. (b) $\qty{3.68}{µmol/mol}$ a year. (c) $\qty{0.0354}{W/m^2}$ a year, 10 percent more than in 2025.
:::

::: solution exr:ghg-keeling-future
(a) Solve $0.01345\,\tau^2 + 1.873\,\tau + 369.52 = 556$. Then
$$ \tau = \frac{-1.873 + \sqrt{1.873^2 + 4 \times 0.01345 \times 186.48}}{2 \times 0.01345} = \frac{-1.873 + 3.680}{0.0269} = 67.2 , $$
so the trend reaches $\qty{556}{µmol/mol}$ in 2067. (b) $\mathrm{d}C/\mathrm{d}t = b + 2c\tau = 1.873 + 0.0269 \times 67.2 = \qty{3.68}{µmol/mol}$ a year. (c) $\qty{5.35}{W/m^2} \times 3.68/556 = \qty{0.0354}{W/m^2}$ a year. This is $0.0354/0.0321 = 1.10$ times the rate of 2025. The logarithm slows the forcing, but the faster rise of $C$ wins. (d) The quadratic is fitted to the past and has no physics in it. The future amount depends on how much carbon dioxide people send out, which no fit to the past can tell.
:::

::: answer exr:ghg-square-root
(b) By $\sqrt 2 = 1.414$. (c) $\qty{3.42}{W/m^2}$ and $\qty{4.83}{W/m^2}$. (d) The exponential band gives $\qty{3.81}{W/m^2}$ for each doubling.
:::

::: solution exr:ghg-square-root
(a) $\kappa\Sigma > 1$ means $\kappa_0\Sigma\gamma^2 > (\tilde\nu - \tilde\nu_0)^2$, or $|\tilde\nu - \tilde\nu_0| < \gamma\sqrt{\kappa_0\Sigma}$. The black part runs from $\tilde\nu_0 - \gamma\sqrt{\kappa_0\Sigma}$ to $\tilde\nu_0 + \gamma\sqrt{\kappa_0\Sigma}$, so $w = 2\gamma\sqrt{\kappa_0\Sigma}$. The edges lie far from the centre since $\kappa_0\Sigma \gg 1$, where the formula for the wings holds. (b) $\Sigma \to 2\Sigma$ multiplies $w$ by $\sqrt 2 = 1.414$. (c) The first doubling widens the band from $\qty{30}{cm^-1}$ to $\qty{42.43}{cm^-1}$, by $\qty{12.43}{cm^-1}$. It gives $\qty{12.43}{cm^-1} \times \qty{0.275}{W/(m^2.cm^-1)} = \qty{3.42}{W/m^2}$. The second widens it to $\qty{60}{cm^-1}$, by $\qty{17.57}{cm^-1}$, which gives $\qty{4.83}{W/m^2}$. (d) The band of @der:ghg-wings widens by $2\ell\ln 2 = \qty{13.86}{cm^-1}$ at each doubling, $\qty{3.81}{W/m^2}$ each time. With inverse-square wings each doubling counts $\sqrt 2$ times more than the one before, and the forcing grows as $\sqrt\Sigma$.
:::

::: answer exr:ghg-methane
(a) $\qty{0.623}{W/m^2}$, about a sixth of the $\qty{3.71}{W/m^2}$ of carbon dioxide. (b) $\qty{4.309e-4}{W/m^2}$ and $\qty{1.466e-5}{W/m^2}$, a ratio of 29.
:::

::: solution exr:ghg-methane
(a) $\Delta F = \qty{0.036}{W/m^2} \times (\sqrt{3490} - \sqrt{1745}) = \qty{0.036}{W/m^2} \times (59.076 - 41.773) = \qty{0.623}{W/m^2}$. This is $0.623/3.71 = 0.17$ of a doubling of carbon dioxide. (b) For methane, $\mathrm{d}\Delta F/\mathrm{d}M = \qty{0.036}{W/m^2}/(2\sqrt M) = \qty{0.036}{W/m^2}/(2 \times 41.773) = \qty{4.309e-4}{W/m^2}$ for each $\mathrm{nmol/mol}$. For carbon dioxide, $\mathrm{d}\Delta F/\mathrm{d}C = \qty{5.35}{W/m^2}/C = \qty{5.35}{W/m^2}/365 = \qty{0.01466}{W/m^2}$ for each $\mathrm{µmol/mol}$. That is $\qty{1.466e-5}{W/m^2}$ for each $\mathrm{nmol/mol}$. The ratio is $4.309/0.1466 = 29.4$, about 29. (c) There is far less methane. From 1750 to 1998 carbon dioxide rose by $\qty{87}{µmol/mol}$, or $87\,000$ $\mathrm{nmol/mol}$. Methane rose by $\qty{1045}{nmol/mol}$, 83 times less.
:::

::: answer exr:ghg-clouds
(a) At $-0.10$: $\lambda_\mathrm{c} = \qty{1.68}{W/(m^2 K)}$ and ECS $\qty{2.34}{K}$. At 0.94: $\qty{0.64}{W/(m^2 K)}$ and $\qty{6.14}{K}$. (b) No: $\qty{1.05}{K}$ below and $\qty{2.75}{K}$ above. (c) $\qty{0.79}{W/(m^2 K)}$.
:::

::: solution exr:ghg-clouds
(a) The ends of the range lie $\qty{0.52}{W/(m^2 K)}$ on each side of 0.42. A cloud feedback of $-0.10$ gives $\lambda_\mathrm{c} = 1.16 + 0.52 = \qty{1.68}{W/(m^2 K)}$ and an ECS of $3.93/1.68 = \qty{2.34}{K}$. A cloud feedback of 0.94 gives $\lambda_\mathrm{c} = 1.16 - 0.52 = \qty{0.64}{W/(m^2 K)}$ and $3.93/0.64 = \qty{6.14}{K}$. (b) The ECS lies $3.39 - 2.34 = \qty{1.05}{K}$ below the middle and $6.14 - 3.39 = \qty{2.75}{K}$ above it. The ECS grows as $1/\lambda_\mathrm{c}$, which rises steeply as $\lambda_\mathrm{c}$ gets small. So an even range of feedbacks gives a range of warming with a long tail on the warm side. (c) An ECS of $\qty{5}{K}$ needs $\lambda_\mathrm{c} = 3.93/5 = \qty{0.786}{W/(m^2 K)}$, which is $1.16 - 0.786 = 0.374$ less than the sum. The cloud feedback must be $0.42 + 0.374 = \qty{0.79}{W/(m^2 K)}$, inside its very likely range.
:::

::: answer exr:ghg-ramp
(c) $\qty{0.277}{K}$ a decade, and a lag of $\qty{0.221}{K}$. (d) $\qty{0.161}{K}$ a decade.
:::

::: solution exr:ghg-ramp
(a) The slope of the trial solution is $\mathrm{d}\Delta T/\mathrm{d}t = (r/\lambda_\mathrm{c})(1 - e^{-t/\tau})$. With $c_\mathrm{a} = \lambda_\mathrm{c}\tau$, the left side of @eq:ghg-response is $r\tau(1 - e^{-t/\tau})$. The right side is $rt - r[t - \tau(1 - e^{-t/\tau})] = r\tau(1 - e^{-t/\tau})$, the same. At $t = 0$ the bracket is zero, so $\Delta T = 0$. (b) For $t \gg \tau$, $e^{-t/\tau}$ is near zero, and $\Delta T = (r/\lambda_\mathrm{c})(t - \tau)$. The equilibrium warming of the forcing $rt$ is $rt/\lambda_\mathrm{c}$, so $\Delta T$ lags it by $r\tau/\lambda_\mathrm{c}$. The planet stays at the equilibrium of the forcing of $\tau$ earlier. (c) The rate is $r/\lambda_\mathrm{c} = \qty{0.0321}{W/m^2}/\qty{1.16}{W/(m^2 K)} = \qty{0.0277}{K}$ a year, or $\qty{0.277}{K}$ a decade. The lag is $0.0321 \times 8.0/1.16 = \qty{0.221}{K}$. (d) In @eq:ghg-deep-ocean, $\lambda_\mathrm{c} + \kappa_\mathrm{o}$ takes the place of $\lambda_\mathrm{c}$. The rate is $0.0321/2.00 = \qty{0.0161}{K}$ a year, or $\qty{0.161}{K}$ a decade. Only the forcing of carbon dioxide is in $r$; the other forcings change the rate too.
:::

::: answer exr:ghg-imbalance
(a) $\lambda_\mathrm{c} = \qty{1.34}{W/(m^2 K)}$, ECS $\qty{2.93}{K}$. (b) $\lambda_\mathrm{c} = \qty{1.07}{W/(m^2 K)}$, ECS $\qty{3.67}{K}$.
:::

::: solution exr:ghg-imbalance
(a) $\lambda_\mathrm{c} = (\Delta F - N)/\Delta T = (2.43 - 1.05)/1.03 = \qty{1.34}{W/(m^2 K)}$. The ECS is $3.93/1.34 = \qty{2.93}{K}$. (b) $\lambda_\mathrm{c} = (2.43 - 1.33)/1.03 = \qty{1.07}{W/(m^2 K)}$, and the ECS is $3.93/1.07 = \qty{3.67}{K}$. (c) The imbalance is a mean over other years than the forcing and the warming. The answer changes a lot with the years chosen, as (a) and (b) show. The forcing of the aerosols is uncertain, and an error in $\Delta F$ goes straight into $\lambda_\mathrm{c}$. The feedbacks of the warming so far need not be those of the planet near its new equilibrium. Short records also hold natural swings of the ocean that are not a reply to the forcing.
:::

::: answer exr:ghg-setting
(a) $t_\text{z} = 0.657$, $t_\text{F} = 0.501$, $F_\text{down} = \qty{327.7}{W/m^2}$. (b) $\qty{330.8}{W/m^2}$. (c) About $\qty{8}{W/m^2}$ and $\qty{5}{W/m^2}$ too low, both more than the $\qty{4}{W/m^2}$ of the reading.
:::

::: solution exr:ghg-setting
(a) $L_\text{z} = 0.95 \times \qty{53.50}{W/m^2} = \qty{50.83}{W/m^2}$, so $\varepsilon_\text{z} = 50.83/148.05 = 0.343$ and $t_\text{z} = 0.657$. From @tbl:ghg-lab-flux, $t_\text{F} = 0.436 + 0.57 \times (0.550 - 0.436) = 0.501$. Then $F_\text{down} = \qty{401.9}{W/m^2} - 0.501 \times \qty{148.05}{W/m^2} = \qty{327.7}{W/m^2}$. (b) $L_\text{z} = \qty{53.50}{W/m^2}$ gives $\varepsilon_\text{z} = 0.361$ and $t_\text{z} = 0.639$. Then $t_\text{F} = 0.436 + 0.39 \times 0.114 = 0.480$ and $F_\text{down} = \qty{401.9}{W/m^2} - 0.480 \times \qty{148.05}{W/m^2} = \qty{330.8}{W/m^2}$. (c) The first student is $336 - 327.7 = \qty{8.3}{W/m^2}$ low, the second $\qty{5.2}{W/m^2}$ low. Both errors are larger than the $\qty{4}{W/m^2}$ of a reading $\qty{3}{K}$ off. The term left out in (a) is $0.05 \times \qty{148.05}{W/m^2} = \qty{7.40}{W/m^2}$, 13 percent of the whole $L_\text{z}$. A cold sky sends so little that a small share of the warm ground counts.
:::

::: answer exr:ghg-hemisphere
(c) 0.334, against 0.335 in the table. (d) $n = 1.58$.
:::

::: solution exr:ghg-hemisphere
(a) With $t_\text{z} = 1$, $t_\text{F} = 2\int_0^1 \mu\,\mathrm{d}\mu = 2 \times \tfrac12 = 1$. A sky that lets all through straight up lets all through in every direction. (b) As $\mu \to 0$, $1/\mu$ grows without limit, so $t_\text{z}^{1/\mu} \to 0$. A line of sight along the ground passes through so much air that it is black. The weight $\mu$ also goes to zero there. (c) The values $f = 2\mu\,(0.5)^{1/\mu}$ at $\mu = 0$, 0.25, 0.5, 0.75 and 1 are 0, 0.03125, 0.25, 0.59528 and 1. Then
$$ t_\text{F} \approx \frac{0.25}{3}\left[0 + 4 \times 0.03125 + 2 \times 0.25 + 4 \times 0.59528 + 1\right] = \frac{0.25}{3} \times 4.00612 = 0.334 . $$
@tbl:ghg-lab-flux gives 0.335, which differs by 0.001. (d) $n = \ln 0.335/\ln 0.5 = 1.58$. The whole sky lets through as much as one slant line through 1.58 times the air straight up. That line lies at $\arccos(1/1.58) = \qty{51}{°}$ from straight up.
:::
