---
title: Summary
---

- Currents make magnetic fields. The Biot-Savart law gives the field of a current element, $\mathrm{d}\mathbf{B} = (\mu_0/4\pi)\,I\,\mathrm{d}\boldsymbol{\ell}\times\hat{\mathbf{r}}/r^2$, and the field of a circuit is the sum over its elements. The field goes round the element, at right angles to $\mathrm{d}\boldsymbol{\ell}$ and to $\hat{\mathbf{r}}$.
- The magnetic constant is $\mu_0 = \qty{1.25663706127e-6}{N/A^2}$, so $\mu_0/4\pi$ is $10^{-7}$ in SI units to one part in $10^9$.
- A long straight wire: $B = \mu_0 I/(2\pi r)$, in circles round the wire by the right-hand rule. A wire of length $L$ gives this field out to about $L/4$, and $\mu_0 I L/(4\pi r^2)$ far away.
- A circular loop on its axis: $B = \mu_0 I R^2/(2(R^2 + z^2)^{3/2})$, with $\mu_0 I/(2R)$ at the centre. Far away the loop is a magnetic dipole with the moment $m = IA$, and its field has the same form as the field of an electric dipole.
- Two parallel wires: $F/L = \mu_0 I_1 I_2/(2\pi d)$. Currents in the same direction attract, and opposite currents repel. From 1948 to 2019 this force defined the ampere and made $\mu_0$ exactly $4\pi \times 10^{-7}\ \mathrm{N/A^2}$. Since 2019 $e$ is exact, and $\mu_0$ is measured.
- Ampère's law: $\oint \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc}$ for steady currents. Only the current through the curve counts, with the sign of the right-hand rule.
- With symmetry, an Amperian loop gives the field. Thick wire: $\mu_0 I r/(2\pi a^2)$ inside, $\mu_0 I/(2\pi r)$ outside. Long solenoid: $\mu_0 n I$ inside, the same at every point and for every radius, and zero outside. Toroid: $\mu_0 N I/(2\pi r)$ inside the ring, zero outside.
- The curl is the circulation for each unit of area, and Stokes' theorem adds it over a surface. At each point, $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$: the field turns only where a current flows.
- $\nabla\cdot\mathbf{B} = 0$: the flux of $\mathbf{B}$ through every closed surface is zero. No magnetic monopole has ever been found. The field lines of $\mathbf{B}$ have no ends, and a magnet cut in two gives two magnets.
- Two equal coils on one axis, one radius apart, make a Helmholtz coil: the $z^2$ term of the field at the centre is zero, the centre field is $0.7155\,\mu_0 N I/R$, and the field stays within 1 percent of it out to $0.31R$ on the axis. The magnet of an MRI scanner uses more groups of turns to cancel more terms.
- A coil of 50 turns and a phone measure $\mu_0$ to about 2 percent from the field on the axis, and two coils on a kitchen scale measure it to about 4 percent from the force between them.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I\,\mathrm{d}\boldsymbol{\ell}$ | a current element | @sec:bsv-biot-savart |
| $\mu_0$ | the magnetic constant | @sec:bsv-biot-savart |
| $m$ | the magnetic moment of a loop, $IA$ | @sec:bsv-biot-savart |
| $\Gamma$ | the circulation round a closed curve | @sec:bsv-ampere |
| $I_\text{enc}$ | the current through a closed curve | @sec:bsv-ampere |
| $n$ | the turns on each metre of a solenoid | @sec:bsv-ampere |
| $N$ | the number of turns of a coil or a toroid | @sec:bsv-ampere |
| $\mathbf{J}$ | the current density | @sec:bsv-differential |
| $\nabla\times\mathbf{F}$ | the curl of a field | @sec:bsv-differential |
