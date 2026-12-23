---
title: Protons, neutrons and the mass of the nucleus
---

A gold nucleus has the charge $79e$, but its mass is 197 times the mass of a hydrogen atom. If the nucleus held only the particles of hydrogen, it would carry a charge of 197. What carries the other 118 units of mass? This section follows the answer from the masses of single atoms in 1919 to the neutron in 1932. Then it weighs nuclei with today's masses, and finds that a nucleus weighs less than its parts.

## Isotopes

The atomic weights of chemistry are averages over many atoms, so they cannot show what one atom weighs. In 1919 Francis Aston built a mass spectrograph that sorted single ions by their mass. Electric and magnetic fields bent the ions, and each mass fell on its own line of a photographic plate. Aston found that the masses of atoms are close to whole numbers, on a scale where oxygen has 16 [@aston1920]. Hydrogen, at 1.008, was the clear exception. Neon, with the atomic weight 20.2, showed two lines, at 20 and 22. Chlorine, at 35.5, is a mixture of atoms of masses 35 and 37.

Atoms with the same charge of the nucleus but different masses are **isotopes** of one element. They have the same electrons, so the same chemistry, and they sit in the same place of the periodic table. The whole number nearest to the mass of an atom in units of $m_\mathrm{u}$ is its **mass number** $A$. A nucleus has the charge $Ze$ and a mass close to $A$ times that of a hydrogen atom.

## The neutron

Before 1932 the simplest guess was that a nucleus holds $A$ protons and $A - Z$ electrons. The electrons would cancel part of the charge and add little mass. The guess had trouble, and an experiment replaced it.

In 1930 Bothe and Becker found that beryllium hit by the alpha particles of polonium gives off a radiation that crosses thick lead. In early 1932 Irène Curie and Frédéric Joliot found that this radiation knocks protons out of paraffin wax, with speeds up to nearly $\qty{3e7}{m/s}$. They took the radiation to be gamma rays. James Chadwick repeated the work in Cambridge and measured speeds up to about $\qty{3.2e7}{m/s}$ [@chadwick1932]. A gamma ray that gave a proton so much energy would need about $\qty{52}{MeV}$. The same gamma rays could then give a nitrogen nucleus at most about $\qty{0.4}{MeV}$. But some nitrogen nuclei that Chadwick saw made at least three times as many ions as such a nucleus could.

Chadwick showed that a neutral particle with about the mass of the proton explains both recoils. A body of mass $m$ that hits a body of mass $M$ at rest head on gives it the share $4mM/(m + M)^2$ of its energy. For $M = m$ this share is 1, so a particle as heavy as a proton gives a proton all its energy. He named the particle the **neutron**, and he wrote the reaction as

