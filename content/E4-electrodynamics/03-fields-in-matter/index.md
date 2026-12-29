---
title: Fields in matter
---

Take two sheets of kitchen foil, \qty{15}{cm} square, and hold them \qty{2}{mm} apart with pieces of drinking straw. In air they make a capacitor of \qty{100}{pF}, and a \qty{9}{V} battery puts \qty{0.90}{nC} on each sheet. Lower the pair into a jar of cooking oil and connect the battery again. At the same voltage the sheets now hold \qty{2.7}{nC}, three times as much. In pure water they would hold \qty{70}{nC}, nearly eighty times as much (@fig:fim-opening). Nothing was added to the sheets, and the battery is the same. The liquid between the sheets has no net charge, and yet it lets the sheets hold more. What do the molecules of the oil and of the water do, and how does the field inside a material differ from the field outside it?

::: figure fig:fim-opening {fig=e4-03-opening width=1}
Three capacitors of the same two sheets, \qty{15}{cm} square and \qty{2}{mm} apart, each at \qty{9}{V}. (a) The sheets in air, in cooking oil and in pure water, with the charge on the upper sheet drawn as plus signs, one sign for each \qty{0.3}{nC}; the water row is cut short. (b) The charge on a log scale: \qty{0.90}{nC} in air, \qty{2.7}{nC} in oil and \qty{70}{nC} in water, the factors 1, 3 and 78. The charges are computed from $\varepsilon_\mathrm{r}$ for each medium, not measured. Tap water conducts, so the value for water needs pure water and a meter that works at a high frequency.
:::

E1 gave the first answer. The field shifts the charges in each molecule, or turns the molecules that already carry a dipole moment, and the material becomes polarized. The polarized material carries a bound charge on its faces, opposite to the free charge on the sheets next to it, and this charge cancels most of the field of the sheets. The battery must then put more charge on the sheets to keep the voltage. E1 found this for a slab that fills a capacitor, where the polarization is uniform and the bound charge sits on two flat faces (@sec:cap-dielectrics).

This chapter does the same for any shape. It finds the bound charge of a body with any polarization and the field of a polarized sphere (@sec:fim-polarization). It writes Gauss's law for the displacement $\mathbf{D}$ in differential form, finds what happens to $\mathbf{D}$ and $\mathbf{E}$ at a surface, and shows when $\mathbf{D}$ is not fixed by the free charge (@sec:fim-displacement). It then solves a slab, a sphere and a cavity in a uniform field, and finds the force that pulls a dielectric into a capacitor (@sec:fim-linear). It links the permittivity of a gas, of a liquid and of water to the polarizability of one molecule (@sec:fim-microscopic). The second part does the same for magnetized matter, with $\mathbf{M}$, $\mathbf{H}$ and the field inside a magnet.

E1 defined the polarization, the bound charge on the face of a slab, the displacement and the dielectric constant, and measured $\varepsilon_0$ with a foil capacitor. Chapter 1 of this book solved a conducting sphere in a uniform field and found the polarizability $4\pi\varepsilon_0a^3$ (@sec:bnd-spheres). Chapter 2 found the potential of a dipole and the mean field inside a source (@sec:mpl-dipole, @sec:mpl-magnetic). This chapter uses all of these with a link. Math 3.0 has the divergence theorem in math3:N9.

## Goals

After this chapter you can:

- find the bound charge of a polarized body, and the field of a uniformly polarized sphere;
- write Gauss's law for $\mathbf{D}$, use the conditions on $\mathbf{D}$ and $\mathbf{E}$ at a surface, and find the bending of field lines there;
- solve a dielectric slab, sphere and cavity in a uniform field, and find the energy and the force of a dielectric in a capacitor;
- connect the permittivity to the polarizability of a molecule through the local field, and say why water does not follow the simple rule;
- find the bound currents of a magnetized body, use $\mathbf{H}$, and read a hysteresis loop;
- find the field inside a magnetized sphere and ellipsoid, and the working point of a magnet;
- measure the permittivity of cooking oil with a capacitor of foil and straws.

## Are you ready?

This chapter builds on E1 and on Chapters 1 and 2. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:fim-ready
1. A slab with $\kappa = 4$ fills the gap of a capacitor whose plates carry $\pm\sigma$. What are the field in the slab, the polarization and the bound charge on each face? (E1, @sec:cap-dielectrics)
2. State the divergence theorem, and use it to turn Gauss's law $\oint\varepsilon_0\mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q$ into a law at each point. (E1, @sec:gau-divergence)
3. What is the potential of a dipole $\mathbf{p}$ at the origin, at the point $\mathbf{r}$? (@sec:mpl-dipole)
4. A conducting sphere of radius $a$ sits in a uniform field $E_0$. What is its dipole moment, and what is the field at its pole? (@sec:bnd-spheres)
5. A molecule with the moment $p$ sits in a field $E$ at the temperature $T$, with $pE \ll k_\mathrm{B}T$. What is its mean moment along the field? (@sec:mpl-dipole)
:::

## Predict

Before you read on, write down your answer to this question about @fig:fim-predict. A ball of glass with $\varepsilon_\mathrm{r} = 6$ sits in a uniform field $E_0$, far from any other body. Glass lowers the field in a capacitor six times. What is the field at the centre of the ball: zero, $E_0/6$, $3E_0/8$, or $E_0$? @sec:fim-linear answers it.

::: figure fig:fim-predict {fig=e4-03-predict width=0.8}
(a) A slab of glass with $\varepsilon_\mathrm{r} = 6$ fills the gap of a capacitor, and the field in it is $E_0/6$. (b) A ball of the same glass in a uniform field $E_0$, with a question mark at its centre.
:::
