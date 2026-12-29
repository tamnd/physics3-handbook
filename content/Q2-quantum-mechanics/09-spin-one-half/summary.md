---
title: Summary
---

- A spin one half gives $+\frac12\hbar$ or $-\frac12\hbar$ in every magnet. The length of the spin never changes, $S^2 = \frac34\hbar^2$ (@eq:spn-length). Only its direction can change.
- The state is a list of two complex numbers, a spinor (@eq:spn-state). The sizes tell the chances along $z$. The angle between the hands tells the chances across.
- Two opposite directions in space have orthogonal states.
- With real numbers only there is room for the axes $z$ and $x$. The third axis needs the $i$ (@eq:spn-y).
- The three components are $\frac12\hbar$ times the Pauli matrices (@eq:spn-pauli). Each has the square 1 and the values $+1$ and $-1$.
- The product of two different ones is $\pm i$ times the third one (@eq:spn-products). In the other order the sign changes.
- Every Hermitian table with two rows is a number $c_0$ and an arrow $\mathbf{c}$. Its values are $c_0 \pm |\mathbf{c}|$ (@eq:spn-values). So every system with two states can be treated as a spin.
- The state of a spin along $\mathbf{n}$ has half of the angle $\theta$ in it: $\cos\frac{\theta}{2}$ and $e^{i\phi}\sin\frac{\theta}{2}$ (@eq:spn-n-state).
- Every state of a spin one half points in one direction, and there it gives a sure answer. The states are the points of a ball (@fig:spn-ball).
- The three means are the components of an arrow of the length $\frac12\hbar$ (@eq:spn-mean-arrow). A single measurement gives only $\pm\frac12\hbar$.
- From one direction to another the chance is $\cos^2\frac{\vartheta}{2}$, where $\vartheta$ is the angle between them (@eq:spn-two-directions).
- For a row of filters you multiply the shares of all steps. One more filter can bring more atoms through (@ex:spn-row). With many small steps nearly all atoms can be turned upside down (@eq:spn-many).
- A magnet that splits a beam has not measured anything yet. If the two beams are joined and nothing keeps a trace of the way, the old state is back. With a trace you add probabilities (@tbl:spn-joined).
- A magnetic field gives a spin two levels at the distance $\hbar|\gamma|B$ (@eq:spn-larmor). A spin that points at an angle to the field runs around it with $\omega_\mathrm{L} = |\gamma|B$ (@eq:spn-precession). A spin along the field stays as it is.
- A beam turns by the angle $|\gamma|B\ell/v$ in a piece of field (@eq:spn-angle). In this way you can bring a spin into any direction without losing an atom.
- After one full turn the direction is back and the state has the factor $-1$. After two full turns the state is back too (@eq:spn-full-turn). Two parts of one neutron wave showed it (@eq:spn-paths, @fig:spn-two-periods).
- Two spins one half have four states: three with the total spin 1 (@eq:spn-triplet) and one with the total spin 0 (@eq:spn-singlet).
- In the singlet the pair has a sharp state, and neither of the two spins has one of its own. Along each axis one half and one half come out. Along equal axes the two results are always opposite (@eq:spn-pairs).
- An atom with spin has two wave functions, one for each result along $z$ (@eq:spn-two-waves). A magnet with a gradient pushes them apart and joins the spin to the place (@eq:spn-joined-state).
- The sure answer along $x$ is lost when the two functions no longer fit together (@eq:spn-overlap). Exact joining brings it back, unless something has taken note of the path (@eq:spn-trace).
- A belt with an even number of twists can become flat without a turn of its ends. With an odd number it cannot (@tbl:spn-belt).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S$ | length of the spin of a particle | @sec:spn-two-numbers |
| $\lvert{+z}\rangle$, $\lvert{-z}\rangle$ | states with a sure answer along $z$; in the same way for other directions | @sec:spn-two-numbers |
| $a$, $b$ | amplitudes for the results $+\frac12\hbar$ and $-\frac12\hbar$ along $z$ | @sec:spn-two-numbers |
| $\phi$ | angle between the two hands; angle of a direction around $z$ | @sec:spn-two-numbers |
| $\hat{S}_x$, $\hat{S}_y$, $\hat{S}_z$ | operators of the three components of the spin | @sec:spn-pauli |
| $\hat{S}_+$, $\hat{S}_-$ | steps up and down between the two states | @sec:spn-pauli |
| $\hat{\sigma}_x$, $\hat{\sigma}_y$, $\hat{\sigma}_z$ | Pauli matrices | @sec:spn-pauli |
| $c_0$ | number in the table of a system with two states | @sec:spn-pauli |
| $\mathbf{c}$ | arrow in the table of a system with two states | @sec:spn-pauli |
| $\mathbf{n}$ | direction of a magnet, an arrow of length 1 | @sec:spn-directions |
| $\theta$ | angle between a direction and the axis $z$ | @sec:spn-directions |
| $\hat{\sigma}_{\mathbf{n}}$ | component of the spin along $\mathbf{n}$ in units of $\frac12\hbar$ | @sec:spn-directions |
| $P_+$, $P_-$ | probabilities of the results $+\frac12\hbar$ and $-\frac12\hbar$ | @sec:spn-directions |
| $\vartheta$ | angle between two directions | @sec:spn-directions |
| $\hat{P}_{\mathbf{n}}$ | projection of a filter along $\mathbf{n}$ | @sec:spn-filters |
| $N$ | number of equal steps in a row of filters | @sec:spn-filters |
| $\gamma$ | gyromagnetic ratio of a particle, with its sign | @sec:spn-field |
| $B$ | size of the magnetic field | @sec:spn-field |
| $\omega_\mathrm{L}$ | angular frequency of the Larmor precession, always positive | @sec:spn-field |
| $\ell$ | length of a piece of field on the path of a beam | @sec:spn-field |
| $\alpha$ | angle by which a spin is turned | @sec:spn-field |
| $\hat{R}_{\mathbf{n}}$ | operator of a turn around $\mathbf{n}$ | @sec:spn-full-turn |
| $P_1$, $P_2$ | shares of the two detectors behind two paths | @sec:spn-full-turn |
| $\hat{\mathbf{S}}_1$, $\hat{\mathbf{S}}_2$ | spin operators of the first and of the second particle | @sec:spn-two-spins |
| $\lvert 1, 0\rangle$ | triplet state with the component 0 along $z$; $\lvert 1, 1\rangle$ and $\lvert 1, -1\rangle$ in the same way | @sec:spn-two-spins |
| $\lvert 0, 0\rangle$ | singlet state | @sec:spn-two-spins |
| $P_{++}$, $P_{+-}$ | probabilities that both spins pass, and that only the first one passes | @sec:spn-two-spins |
| $\psi_+$, $\psi_-$ | wave functions for the spin up and down along $z$ | @sec:spn-space-and-spin |
| $B_0$ | field at the height of the middle of the beam | @sec:spn-space-and-spin |
| $G$ | gradient of the field along $z$ | @sec:spn-space-and-spin |
| $\lvert D_+\rangle$, $\lvert D_-\rangle$ | states of a detector that has noted the upper or the lower path | @sec:spn-space-and-spin |
