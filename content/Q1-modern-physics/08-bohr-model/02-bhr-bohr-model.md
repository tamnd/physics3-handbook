---
title: Bohr's model
---

Rutherford's atom of Chapter 6 has a small nucleus with the electrons around it. Classical physics gives such an atom no chance. An electron on a circle accelerates, so it radiates and spirals into the nucleus, in $\qty{15.6}{ps}$ for hydrogen (@ex:cri-collapse). Yet a hydrogen atom lasts for ever, and it sends out only sharp lines. Ritz's terms of Section 1 hint at the way out. If each term is an energy of the atom, the atom has only a few allowed energies. In 1913 Bohr turned this hint into the **Bohr model** of the atom [@bohr1913].

## Bohr's postulates

Bohr kept Newton's mechanics and Coulomb's law for the electron on its orbit. He gave up the radiation of classical electrodynamics, and he added a rule from the Planck constant.

::: law law:bhr-postulates (Bohr's postulates) {evidence=xp:bhr-lines lean="none: postulates of a model, tested through the lines that follow from them"}
1. The electron of a hydrogen atom moves on a circle around the nucleus, held by the Coulomb force, as Newton's laws say. On certain orbits it does not radiate. The atom then has a fixed energy, and it is in a **stationary state**.
2. The stationary orbits are those whose angular momentum is a whole multiple of $\hbar = h/2\pi$:
$$
L = m_\mathrm{e}vr = n\hbar, \qquad n = 1, 2, 3, \ldots
$$ {#eq:bhr-quant}
3. The atom emits or absorbs light only when it jumps from one stationary state to another. The light is one photon, with the energy difference of the two states:
$$
h\nu = E_i - E_f.
$$ {#eq:bhr-frequency}
:::

The first postulate keeps classical mechanics and drops classical radiation. The second picks the orbits, @fig:bhr-orbits. The third joins the atom to Einstein's photon of Chapter 4 (@eq:pho-photon-energy). The frequency of the light is not the frequency of the orbit, as it would be for an antenna. Bohr had no deeper reason for these rules in 1913. He judged them by what they predict. We take the nucleus to be at rest here; Section 4 lets it move.

::: figure fig:bhr-orbits {fig=q1-08-orbits width=1 alt="Two panels. Panel (a): a dot labelled proton at the centre of a circle of radius r. A smaller dot on the circle, labelled electron, has an arrow along the circle labelled v and an arrow towards the proton labelled F. Panel (b): four circles around the same centre, labelled n equals 1, 2, 3 and 4, with radii in the ratio 1 to 4 to 9 to 16. A scale bar is labelled 0.5 nm."}
Bohr's orbits of hydrogen. (a) On a circle of radius $r$ the Coulomb force $F$ gives the electron its centripetal acceleration, and the velocity $v$ is along the circle. (b) The orbits with $n = 1$ to 4, drawn to scale. Their radii are $n^2a_0$, so the orbit $n = 4$ is 16 times as wide as the orbit $n = 1$.
:::

## Radii and speeds

What orbits do the postulates allow? Two equations fix the radius and the speed for each $n$.

::: derivation der:bhr-orbits (The radius and the speed of an orbit)
On a circle of radius $r$ the electron has the centripetal acceleration $v^2/r$ (@sec:circular-motion). The Coulomb force of the proton gives it, by @eq:rth-coulomb with the charges $e$ and $-e$:
$$
\frac{m_\mathrm{e}v^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}.
$$ {#eq:bhr-force}
The second postulate gives $v = n\hbar/(m_\mathrm{e}r)$. Put this into @eq:bhr-force: $n^2\hbar^2/(m_\mathrm{e}r^3) = e^2/(4\pi\varepsilon_0 r^2)$. Solve for $r$:
$$
r_n = n^2a_0, \qquad a_0 = \frac{4\pi\varepsilon_0\hbar^2}{m_\mathrm{e}e^2}.
$$ {#eq:bhr-radius}
Then $v_n = n\hbar/(m_\mathrm{e}n^2a_0)$, and with $a_0$ from @eq:bhr-radius,
$$
v_n = \frac{v_1}{n}, \qquad v_1 = \frac{e^2}{4\pi\varepsilon_0\hbar}.
$$ {#eq:bhr-speed}
:::

The length $a_0$ is the **Bohr radius**. With the constants it is $a_0 = \const[4]{a_0}$, about half an ångström. That is the right order of size for an atom, as the kinetic theory of gases had found it. The orbits grow as $n^2$, @fig:bhr-orbits, and the speed falls as $1/n$. So the electron moves fastest on the smallest orbit, where the force is strongest.

::: example ex:bhr-ground-speed (The electron in the smallest orbit)
Find the speed, the force, the acceleration and the time of one turn for the orbit $n = 1$.

By @eq:bhr-speed, $v_1 = e^2/(4\pi\varepsilon_0\hbar) = \qty{2.188e6}{m/s}$. That is $c/137.04$, so relativity changes the motion only a little. The pure number $v_1/c$ is the fine-structure constant $\alpha$, to which Section 6 returns. The force is $e^2/(4\pi\varepsilon_0a_0^2) = \qty{8.24e-8}{N}$, and the acceleration is $\qty{9.04e22}{m/s^2}$. One turn takes $2\pi a_0/v_1 = \qty{1.520e-16}{s}$, so the electron goes round $6.58 \times 10^{15}$ times each second.
:::

## The energy levels

A line is a difference of two energies, so we need the energy of each orbit. It is the kinetic energy of the electron plus the potential energy of the pair. Multiply @eq:bhr-force by $r/2$: the kinetic energy is $K = \frac{1}{2}m_\mathrm{e}v^2 = e^2/(8\pi\varepsilon_0 r)$. The potential energy is $U = -e^2/(4\pi\varepsilon_0 r)$, twice as large and negative. So $E = K + U = -e^2/(8\pi\varepsilon_0 r)$, and on the orbit $n$, with $r_n$ from @eq:bhr-radius:

::: theorem thm:bhr-levels (The energy levels of hydrogen) {lean="none: the levels and the transition frequencies are a target of the Lean list of Q1 (Physlib Hydrogen/Rydberg.lean, energyLevel and transitionFrequency) that is not written yet"}
Under Bohr's postulates, with the nucleus at rest, the hydrogen atom has the energies
$$
E_n = -\frac{e^2}{8\pi\varepsilon_0a_0}\,\frac{1}{n^2} = -\frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^2}\,\frac{1}{n^2}, \qquad n = 1, 2, 3, \ldots
$$ {#eq:bhr-energy}
A jump from the level $n_i$ to a lower level $n_f$ emits light with the wave number
$$
\tilde{\nu} = \frac{E_{n_i} - E_{n_f}}{hc} = \frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^3c}\left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right).
$$ {#eq:bhr-lines}
:::

The allowed energies are the **energy levels** of the atom, @fig:bhr-levels. With the constants, $E_1 = \qty{-13.606}{eV}$, $E_2 = \qty{-3.401}{eV}$ and $E_3 = \qty{-1.512}{eV}$. The level $n = 1$ is the **ground state**, the state of least energy. An atom left to itself falls to it and stays there. The levels above it are the **excited states**. They crowd towards $E = 0$, where the electron is free. To pull the electron away from the ground state takes the **ionization energy**, $\qty{13.606}{eV}$ in this model.

@eq:bhr-lines has the form of Rydberg's formula, @eq:bhr-rydberg, with $m = n_f$ and $n = n_i$. The terms of Ritz are the levels: $T_n = -E_n/(hc)$. A series is the set of jumps that end on one level. The Lyman lines end on $n = 1$, the Balmer lines on $n = 2$ and the Paschen lines on $n = 3$. The constant in front of the bracket is made only of $m_\mathrm{e}$, $e$, $\varepsilon_0$, $h$ and $c$. Section 3 computes it and compares it with $R_\mathrm{H}$.

::: figure fig:bhr-levels {fig=q1-08-levels width=1 alt="A diagram of horizontal lines, the levels of hydrogen, on a vertical axis of the energy from minus 14 eV to 0. The lowest line, n equals 1, is at minus 13.6 eV. Above it are n equals 2 at minus 3.4 eV, n equals 3 at minus 1.5 eV and more lines that crowd below a dashed line at 0 eV labelled ionization. Downward arrows from the higher levels end on n equals 1 in a group labelled Lyman, ultraviolet, on n equals 2 in a group labelled Balmer, visible, and on n equals 3 in a group labelled Paschen, infrared."}
The energy levels of hydrogen from @eq:bhr-energy, with the jumps of the first three series as arrows. The Lyman jumps end on the ground state, the Balmer jumps on $n = 2$ and the Paschen jumps on $n = 3$. Each arrow is a photon with the energy of its length.
:::

::: example ex:bhr-halpha-energy (The photon of H-alpha)
Find the energy and the wavelength of the photon of the jump from $n = 3$ to $n = 2$.

By @eq:bhr-energy, $E_3 - E_2 = \qty{13.6057}{eV} \times (1/4 - 1/9) = \qty{1.8897}{eV}$. So $\lambda = hc/(E_3 - E_2) = \qty{656.11}{nm}$ in vacuum. The measured line is at $\qty{656.46}{nm}$ in vacuum. The model is $\qty{0.35}{nm}$ short, an error of 5 parts in $10^4$. That error is far larger than the uncertainty of the line, and Section 4 finds its cause.
:::

The levels also explain why cold hydrogen absorbs so few lines. An atom absorbs a photon only if the photon lifts it from its own level to a higher one. At room temperature, $k_\mathrm{B}T = \qty{0.026}{eV}$, far less than the $\qty{10.2}{eV}$ from $n = 1$ to $n = 2$. Less than $10^{-170}$ of the atoms are in the state $n = 2$, so cold hydrogen absorbs only the Lyman lines, in the far ultraviolet. It cannot absorb the Balmer lines, because almost no atom starts on $n = 2$.

## Large orbits

Bohr checked his rules against classical physics. A classical electron on a circle radiates at the frequency of its orbit and at whole multiples of it. Its orbit frequency is $f_n = v_n/(2\pi r_n)$. With @eq:bhr-radius and @eq:bhr-speed,
$$
f_n = \frac{v_1}{2\pi a_0}\,\frac{1}{n^3} = \frac{m_\mathrm{e}e^4}{4\varepsilon_0^2h^3}\,\frac{1}{n^3}.
$$ {#eq:bhr-orbit-frequency}
A jump from $n$ to $n - 1$ emits instead the frequency $\nu = \frac{1}{2}f_1\left[1/(n - 1)^2 - 1/n^2\right]$, by @eq:bhr-lines. The bracket is $(2n - 1)/[n^2(n - 1)^2]$, so $\nu/f_n = (2n - 1)n/[2(n - 1)^2]$. For small orbits the two frequencies differ widely; for large orbits they meet, @fig:bhr-correspondence:

| $n$ | 2 | 3 | 5 | 10 | 20 | 100 | 1000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\nu/f_n$ | 3.000 | 1.875 | 1.406 | 1.173 | 1.080 | 1.015 | 1.0015 |

So at large $n$ the light of a jump has the frequency that classical physics expects from the orbit. The jump from $n$ to $n - 2$ gives about $2f_n$, the second harmonic. Bohr's rules give the old physics back where the steps between the orbits are small. Section 6 takes up this agreement, which Bohr made a principle.

::: figure fig:bhr-correspondence {fig=q1-08-correspondence width=1 alt="A plot of a ratio from 0 to 4 against n on a logarithmic axis from 2 to 1000. A falling curve of dots labelled n to n minus 1 starts at 3 at n equals 2 and comes down towards a horizontal dashed line at 1. A second falling curve of dots labelled n to n minus 2 starts near 3.8 at n equals 6 and comes down towards a dashed line at 2. A label at the right says classical harmonics."}
The frequency of the light of a jump, divided by the orbit frequency $f_n$ of @eq:bhr-orbit-frequency, against $n$. For the jumps from $n$ to $n - 1$ the ratio falls from 3 to 1 as $n$ grows. For the jumps from $n$ to $n - 2$ it falls towards 2; it is 12 at $n = 3$ and 6 at $n = 4$, above the plot. At large $n$ the light has the frequencies of a classical orbit and its harmonics (dashed).
:::

Such large atoms exist. Clouds of gas in space hold hydrogen atoms in states with $n$ above 100, which are about a micrometre across. In 1965 Höglund and Mezger found the line of the jump from $n = 110$ to $n = 109$ with a radio telescope, at $\qty{5009}{MHz}$ [@hoglund1965]. Bohr's formula, with the small correction of Section 4, gives $\qty{5008.9}{MHz}$. The orbit frequency of $n = 110$ is only 1.4 percent lower.

::: check chk:bhr-bohr-model
1. By what factors do the radius, the speed and the energy change from the orbit $n = 1$ to the orbit $n = 3$?
2. A gas has atoms in the state $n = 4$, and each can jump down to any lower level. How many different lines can the gas emit as its atoms fall to the ground state, and in which series are they?
3. Why does the frequency of the emitted light differ from the orbit frequency for small $n$, if the electron moves on a classical orbit?
:::
