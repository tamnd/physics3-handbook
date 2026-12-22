---
title: Scales from the constants
---

Most rungs of the ladders are chance. The Earth could be a little larger, and a person a little smaller. Some rungs are not chance: the constants of physics fix them. All hydrogen atoms in the universe have the same size, and the size follows from three constants. This section finds two such scales, the size of an atom and the Planck scale.

## The size of an atom

An electron in an atom is held near the nucleus by the electric force. Quantum physics does not let it fall in. An electron held in a region of size $r$ has a momentum of about $\hbar/r$, where $\hbar$ is the reduced Planck constant, and so a kinetic energy of about $\hbar^{2}/(2 m_\mathrm{e} r^{2})$. A smaller atom costs more kinetic energy. The electric energy, $-e^{2}/(4\pi\varepsilon_0 r)$, is lower for a smaller atom. The atom takes the size at which the sum is least, and the sum has its minimum where its derivative by $r$ is zero:
$$ r = a_0 = \frac{4\pi\varepsilon_0 \hbar^{2}}{m_\mathrm{e} e^{2}} . $$ {#eq:oom-bohr-radius}
This length is the [[bohr-radius>]]. The argument is rough, but the full quantum theory of hydrogen gives the same length for the most likely distance of the electron from the nucleus.

::: example ex:oom-bohr-radius (The Bohr radius from the constants)
Find the Bohr radius from the constants.

*Inputs.* $\hbar = \const[4]{hbar}$, $m_\mathrm{e} = \const[4]{m_e}$, $e = \const[4]{e}$ and $\varepsilon_0 = \const[4]{epsilon_0}$.

*The length.* By @eq:oom-bohr-radius,
$$ a_0 = \frac{4\pi\varepsilon_0 \hbar^{2}}{m_\mathrm{e} e^{2}} = \qty{5.29e-11}{m} . $$
*Check.* The diameter $2 a_0$ is about $10^{-10}$ m, the rung of the atom on the ladder of lengths. At $r = a_0$ the sum of the two energies is $-\qty{2.18e-18}{J}$, which is $-13.6$ eV, the energy that frees the electron of hydrogen.
:::

No atom is much smaller than $a_0$ or more than a few times larger, because the electrons of all atoms obey the same balance.

## The Planck scale

Three constants describe gravity, light and quantum physics: $G$, $c$ and $\hbar$. From them, one combination has the unit of a length, one of a time, one of a mass and one of an energy. These are the **Planck units**:
$$ l_\mathrm{P} = \sqrt{\frac{\hbar G}{c^{3}}} , \qquad t_\mathrm{P} = \frac{l_\mathrm{P}}{c} , \qquad m_\mathrm{P} = \sqrt{\frac{\hbar c}{G}} , \qquad E_\mathrm{P} = m_\mathrm{P} c^{2} . $$ {#eq:oom-planck-units}
You can check the units of each: in $\hbar G/c^{3}$, the units J s times m³/(kg s²) divided by m³/s³ give m². Chapter 4 shows how to find such a combination when you do not know it, by the method of dimensional analysis.

::: example ex:oom-planck-length (The Planck length)
Find the Planck units, and compare them with the ladders.

*Inputs.* $\hbar = \const[4]{hbar}$, $G = \const[4]{G}$ and $c = \const{c}$.

*The units.* By @eq:oom-planck-units,
$$ l_\mathrm{P} = \sqrt{\frac{\hbar G}{c^{3}}} = \qty{1.616e-35}{m} , \qquad t_\mathrm{P} = \frac{l_\mathrm{P}}{c} = \qty{5.391e-44}{s} , $$
$$ m_\mathrm{P} = \sqrt{\frac{\hbar c}{G}} = \qty{2.176e-8}{kg} , \qquad E_\mathrm{P} = m_\mathrm{P} c^{2} = \qty{1.956e9}{J} . $$
*Check.* The Planck length is 20 orders of magnitude below the proton, and the Planck time 19 below the life of the top quark. The Planck mass is not small: it is about a tenth of the grain of sand of @ex:oom-sand-atoms. The Planck energy is about the chemical energy of a full tank of a car.
:::

The Planck length is not a length that anyone has measured. Nothing that we can make or see comes near it. It is the scale at which the quantum effects of gravity should be as large as the others, so that neither general relativity nor quantum physics by itself can describe what happens. Physics has no tested theory there. The Planck length marks where the theories that we have stop, not a smallest length of nature.

@fig:oom-constants shows the two scales on the ladder of lengths. The Bohr radius is in the middle of the ladder, among the things of everyday matter. The Planck length is far below the bottom of the ladder of @fig:oom-opening, 20 orders of magnitude below anything measured. Between the two is the range where the particles of the Standard Model live.

::: figure fig:oom-constants {fig=f1-02-constants width=0.8}
The ladder of lengths from $10^{-36}$ m to $10^{27}$ m, with two lengths that the constants fix. They are the Bohr radius $a_0$, from $\hbar$, $m_\mathrm{e}$, $e$ and $\varepsilon_0$, and the Planck length $l_\mathrm{P}$, from $\hbar$, $G$ and $c$. The bar from the proton to the universe is the part of the ladder that has been measured.
:::

::: check chk:oom-natural-scales
1. How does $a_0$ change if the mass of the electron is twice as large?
2. Show that $\hbar c/G$ has the unit kg².
3. How many Planck lengths fit across a proton?
:::
