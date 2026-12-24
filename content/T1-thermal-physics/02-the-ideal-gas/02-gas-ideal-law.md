---
title: The ideal-gas law
---

The equation of state of @sec:gas-laws left a question: what is the constant $pV/T$ for a given gas? Part of the answer is easy. Double the amount of gas, at the same pressure and temperature, and the volume doubles. So the constant is proportional to the amount of gas. The rest is a surprise. Count the amount in moles, and the constant is the same for every gas.

## The amount of substance

To count the amount of gas, we have to count its molecules, and there are a great many of them. A breath holds about $10^{22}$. So physics and chemistry count them in a large unit. The **amount of substance** $n$ of a sample is the number $N$ of its particles counted in moles:
$$ n = \frac{N}{N_\mathrm{A}} , $$ {#eq:gas-amount}
where the Avogadro constant $N_\mathrm{A} = \const{N_A}$ is exact. Since 2019, one mole is that number of particles [@bipm2019]. It is fixed in the same way as the Boltzmann constant, which fixes the kelvin. The particles must be named, because a mole of oxygen molecules has two moles of oxygen atoms.

How heavy is a mole? Its mass is the molar mass $M$. Nitrogen, $\mathrm{N_2}$, has the molar mass \qty{28.01}{g/mol}, so each of its molecules has the mass
$$ m = \frac{M}{N_\mathrm{A}} = \frac{\qty{0.02801}{kg/mol}}{\qty{6.022e23}{mol^{-1}}} = \qty{4.65e-26}{kg} . $$
Dry air is a mixture of about 78 % nitrogen, 21 % oxygen and 1 % argon by number. Its mean molar mass is \qty{28.96}{g/mol}. A sample of mass $m_\text{s}$ has $n = m_\text{s}/M$ moles.

## Avogadro's law and the molar volume

Why should a mole of every gas behave alike? The first hint came from chemistry. In 1811 Amedeo Avogadro read the results of Gay-Lussac on the volumes of reacting gases [@avogadro1811]. Two volumes of hydrogen and one of oxygen give two volumes of steam, at the same pressure and temperature. The volumes stand in small whole numbers. Avogadro proposed a reason: equal volumes of all gases, at the same pressure and temperature, hold the same number of molecules. Then the small whole numbers count the molecules that react. The hypothesis took fifty years to be accepted.

If Avogadro was right, one mole of any gas at a given pressure and temperature fills the same volume, the molar volume. At \qty{0}{°C} and \qty{101.325}{kPa}, it is \qty{22.414}{L}. How close do real gases come? @fig:gas-molar-volume compares five of them. Helium and hydrogen take 0.05 and 0.06 % more room, and carbon dioxide takes 0.7 % less. Lower the pressure, and these differences shrink in proportion.

::: figure fig:gas-molar-volume {fig=t1-02-molar-volume width=0.8}
The volume of one mole of five gases at \qty{0}{°C} and \qty{101.325}{kPa}, from their measured second virial coefficients [@dymond1980]. The dashed line is the molar volume of the ideal gas, \qty{22.414}{L}. The axis starts at \qty{22.0}{L} to show the differences, which are 0.7 % at most.
:::

## The ideal gas and its law

Now put the three facts together. For a fixed amount of gas, $pV/T$ is a constant. The constant is proportional to the amount. And by Avogadro's law, it is the same for one mole of any gas. Call its value for one mole $R$. Then for $n$ moles
$$ pV = nRT . $$ {#eq:gas-ideal-law}
The molar gas constant $R = \const{R}$ is the product $N_\mathrm{A} k_\mathrm{B}$, so it too is exact since 2019. To count molecules instead of moles, put $n = N/N_\mathrm{A}$ in @eq:gas-ideal-law:
$$ pV = N k_\mathrm{B} T . $$ {#eq:gas-ideal-law-n}
Chemistry uses the form with moles, and physics often the form with molecules. They are one law.

::: definition def:gas-ideal (The ideal gas)
An **ideal gas** is a gas whose equation of state is $pV = nRT$ in every state. The relation $pV = nRT = N k_\mathrm{B} T$ is the **ideal-gas law**.
:::

No real gas is ideal, but every gas comes close to it at low pressure. The air of a room is within 0.1 % of it. This is the law that Chapter 1 used for the gas thermometer, and it holds best where that thermometer works best. Where does it fail? @sec:gas-mixtures shows that.

What does the law tell us about the air in a room? First, it fixes the density of a gas. A volume $V$ holds the mass $nM$, so the density is
$$ \rho = \frac{nM}{V} = \frac{pM}{RT} . $$ {#eq:gas-density}
For dry air at \qty{20}{°C} and \qty{101.325}{kPa}, it gives \qty{1.204}{kg/m^3}. The law also tells how crowded the molecules are. The number in a unit volume is $N/V = p/(k_\mathrm{B}T) = \qty{2.50e25}{m^{-3}}$. One over its cube root, \qty{3.4}{nm}, is the mean spacing of the molecules. That is about ten times their size.

::: example ex:gas-tyre (A tyre on a frosty morning)
The tyre of the opening reads \qty{220}{kPa} on its gauge at \qty{30}{°C}, with the air around it at \qty{101.3}{kPa}. Find the gauge reading at \qty{-5}{°C} and at \qty{0}{°C}, if no air leaks and the volume of the tyre stays the same.

*The absolute pressure.* The gas in the tyre is at $p_1 = 220 + 101.3 = \qty{321.3}{kPa}$ and $T_1 = \qty{303.15}{K}$. At $T_2 = \qty{268.15}{K}$ the amount and the volume are the same.

*Solve.* By @eq:gas-ideal-law, $p/T = nR/V$ stays the same, so
$$ p_2 = p_1 \frac{T_2}{T_1} = \qty{321.3}{kPa} \times \frac{268.15}{303.15} = \qty{284.2}{kPa} . $$
The gauge reads $284.2 - 101.3 = \qty{183}{kPa}$. At \qty{0}{°C}, $p = \qty{321.3}{kPa} \times 273.15/303.15 = \qty{289.5}{kPa}$, and the gauge reads \qty{188}{kPa}, not zero.

*Check.* The pressure fell by 12 %, as the kelvin temperature did. Had the gauge followed the Celsius temperature, it would read below zero at \qty{-5}{°C}. The tyre would then hold air at a lower pressure than the air around it. So the line of your prediction in @fig:gas-predict should meet zero absolute pressure at \qty{-273}{°C}, not zero gauge pressure at \qty{0}{°C}.
:::

::: example ex:gas-breath (The molecules in a breath)
A quiet breath moves \qty{0.50}{L} of air at body temperature, \qty{37}{°C}, and \qty{101.3}{kPa}. Find the amount of gas and the number of molecules.

*Solve.* With $T = \qty{310.15}{K}$, @eq:gas-ideal-law-n gives
$$ N = \frac{pV}{k_\mathrm{B} T} = \frac{\qty{101300}{Pa} \times \qty{5.0e-4}{m^3}}{\qty{1.381e-23}{J/K} \times \qty{310.15}{K}} = 1.18 \times 10^{22} , $$
and $n = N / N_\mathrm{A} = \qty{0.0196}{mol}$.

*Check.* At \qty{0}{°C}, one mole fills \qty{22.4}{L}, so half a litre is about $1/45$ of a mole, \qty{0.022}{mol}. The breath is warmer, so the same volume holds 12 % fewer molecules, and that gives \qty{0.0196}{mol}.
:::

::: example ex:gas-everest (The air at the top of Everest)
At the summit of Everest the pressure is \qty{33.7}{kPa} [@west1983]. Take the air there at \qty{-25}{°C}. Find its density, and compare it with that of the air at sea level at \qty{20}{°C}.

*Solve.* By @eq:gas-density with $M = \qty{0.02896}{kg/mol}$ and $T = \qty{248.15}{K}$,
$$ \rho = \frac{\qty{33700}{Pa} \times \qty{0.02896}{kg/mol}}{\qty{8.314}{J/(mol.K)} \times \qty{248.15}{K}} = \qty{0.473}{kg/m^3} . $$
At sea level \qty{1.204}{kg/m^3}, so the ratio is 0.393.

*Check.* The pressure by itself would give the ratio $33.7/101.3 = 0.333$. But the cold air is denser, by the factor $293.15/248.15 = 1.18$, and $0.333 \times 1.18 = 0.393$. So a breath of the same volume brings the climber 39 % of the oxygen that it brings at sea level. This is why most who climb Everest use bottled oxygen.
:::

::: check chk:gas-ideal-law
1. How many molecules are in \qty{2.0}{mol} of helium? What is their mass, with $M = \qty{4.00}{g/mol}$?
2. Find the volume of \qty{1.0}{mol} of an ideal gas at \qty{20}{°C} and \qty{101.3}{kPa}.
3. Two flasks of the same volume at the same temperature and pressure hold hydrogen and carbon dioxide. Which holds more molecules? Which holds more mass?
4. Find the density of helium at \qty{20}{°C} and \qty{101.3}{kPa}. Why does a balloon of helium rise?
:::
