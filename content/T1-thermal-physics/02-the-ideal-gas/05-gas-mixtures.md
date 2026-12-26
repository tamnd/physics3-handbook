---
title: Mixtures and real gases
---

Every breath you take is a mixture: nitrogen, oxygen, argon, carbon dioxide and water vapour. Your lungs care about the oxygen, not about the rest. So how much of the pressure of the air belongs to the oxygen? This section answers that first. Then it asks how far a real gas departs from the ideal-gas law as we squeeze it.

## Dalton's law

In an ideal gas the molecules do not act on one another between hits. So a molecule of oxygen in the air hits a wall as if the nitrogen were not there. Each gas of a mixture then pushes on the walls as it would if it filled the container by itself.

::: definition def:gas-partial (Partial pressure)
Let one gas of a mixture fill the whole volume of the mixture by itself, at the same temperature. The pressure that it would then have is its **partial pressure** $p_i$.
:::

John Dalton found in 1801 that the pressure of a mixture of gases is the sum of their partial pressures,
$$ p = p_1 + p_2 + p_3 + \cdots . $$ {#eq:gas-dalton}
For ideal gases we can see why. Put $n_i$ moles of gas $i$ in the volume $V$. Its partial pressure is $p_i = n_i RT/V$, and the sum of the $p_i$ is $nRT/V$, with $n$ the total amount. So each gas has the same share of the pressure as of the molecules:
$$ \frac{p_i}{p} = \frac{n_i}{n} = x_i , $$ {#eq:gas-partial}
where $x_i$ is the mole fraction of gas $i$, the fraction of the molecules that are of that gas.

| Gas of dry air | Mole fraction (%) | Partial pressure at \qty{101.3}{kPa} (kPa) |
| --- | --- | --- |
| Nitrogen | 78.08 | 79.1 |
| Oxygen | 20.95 | 21.2 |
| Argon | 0.93 | 0.94 |
| Carbon dioxide | 0.04 | 0.04 |

This matters for the body, because the lungs take in oxygen at a rate set by its partial pressure. The pressure of the whole air matters only through it. That is why the climbers of @ex:gas-everest feel the thin air. Divers meet the opposite limit.

::: example ex:gas-everest-oxygen (Oxygen on Everest)
The air at the summit of Everest has the pressure \qty{33.7}{kPa}. Its mole fraction of oxygen is 20.95 %, the same as at sea level. In the lungs the air is warmed to \qty{37}{°C} and filled with water vapour, whose partial pressure there is \qty{6.3}{kPa}. Find the partial pressure of oxygen in the air breathed in, at sea level and on the summit.

*Solve.* The water vapour takes \qty{6.3}{kPa} of the pressure, and the rest is dry air, 20.95 % of it oxygen. At sea level
$$ p_\mathrm{O_2} = 0.2095 \times (\qty{101.3}{kPa} - \qty{6.3}{kPa}) = \qty{19.9}{kPa} , $$
and on the summit $0.2095 \times (\qty{33.7}{kPa} - \qty{6.3}{kPa}) = \qty{5.7}{kPa}$.

*Check.* The pressure falls by the factor 3.0, but the oxygen in the lungs falls by 3.5. The water vapour takes the same \qty{6.3}{kPa} at both places, which is a larger share on the summit. With \qty{5.7}{kPa} of oxygen, a body can stay alive only at rest and after weeks at altitude [@west1983].
:::

::: example ex:gas-diving (How deep on air?)
A diver breathes air at the pressure of the water around her. A partial pressure of oxygen above about \qty{160}{kPa} can poison the nerves and cause fits. Find the partial pressure of oxygen at a depth of \qty{40}{m} in the sea, and the depth at which it reaches \qty{160}{kPa}. Take $\rho g = \qty{10.1}{kPa/m}$ for sea water.

*Solve.* At \qty{40}{m}, $p = \qty{101.3}{kPa} + 40 \times \qty{10.1}{kPa} = \qty{505}{kPa}$, and $p_\mathrm{O_2} = 0.2095 \times \qty{505}{kPa} = \qty{106}{kPa}$. The oxygen reaches \qty{160}{kPa} when $p = \qty{160}{kPa}/0.2095 = \qty{764}{kPa}$, at the depth
$$ h = \frac{\qty{764}{kPa} - \qty{101.3}{kPa}}{\qty{10.1}{kPa/m}} = \qty{66}{m} . $$
*Check.* At \qty{66}{m} the pressure is 7.5 times that at the surface, and so is each partial pressure. Divers who go deeper breathe mixtures with less oxygen. They also put helium in place of some nitrogen, because nitrogen at a high partial pressure dulls the mind.
:::

## Water vapour

Why does a bathroom mirror fog after a hot shower? Water vapour in the air is a gas like the others, with its own partial pressure. But it has a ceiling. At each temperature, its partial pressure over water can rise only to the saturated vapour pressure. This is \qty{1.23}{kPa} at \qty{10}{°C}, \qty{2.34}{kPa} at \qty{20}{°C} and \qty{4.25}{kPa} at \qty{30}{°C}. Cool the vapour, and the ceiling comes down to meet it. Below the dew point, where the two are equal, some of the vapour condenses. The relative humidity of the air is the partial pressure of the vapour divided by the saturated vapour pressure.

After the shower, the air of the bathroom is at \qty{30}{°C} and near saturation, with about \qty{4}{kPa} of vapour. The mirror is at \qty{20}{°C}, and it cools the air next to it. There the ceiling is only \qty{2.34}{kPa}, so water condenses on the glass and it fogs. A cold can from the fridge fogs on a humid day for the same reason. Chapter 12 explains why the ceiling rises so fast with the temperature.

## How ideal is a real gas?

The ideal-gas law treats molecules as points that never pull on one another. Real molecules have a size, and they pull when they come close. So the law can hold only in the limit of low pressure. How far is a real gas from it? We compare $pV$ with $nRT$. The compressibility factor
$$ Z = \frac{pV}{nRT} $$ {#eq:gas-compressibility}
is 1 for an ideal gas. At low pressure a real gas has $Z = 1 + Bp/(RT)$. Here $B$ is the second virial coefficient of @sec:tem-gas-thermometer, a volume for each mole. It is measured for each gas at each temperature [@dymond1980]. A positive $B$ means that the size of the molecules wins, and the gas is harder to squeeze than an ideal gas. A negative $B$ means that the pull between the molecules wins.

@fig:gas-real shows $Z$ for five gases at \qty{0}{°C} up to \qty{1}{MPa}, ten times the pressure of the air. Helium and hydrogen have molecules that pull weakly, and they lie 0.5 % and 0.6 % above the ideal gas there. Nitrogen and oxygen lie 0.5 % and 1.0 % below. Carbon dioxide lies 6.6 % below. Its molecules pull hard, so hard that it turns to liquid at room temperature when squeezed to about \qty{6}{MPa}.

::: figure fig:gas-real {fig=t1-02-real-gases width=0.8}
The compressibility factor $Z = pV/(nRT)$ of five gases at \qty{0}{°C}, against the pressure up to \qty{1}{MPa}. It comes from their second virial coefficients [@dymond1980]. Helium and hydrogen lie above the ideal gas ($Z = 1$, dashed), and nitrogen, oxygen and carbon dioxide below it.
:::

Which wins, the size or the pull, depends on the temperature. Fast molecules fly past one another before the pull can do much. So the sign of $B$ changes as the gas warms. For nitrogen, $B$ is \qty{-10.5}{cm^3/mol} at \qty{0}{°C} and \qty{+6.2}{cm^3/mol} at \qty{100}{°C}. In between, near \qty{54}{°C}, the pull and the size cancel. This is the Boyle temperature, where nitrogen at low pressure follows Boyle's law better than anywhere else. Room temperature is close to it, which is why the air obeys the ideal-gas law so well. Chapter 13 builds an equation of state for real gases from the size and the pull of the molecules.

::: check chk:gas-mixtures
1. A tank holds 2.0 mol of nitrogen and 0.5 mol of oxygen at a total pressure of \qty{500}{kPa}. Find the partial pressure of each gas.
2. Find the partial pressure of argon in the air at the summit of Everest, at \qty{33.7}{kPa}.
3. A gas has $Z = 0.95$ at some pressure and temperature. Does it fill more or less volume than an ideal gas would?
4. At \qty{20}{°C} the partial pressure of the water vapour in a room is \qty{1.17}{kPa}. Find the relative humidity.
:::
