---
title: Ionization energies and absorption
---

Franck and Hertz took their $\qty{4.9}{V}$ for the energy that ionizes mercury. That energy, the work needed to free the outermost electron, is now known for nearly every element. Set side by side, the values show where an atom holds its electrons tightly and where it gives one up easily.

## The ionization energies of the elements

Chapter 8 defined the ionization energy of an atom (@sec:bhr-bohr-model). Here $E_\mathrm{i}$ stands for the first one, the energy that frees one electron from the neutral atom in its ground state. NIST lists $E_\mathrm{i}$ for the elements from hydrogen to hassium, $Z = 108$ [@kramida2026]. Most of the values are measured, many to six figures or better, and a few are calculated, @fig:frh-ionization.

::: figure fig:frh-ionization {fig=q1-09-ionization width=1}
The first ionization energy $E_\mathrm{i}$ of the elements against the atomic number $Z$, from the NIST Atomic Spectra Database [@kramida2026]. The noble gases (above) sit at the peaks and the alkali metals (below) in the troughs. Open circles are values that are calculated or estimated rather than measured.
:::

The graph is a saw. Each tooth starts low at an alkali metal, climbs unevenly and ends high at a noble gas. Helium has the largest value of all, $\qty{24.587}{eV}$. The next element, lithium, needs only $\qty{5.392}{eV}$. Neon has $\qty{21.565}{eV}$ and sodium $\qty{5.139}{eV}$, argon $\qty{15.760}{eV}$ and potassium $\qty{4.341}{eV}$. Cesium has the smallest value, $\qty{3.894}{eV}$; francium, one row lower, sits a little higher at $\qty{4.073}{eV}$. The noble gas peaks shrink down the table, from helium to radon at $\qty{10.749}{eV}$. Mercury, at $\qty{10.438}{eV}$, makes a smaller peak of its own, at the end of a row of the transition metals.

The saw shows that the electrons sit in shells, like the shells K, L and M of Chapter 5 (@sec:xry-xrays). A noble gas has its outer shell full, and each electron in it feels much of the charge of the nucleus. The alkali atom that follows has a single electron in a new shell, further out. The full shells below screen most of the nuclear charge from it, so it is held loosely. Within a row the charge of the nucleus grows by one at each step, and the shell does not grow much, so $E_\mathrm{i}$ climbs. The climb has small dips, for example from beryllium, $\qty{9.323}{eV}$, to boron, $\qty{8.298}{eV}$, and from nitrogen, $\qty{14.534}{eV}$, to oxygen, $\qty{13.618}{eV}$. Volume Q2 explains them with the subshells and the spin of the electrons.

::: example ex:frh-sodium-ie (The ionization energy of sodium)
Sodium has 11 electrons, 10 of them in full shells. Guess its ionization energy from Bohr's model, with the outer electron in the shell $n = 3$ and the full shells screening 10 charges. Compare with the NIST value $\qty{5.13908}{eV}$, and find the effective charge and $n^*$ that fit it.

With full screening the outer electron sees the charge $e$, as in hydrogen. Bohr's model then gives $\qty{13.606}{eV}/3^2 = \qty{1.512}{eV}$, only 29 percent of the measured value. Write the energy instead as $E_\mathrm{i} = \qty{13.606}{eV} \times Z_\mathrm{eff}^2/n^2$ with $n = 3$. This gives $Z_\mathrm{eff} = 3\sqrt{5.13908/13.6057} = 1.844$: the screening is far from complete. With the Rydberg constant of sodium, $R_\mathrm{Na}hc = \qty{13.6054}{eV}$, and $Z_\mathrm{eff} = 1$, the same value gives $n^* = \sqrt{13.6054/5.13908} = 1.627$ and the quantum defect $3 - 1.627 = 1.373$. This is the defect of the ground level 3s in @tbl:bhr-sodium-defects.
:::

The outer electron of sodium does not stay outside the core. As Q2 shows, a 3s electron spends part of its time inside the full shells, where it feels more of the nuclear charge. This binds it more strongly than full screening would. The example puts that one fact in two forms, as an effective charge larger than 1, or as an effective number $n^*$ smaller than 3.

## Excitation by light and by electrons

A cold gas also takes in energy from light. Chapter 8 showed which light: a gas absorbs the lines that start on the level its atoms sit in (@sec:bhr-sun-and-flames). Light and electrons excite the same levels, but under different rules. A photon is absorbed whole, so its energy must match the step from the ground state to a level, within the width of the line. Some steps are not allowed for one photon at all. An electron need not match. It gives the atom exactly one step and keeps the rest, so any electron above the threshold of a level can excite it.

So collisions reach levels that light cannot. No light from the ground state reaches the level $6^3P_0$ of mercury, or the two 3s levels of neon with $J = 0$ and $J = 2$. Electrons excite them all the same, and Rapior's tube read $6^3P_0$ from its spacings (@sec:frh-meaning). Light, for its part, is the sharper probe. The NIST levels come from the wavelengths of lines, measured to one part in $10^7$ or better. A Franck-Hertz curve fixes a level only to about one percent. Above $E_\mathrm{i}$ both rules change. A photon or an electron with more than $E_\mathrm{i}$ can free an electron, which carries off the rest, as in Chapter 4.

::: check chk:frh-ionization
1. Which needs more energy, to excite a neon atom to its highest 3p level or to ionize a sodium atom? By what factor?
2. Lithium has $E_\mathrm{i} = \qty{5.392}{eV}$, with its outer electron in the shell $n = 2$. Find $Z_\mathrm{eff}$.
3. Can a photon of $\qty{4.80}{eV}$ excite a mercury atom from the ground state? Can an electron of $\qty{4.80}{eV}$?
:::
