---
title: Summary
---

- Split the energy operator into a part that you can solve and a small term, $\hat{H} = \hat{H}_0 + \hat{H}'$ (@eq:ptb-split). Small means small compared with the distance to the other levels.
- Multiply the small term by $\eta$ and sort by powers of $\eta$. Each order follows from the ones before (@fig:ptb-orders).
- First order: the shift of a level is the mean value of the small term in the old state (@thm:ptb-first).
- A bump in a box moves a level most if the electron is often at the place of the bump (@fig:ptb-bump).
- The state takes in a little of its neighbours. A neighbour comes in strongly if it is close and well connected (@eq:ptb-state).
- Second order: the shift is a sum over the other states, each with a square over a distance (@eq:ptb-second). Two connected levels push each other apart.
- The lowest level always goes down in second order (@thm:ptb-ground).
- An electric field pulls the ground state of hydrogen into a small dipole. The shift is $-\frac12\alpha_\mathrm{pol}\mathcal{E}^2$ (@eq:ptb-polarizability).
- The sum over the orders often diverges. Stop where the terms are smallest. Tunnelling does not show up in any order.
- If states share a level, solve the table of the small term for these states exactly. Its eigenvalues are the shifts, and its eigenvectors are the right states (@eq:ptb-table).
- A quantity that commutes with both parts of the energy finds the right states without a table (@eq:ptb-symmetry).
- In an electric field the level $n = 2$ of hydrogen splits by $\pm3ea_0\mathcal{E}$, in proportion to the field (@eq:ptb-stark). Two of the four clouds are lopsided.
- The fine structure of hydrogen has two sources of equal size. The electron is fast, and its spin feels the magnetic field of the proton that runs around it.
- With speed and spin the levels depend on $n$ and $j$ only (@eq:ptb-fine). The level $n = 2$ splits by $\qty{45.3}{\micro eV}$ or $\qty{10.95}{GHz}$.
- In a weak magnetic field a level splits into $2j + 1$ parts with its own factor $g_j$. In a strong field the orbit and the spin go separate ways. For 2p the change happens at about $\qty{0.5}{T}$.
- The corrected Balmer lines agree with the measured ones to $\qty{0.01}{GHz}$. Lines from 2s keep a rest of $\qty{1.04}{GHz}$, the Lamb shift.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{H}_0$ | energy operator of the solved problem | @sec:ptb-small |
| $\hat{H}'$ | small term | @sec:ptb-small |
| $\eta$ | knob that turns the small term on | @sec:ptb-first |
| $E_n^{(0)}$, $E_n^{(1)}$, $E_n^{(2)}$ | level without the small term, its shift of first and of second order | @sec:ptb-first |
| $\lvert n^{(1)}\rangle$ | change of the state in first order | @sec:ptb-first |
| $D$ | distance of two levels | @sec:ptb-second |
| $W$ | number that connects two states | @sec:ptb-second |
| $\mathcal{E}$ | strength of the electric field | @sec:ptb-second |
| $\alpha_\mathrm{pol}$ | polarizability | @sec:ptb-second |
| $b$ | strength of the term with $x^4$ | @sec:ptb-test |
| $H'_{jk}$ | entry of the table of the small term | @sec:ptb-degenerate |
| $\hat{\mathbf{J}}$ | total angular momentum, orbit and spin | @sec:ptb-fine |
| $j$, $m_j$ | numbers of the total angular momentum | @sec:ptb-fine |
| $\xi$ | strength of the spin-orbit coupling | @sec:ptb-zeeman |
| $g_j$ | g-factor of a level | @sec:ptb-zeeman |
