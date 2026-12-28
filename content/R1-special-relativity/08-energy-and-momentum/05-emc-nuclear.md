---
title: Mass in nuclear reactions
---

@sec:emc-energy found that a body which gives off the energy $E$ loses the mass $E/c^2$. In a chemical reaction the change is far too small to weigh. In a nuclear reaction it is about a thousandth of the mass, and the masses of the atoms before and after give the energy of the reaction to within a few keV.

## The energy of a reaction

::: derivation der:emc-q (The energy of a reaction from the masses)
Particles with the masses $m_1, m_2, \ldots$ react and become particles with the masses $m'_1, m'_2, \ldots$. In the frame of the laboratory each particle has the energy $mc^2 + K$, by @eq:emc-energy. The sum of the energies is conserved (@sec:fvc-four-momentum), so

$$
\sum m_i c^2 + \sum K_i = \sum m'_j c^2 + \sum K'_j .
$$

The kinetic energy that the reaction sets free is the gain $\sum K'_j - \sum K_i$. Move the masses to the other side:

$$
Q = \sum K'_j - \sum K_i = \Big( \sum m_i - \sum m'_j \Big)\, c^2 .
$$ {#eq:emc-q}
:::

A reaction with $Q > 0$ gives out energy, and its products have less mass than what went in. A reaction with $Q < 0$ needs energy from the kinetic energy of the particles that go in. The rule holds in every frame, since the masses are invariant (@sec:emc-energy).

The tables give the masses of neutral atoms, not of bare nuclei. If the number of protons is the same on both sides of the reaction, the masses of the electrons cancel. The energies that bind the electrons are left out; they are below \qty{1}{MeV} even in uranium. Masses are given in the atomic mass unit u, a twelfth of the mass of an atom of carbon 12. Its rest energy is $m_\mathrm{u}c^2 = \qty{931.494}{MeV}$.

::: example ex:emc-dt (Deuterium and tritium)
A fusion reactor would join a nucleus of deuterium, hydrogen 2, to one of tritium, hydrogen 3: $^2\mathrm{H} + {}^3\mathrm{H} \to {}^4\mathrm{He} + \mathrm{n}$. The Atomic Mass Evaluation of 2020 gives the masses $\qty{2.014101778}{u}$, $\qty{3.016049281}{u}$, $\qty{4.002603254}{u}$ and $\qty{1.008664916}{u}$ [@wang2021]. Find the energy of the reaction, and how the helium and the neutron share it.

*Solution.* Both sides have one proton in each hydrogen atom and two in helium, so the electrons cancel. The mass before is $2.014101778 + 3.016049281 = \qty{5.030151059}{u}$. The mass after is $4.002603254 + 1.008664916 = \qty{5.011268170}{u}$. The difference is $\qty{0.018882889}{u}$, and by @eq:emc-q $Q = 0.018882889 \times \qty{931.494}{MeV} = \qty{17.589}{MeV}$. The nuclei start almost at rest, so the products fly apart with equal and opposite momenta. Their kinetic energies, $p^2/2m$, are small against $mc^2$, so they share $Q$ in the inverse ratio of their masses. The neutron takes $17.589 \times 4.0026/5.0113 = \qty{14.05}{MeV}$, and the helium the other \qty{3.54}{MeV}.

*Check.* The reaction loses $0.018882889/5.030151059 = 3.75 \times 10^{-3}$ of its mass, about four parts in a thousand.
:::

## Fission

A slow neutron that enters a nucleus of uranium 235 can split it into two lighter nuclei and a few neutrons. The pieces vary from one fission to the next.

::: example ex:emc-fission (The fission of uranium 235)
One way of splitting is $\mathrm{n} + {}^{235}\mathrm{U} \to {}^{141}\mathrm{Ba} + {}^{92}\mathrm{Kr} + 3\,\mathrm{n}$. The masses are $\qty{235.043928}{u}$ for uranium 235, $\qty{140.914404}{u}$ for barium 141, $\qty{91.926173}{u}$ for krypton 92 and $\qty{1.008665}{u}$ for the neutron [@wang2021]. Find the energy of one fission.

*Solution.* Barium has 56 protons and krypton 36, and $56 + 36 = 92$, the protons of uranium, so the electrons cancel. One neutron goes in and three come out, so two neutrons are left on the side of the products. The mass before, less these two neutrons, is $235.043928 - 2 \times 1.008665 = \qty{233.026598}{u}$. The mass after is $140.914404 + 91.926173 = \qty{232.840577}{u}$. The difference is $\qty{0.186021}{u}$, and $Q = 0.186021 \times 931.494 = \qty{173.28}{MeV}$.

*Check.* The reaction loses $0.186021/236.052593 = 7.88 \times 10^{-4}$ of its mass, about eight parts in ten thousand, a fifth as much as the fusion of @ex:emc-dt.
:::

The plant of the introduction gives out $\qty{9.47e16}{J}$ of heat in a year and loses \qty{1.05}{kg} of mass. If each fission gave \qty{173.28}{MeV}, which is $\qty{2.776e-11}{J}$, the plant would split $3.41 \times 10^{27}$ nuclei, or \qty{1331}{kg} of uranium 235. The two pieces of a fission are radioactive, and their decays add more heat later, so the true mass of uranium is somewhat less. Either way the mass that disappears is about a thousandth of the uranium that fissions.

## The binding energy

A nucleus with $Z$ protons and $N$ neutrons has less mass than its parts. The difference, times $c^2$, is the energy that would take the nucleus apart, its binding energy:

$$
B = \big( Z\,m(^1\mathrm{H}) + N\,m_\mathrm{n} - m(A, Z) \big)\, c^2 .
$$ {#eq:emc-binding}

Here $m(A, Z)$ is the mass of the atom with $A = Z + N$, and the $Z$ atoms of hydrogen bring the $Z$ electrons. The difference of masses in the brackets is the mass defect. Write $Q$ of a reaction with the help of @eq:emc-binding. If the numbers of protons and of neutrons are the same on both sides, the masses of the free protons and neutrons cancel, and

$$
Q = \sum B'_j - \sum B_i .
$$ {#eq:emc-q-binding}

A reaction gives out energy when its products are bound more tightly than what went in. @fig:emc-binding plots the binding energy for each nucleon, $B/A$. It rises from \qty{1.11}{MeV} for hydrogen 2 to \qty{7.07}{MeV} for helium 4, reaches its top of \qty{8.79}{MeV} near iron 56 and nickel 62, and falls slowly to \qty{7.59}{MeV} for uranium 235.

::: figure fig:emc-binding {fig=r1-08-binding width=1 interactive=emc-binding}
The binding energy for each nucleon against the mass number $A$, for the most tightly bound nucleus of each $A$ in the Atomic Mass Evaluation of 2020. Larger dots mark the nuclei of the two reactions and iron 56 and nickel 62 at the top. The arrows show two reactions that climb the curve. Fusion joins hydrogen 2 and hydrogen 3 into helium 4 and gives \qty{17.59}{MeV}. Fission splits uranium 235 into barium 141 and krypton 92 and gives \qty{173.28}{MeV}.
:::

Both ways climb towards the top of the curve. For fission, @eq:emc-q-binding gives $141 \times 8.3261 + 92 \times 8.5127 - 235 \times 7.5909 = \qty{173.3}{MeV}$: each of the 235 nucleons of the uranium gains about \qty{0.74}{MeV}. For fusion it gives $28.2957 - 2.2246 - 8.4818 = \qty{17.589}{MeV}$, the result of @ex:emc-dt. The light nuclei climb steeply, so fusion gives more energy for each nucleon. Near the top the curve is flat: two nuclei near iron need energy to join with each other, and one of them needs energy to split.

## The Sun

The Sun of the introduction turns hydrogen into helium. Four protons go in, and one nucleus of helium 4, two positrons and two neutrinos come out. The two positrons meet two electrons and turn into light. Count the electrons: four hydrogen atoms bring four, the helium atom keeps two, and the positrons take the other two. So the energy from the atomic masses, $4\,m(^1\mathrm{H}) - m(^4\mathrm{He})$, counts the light of the positrons too:

$$
Q = (4 \times 1.007825032 - 4.002603254) \times \qty{931.494}{MeV} = 0.028696874 \times \qty{931.494}{MeV} = \qty{26.731}{MeV} .
$$

The neutrinos carry a small part of it out of the Sun. The hydrogen loses $0.028696874/4.031300128 = 7.12 \times 10^{-3}$ of its mass. The Sun loses $\qty{4.26e9}{kg}$ each second (@ex:emc-sun), so it burns $\qty{4.26e9}{kg}/(7.12 \times 10^{-3}) = \qty{5.98e11}{kg}$ of hydrogen each second, about 600 million tonnes.

## Chemistry

A chemical reaction changes mass by the same rule, by far less. When hydrogen burns to one mole of liquid water, \qty{18.015}{g}, it gives out $\qty{285.8}{kJ}$ [@cox1989]. The mass lost is $\qty{285.8e3}{J}/c^2 = \qty{3.180e-12}{kg}$, which is $1.77 \times 10^{-10}$ of the mass. A balance that weighs \qty{18}{g} to a microgram reads one part in $1.8 \times 10^{7}$, so the change is about 300 times too small for it. @fig:emc-fractions compares the share of the mass that each kind of reaction sets free.

::: figure fig:emc-fractions {fig=r1-08-fractions width=0.9}
The share of the mass that a reaction gives out as energy, on a scale of powers of ten. The burning of hydrogen to water gives $1.8 \times 10^{-10}$, the fission of uranium 235 $7.9 \times 10^{-4}$, the fusion of deuterium and tritium $3.8 \times 10^{-3}$, and the burning of hydrogen into helium in the Sun $7.1 \times 10^{-3}$. An electron and a positron that annihilate give all their mass, 1.
:::

The scale of nuclear energy comes from the scale of nuclear binding. An electron in an atom is bound by a few electronvolts, a nucleon in a nucleus by several million.

::: check chk:emc-nuclear
1. Why do the masses of the electrons cancel in @ex:emc-fission?
2. Helium 4 has $B = \qty{28.296}{MeV}$. Find $B/A$, and the share of the mass of its parts that it has lost.
3. A reaction has $Q < 0$. Where does the energy come from?
4. Why do two nuclei of iron 56 need energy to join, and why does one nucleus of iron 56 need energy to split?
:::
