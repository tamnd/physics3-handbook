---
title: Estimates from the atom
---

Chapter 2 found the size of the hydrogen atom from three constants. The same few constants also fix the properties of ordinary matter: how dense a metal is, how much energy holds it together, how stiff it is and how fast sound runs through it. This section estimates each of them for iron, in a few lines, and compares the estimates with the measured values.

## The atom and its energy

An electron held in a region of size $r$ has a kinetic energy of about $\hbar^{2}/(2 m_\mathrm{e} r^{2})$ and an electric energy of $-e^{2}/(4\pi\varepsilon_0 r)$. @sec:oom-natural-scales found that the sum is least at the Bohr radius, $a_0 = \qty{0.0529}{nm}$, where it is $-13.6$ eV. @fig:phe-atom draws the two parts and their sum.

::: figure fig:phe-atom {fig=f1-11-atom width=0.8}
The energy of the electron of hydrogen held in a region of size $r$, in electronvolts, against $r$ in units of $a_0$. The dashed curve is the kinetic energy, $\hbar^{2}/(2 m_\mathrm{e} r^{2})$, and the dotted curve the electric energy, $-e^{2}/(4\pi\varepsilon_0 r)$. Their sum has its least value, $-13.6$ eV, at $r = a_0$.
:::

Two numbers come out of this balance: a length near 0.05 nm and an energy near 10 eV. Atoms with many electrons are larger, because their outer electrons are held more loosely, and their bonds hold with a part of the energy. An estimate of a property of matter from $\hbar$, $m_\mathrm{e}$, $e$, $\varepsilon_0$ and the masses of the nuclei, with the numbers near 1 left out, is a **Weisskopf estimate** [@weisskopf1975]. Its rules are short. The atoms of a solid touch, and they sit a few $a_0$ apart, about 0.25 nm. A bond holds with a few electronvolts.

## The density of a solid

Each atom of mass $A m_\mathrm{u}$ takes up a cube of side $d$, the spacing of the atoms. So the density is
$$ \rho \approx \frac{A m_\mathrm{u}}{d^{3}} . $$ {#eq:phe-density}
With $d = \qty{0.25}{nm}$, $m_\mathrm{u}/d^{3} = \qty{106}{kg/m^3}$, and the density of a solid is about 100 kg/m³ times its mass number $A$. For aluminium, with $A = 27$, it gives 2900 kg/m³. The mass number runs from 7 to about 240, while $d$ changes little, so the estimate puts all solids between about 700 and $\qty{25000}{kg/m^3}$.

## Stiffness and the speed of sound

To squeeze a solid you must push its atoms closer, against the energy of the bonds. The bulk modulus $B$ says how hard that is: a pressure $\Delta p$ changes the volume by the part $\Delta V/V = -\Delta p/B$. Its unit is the pascal, an energy per volume. The only energy per volume of the solid is the energy of a bond for each volume of an atom, so
$$ B \approx \frac{E_\mathrm{b}}{d^{3}} . $$ {#eq:phe-bulk}
A wave of sound in the solid has the speed $c \approx \sqrt{B/\rho}$, from the stiffness and the inertia. It has the form of the speed of sound in a gas, @eq:dan-sound, with $B$ in the place of $p$.

::: example ex:phe-iron (Iron from the constants)
Estimate the density, the bulk modulus and the speed of sound of iron, and compare them with the measured values.

*Inputs.* $A = 55.85$, $m_\mathrm{u} = \const[4]{m_u}$, $d = \qty{0.25}{nm}$, and the energy that holds each atom in the metal, $E_\mathrm{b} = \qty{4.28}{eV}$ [@kittel2005].

*The density.* By @eq:phe-density, $\rho = 55.85 \times \qty{1.661e-27}{kg}/(\qty{2.5e-10}{m})^{3} = \qty{5900}{kg/m^3}$.

*The stiffness.* By @eq:phe-bulk, $B = \qty{6.86e-19}{J}/\qty{1.56e-29}{m^3} = \qty{4.4e10}{Pa}$.

*The speed.* $c = \sqrt{B/\rho} = \qty{2.7}{km/s}$.

*Check.* Iron has $\rho = \qty{7874}{kg/m^3}$ and $B = \qty{1.68e11}{Pa}$ [@kittel2005], so $\sqrt{B/\rho} = \qty{4.6}{km/s}$. The estimates are low by the factors 1.3, 3.8 and 1.7, and all three are within a factor of 4.
:::

::: figure fig:phe-iron {fig=f1-11-iron width=0.8}
The Weisskopf estimates of the density, the bulk modulus and the speed of sound of iron, as parts of the measured values of Kittel, on a log axis. A bar at 1 would be exact. The shaded band runs from a third to three times the measured value.
:::

@fig:phe-iron puts the three ratios on one log axis. The stiffness is the worst, because @eq:phe-bulk uses the depth of the energy of the bond and not its curvature. The bond is stiffer than its depth says, by a factor of a few, for most solids. The estimates have no free number in them, and they are all near the measured values.

## The strength of rock

The same estimate gives a bound on the strength of a solid. To break it, you must pull its atoms apart, against a stress near the bulk modulus. A perfect crystal would break near $B/10$, about $\qty{1e10}{Pa}$. Rock yields at $\qty{3e8}{Pa}$, 30 times less. Real rock has grains and small cracks, and a crack puts the stress of a large region onto a few bonds at its tip. So the strength of rock does not follow from the constants, and @sec:phe-mountains had to take it from measurements. A mountain of perfect crystal on the Earth could be nearly 400 km high.

::: check chk:phe-atoms
1. By @eq:phe-density, estimate the density of copper, with $A = 63.5$.
2. Show from @eq:phe-density and @eq:phe-bulk that $c \approx \sqrt{E_\mathrm{b}/(A m_\mathrm{u})}$. By what factor does $c$ change from $A = 9$ to $A = 225$, at the same $E_\mathrm{b}$?
3. Find the bulk modulus of a solid with bonds of 1 eV and $d = \qty{0.3}{nm}$.
:::
