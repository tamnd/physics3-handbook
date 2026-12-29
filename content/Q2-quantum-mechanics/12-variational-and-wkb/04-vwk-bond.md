---
title: One electron, two protons
---

Two protons repel each other. Put one electron between them, and they stay together. The result is the ion $\mathrm{H_2^+}$, the simplest molecule of all. It has two repelling charges and only one electron to hold them. Why does it not fly apart, and where does the bond get its energy from?

## Two places for one electron

Let the two protons rest at the distance $R$. This is a good approximation, because they are 1836 times heavier than the electron and move much more slowly. The electron has the energy operator
$$ \hat{H} = \hat{T} - \frac{e^2}{4\pi\varepsilon_0r_a} - \frac{e^2}{4\pi\varepsilon_0r_b} + \frac{e^2}{4\pi\varepsilon_0R} , $$ {#eq:vwk-ion}
where $r_a$ and $r_b$ are its distances from the two protons. The last term is the repulsion of the protons.

Which guess is reasonable? If the protons are far apart, the electron sits at one of them, in the 1s state $a$ of a hydrogen atom. Or it sits at the other one, in the 1s state $b$. Neither proton is special, so the electron belongs to both. There are two mixtures that treat them alike:
$$ \psi_+ = \frac{a + b}{\sqrt{2(1 + S)}} , \qquad \psi_- = \frac{a - b}{\sqrt{2(1 - S)}} . $$ {#eq:vwk-plus-minus}
A state of this kind, which spreads over a whole molecule, is called a **molecular orbital**. The number $S = \langle a|b\rangle$ is the overlap of the two clouds. It is 1 if the protons sit at the same place, and it goes to zero when they are far apart. It stands in the norm because $a$ and $b$ are not orthogonal.

::: figure fig:vwk-bond-states {fig=q2-12-bond-states width=1}
The two mixtures for protons at the distance $R = 2.5a_0$. (a) The wave functions along the line through both protons. The thin lines are the two atomic states. (b) The densities. In grey the mean of the two atomic densities. The sum has more density between the protons, and the difference has none in the middle.
:::

The two signs make a large difference, @fig:vwk-bond-states. In the sum the two waves add up between the protons. In the middle the density is 1.37 times as high as the mean of the two separate atoms. In the difference they cancel, and there is a node in the middle.

Chapter 2 has shown you such a pair before. There a particle had two wells with a barrier between them, and each level became two (@eq:sst-splitting). The two protons are the two wells. The state without a node lies lower.

## The energy of the guess

::: derivation der:vwk-bond (Four integrals)
*Use the atom.* The state $a$ solves the hydrogen atom of its own proton. So $\hat{H}\,a$ gives $-E_\mathrm{R}\,a$, plus the attraction of the other proton, plus the repulsion of the protons:
$$ \hat{H}\,a = \left(-E_\mathrm{R} - \frac{e^2}{4\pi\varepsilon_0r_b} + \frac{e^2}{4\pi\varepsilon_0R}\right)a . $$
The same holds for $b$ with $r_a$ in place of $r_b$.

*Take the mean.* Two integrals are left. In units of $2E_\mathrm{R}$ and with $\rho = R/a_0$ they are
$$ C = \left\langle a\left|\frac{a_0}{r_b}\right|a\right\rangle = \frac1\rho - e^{-2\rho}\left(1 + \frac1\rho\right) , \qquad A = \left\langle a\left|\frac{a_0}{r_b}\right|b\right\rangle = e^{-\rho}(1 + \rho) . $$
$C$ is the attraction of the cloud $a$ by the far proton. You know it from the cloud in helium (@ex:ptb-helium). $A$ belongs to the product $a\,b$, which is large only where the two clouds overlap.

*The overlap.* In the same way $S = e^{-\rho}\left(1 + \rho + \frac13\rho^2\right)$.

*Put together.* The mean energy, counted from a hydrogen atom and a proton far away, is
$$ \Delta E_\pm = 2E_\mathrm{R}\left(\frac1\rho - \frac{C \pm A}{1 \pm S}\right) . $$ {#eq:vwk-bond}
:::

If @eq:vwk-bond is negative at some distance, the theorem gives a proof. The true energy lies even lower, so the ion is bound.

::: figure fig:vwk-bond-curve {fig=q2-12-bond-curve width=1 interactive=vwk-bond}
The energy of the ion $\mathrm{H_2^+}$ against the distance of the protons, counted from a hydrogen atom and a free proton. Solid: the two mixtures of the simple guess. Dashed: the exact lowest level. The sum has a lowest point, so the protons stay together. The difference pushes them apart at every distance. On the web page you move the protons.
:::

::: example ex:vwk-bond (How long and how strong is the bond?)
Find the energy of $\psi_+$ at $R = 2.5a_0$, and compare the lowest point of the curve with the measured bond.

*Integrals.* $e^{-2.5} = 0.0821$ and $e^{-5} = 0.0067$. So $C = 0.4 - 0.0067 \times 1.4 = 0.3906$ and $A = 0.0821 \times 3.5 = 0.2873$. The overlap is $S = 0.0821 \times 5.583 = 0.4583$.

*Energy.* $(C + A)/(1 + S) = 0.6779/1.4583 = 0.4648$. The bracket is $0.4 - 0.4648 = -0.0648$, and $\Delta E_+ = -0.0648 \times \qty{27.21}{eV} = -\qty{1.76}{eV}$.

*Lowest point.* It lies at $2.49a_0 = \qty{0.132}{nm}$, with the same $\qty{1.76}{eV}$.

*Measured.* The bond has the length $\qty{0.106}{nm}$. To break it from the lowest vibration takes $\qty{2.65}{eV}$ [@huber1979]. The zero-point energy of the vibration is $\qty{0.14}{eV}$, so the well is $\qty{2.79}{eV}$ deep.

*Read it.* The guess finds a bond, but one that is too long and too weak. It has no free number at all. The sign is certain, and the size is off by more than a third.
:::

@fig:vwk-bond-curve tells the whole story of the molecule. Far apart the two protons hardly notice each other. Closer together $\psi_+$ gains energy, and at the shortest distances the repulsion of the protons wins. The state $\psi_-$ has no lowest point. An electron in it drives the protons apart. Chemists speak of a bonding and an antibonding orbital.

## Where does the energy come from?

The usual answer is short. The electron sits between the protons and pulls both to the middle. There is some truth in this, but it is not all. Look at the two kinds of energy separately. At the distance $2.49a_0$ the guess gives

::: table tbl:vwk-bond-parts
The mean kinetic and potential energy of the ion $\mathrm{H_2^+}$, with the repulsion of the protons in the potential part. The first row is a hydrogen atom and a far proton.

| State | Kinetic (eV) | Potential (eV) | Total (eV) |
| --- | --- | --- | --- |
| atom and proton | 13.61 | $-27.21$ | $-13.61$ |
| $\psi_+$, no free number, $2.49a_0$ | 10.41 | $-25.78$ | $-15.37$ |
| $\psi_+$, free charge $\zeta$, $2.00a_0$ | 15.96 | $-31.92$ | $-15.96$ |
:::

In the simple guess the potential energy goes *up* by $\qty{1.4}{eV}$. All of the gain comes from the kinetic energy. The electron has two places to live, so it has more room along the line of the protons. Its wave function is flatter there, and flat functions are cheap. This is the same reason why the lowest level of a wide box lies below that of a narrow box.

But the simple guess is not the end. Let the clouds shrink or grow, with $\zeta$ in both atomic states. The best value is $\zeta = 1.24$ at $R = 2.00a_0$, and the depth becomes $\qty{2.35}{eV}$. Now the clouds are drawn in closer to both protons. The kinetic energy is higher than in the atom, and the potential energy is much lower. The rule of Chapter 8 returns: the potential energy is $-2$ times the kinetic energy.

So both answers have their place. Sharing the electron gives it more room, and this starts the bond. Then the electron uses its freedom to come closer to the protons. In the final balance the gain sits in the attraction. Which part you call "the reason" depends on the step that you look at.

## From one electron to two

The neutral molecule $\mathrm{H_2}$ has a second electron. It can go into the same orbital $\psi_+$, if its spin is opposite. Two electrons bind better than one, although they repel each other. The bond is shorter, with $\qty{0.074}{nm}$, and it takes $\qty{4.48}{eV}$ to break it [@huber1979].

::: figure fig:vwk-filling {fig=q2-12-filling width=0.9}
The two orbitals of a molecule with two equal atoms, filled with one to four electrons. The arrows show the spins. An electron in the lower orbital binds, and one in the upper orbital drives the atoms apart.
:::

A third and a fourth electron find $\psi_+$ full. They have to go into $\psi_-$, and this state pushes the atoms apart, @fig:vwk-filling. Two helium atoms have four electrons, so what the first pair gains the second pair loses again. This is why helium does not form molecules as hydrogen does. The same count, with more orbitals, explains why nitrogen has a strong bond and neon has none. It is the starting point of the chemistry of molecules.

::: check chk:vwk-bond
1. Why does $\psi_-$ lie higher than $\psi_+$? Give one reason with the kinetic energy and one with the density.
2. At the distance $4a_0$ the sum lies $\qty{1.00}{eV}$ below the free atom, and the difference lies $\qty{1.50}{eV}$ above it. Why are the two numbers not equal?
3. Has the ion $\mathrm{He_2^+}$, with three electrons, a bond? Count the electrons in both orbitals.
:::
