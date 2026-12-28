---
title: The particle in a box
---

The simplest way to hold a particle is a box with walls that it cannot enter. The box is a model, not a real object, but Section 6 finds it inside dyes and grains of semiconductor. This section solves it completely, with the equation of Section 3 and the conditions at a wall.

## The infinite well

Let $U = 0$ for $0 < x < L$, and let $U$ be infinite outside, @fig:sch-box-levels. A particle in this well is a **particle in a box**. Outside the box $\psi = 0$. Inside, @eq:sch-tise with $U = 0$ reads
$$
\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -k^2\psi, \qquad k = \frac{\sqrt{2mE}}{\hbar}.
$$ {#eq:sch-box-ode}
This is the equation of the harmonic oscillator, with the place in the role of the time (@sec:sho-solution). For $E > 0$ its solutions are $\psi = A\sin kx + B\cos kx$ (math3:N1, Chapter 17). For $E \leq 0$ they are straight lines or exponentials, and none of these is zero at both walls unless it is zero everywhere.

The walls give two conditions. From $\psi(0) = 0$ follows $B = 0$. From $\psi(L) = 0$ follows $A\sin kL = 0$. The choice $A = 0$ leaves no particle at all, so $\sin kL = 0$, and $kL = n\pi$ with $n$ a whole number. A whole number of half waves fits between the walls, as on a string with fixed ends (@sec:stw-string-modes). The number $n = 0$ gives $\psi = 0$ again, and a negative $n$ gives the same state as $-n$ with the opposite sign, which is no new state.

::: theorem thm:sch-box (The states of a box) {lean="none: a target of the Lean list of Q1 that is not written yet"}
A particle of mass $m$ in a box of width $L$ has the stationary states
$$
\psi_n(x) = \sqrt{\frac{2}{L}}\,\sin\frac{n\pi x}{L} \quad (0 \leq x \leq L), \qquad n = 1, 2, 3, \ldots,
$$ {#eq:sch-box-psi}
with $\psi_n = 0$ outside, and the energies
$$
E_n = \frac{n^2h^2}{8mL^2} = \frac{n^2\pi^2\hbar^2}{2mL^2}.
$$ {#eq:sch-box-energy}
Each $\psi_n$ is normalized, and two states with different numbers are orthogonal: $\int_0^L\psi_m\psi_n\,\mathrm{d}x = 0$ for $m \neq n$.
:::

The energy follows from $k = n\pi/L$ and $E = \hbar^2k^2/(2m)$. For the normalization, write $\sin^2\theta = (1 - \cos 2\theta)/2$. The cosine runs through whole periods between $0$ and $L$, so its integral is zero, and $\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x = L/2$ (math3:N1, Chapter 11). Then $A^2L/2 = 1$ gives $A = \sqrt{2/L}$. For the orthogonality, $\sin a\sin b = \frac{1}{2}[\cos(a - b) - \cos(a + b)]$, and both cosines again run through whole periods when $m \neq n$.

::: figure fig:sch-box-levels {fig=q1-13-box-levels width=0.8 alt="A tall box drawn as two thick vertical walls at x equals 0 and x equals L, with the energy axis up. Four horizontal lines inside the box mark the levels E1, 4 E1, 9 E1 and 16 E1, labelled n equals 1 to 4 on the right. On each line sits a wave that is zero at both walls: half a sine hump on the lowest, a full sine wave on the next, one and a half on the third and two full waves on the top one. The waves have 0, 1, 2 and 3 crossings of their line inside the box."}
The first four states of a particle in a box. Each wave $\psi_n$ is drawn on the line of its energy $E_n = n^2E_1$, with a scale of its own. The state $n$ holds $n$ half waves and has $n - 1$ nodes inside the box.
:::

## Energies, nodes and the zero-point energy

The energies grow as $n^2$: $E_2 = 4E_1$, $E_3 = 9E_1$, and so on, @fig:sch-box-levels. The gap between neighbours, $E_{n+1} - E_n = (2n + 1)E_1$, grows with $n$. The state $\psi_n$ has $n - 1$ nodes inside the box, places where it is zero. More nodes mean a shorter wavelength, more bending, and so a larger kinetic energy.

The energies go as $1/L^2$. Halve the box, and every level is four times as high. They also go as $1/m$, so a proton in the same box has levels 1836 times lower than an electron. A light particle in a small box has the widest gaps.

::: example ex:sch-box-electron (An electron in a box)
Find the lowest energy of an electron in a box of width $\qty{1.0}{nm}$ and of width $\qty{0.10}{nm}$. Find the wavelength of the photon that the electron in the wider box emits when it falls from $n = 2$ to $n = 1$.

By @eq:sch-box-energy,
$$
E_1 = \frac{h^2}{8m_\mathrm{e}L^2} = \frac{(\qty{6.626e-34}{J.s})^2}{8 \times \qty{9.109e-31}{kg} \times (\qty{1.0e-9}{m})^2} = \qty{6.025e-20}{J} = \qty{0.376}{eV}.
$$
The box of $\qty{0.10}{nm}$ is ten times narrower, so its lowest energy is a hundred times higher, $\qty{37.6}{eV}$. That is the size of the energies of the electrons in atoms, such as the $\qty{13.6}{eV}$ that frees the electron of hydrogen. An atom holds its electrons in a space of about that width.

The photon carries $E_2 - E_1 = 3E_1 = \qty{1.128}{eV}$. Its wavelength is $hc/(E_2 - E_1) = \qty{1099}{nm}$, in the near infrared. A box of $\qty{1}{nm}$ with one electron does not give a visible colour. Section 6 finds visible colours in boxes that hold many electrons.
:::

The lowest energy $E_1$ is not zero. A particle in a box can never be at rest. A state with $E = 0$ would need $k = 0$ and a straight line for $\psi$, and the walls force that line to be zero everywhere. This least energy is the zero-point energy of the box, which Chapter 12 met for a spring (@sec:wpk-estimates).

The uncertainty relation agrees. In the state $\psi_1$ all the energy is kinetic, so the mean of $p_x^2$ is $2mE_1 = (\pi\hbar/L)^2$. The mean of $p_x$ is zero, since the wave has no preferred direction. So $\Delta p_x = \pi\hbar/L$. With $\Delta x = 0.181\,L$ from @exr:sch-box-widths, the product is $0.568\,\hbar$, above the bound $\hbar/2$ of @eq:wpk-heisenberg.

::: example ex:sch-neutron-nucleus (A neutron in a nucleus)
Treat a neutron in a nucleus as a particle in a box of width $\qty{10}{fm}$. Find its zero-point energy.

With $m_\mathrm{n} = \qty{1.675e-27}{kg}$,
$$
E_1 = \frac{h^2}{8m_\mathrm{n}L^2} = \frac{(\qty{6.626e-34}{J.s})^2}{8 \times \qty{1.675e-27}{kg} \times (\qty{1.0e-14}{m})^2} = \qty{3.277e-13}{J} = \qty{2.05}{MeV}.
$$
The box is crude: a nucleus has three dimensions and no sharp walls. Still, the answer has the size of nuclear energies, a few mega-electronvolts, like the binding energy of about $\qty{8}{MeV}$ for each nucleon in @fig:rth-binding. The box is $10^4$ times narrower than an atom, which raises the level $10^8$ times, and the heavier particle takes back a factor of 1836. So the level is about $5 \times 10^4$ times that of an electron in a box the size of an atom.
:::

## Where the particle is found

In the state $\psi_n$ the density is $|\psi_n|^2 = (2/L)\sin^2(n\pi x/L)$, @fig:sch-box-density. In the lowest state it is largest in the middle and zero at the walls. A classical ball that bounces between the walls at a constant speed spends equal times in equal lengths, so its density is $1/L$ everywhere.

::: figure fig:sch-box-density {fig=q1-13-box-density width=1 alt="Three panels side by side, each a graph of L times the absolute square of psi n against x over L, from 0 to 1, with a dashed flat line at 1. Panel n equals 1: one hump with its peak of 2 in the middle. Panel n equals 2: two humps with a zero in the middle. Panel n equals 10: ten narrow humps of equal height 2, whose average follows the dashed line."}
The density $|\psi_n|^2$ for $n = 1$, 2 and 10, against the classical density $1/L$ (dashed). Each hump has the height $2/L$. For large $n$ the humps are so close that any detector of finite size averages over many of them, and sees the classical density.
:::

::: example ex:sch-middle-third (The middle third of the box)
Find the probability of finding the particle in the middle third of the box, $L/3 < x < 2L/3$, in the states $n = 1$ and $n = 2$.

By @eq:sch-interval with $\sin^2\theta = (1 - \cos 2\theta)/2$,
$$
P_n = \frac{2}{L}\int_{L/3}^{2L/3}\sin^2\frac{n\pi x}{L}\,\mathrm{d}x = \frac{1}{3} - \frac{1}{2n\pi}\left[\sin\frac{4n\pi}{3} - \sin\frac{2n\pi}{3}\right].
$$
For $n = 1$ the bracket is $-\sqrt{3}$, so $P_1 = 1/3 + \sqrt{3}/(2\pi) = 0.609$. For $n = 2$ it is $+\sqrt{3}$, so $P_2 = 1/3 - \sqrt{3}/(4\pi) = 0.196$. The classical ball gives $1/3$. The lowest state crowds the particle into the middle, and the state $n = 2$ has its node there.
:::

A particle in the state $\psi_2$ is found on both sides of the node at $L/2$, and never at the node itself. It does not have to pass through the node to get from one side to the other. The wave function gives the probabilities of finding the particle at each place, not a path between them.

## A sum of two states moves

Each stationary state has a density that stands still. Yet a particle in a box can move. Take the sum of the two lowest states, with their time factors:
$$
\Psi(x, t) = \frac{1}{\sqrt{2}}\left(\psi_1(x)\,e^{-iE_1t/\hbar} + \psi_2(x)\,e^{-iE_2t/\hbar}\right).
$$ {#eq:sch-two-states}
By linearity it solves the equation, and by the orthogonality of @thm:sch-box it is normalized. The states are real, so
$$
|\Psi(x, t)|^2 = \frac{1}{2}\psi_1^2 + \frac{1}{2}\psi_2^2 + \psi_1\psi_2\cos\frac{(E_2 - E_1)t}{\hbar}.
$$ {#eq:sch-two-density}
The last term swings with the period $T = h/(E_2 - E_1)$. The density sloshes from the left half to the right half and back, @fig:sch-box-sloshing. The mean position, from @eq:sch-mean, is
$$
\langle x\rangle = \frac{L}{2} - \frac{16L}{9\pi^2}\cos\frac{(E_2 - E_1)t}{\hbar},
$$ {#eq:sch-two-mean}
which swings between $0.32\,L$ and $0.68\,L$.

::: figure fig:sch-box-sloshing {fig=q1-13-box-sloshing width=1 interactive=sch-states alt="Five panels side by side, labelled t equals 0, T over 4, T over 2, 3 T over 4 and T. Each is a graph of a density against x from 0 to L, with a dot on the axis at the mean position. At 0 the density has a large hump on the left and a small one on the right, and the dot is at 0.32 L. At T over 4 and 3 T over 4 the density is symmetric with a dip in the middle, and the dot is at one half. At T over 2 the large hump is on the right and the dot is at 0.68 L. At T the picture is the same as at 0."}
The density of the sum @eq:sch-two-states of the two lowest states at five times in one period $T = h/(E_2 - E_1)$. The dot marks the mean position @eq:sch-two-mean. The density swings from left to right and back, and after one period it repeats.
:::

For an electron in a box of $\qty{1.0}{nm}$, $E_2 - E_1 = \qty{1.128}{eV}$ and $T = \qty{3.67}{fs}$. The charge swings at the frequency $(E_2 - E_1)/h$, which is the frequency of the photon that a jump from $n = 2$ to $n = 1$ emits. Bohr's rule for the frequency of light here gets a picture: a charge that swings at a frequency radiates at that frequency. Q2 follows this up.

## The classical limit

The levels of a box are separate. Why does a marble in a box not move in steps? Take a bead of $\qty{1.0}{g}$ in a box $\qty{1.0}{cm}$ wide, moving at $\qty{1.0}{cm/s}$. Its energy is $\frac{1}{2}mv^2 = \qty{5.0e-8}{J}$. By @eq:sch-box-energy its lowest level is $E_1 = \qty{5.5e-61}{J}$, so it sits at $n = \sqrt{E/E_1} = 3.0 \times 10^{26}$.

Neighbouring levels differ by the fraction $(2n + 1)/n^2 \approx 2/n$ of the energy, here $7 \times 10^{-27}$. No balance or clock can see such a step. The density $|\psi_n|^2$ has $n$ humps, each $\qty{3e-29}{m}$ wide, far below the size of a nucleus. Every real detector averages over a huge number of humps and finds the flat classical density of @fig:sch-box-density. This is the correspondence principle of Chapter 8 at work in a box. At large quantum numbers the quantum results go over into the classical ones.

::: check chk:sch-box
1. A box is made three times wider. By what factor does $E_1$ change?
2. How many nodes does $\psi_5$ have inside the box?
3. What is $E_3 - E_2$ in units of $E_1$?
:::