$$
{}^{9}_{4}\mathrm{Be} + {}^{4}_{2}\mathrm{He} \to {}^{12}_{6}\mathrm{C} + {}^{1}_{0}\mathrm{n}.
$$ {#eq:rth-chadwick}

The neutron has no charge, and its mass is $\qty{1.008665}{u}$, a little more than that of the proton, @sec:fst-units.

A nucleus holds $Z$ protons and $N$ neutrons, together called nucleons. The mass number is their total, $A = Z + N$. A nucleus is written ${}^{A}_{Z}\mathrm{X}$, or ${}^{A}\mathrm{X}$, since the symbol X of the element already fixes $Z$. Gold 197 has 79 protons and 118 neutrons. Isotopes have the same $Z$ and different $N$. @fig:rth-nuclide-chart places every nucleus whose mass is known on a chart of $N$ against $Z$. The light nuclei lie near the line $N = Z$, and the heavy ones hold more neutrons than protons: lead 208 has $N/Z = 1.54$.

::: figure fig:rth-nuclide-chart {fig=q1-06-nuclide-chart width=1 alt="A chart of the neutron number N, from 0 to 160, against the proton number Z, from 0 to 110. About 2500 small dots form a band that starts at the origin, follows a dashed line labelled N = Z up to about Z equal to 20, and then bends above it. At Z equal to 82 the band spans N from 96 to 133, and it ends near Z equal to 110 and N equal to 160. Larger dots labelled helium 4, iron 56, lead 208 and uranium 238 lie in the band."}
The chart of the nuclides: the 2550 nuclides whose masses AME2020 gives from measurements, not from estimates [@wang2021; @huang2021]. Each dot is one nuclide with $Z$ protons and $N$ neutrons. The data set is `data/Q1/ame2020`.
:::

## The mass of a nucleus

A nucleus is held together, so taking it apart costs energy. By $E = mc^2$, @eq:fst-rest-energy, the parts must then weigh more than the whole. Today the masses of most stable atoms are known to a few keV or better. The Atomic Mass Evaluation of 2020, AME2020, collects them [@wang2021]. Masses are given for neutral atoms, with their electrons, in the unit $m_\mathrm{u}$ of @eq:fst-mass-unit.

Take an atom with $Z$ protons and $N$ neutrons, and its mass $m(A, Z)$. Its parts are $Z$ atoms of hydrogen 1 and $N$ neutrons. The **mass defect** is the mass that goes missing when they join:

$$
\Delta m = Zm(^{1}\mathrm{H}) + Nm_\mathrm{n} - m(A, Z).
$$ {#eq:rth-mass-defect}

The $Z$ electrons of the hydrogen atoms cancel the $Z$ electrons of the atom. The energies that bind the electrons are left out: they are below $\qty{1}{MeV}$ even for uranium. The energy $\Delta m\,c^2$ is the binding energy $B$ of the nucleus: the energy needed to take it apart into free protons and neutrons.

::: example ex:rth-helium-binding (The binding energy of helium 4)
AME2020 gives $m(^{1}\mathrm{H}) = \qty{1.007825031898}{u}$, $m_\mathrm{n} = \qty{1.00866491590}{u}$ and $m(^{4}\mathrm{He}) = \qty{4.00260325413}{u}$ [@wang2021]. Find the binding energy of helium 4 and its share per nucleon.

*Solution.* By @eq:rth-mass-defect, $\Delta m = 2 \times \qty{1.007825031898}{u} + 2 \times \qty{1.00866491590}{u} - \qty{4.00260325413}{u} = \qty{0.0303766}{u}$. That is 0.76 percent of the mass. With $m_\mathrm{u}c^2 = \qty{931.494}{MeV}$, $B = \qty{28.296}{MeV}$, and $B/A = \qty{7.074}{MeV}$ per nucleon. The bond of the electron in hydrogen is $\qty{13.6}{eV}$, so a nucleon is bound about half a million times more strongly than an electron.
:::

@fig:rth-binding plots $B/A$ for all the nuclides of AME2020. It rises steeply from $\qty{1.112}{MeV}$ for hydrogen 2 to $\qty{7.074}{MeV}$ for helium 4. Its highest value is $\qty{8.7946}{MeV}$ for nickel 62, a little above iron 56 with $\qty{8.7904}{MeV}$. From there it falls slowly: uranium 238 has $\qty{7.570}{MeV}$. For the nuclei found in nature above carbon 12, $B/A$ lies between 7.4 and $\qty{8.8}{MeV}$.

::: figure fig:rth-binding {fig=q1-06-binding width=1 alt="A plot of the binding energy per nucleon in MeV, from 0 to 9, against the mass number A, from 0 to 270. About 2500 small dots form a curve that rises steeply from about 1 at A equal to 2, with a high point labelled helium 4 near 7.1 at A equal to 4. The curve reaches its top near 8.8 at A between 56 and 62, where iron 56 and nickel 62 are labelled, and falls slowly to about 7.6 at A equal to 238, where uranium 238 is labelled. Below the top of the curve the light nuclei spread down by several MeV, and those above A equal to 60 by less than 1 MeV."}
The binding energy per nucleon, $B/A$, of the 2548 nuclides with $A \ge 2$ whose masses AME2020 gives from measurements [@wang2021]. The nuclides far from the middle of the band of @fig:rth-nuclide-chart lie below the top of the curve.
:::

That $B/A$ is nearly the same for all nuclei says that a nucleon is bound only to its neighbours. If each nucleon pulled on all the others, $B$ would grow as $A^2$. The force between nucleons has a short reach, a few femtometres, as @sec:rth-size found. The curve also tells where nuclear energy comes from. Light nuclei that join into a heavier one move up the curve, and so do heavy nuclei that split. In both cases energy is set free. H1 treats these processes.

## The density of nuclear matter

By @eq:rth-radius-law the volume of a nucleus is in proportion to $A$, and by @fig:rth-binding its mass is close to $A\,m_\mathrm{u}$. So every nucleus has about the same density.

::: example ex:rth-density (The density of a nucleus)
Find the density of nuclear matter with $r_0 = \qty{1.2248}{fm}$ from @sec:rth-size.

*Solution.* A nucleon takes the volume $\frac{4}{3}\pi r_0^3 = \qty{7.697}{fm^3}$, so there are 0.130 nucleons per $\mathrm{fm^3}$. The density is
$$
\rho = \frac{m_\mathrm{u}}{\frac{4}{3}\pi r_0^3} = \frac{\qty{1.6605e-27}{kg}}{\qty{7.697e-45}{m^3}} = \qty{2.16e17}{kg/m^3}.
$$
This is $2.2 \times 10^{14}$ times the density of water. A teaspoon of $\qty{5}{cm^3}$ of nuclear matter would have the mass $\qty{1.1e12}{kg}$. The only large bodies with this density are neutron stars.
:::

An atom of gold is about $\qty{0.32}{nm}$ across and its nucleus about $\qty{14}{fm}$, a ratio of about 23,000. The nucleus holds 99.98 percent of the mass in $10^{-13}$ of the volume. This is the atom that Rutherford's alpha particles found.

::: check chk:rth-protons-neutrons
1. How many protons and neutrons does uranium 238 hold?
2. Why do the masses of the electrons cancel in @eq:rth-mass-defect?
3. Iron 56 has $B/A = \qty{8.79}{MeV}$. Find its binding energy.
:::
