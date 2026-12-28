---
title: Summary
---

- In space the wave function depends on three numbers, and $|\psi|^2$ is a probability per volume (@eq:agm-density). Each direction has its own momentum operator (@eq:agm-momenta).
- If the potential energy is a sum of parts for $x$, $y$ and $z$, the equation splits. Then the states are products, and the energies add up (@der:agm-product, @eq:agm-box).
- Different states can have the same energy. The degeneracy of a level is the number of states that you need so that all others are sums of them.
- A level is shared because of a symmetry. If you spoil the symmetry, the level splits (@fig:agm-cube-levels).
- The number of states below an energy is about the volume of an eighth of a ball, $N \approx \frac{\pi}{6}R^3$ (@eq:agm-count). It depends on the volume of the box and not on its shape.
- The components of the angular momentum are $\hat{L}_z = \hat{x}\hat{p}_y - \hat{y}\hat{p}_x$, and so on around the circle (@eq:agm-components). They have the unit of $\hbar$.
- They do not commute: $[\hat{L}_x, \hat{L}_y] = i\hbar\,\hat{L}_z$, and so on around the circle (@eq:agm-algebra).
- The angular momentum is the operator of a small turn (@eq:agm-small-turn). Two small turns in the two orders differ by a turn of $\varepsilon^2$ about the third axis (@fig:agm-turns).
- $\hat{L}^2$ commutes with each component (@thm:agm-square). So the length of the arrow and one component can be sharp together.
- All three components are sharp only if there is no angular momentum at all.
- If the force points to a centre, the energy is compatible with $L^2$ and $L_z$. The three values are names for the states (@fig:agm-compatible).
- $\hat{L}_+$ and $\hat{L}_-$ change $L_z$ by one $\hbar$ and leave $L^2$ as it is (@der:agm-step).
- The ladder ends above and below. So $L^2 = l(l + 1)\hbar^2$ and $L_z = m_l\hbar$ with $m_l$ from $-l$ to $l$ (@thm:agm-values). The number $l$ is whole or half.
- The arrow is longer than its largest component. The extra $l$ in $l(l + 1)$ is the smallest spread that the uncertainty relation allows (@eq:agm-top-spreads).
- A turning molecule has the energies $\hbar^2l(l + 1)/2I$ (@eq:agm-turning). Their steps go as 1, 2, 3, 4, and these are the ratios of the radio lines.
- If $L_z$ is sharp, a measurement of $L_x$ gives one of the same values, with chances that you can calculate (@ex:agm-l-one). For a large $l$ the results crowd around zero (@fig:agm-sideways).
- In angles $\hat{L}_z = -i\hbar\,\partial/\partial\phi$ (@eq:agm-lz-angle). Its functions are $e^{im_l\phi}$.
- A full turn leads back to the same place. So $m_l$ and $l$ are whole numbers for a particle in space (@eq:agm-whole).
- On a ring the energies go as $m_l^2$, and each level above the lowest one has two states (@eq:agm-ring-levels).
- The top function of each column is $\sin^l\theta\,e^{il\phi}$ (@eq:agm-top-function). All others follow with $\hat{L}_-$.
- With $l = \frac12$ the ladder of functions breaks (@eq:agm-half-step). Half numbers belong to the spin and not to a motion in space.
- The spherical harmonics $Y_l^{m_l}$ are the functions of the direction with a sharp $L^2$ and $L_z$ (@tbl:agm-harmonics). Their square is a probability per solid angle, and it does not depend on $\phi$.
- The real part of $Y_l^{m_l}$ has $l$ circles of zero. $|m_l|$ of them run through the poles (@fig:agm-nodes). On the opposite side the sign is $(-1)^l$ (@eq:agm-parity).
- In the field of a centre $\psi = \frac{u(r)}{r}\,Y_l^{m_l}$. The function $u$ obeys the equation of a particle on a line, with $u = 0$ at the centre and the centrifugal barrier $\hbar^2l(l + 1)/2mr^2$ added (@eq:agm-radial).
- The energy does not depend on $m_l$. Close to the centre $\psi$ goes as $r^l$, so only states with $l = 0$ are found there (@eq:agm-near-centre).
- A molecule in a cold gas is a rigid rotor. Its lines lie at $h\nu = \hbar^2l/I$, with equal gaps (@eq:agm-rotor-line). One line gives the length of the bond (@ex:agm-co-size).
- Light changes $l$ by one, because only such pairs of states make charge swing (@der:agm-one-step). A molecule with two equal ends has no lines of this kind.
- The part of the molecules in a level is $(2l + 1)$ times the Boltzmann factor (@eq:agm-population). Two lines give the temperature.
- Sums of the states with $l = 1$ give dumbbells along $x$, $y$, $z$ or any other axis (@eq:agm-any-axis).
- The densities of a full column add up to a ball, $(2l + 1)/4\pi$ (@eq:agm-full).
- Behind a magnet tilted by $\beta$ a beam with $m_l = 1$ splits with the chances of @eq:agm-tilted.
- A molecule that turns faster is a little longer. From this small effect in radio lines you can find the frequency of its vibration (@eq:agm-lab-line).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $n_1$, $n_2$, $n_3$ | numbers of the waves along $x$, $y$ and $z$ | @sec:agm-box |
| $\hat{p}_x$, $\hat{p}_y$, $\hat{p}_z$ | operators of the three components of the momentum | @sec:agm-box |
| $\varepsilon_0$ | unit of energy of a cube | @sec:agm-box |
| $R$ | radius of a ball in the space of the three numbers, of a ring, or of a round well | @sec:agm-box |
| $N$ | number of states below an energy | @sec:agm-box |
| $\hat{L}_x$, $\hat{L}_y$, $\hat{L}_z$ | operators of the three components of the angular momentum | @sec:agm-operators |
| $\varepsilon$ | angle of a small turn | @sec:agm-operators |
| $\hat{L}^2$ | operator of the square of the angular momentum | @sec:agm-operators |
| $\lambda$ | value of $\hat{L}^2$ in units of $\hbar^2$ | @sec:agm-ladder |
| $\hat{L}_+$, $\hat{L}_-$ | steps up and down the ladder of $L_z$ | @sec:agm-ladder |
| $l$ | orbital quantum number | @sec:agm-ladder |
| $m_l$ | magnetic quantum number | @sec:agm-ladder |
| $\lvert l, m_l\rangle$ | state with sharp $L^2$ and $L_z$ | @sec:agm-ladder |
| $I$ | moment of inertia | @sec:agm-ladder |
| $E_l$ | energy of a turning molecule | @sec:agm-ladder |
| $\theta$, $\phi$ | angle from the axis $z$, and angle around it | @sec:agm-angles |
| $\Theta$ | part of a wave function that depends on $\theta$ | @sec:agm-angles |
| $Y_l^{m_l}$ | spherical harmonic with the numbers $l$ and $m_l$ | @sec:agm-harmonics |
| $u$ | distance $r$ times the part of the wave function that depends on it | @sec:agm-radial |
| $k$ | wave number in a round well; in the lab, the stiffness of a bond | @sec:agm-radial |
| $\mu$ | reduced mass | @sec:agm-molecule |
| $r_0$ | length of a bond | @sec:agm-molecule |
| $p_l$ | part of the molecules in the level $l$ | @sec:agm-molecule |
| $T$ | temperature of a gas | @sec:agm-molecule |
| $p_x$, $p_y$, $p_z$ | states with $l = 1$ and a dumbbell along $x$, $y$ or $z$ | @sec:agm-sum |
| $p_{\mathbf{n}}$ | state with $l = 1$ and a dumbbell along $\mathbf{n}$ | @sec:agm-sum |
| $\beta$ | tilt of the second magnet | @sec:agm-sum |
| $P_+$, $P_0$, $P_-$ | chances for the three beams behind a tilted magnet | @sec:agm-sum |
| $a$, $b$ | a side of a box; in the lab, the value of $\nu/l$ at $l = 0$ and its fall for each unit of $l^2$ | @sec:agm-carbon-monoxide-lab |
