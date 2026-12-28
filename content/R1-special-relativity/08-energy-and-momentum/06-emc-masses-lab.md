---
title: "Lab: the curve of binding energy from the masses"
---

@fig:emc-binding was drawn from a table of atomic masses. In this lab you draw it yourself from the same table, find its top, and use it to judge which reactions give out energy. Every number comes from @eq:emc-binding and @eq:emc-q and a list of measured masses.

::: lab lab:emc-binding (The curve of binding energy from the masses) {kind=data data=ame2020}
*Kit.* A computer with Python or a spreadsheet.

*Data.* The data set `ame2020` holds the measured masses of the Atomic Mass Evaluation of 2020 [@wang2021; @huang2021], one row for each of 2550 nuclides. Each row gives $Z$, $N$, $A$, the symbol of the element, the mass of the neutral atom in micro-u with its uncertainty, and the binding energy for each nucleon that the evaluation itself computed. The first two rows are the neutron and the atom of hydrogen 1.

*Steps.*

1. Load the file. Keep the rows with $A \ge 2$.
2. For each row, find the binding energy $B$ by @eq:emc-binding, with $m(^1\mathrm{H})$ and $m_\mathrm{n}$ from the first two rows and $m_\mathrm{u}c^2 = \qty{931.494}{MeV}$. Divide by $A$.
3. Compare your $B/A$ with the column of the evaluation. The two should agree to a fraction of an electronvolt; a larger gap means an error in a mass or in the unit.
4. Plot $B/A$ against $A$ for all rows. For each $A$, mark the row with the largest $B/A$.
5. Find the three nuclides with the largest $B/A$.
6. Each mass in @eq:emc-binding brings its uncertainty into $B$. The mass of the neutron enters $N$ times, so its uncertainty counts $N$ times, and the same holds for hydrogen 1 and $Z$. Find the uncertainty of $B/A$ for helium 4, iron 56 and uranium 235, and see which mass gives most of it.
7. Find $Q$ by @eq:emc-q for three reactions: uranium 235 split into two equal halves, $\mathrm{n} + {}^{235}\mathrm{U} \to {}^{117}\mathrm{Pd} + {}^{116}\mathrm{Pd} + 3\,\mathrm{n}$; two nuclei of iron 56 joined into tellurium 112; and the alpha decay of polonium 210 into lead 206. Find each $Q$ a second time from your binding energies by @eq:emc-q-binding.
:::

## What you should find

The file has 2548 nuclides with $A \ge 2$, and your $B/A$ agrees with the column of the evaluation to better than \qty{0.001}{keV}. The curve rises steeply to helium 4 and has its top among the nuclei near iron. The three most tightly bound nuclides are nickel 62 with \qty{8.7946}{MeV}, iron 58 with \qty{8.7923}{MeV} and iron 56 with \qty{8.7904}{MeV}. Nickel 62 beats iron 58 by \qty{2.3}{keV} for each nucleon, and iron 56 by \qty{4.2}{keV}. Below the top line of @fig:emc-binding the rows spread down: for each $A$, the nuclides with too many or too few neutrons are bound less.

The uncertainties are tiny. For iron 56 and uranium 235 the mass $m(A, Z)$ gives almost all of it, and $B/A$ is uncertain by \qty{0.005}{keV} for both. For helium 4 the neutrons give most of it. The mass of a neutron is uncertain by 0.00047 micro-u, that of helium 4 by 0.00016 micro-u. Two neutrons bring 0.00094 micro-u, or \qty{0.88}{eV}, so $B/A$ of helium 4 is uncertain by $\qty{2e-4}{keV}$, as the column of the evaluation says. For half of the nuclides it is below \qty{0.05}{keV}, about five parts in a hundred million of the rest energy of a nucleon. The largest, up to about \qty{50}{keV}, belong to light nuclei that live too briefly to weigh well, such as lithium 4.

The three reactions give these values.

| Reaction | $Q$ (MeV) |
| --- | --- |
| $\mathrm{n} + {}^{235}\mathrm{U} \to {}^{117}\mathrm{Pd} + {}^{116}\mathrm{Pd} + 3\,\mathrm{n}$ | 181.03 |
| $^{56}\mathrm{Fe} + {}^{56}\mathrm{Fe} \to {}^{112}\mathrm{Te}$ | $-43.65$ |
| $^{210}\mathrm{Po} \to {}^{206}\mathrm{Pb} + {}^{4}\mathrm{He}$ | 5.408 |

The split into equal halves gives a little more than the split of @ex:emc-fission, since the two palladium nuclei are bound more tightly, on average, than barium and krypton. Two nuclei of iron would need \qty{43.65}{MeV} to join: past the top, fusion costs energy. @eq:emc-q and @eq:emc-q-binding give the same values, since they use the same masses.

::: example ex:emc-polonium (The alpha decay of polonium 210)
Polonium 210 decays into lead 206 and a nucleus of helium 4. The atomic masses are $\qty{209.982874}{u}$, $\qty{205.974465}{u}$ and $\qty{4.002603}{u}$ [@wang2021]. Find $Q$, and the kinetic energy of the helium nucleus.

*Solution.* Polonium has 84 protons, lead 82 and helium 2, so the electrons cancel. The products have $205.974465 + 4.002603 = \qty{209.977068}{u}$, and the difference is $\qty{0.005806}{u}$. By @eq:emc-q, $Q = 0.005806 \times 931.494 = \qty{5.408}{MeV}$. The nucleus at rest breaks into two pieces with equal and opposite momenta, and the light one takes the larger share. The helium gets $5.408 \times 205.974/209.977 = \qty{5.305}{MeV}$.

*Check.* $Q$ is positive, so polonium 210 can decay without any push. The decay loses $0.005806/209.982874 = 2.8 \times 10^{-5}$ of the mass, much less than a fission.
:::

The lab measures nothing new; it reads a table. But the table holds the masses of the atoms, and every energy of a reaction in this section follows from them by $E = mc^2$.

::: check chk:emc-masses-lab
1. Why has hydrogen 1 no point on the curve?
2. In which direction along the curve must a reaction move to give out energy?
3. The uncertainty of the mass of a nuclide is 1 micro-u. What is the uncertainty of its binding energy?
:::
