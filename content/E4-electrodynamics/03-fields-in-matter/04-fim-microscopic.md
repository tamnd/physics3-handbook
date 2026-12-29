---
title: Molecules and the local field
---

The permittivity is a property of a material, but it comes from its molecules. This section links the two. It defines the polarizability of one molecule and finds the field that a molecule feels inside a dense material. From the molecules it then gets the permittivity of a gas, of a liquid of non-polar molecules and of water. The gas and the non-polar liquid follow the rule to a fraction of a percent. Water does not, and the reason says something about water.

## The polarizability

A field pulls the electrons of an atom one way and its nucleus the other, and the atom gets a dipole moment. For fields far below those inside the atom, the moment is in proportion to the field. The **polarizability** $\alpha$ of an atom or a molecule is the ratio
$$ \mathbf{p} = \alpha\,\mathbf{E}_\text{loc} , $$ {#eq:fim-polarizability}
where $\mathbf{E}_\text{loc}$ is the field at the molecule, made by everything except the molecule itself. The unit of $\alpha$ is $\mathrm{C\,m^2/V}$, and $\alpha/4\pi\varepsilon_0$ is a volume. Chapter 1 found that a conducting ball of radius $a$ has $\alpha = 4\pi\varepsilon_0a^3$ (@eq:bnd-polarizability), and the hydrogen atom has $\alpha/4\pi\varepsilon_0 = 4.5\,a_0^3 = \qty{0.667e-30}{m^3}$. An atom polarizes like a metal ball about its own size.

In a gas the molecules are far apart, the field of the others is small, and $\mathbf{E}_\text{loc}$ is the applied field $\mathbf{E}$. With $n$ molecules per volume, $\mathbf{P} = n\alpha\mathbf{E}$, and
$$ \varepsilon_\mathrm{r} - 1 = \frac{n\alpha}{\varepsilon_0} \quad \text{(dilute gas)} . $$

## The local field

In a liquid or a solid the neighbours are close, and each one is a dipole. The field at a molecule is the macroscopic field $\mathbf{E}$ plus a correction from its near neighbours, and the correction is not small.

::: derivation der:fim-local-field (The local field of Lorentz)
Draw a sphere round the chosen molecule, large next to the distance between molecules and small next to the body. Split the rest of the material into the part outside the sphere and the molecules inside it. The macroscopic field $\mathbf{E}$ at the molecule is the field of the whole polarized body, which includes the sphere with its uniform polarization $\mathbf{P}$. By @eq:fim-sphere-in, that sphere by itself makes $-\mathbf{P}/3\varepsilon_0$ at its centre. So the material outside the sphere makes $\mathbf{E} + \mathbf{P}/3\varepsilon_0$ there. The molecules inside the sphere, other than the chosen one, make a sum of dipole fields at the centre. The sum is zero for a cubic lattice, and zero on average for molecules placed at random (@exr:fim-cubic). The local field is
$$ \mathbf{E}_\text{loc} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0} . $$ {#eq:fim-local-field}
:::

The sphere in this argument is drawn in the mind, and the material inside it keeps its polarization. It is not the real hole of @eq:fim-cavity, in which the material round the hole changes its polarization to suit the hole. The molecule feels a field larger than the average. The extra $\mathbf{P}/3\varepsilon_0$ comes from the material outside the imagined sphere. Its bound charge on the wall of the sphere is negative above the molecule and positive below it, and both push the molecule along the field (@fig:fim-local).

::: figure fig:fim-local {fig=e4-03-local width=1}
A molecule (accent) in a polarized material, with the macroscopic field $\mathbf{E}$ upward. (a) The imagined sphere round the molecule, with the bound charge on its wall as the material outside sees it. It is negative on the upper wall and positive on the lower wall, so that its field at the centre, $\mathbf{P}/3\varepsilon_0$, points up. (b) The dipoles inside the sphere on a cubic grid: their fields at the centre cancel.
:::

## Clausius and Mossotti

With @eq:fim-local-field the polarization of a material of $n$ molecules per volume is $\mathbf{P} = n\alpha(\mathbf{E} + \mathbf{P}/3\varepsilon_0)$. Solve for $\mathbf{P}$, write it as $\varepsilon_0(\varepsilon_\mathrm{r} - 1)\mathbf{E}$, and the result is the **Clausius-Mossotti relation**,
$$ \frac{\varepsilon_\mathrm{r} - 1}{\varepsilon_\mathrm{r} + 2} = \frac{n\alpha}{3\varepsilon_0} . $$ {#eq:fim-clausius-mossotti}
Mossotti found it in 1850 for a model of conducting balls, and Clausius in 1879 for molecules. At optical frequencies, where $\varepsilon_\mathrm{r}$ becomes the square of the refractive index, the same formula is called the Lorentz-Lorenz relation. For a dilute gas, $\varepsilon_\mathrm{r} + 2 \approx 3$ and the relation reduces to $\varepsilon_\mathrm{r} - 1 = n\alpha/\varepsilon_0$.

Chemists write it per mole. Multiply both sides by the molar volume $M/\rho$, and the left side becomes the molar polarization $P_\mathrm{m} = (\varepsilon_\mathrm{r} - 1)/(\varepsilon_\mathrm{r} + 2) \times M/\rho$, while the right side becomes $N_\mathrm{A}\alpha/3\varepsilon_0$, a property of one molecule. A gas and a liquid of the same molecules should then have the same $P_\mathrm{m}$, though their densities differ by a factor of hundreds.

::: example ex:fim-noble (Helium and argon from their permittivities)
At \qty{20}{°C} and one atmosphere, helium has $\varepsilon_\mathrm{r} - 1 = 65.0 \times 10^{-6}$ and argon $517.2 \times 10^{-6}$ [@maryott1953]. Find $\alpha/4\pi\varepsilon_0$ for each atom, and compare with the values of quantum theory and other measurements, \qty{0.2051e-30}{m^3} for helium and \qty{1.642e-30}{m^3} for argon [@schwerdtfeger2019].

*Estimate.* Hydrogen has \qty{0.67e-30}{m^3}. Helium holds two electrons in a tighter orbit, so expect less. Argon has 18 electrons, and its outer ones are farther out, so expect more.

*Solution.* The number of atoms per volume is $n = p/k_\mathrm{B}T = \qty{101325}{Pa}/(\qty{1.381e-23}{J/K} \times \qty{293.15}{K}) = \qty{2.503e25}{m^{-3}}$. @eq:fim-clausius-mossotti gives $\alpha/4\pi\varepsilon_0 = 3(\varepsilon_\mathrm{r} - 1)/[4\pi n(\varepsilon_\mathrm{r} + 2)]$. For helium this is \qty{0.2066e-30}{m^3}, and for argon \qty{1.644e-30}{m^3}.

*Check.* Helium is 0.7 % above the value from theory, while the measured $\varepsilon_\mathrm{r} - 1$ is good to about 0.6 %. Argon agrees to 0.1 %. The factor $\varepsilon_\mathrm{r} + 2$ in place of 3 changes $\alpha$ only by a part in $10^4$ here, so in a gas the local field does not matter.
:::

A liquid is the test of the local field. Molecules of carbon tetrachloride, $\mathrm{CCl_4}$, have no dipole moment of their own. In the vapour their molar polarization is \qty{28.14}{cm^3/mol} [@maryott1953]. The liquid at \qty{20}{°C} has the density \qty{1.594}{g/cm^3} [@haynes2016] and the molar mass \qty{153.82}{g/mol}, so its molar volume is \qty{96.50}{cm^3/mol}, and $n\alpha/3\varepsilon_0 = 28.14/96.50 = 0.2916$. @eq:fim-clausius-mossotti then gives $\varepsilon_\mathrm{r} = 2.235$. The measured value is 2.238 [@maryott1951]. Without the local field, $\varepsilon_\mathrm{r} - 1 = n\alpha/\varepsilon_0$ would give 1.875, far off (@fig:fim-clausius-mossotti). The local field gives the liquid about 40 % more polarization, and the relation gets it right from the vapour to the liquid, through a factor of about 300 in density from the vapour at its boiling point, \qty{77}{°C}, and one atmosphere.

::: figure fig:fim-clausius-mossotti {fig=e4-03-clausius-mossotti width=1}
$\varepsilon_\mathrm{r} - 1$ against $x = n\alpha/3\varepsilon_0$, both on log scales. The dashed line is the rule without the local field, $\varepsilon_\mathrm{r} - 1 = 3x$. The solid curve is the Clausius-Mossotti relation, $\varepsilon_\mathrm{r} - 1 = 3x/(1 - x)$, which follows it for small $x$ and runs off to infinity at $x = 1$. The points are helium and argon gas at \qty{20}{°C} and one atmosphere, from their measured permittivity and the polarizability from theory, and liquid carbon tetrachloride, with $x$ from its vapour. Liquid water, with $x = 4.1$, lies beyond $x = 1$, where the relation has no answer.
:::

## Polar molecules

A molecule with a dipole moment $p$ of its own adds a second part. Chapter 2 found that a field $E$ at the temperature $T$ turns it on average by $\langle\cos\theta\rangle = pE/3k_\mathrm{B}T$ (@ex:mpl-torque). The mean moment along the field is $p^2E/3k_\mathrm{B}T$, as if the molecule had the polarizability
$$ \alpha_\text{eff} = \alpha + \frac{p^2}{3k_\mathrm{B}T} . $$ {#eq:fim-debye}
This is the Debye term [@debye1912b]. A plot of $P_\mathrm{m}$ against $1/T$ for a vapour is a straight line, whose slope gives $p$ and whose intercept gives $\alpha$. The measured line for water vapour gives $p = 1.85$ debye and an intercept of \qty{3.9}{cm^3/mol} [@maryott1953]. At \qty{100}{°C} and one atmosphere this predicts $\varepsilon_\mathrm{r} - 1 = 5.87 \times 10^{-3}$ for steam, of which $5.47 \times 10^{-3}$ comes from turning, the value found in @exr:mpl-steam.

::: example ex:fim-water (Water at 25 °C from its molecules)
Apply @eq:fim-clausius-mossotti with @eq:fim-debye to liquid water at \qty{25}{°C}, with $p = \qty{6.17e-30}{C.m}$, or 1.85 debye, the intercept \qty{3.9}{cm^3/mol}, and the molar volume \qty{18.07}{cm^3/mol}. The measured permittivity is 78.30 [@malmberg1956].

*Estimate.* The turning part at \qty{100}{°C} was \qty{56}{cm^3/mol}, and it grows as $1/T$, so at \qty{25}{°C} it is near \qty{70}{cm^3/mol}. That is four times the molar volume.

*Solution.* The turning part is $N_\mathrm{A}p^2/(9\varepsilon_0k_\mathrm{B}T) = \qty{69.9}{cm^3/mol}$, and the total is \qty{73.8}{cm^3/mol}. So $n\alpha_\text{eff}/3\varepsilon_0 = 73.81/18.07 = 4.085$. The left side of @eq:fim-clausius-mossotti cannot exceed 1 for any positive $\varepsilon_\mathrm{r}$, so the relation has no answer.

*Check.* As $x$ grows toward 1, $\varepsilon_\mathrm{r}$ grows without bound. The relation says that water should polarize itself with no field at all, like a ferroelectric. Water does not, so the local field of Lorentz must be wrong for water.
:::

What goes wrong is the sphere of @der:fim-local-field. It assumes that the neighbours keep their polarization while the chosen molecule turns. In a polar liquid they do not. A molecule's own field turns its neighbours, and their answering field, the reaction field, turns with the molecule and gives it no torque. Onsager removed that part of the local field in 1936 [@onsager1936]. With $p = \qty{6.17e-30}{C.m}$ and the optical value $\varepsilon_\mathrm{r} = 1.333^2 = 1.78$ for the part that is not turning, his formula gives $\varepsilon_\mathrm{r} = 29$ for water at \qty{25}{°C}, a sensible number but still less than half of 78. The rest comes from the hydrogen bonds. Each molecule holds its neighbours in a net, and the net turns as a unit, so the moments of near neighbours point the same way more often than at random. Kirkwood wrote this as a factor $g$ on the turning part [@kirkwood1939], and water at \qty{25}{°C} needs $g \approx 2.8$. Water has a large permittivity because its molecules are polar and are held together in line, not because they are large.

## The permittivity of water against temperature

The data set `malmberg-water` gives the permittivity of water from 0 to \qty{100}{°C}, measured at the National Bureau of Standards with an uncertainty of 0.05 [@malmberg1956]. It falls from 87.7 at the freezing point to 55.7 at the boiling point. If the turning part were all, it would fall as $1/T$, and a fit of $\varepsilon_\mathrm{r} = a + b/T$ to the measurements gives $b = \qty{32700}{K}$ and $a = -31.6$, with no point more than 0.47 from the curve (@fig:fim-water). The fit looks good, but the constant is negative. The part that does not turn must be positive, about 1.8, so the turning part falls faster than $1/T$.

The product $\varepsilon_\mathrm{r}T$ shows it. A pure $1/T$ law would hold it constant, and it falls by 13 % from \qty{0.1}{°C} to \qty{99}{°C}, the first and last measured temperatures. The density falls by 4 % over the same range [@haynes2016]. The rest is the net of hydrogen bonds, which loosens as the water warms, so that the factor $g$ falls. @exr:fim-water-fit asks you to fit the data yourself.

::: figure fig:fim-water {fig=e4-03-water width=1}
The static permittivity of water from 0 to \qty{100}{°C} [@malmberg1956]. (a) The measured points every \qty{5}{°C} and the fit $a + b/T$ with $a = -31.6$ and $b = \qty{32700}{K}$; the misfit, at most 0.47, is drawn ten times larger below. (b) The product $\varepsilon_\mathrm{r}T$, which a turning part in $1/T$ with a positive constant would hold almost level: it falls from \qty{23960}{K} at \qty{0.1}{°C} to \qty{20830}{K} at \qty{99}{°C}, the first and last measured points.
:::

Turning takes time. A water molecule needs about ten picoseconds to follow a field, so above a few tens of gigahertz the turning part fades and only the electrons and the nuclei follow. At the frequency of light, the permittivity of water is $1.333^2 = 1.78$, the square of its refractive index. Chapter 6 follows the permittivity from the static value to the optical one. A microwave oven, at \qty{2.45}{GHz}, works below that range, where the molecules still follow the field but lag a little behind it, and the lag heats the water.

::: check chk:fim-microscopic
1. Nitrogen at \qty{20}{°C} and one atmosphere has $\varepsilon_\mathrm{r} - 1 = 548.0 \times 10^{-6}$. Find $\alpha/4\pi\varepsilon_0$ for one molecule.
2. Liquid argon has 840 times the density of argon gas at \qty{20}{°C} and one atmosphere. Use @eq:fim-clausius-mossotti to find its permittivity.
3. Why does the permittivity of a gas of polar molecules fall as it warms at fixed density, while that of a gas of non-polar molecules does not?
:::
