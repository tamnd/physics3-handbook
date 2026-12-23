---
title: Hydrogen-like ions and the limits of the model
---

Bohr's formula has room for one electron and one nucleus, of any charge and any mass. Nature offers many such pairs: ions that have lost all their electrons but one, and atoms with a muon in place of the electron. They test how far the model reaches. Helium, with only one electron more, shows where it stops.

## One electron and a nucleus of charge Ze

Take a nucleus of charge $Ze$ and a single electron. The Coulomb force of Section 2 grows by the factor $Z$, so each $e^2$ in the derivation becomes $Ze^2$. With the reduced mass of Section 4, the radii and the energies of the orbits are
$$
r_n = \frac{n^2}{Z}\,\frac{m_\mathrm{e}}{\mu}\,a_0, \qquad E_n = -Z^2\,\frac{\mu}{m_\mathrm{e}}\,\frac{hcR_\infty}{n^2}.
$$ {#eq:bhr-ions}
For $Z = 1$ these are the orbits of hydrogen. The ion He⁺ has $Z = 2$, and Li²⁺ has $Z = 3$. Their orbits are two and three times smaller, and their levels lie four and nine times lower, @fig:bhr-ions.

::: figure fig:bhr-ions {fig=q1-08-ions width=1 alt="Three ladders of horizontal lines side by side, labelled H, He plus and Li 2 plus, on one energy axis from minus 130 to 0 eV. The H ladder has its lowest line at minus 13.6 eV. The He plus ladder starts at minus 54.4 eV, and the Li 2 plus ladder at minus 122.4 eV. Each ladder has lines for n equals 1 to 5, closer together towards 0. A dashed horizontal line at minus 13.6 eV passes through the lowest line of H, the line n equals 2 of He plus and the line n equals 3 of Li 2 plus."}
The levels $n = 1$ to 5 of hydrogen, He⁺ and Li²⁺ from @eq:bhr-ions. The dashed line at $\qty{-13.6}{eV}$ meets the level $n = 1$ of H, $n = 2$ of He⁺ and $n = 3$ of Li²⁺.
:::

The level $n = Z$ of each ion lies close to the ground level of hydrogen. Section 4 met this in the Pickering lines, where every second line of He⁺ falls near a Balmer line.

The deepest level gives the energy that frees the last electron. The mass of the nucleus of lithium 7 is the atomic mass of AME2020 less three electrons, $12786\,m_\mathrm{e}$ [@wang2021]. Then @eq:bhr-ions gives $\qty{54.4153}{eV}$ for He⁺ and $\qty{122.4417}{eV}$ for Li²⁺. The NIST values are $\qty{54.4178}{eV}$ and $\qty{122.4544}{eV}$ [@kramida2026]. So Bohr's energies are low by 4.5 and 10.4 parts in $10^5$, and by 1.08 parts in $10^5$ for hydrogen (@ex:bhr-ionization-mu). Divide each gap by $Z^2$, and you get 1.08, 1.13 and 1.15 parts in $10^5$. The share of the error grows as $Z^2$.

## The fine-structure constant

The speed on the orbit $n$ grows with the charge too. Each $e^2$ in @eq:bhr-speed becomes $Ze^2$, so $v_n = Z\alpha c/n$, where
$$
\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} = \const{alpha} \approx \frac{1}{137.036}.
$$ {#eq:bhr-alpha}
This pure number is the **fine-structure constant**. It has no unit, so it has the same value in any system of units. Sommerfeld named it in 1916 [@sommerfeld1916]. He let the orbits be ellipses and added relativity. The energies then shift by a share of the order of $(Z\alpha)^2$, and the shift depends on the shape of the orbit. That splits each line into the close components of Section 5.

For the ground state the relativistic share is $(Z\alpha)^2/4$, which is $1.33 \times 10^{-5}$ for $Z = 1$. That is close to the gaps of 1.08 to 1.15 parts in $10^5$ per $Z^2$ above, and it has their sign. Most of the rest comes from quantum electrodynamics, the effect that Lamb measured in 1947 [@lamb1947].

For heavy nuclei the correction is no longer small. A uranium nucleus with one electron has $Z\alpha = 0.671$, so the electron of Bohr's first orbit would move at two thirds of the speed of light. Its Lorentz factor is 1.35 (Chapter 2). Newton's mechanics fails there, and so does Bohr's formula.

## Moseley's law explained

Chapter 5 used @eq:xry-bohr-levels as given, to explain Moseley's X-ray lines. Now it follows from @eq:bhr-ions with a nucleus at rest. An electron that falls from $n = 2$ into a hole in the shell $n = 1$ sees the nucleus screened by the one electron left there. So it feels about $(Z - 1)e$, and its photon has the energy $\frac{3}{4}hcR_\infty(Z - 1)^2 = \qty{10.204}{eV} \times (Z - 1)^2$. That is @eq:xry-moseley. For copper it gives $\qty{8000}{eV}$, 0.51 percent below the measured $\qty{8041}{eV}$ (@sec:xry-moseley). The screening is not exactly one charge. And the inner electrons of copper move at about $(Z - 1)\alpha c = 0.20c$, so relativity adds its share.

## Muonic hydrogen

The muon has the charge of the electron and 207 times its mass. Bound to a proton, it has the reduced mass $\mu = 185.841\,m_\mathrm{e}$ [@mohr2025]. By @eq:bhr-ions with $Z = 1$, all the energies grow by this factor and all the radii shrink by it. The ground level lies at $\qty{-2528.5}{eV}$, and the first orbit has the radius $\qty{284.7}{fm}$, @fig:bhr-muonic. Its Lyman-alpha line has the energy $\qty{1896.4}{eV}$, so muonic hydrogen sends out X-rays.

::: figure fig:bhr-muonic {fig=q1-08-muonic width=1 alt="A horizontal logarithmic axis of length from 0.1 to 100000 femtometres. A short bar at 0.84 fm is labelled proton. A bar at 284.7 fm is labelled muonic hydrogen, first orbit. A bar at 52918 fm is labelled hydrogen, first orbit. Arrows between the bars are labelled times 339 and times 186."}
Three sizes on a logarithmic axis. The radius of the proton [@mohr2025] is small beside the first orbit of the muon from @eq:bhr-ions. That orbit is small beside the first orbit of the electron in hydrogen.
:::

Bohr's model gives the states $n = 2$ one energy, whatever their angular momentum. Pohl's laser of Section 3 drove a jump between two such states of muonic hydrogen [@pohl2010]. Its line is at $\qty{6.01}{\micro m}$, with the energy $\qty{0.206}{eV}$. That is $1.1 \times 10^{-4}$ of the Lyman-alpha energy, mostly from quantum electrodynamics, with a small part from the size of the proton. Bohr's model has no place for it.

## Helium: two electrons

Helium has two electrons, and Bohr's rules do not fix their orbits on their own. The simplest guess in the spirit of Bohr puts the two electrons on one circle, on opposite sides of the nucleus. Each then has $L = \hbar$.

::: example ex:bhr-helium-ring (Helium as a ring of two electrons)
Find the energy of the ring, and the energy that it needs to lose one electron. Compare with the NIST data.

The other electron is at the distance $2r$. So it pushes outward with a quarter of the force of one charge $e$ at the distance $r$. Each electron feels the charge $(2 - \frac{1}{4})e = 1.75e$. Each then moves on the orbit $n = 1$ of @eq:bhr-ions with $Z = 1.75$ and a nucleus at rest. The two electrons together have the energy $-2 \times 1.75^2 \times \qty{13.6057}{eV} = \qty{-83.33}{eV}$. When one leaves, He⁺ remains in its ground state at $\qty{-54.42}{eV}$ [@kramida2026]. So the ring needs $\qty{28.92}{eV}$ to lose the first electron.

NIST gives $\qty{24.587}{eV}$ for the first electron and $\qty{54.418}{eV}$ for the second [@kramida2026]. The total energy is $\qty{-79.01}{eV}$, and the ring is bound 5.5 percent too strongly. Its first ionization energy is 18 percent too high.
:::

The error is far larger than in hydrogen, @fig:bhr-helium. The two electrons push on each other, and the model has no rule for orbits that do. Its postulates also give the frequency of each line, but not the strength of its light.

::: figure fig:bhr-helium {fig=q1-08-helium width=1 alt="Two columns of horizontal lines on an energy axis from minus 90 to 0 eV. The left column, labelled Bohr ring, has a line at minus 83.3 eV. The right column, labelled NIST, has a line at minus 79.0 eV. Both columns have a dashed line at minus 54.4 eV labelled He plus. Arrows from the lowest lines up to the dashed line are labelled 28.9 eV and 24.6 eV."}
The ground state of helium as a ring of two electrons (@ex:bhr-helium-ring) and from the NIST ionization energies [@kramida2026]. The dashed line is the ground state of He⁺, one electron removed. The arrows give the first ionization energy.
:::

## The ground state and the step to quantum mechanics

Even for hydrogen the model gets one property wrong. It gives the ground state the angular momentum $\hbar$, from an electron on a flat circle. In quantum mechanics the ground state has no orbital angular momentum at all. The electron fills a round cloud about the proton, and its magnetism comes from its spin, which Chapter 10 meets. Volume Q2 derives this from the Schrödinger equation.

Still, Bohr knew where his rules must hold. Section 2 showed that at large $n$ the light of a jump has the frequency of the classical orbit and its harmonics. Bohr made this agreement a rule for building the new theory, the **correspondence principle** [@bohr1920]. A quantum theory must give the results of classical physics in the limit of large quantum numbers. With it Bohr estimated which jumps are bright and which never happen.

The model left two clues for its successor. The condition $L = n\hbar$ is a standing wave of the electron around the orbit, the idea of de Broglie in Chapter 11. And the levels of @eq:bhr-ions are the energies that Schrödinger's equation of Chapter 13 gives for hydrogen. Only the picture of the orbits is lost.

::: check chk:bhr-limits
1. Find the wavelength of the Lyman-alpha line of Li²⁺, from $n = 2$ to $n = 1$.
2. In which ion with one electron does the electron of the first orbit move at a tenth of the speed of light?
3. Why does the ring of @ex:bhr-helium-ring use the charge $1.75e$, and not $2e$ or $e$?
:::
