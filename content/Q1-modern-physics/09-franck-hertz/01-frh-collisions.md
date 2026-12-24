---
title: Elastic and inelastic collisions of electrons
---

An electron that crosses a gas hits one atom after another. To read the current curve of @fig:frh-opening we need to know what a single hit does to it. How much energy does the electron lose when it bounces off, and when can it lose more? Two rules of mechanics answer this, and the cross-section of Chapter 6 tells how often the hits come.

## An electron bounces off a heavy atom

A ball that bounces off a heavy wall keeps its speed, and an electron that bounces off a mercury atom nearly does too. Let the electron, of mass $m_\mathrm{e}$ and kinetic energy $K$, hit the atom, of mass $M$ and at rest, head-on. If nothing changes inside the atom, the collision is elastic: it keeps both the momentum and the kinetic energy. M1 solved this case. With the mass ratio $q = M/m_\mathrm{e}$, the electron leaves with $(1 - q)/(1 + q)$ times its old velocity (@eq:elastic-at-rest). Its kinetic energy is then multiplied by $(1 - q)^2/(1 + q)^2$, and the atom takes the rest.

::: theorem thm:frh-elastic-fraction (Energy given away in a head-on elastic collision) {lean="none: the share is a target of the Lean list of Q1 (algebra from the collision tie of M1) that is not written yet"}
An electron of mass $m_\mathrm{e}$ and kinetic energy $K$ hits an atom of mass $M$ at rest, head-on, and the collision is elastic. Then the electron gives the atom the share
$$
\frac{\Delta K}{K} = \frac{4m_\mathrm{e}M}{(m_\mathrm{e} + M)^2}
$$ {#eq:frh-elastic-fraction}
of its kinetic energy.
:::

The proof is one line: $1 - (1 - q)^2/(1 + q)^2 = 4q/(1 + q)^2$, and $q = M/m_\mathrm{e}$ turns this into @eq:frh-elastic-fraction. The share is 1 for equal masses, as for two equal balls in M1. When the atom is much heavier it falls as $4m_\mathrm{e}/M$, @fig:frh-fraction. A mercury atom has the mass $\qty{200.592}{u}$ and the electron $\qty{5.48579909065e-4}{u}$, so $q = 365657$ and $\Delta K/K = 1.0939 \times 10^{-5}$. A collision that is not head-on turns the electron through a smaller angle and gives away less. If the electron leaves in every direction of the centre-of-mass frame with the same chance, it gives away half the head-on share on average.

::: figure fig:frh-collision {fig=q1-09-collision width=1 alt="Two panels, each with an upper row labelled before and a lower row labelled after. In each upper row a small dark dot, the electron, moves right towards a large shaded circle, the mercury atom, with a long arrow. Panel a, elastic: in the lower row the electron moves left with an arrow as long as before, and the atom has a tiny arrow to the right. Panel b, inelastic: in the lower row the electron moves on to the right with an arrow less than half as long, and the atom has a ring around it labelled excited, 4.89 eV."}
Two head-on collisions of an electron with a mercury atom at rest. (a) Elastic: the electron comes back with nearly all its speed, and the atom moves off far more slowly than drawn. (b) Inelastic: the atom takes $\qty{4.89}{eV}$ inside, drawn as a ring. An electron of $\qty{6}{eV}$ keeps $\qty{1.11}{eV}$, so its arrow shrinks to 0.43 of the first. The sizes are not to scale.
:::

::: example ex:frh-four-ev (A 4 eV electron hits a mercury atom)
An electron of $\qty{4.0}{eV}$ hits a mercury atom at rest head-on, and the collision is elastic. How much energy does it lose, and how fast does the atom move afterwards?

By @eq:frh-elastic-fraction the electron loses $1.0939 \times 10^{-5} \times \qty{4.0}{eV} = \qty{4.38e-5}{eV}$. Its speed is $v = \sqrt{2K/m_\mathrm{e}} = \qty{1.186e6}{m/s}$. By @eq:elastic-at-rest the atom leaves with $2v/(1 + q) = \qty{6.49}{m/s}$, a walking pace, while the electron comes back with $0.9999945\,v$. Even a thousand such collisions take at most $\qty{0.044}{eV}$ from the electron.
:::

::: figure fig:frh-fraction {fig=q1-09-fraction width=1 alt="A graph on logarithmic axes of the share of the kinetic energy given away in a head-on elastic collision, from ten to the minus 6 to 1, against the mass ratio M over m from 1 to one million. The curve starts at 1 for equal masses and then falls as a straight line of slope minus 1. Dots on the curve are labelled electron at 1, H near 1800, He near 7300, Ne near 37 000, Ar near 73 000 and Hg near 366 000, where the share is about ten to the minus 5."}
The share of the kinetic energy that a particle of mass $m$ gives a resting body of mass $M$ in a head-on elastic collision. The curve is @eq:frh-elastic-fraction, and the atoms have their standard atomic weights. An electron gives a hydrogen atom $2.17 \times 10^{-3}$ of its energy and a mercury atom $1.094 \times 10^{-5}$.
:::

So an electron in mercury vapour keeps its energy through many elastic collisions. It changes direction at each one, but the field of the tube can go on speeding it up. This is the first reason why Franck and Hertz chose mercury: the electrons lose almost nothing on their way unless something happens inside an atom.

## An electron excites an atom

Bounces cannot explain the falls of the current, since each one costs so little. A collision is inelastic when some kinetic energy goes into the inside of the atom. Classical physics pictured an atom as charges held by springs. Such an atom could take a little energy at every hit, and an electron would lose energy smoothly as it crossed the gas. Bohr's atom of Chapter 8 can take energy only in steps, by a jump from its ground state to an excited state. Let $E_\mathrm{x}$ be the energy of the first excited state above the ground state. A collision can give the atom $E_\mathrm{x}$ or more, and never less.

Momentum limits how much the electron can give. In the centre-of-mass frame the total momentum is zero, so all the kinetic energy there can go into the atom. That energy is $KM/(m_\mathrm{e} + M)$ (@sec:centre-of-mass-frame), and it must reach $E_\mathrm{x}$. The electron therefore excites the atom only when
$$
K \ge K_\mathrm{th} = E_\mathrm{x}\left(1 + \frac{m_\mathrm{e}}{M}\right),
$$ {#eq:frh-threshold}
the threshold of the inelastic collision. For mercury the bracket is $1 + 2.73 \times 10^{-6}$. A level at $\qty{4.8865}{eV}$ then needs only $\qty{1.34e-5}{eV}$ more, far less than any voltage in the experiment can show. To this precision an electron excites the atom once its kinetic energy reaches $E_\mathrm{x}$. It then goes on with $K - E_\mathrm{x}$, as in @fig:frh-collision (b).

## The mean free path

How far does an electron go between two hits? Picture each atom as a small disc of area $\sigma$, the cross-section of @sec:rth-cross-section, facing the electron. A thin layer of gas of thickness $\mathrm{d}x$ holds $n\,\mathrm{d}x$ atoms per unit area, where $n$ is the number of atoms per unit volume. So an electron hits an atom in the layer with the chance $n\sigma\,\mathrm{d}x$, by @eq:rth-count with the thickness $\mathrm{d}x$. Let $P(x)$ be the share of the electrons that have gone the distance $x$ without a hit. The layer removes the share $n\sigma\,\mathrm{d}x$ of them, so $\mathrm{d}P = -n\sigma P\,\mathrm{d}x$, and
$$
P(x) = e^{-x/\ell}.
$$ {#eq:frh-survival}
The free paths follow an exponential distribution, @fig:frh-free-paths, whose mean is $\ell$ (math3:P1, Chapter 6). This length is the **mean free path**, and for an ideal gas, with $p = nk_\mathrm{B}T$,
$$
\ell = \frac{1}{n\sigma} = \frac{k_\mathrm{B}T}{p\sigma}.
$$ {#eq:frh-free-path}
These two results assume that the atoms sit at random and do not shadow one another, and that $\sigma$ does not change along the path. Each kind of collision has its own cross-section and so its own mean free path. In this chapter $\sigma$ and $\ell$ belong to the exciting collisions of electrons that have more than the threshold energy.

::: figure fig:frh-free-paths {fig=q1-09-free-paths width=1 alt="Two panels. Panel a: a strip with many small grey dots, the atoms, and a zigzag path of straight steps of different lengths from the left edge to the right edge; each step ends on a dot. Panel b: a falling curve of the share of electrons that go at least the distance x without a collision, from 1 at x equal to 0 down towards 0, against x in units of the mean free path from 0 to 5. A dashed line marks x equal to 1 mean free path, where the curve has fallen to 0.37."}
(a) A sketch of an electron that crosses a gas. Each step ends where the electron hits an atom, and its length does not depend on the steps before. (b) The share of the electrons that go at least $x$ without a collision, @eq:frh-survival. At one mean free path it has fallen to $1/e = 0.368$.
:::

::: example ex:frh-free-path (Electrons in mercury vapour at 180 °C)
A tube holds mercury vapour at $\qty{180}{°C}$. Rapior, Sengstock and Baev give the vapour pressure as $p = 8.7 \times 10^{9 - (\qty{3110}{K})/T}\ \mathrm{Pa}$ for $T$ from $\qty{300}{K}$ to $\qty{500}{K}$ [@rapior2006]. They also give $\sigma = \qty{2.1e-19}{m^2}$ for exciting collisions. Find the mean free path and the share of the electrons that go $\qty{0.1}{mm}$ without exciting an atom.

At $T = \qty{453.15}{K}$ the pressure is $p = \qty{1192.5}{Pa}$, so $n = p/(k_\mathrm{B}T) = \qty{1.906e23}{m^{-3}}$. By @eq:frh-free-path, $\ell = 1/(n\sigma) = \qty{2.498e-5}{m} = \qty{0.0250}{mm}$. A cathode $\qty{7}{mm}$ from the grid lies about 280 mean free paths away. A distance of $\qty{0.1}{mm}$ is $4.00\,\ell$, and by @eq:frh-survival only $e^{-4.00} = 0.018$ of the electrons cross it without exciting an atom.
:::

The vapour pressure of mercury rises ninefold between $\qty{140}{°C}$ and $\qty{200}{°C}$, so the oven around the tube sets the mean free path. Once an electron passes the threshold, it excites an atom within a few hundredths of a millimetre. This sharp onset is what makes the current fall at a definite voltage, as Section 2 shows.

::: check chk:frh-collisions
1. What share of its kinetic energy does an electron give a helium atom, of mass $\qty{4.0026}{u}$, in a head-on elastic collision?
2. Why does an electron of $\qty{4.5}{eV}$ lose almost no energy in mercury vapour, while an electron of $\qty{5}{eV}$ can lose most of it?
3. You double the pressure of a gas at a fixed temperature. What happens to the mean free path, and to the share of electrons that go $\qty{1}{mm}$ without a hit?
:::
