---
title: Solutions
---

## Check yourself

::: answer chk:agm-box
1. $14 = 1 + 4 + 9$. The numbers 1, 2 and 3 can stand in six orders: 123, 132, 213, 231, 312 and 321. The degeneracy is 6.
2. 123 and 213 have the same energy, because you can exchange $x$ and $y$. 123 and 132 can differ, because the height is not the same as the other two sides.
3. $\varepsilon_0$ becomes a quarter. The volume is 8 times as large, and so is the number of states.
:::

::: answer chk:agm-operators
1. $\hat{L}_z\,(x + iy)^2 = 2\hbar\,(x + iy)^2$. The value is sharp, and it is $2\hbar$.
2. $-i\hbar\,\hat{L}_z$ and $-i\hbar\,\hat{L}_x$. If you exchange the two operators, the sign changes.
3. No. If $L_x$ and $L_y$ were both sharp, their commutator would turn the state into zero. Then $L_z$ would be zero for sure, and all three would be sharp. This is possible only without any angular momentum, and here $L_x = \hbar$.
:::

::: answer chk:agm-ladder
1. $-3\hbar$, $-2\hbar$, $-\hbar$, 0, $\hbar$, $2\hbar$ and $3\hbar$. The length is $\sqrt{12} = 3.46$.
2. $2l + 1 = 4$ gives $l = \frac32$. The values are $\pm\frac12\hbar$ and $\pm\frac32\hbar$.
3. No. The length of the arrow is $\sqrt6\,\hbar$. The other two components share $6\hbar^2$, so $\langle L_x^2\rangle = 3\hbar^2$.
:::

::: answer chk:agm-angles
1. $L_z = \hbar$. $\hat{L}_+$ gives $-\hbar\sin^2\theta\,e^{2i\phi}$. This is not zero, so there is a higher rung. The state belongs to $l = 2$.
2. $\cos 2\phi$ and $\sin^2\phi$. After a full turn $\cos\frac{\phi}{2}$ has the opposite sign, and $\phi$ makes a jump.
3. Near the poles, because the density goes as $\cos^2\theta$. Less than $45°$ from the axis there are 29 % of all directions, and 65 % of the probability. It is not at rest. $L^2 = 2\hbar^2$, and only the component along $z$ is zero.
:::

::: answer chk:agm-harmonics
1. Five circles, and two of them run through the poles. $(-1)^5 = -1$, so the sign is opposite.
2. Measure $L_z$. A magnet that sorts the atoms does it (@sec:agm-sum). Measuring the position again and again does not help, because the densities are equal.
3. At $45°$ and at $135°$. The arrow has the length $\sqrt6\,\hbar$ and the component $\hbar$, so it is tilted by $66°$. The path is tilted by the same angle, and it stays $24°$ away from the poles. That fits. But the density is also zero at the equator, and no arrow explains this. It is a node.
:::

::: answer chk:agm-radial
1. $\psi$ holds $u/r$. If $u$ did not go to zero, $\psi$ would be infinite at the centre. If $u$ goes to zero as $r$ does, $u/r$ stays finite and need not be zero.
2. Yes, the term is $3\hbar^2/mr^2$. No force acts. The term is the kinetic energy of the motion around the centre.
3. The level splits. The state with $m_l = 0$ has its two lobes along the short axis. It is squeezed and moves up. The states with $m_l = \pm 1$ keep one common energy, because the ball is still round about $z$.
:::

::: answer chk:agm-molecule
1. Down. The reduced mass and the moment of inertia grow, and the frequency goes as $1/I$.
2. The two atoms of nitrogen are equal, and so are those of oxygen. No end is positive, so no charge swings when they turn. In water one side must be positive and another one negative.
3. It has more states. The level $l$ has $2l + 1$ of them, and each gets its own Boltzmann factor.
:::

::: answer chk:agm-sum
1. $+\hbar$ and $-\hbar$, each in one half of all cases. $p_y$ has zero along $y$, and $x$ stands at a right angle to it. It is the same as $L_z$ in $p_x$.
2. $p_x^2 + p_y^2 \propto \sin^2\theta$. This is a belt around the equator, the same as for $m_l = \pm 1$. It is round about $z$, and it has a gap at each pole.
3. $\frac14 \cdot 1.5^2 = 0.5625$, $\frac12 \cdot 0.75 = 0.375$ and $\frac14 \cdot 0.5^2 = 0.0625$. The sum is 1.
:::

::: answer chk:agm-lab
1. The points lie on a bent curve. From one point to the next the fall grows: 2.2, 3.7, 5.1 MHz, and so on.
2. Only $r_0$. For $a$, $b$ and $f$ you need nothing but frequencies. The moment of inertia does not need the mass either, but the step from $I$ to $r_0$ does.
3. Larger. By @eq:agm-lab-line $b$ goes as $1/(r_0^2k)$, and $k$ is small. A long bond would make $b$ smaller.
:::

## Boxes

::: answer exr:agm-flat-box
(a) $\varepsilon = \qty{0.0940}{eV}$. (b) 0.564 (1 state), 0.846 (2), 1.128 (1), 1.316 (2) and $\qty{1.598}{eV}$ (2). (c) 112, and five levels lie below it. (d) See the full solution.
:::

::: solution exr:agm-flat-box
(a) With $a = b = 2c$ the bracket in @eq:agm-box is $(n_1^2 + n_2^2 + 4n_3^2)/a^2$. So $\varepsilon = h^2/(8ma^2)$ with $a = \qty{2}{nm}$. This is a quarter of $\qty{0.376}{eV}$.

(b) The lowest levels have $n_3 = 1$, which adds 4 to the sum.

| Numbers | Sum | States | Energy in eV |
| --- | --- | --- | --- |
| 111 | 6 | 1 | 0.564 |
| 211, 121 | 9 | 2 | 0.846 |
| 221 | 12 | 1 | 1.128 |
| 311, 131 | 14 | 2 | 1.316 |
| 321, 231 | 17 | 2 | 1.598 |

(c) The state 112 has the sum $1 + 1 + 16 = 18$ and the energy $\qty{1.692}{eV}$. The five levels of the table lie below it.

(d) In a much flatter box the step from $n_3 = 1$ to $n_3 = 2$ is huge. All states that the electron can reach have $n_3 = 1$. The motion along $z$ adds the same energy to all of them and cannot change. So the electron behaves as if there were no third direction. This is what people mean by an electron in two dimensions.
:::

::: answer exr:agm-which-box
(a) A has the longer side, B has the shorter side, C is the cube. (b) $\qty{1.1}{nm}$. (c) A: 0.9, 0.9 and $\qty{1.4}{nm}$. B: 1.3, 1.3 and $\qty{0.8}{nm}$. (d) In A, with $\qty{2.15}{\micro m}$.
:::

::: solution exr:agm-which-box
(a) The first excited state changes the number of the longest side. In a cube there are three such sides, so the level has three states: this is C. If one side is longer than the others, there is one state: A. If two equal sides are the longest, there are two states: B.

(b) The step is $3\varepsilon_0 = 1.86 - 0.93 = \qty{0.93}{eV}$, so $\varepsilon_0 = \qty{0.31}{eV}$. With $\varepsilon_0 = \qty{0.376}{eV}$ for $\qty{1}{nm}$ the side is $\sqrt{0.376/0.31} = \qty{1.10}{nm}$.

(c) *Box A.* The first step belongs to the long side $c$: $3 \times 0.376/c^2 = 0.58$ gives $c = \qty{1.4}{nm}$. The second level above the ground has two states, so it belongs to the equal sides: $3 \times 0.376/a^2 = 2.51 - 1.12$ gives $a = \qty{0.90}{nm}$. *Box B.* The first step belongs to the equal sides: $3 \times 0.376/a^2 = 0.67$ gives $a = \qty{1.3}{nm}$. The energy of 111 is $0.376\,(2/a^2 + 1/c^2) = 1.03$. This leaves $0.376/c^2 = 0.585$, so $c = \qty{0.80}{nm}$.

(d) The longest wavelength belongs to the smallest step. That is box A with $\qty{0.576}{eV}$, and $\lambda = 1240/0.576 = \qty{2150}{nm}$. The longest side makes the smallest step. The cube has $\qty{1.33}{\micro m}$ and box B $\qty{1.86}{\micro m}$.
:::

::: answer exr:agm-layer-count
(a) A quarter of a disc with the radius $R$. (b) 67 against 78. (c) In a plane it grows as $E$, in space as $E^{3/2}$. (d) $2.1 \times 10^6$ for each electronvolt, at every $E$.
:::

::: solution exr:agm-layer-count
(a) A state has two positive numbers, and each dot has a square with the area 1. The energy is $\varepsilon_0(n_1^2 + n_2^2)$. The states below $E$ lie in a quarter of a disc with the radius $R = \sqrt{E/\varepsilon_0}$. Its area is $\pi R^2/4$.

(b) The rows with $n_2 = 1$ to 9 have 9, 9, 9, 9, 8, 7, 7, 5 and 4 dots, together 67. The formula with $R^2 = 99$ gives 77.8. It is too large, because squares are cut at the two straight edges.

(c) $N = \frac{\pi}{4}\,E/\varepsilon_0$ grows in proportion to $E$. In space $N$ grows as $R^3$, that is as $E^{3/2}$. There the states get denser towards higher energies, and in the plane they do not.

(d) The derivative of $N$ is constant:
$$ \frac{\mathrm{d}N}{\mathrm{d}E} = \frac{\pi}{4\varepsilon_0} = \frac{2\pi m a^2}{h^2} . $$
For $a^2 = \qty{1e-12}{m^2}$ this is $1.30 \times 10^{25}$ for each joule, or $2.1 \times 10^6$ for each electronvolt. So there are $2.1 \times 10^6\,\mathrm{d}E/\mathrm{eV}$ states, and the energy $E$ does not matter.
:::

::: answer exr:agm-nitrogen
(a) $\varepsilon_0 = \qty{1.18e-40}{J}$ and $R = 7.3 \times 10^9$. (b) $2.0 \times 10^{29}$. (c) About 8 million. (d) At about $\qty{7}{mK}$. Nitrogen is solid long before.
:::

::: solution exr:agm-nitrogen
(a) $\varepsilon_0 = h^2/(8ma^2) = (6.63 \times 10^{-34})^2/(8 \times 4.65 \times 10^{-26} \times 0.01) = \qty{1.18e-40}{J}$. The energy is $\frac32 k_\mathrm{B}T = \qty{6.21e-21}{J}$. So $R = \sqrt{6.21 \times 10^{-21}/1.18 \times 10^{-40}} = 7.26 \times 10^9$.

(b) $N = \frac{\pi}{6}R^3 = 2.0 \times 10^{29}$.

(c) $2.0 \times 10^{29}/2.4 \times 10^{22} = 8.3 \times 10^6$. The molecules almost never want the same state. That is why Newton's mechanics works so well for air.

(d) $N$ grows as $T^{3/2}$. It must shrink by the factor $8.3 \times 10^6$, so $T$ shrinks by $(8.3 \times 10^6)^{2/3} = 4.1 \times 10^4$. This gives $\qty{7.3}{mK}$. But nitrogen turns liquid at $\qty{77}{K}$ and solid at $\qty{63}{K}$. To see many atoms in one state, people use gases that are thinner by many powers of ten.
:::

::: answer exr:agm-spring-ball
(b) 1, 3, 6 and 10. (c) 2, 8 and 20. (d) The protons sit in levels, and a nucleus is stable when a level is full.
:::

::: solution exr:agm-spring-ball
(a) Put in $\psi = X(x)\,Y(y)\,Z(z)$ and divide by it. The potential energy is a sum of three parts, so each part goes to its own direction. For $X$ this leaves $-\frac{\hbar^2}{2m}X'' + \frac12 m\omega^2x^2X = E_xX$, the oscillator of Chapter 4 with $E_x = \hbar\omega(n_1 + \frac12)$. The three energies add up to $\hbar\omega(n_1 + n_2 + n_3 + \frac32)$. Here the numbers start with 0.

(b) Count the ways to write the sum $n$ with three numbers. For 0 there is one. For 1 there are three: 100, 010, 001. For 2 there are six: 200, 020, 002, 110, 101, 011. For 3 there are ten: three like 300, six like 210, and 111.

(c) Two protons for each state: 2, then $2 + 6 = 8$, then $8 + 12 = 20$.

(d) The protons of a nucleus sit in levels much like those of this spring, and a full level makes a nucleus stable. The next number of the model is 40, but in real nuclei it is 28. So the picture is a start and not the whole story.
:::

## Operators

::: answer exr:agm-lz-shapes
(a) Sharp, 0. (b) Not sharp. (c) Not sharp. (d) Sharp, $2\hbar$. (e) $\frac12(x + iy)^2 + \frac12(x - iy)^2$. The results are $2\hbar$ and $-2\hbar$, each with the chance $\frac12$.
:::

::: solution exr:agm-lz-shapes
Use $\hat{L}_z = -i\hbar\,(x\,\partial/\partial y - y\,\partial/\partial x)$.

(a) $-i\hbar\,(2xy - 2xy) = 0$. The value is zero for sure.

(b) $-i\hbar\,(x^2 - y^2)$. This is not a number times $xy$.

(c) $-i\hbar\,(-2xy - 2xy) = 4i\hbar\,xy$. This is not a number times $x^2 - y^2$.

(d) $-i\hbar\,\bigl(2ix(x + iy) - 2y(x + iy)\bigr) = 2\hbar\,(x + iy)^2$. The value is $2\hbar$.

(e) $(x + iy)^2 = x^2 - y^2 + 2ixy$, and with the minus sign the last term changes its sign. Half the sum of the two is $x^2 - y^2$. Both parts have the same size, so $2\hbar$ and $-2\hbar$ come out equally often. The shape $xy$ gives the same, because it is the same shape turned by $45°$.
:::

::: answer exr:agm-vector-rule
(a) $[\hat{L}_z, \hat{p}_y] = -i\hbar\,\hat{p}_x$, $[\hat{L}_z, \hat{p}_x] = i\hbar\,\hat{p}_y$, $[\hat{L}_z, \hat{p}_z] = 0$. (d) The arrow $\mathbf{L}$ is at a right angle to $\mathbf{r}$.
:::

::: solution exr:agm-vector-rule
(a) In $[\hat{x}\hat{p}_y - \hat{y}\hat{p}_x, \hat{p}_x]$ only $\hat{x}$ and $\hat{p}_x$ meet. This gives $[\hat{x}, \hat{p}_x]\,\hat{p}_y = i\hbar\,\hat{p}_y$.

(b) By the product rule $[\hat{L}_z, \hat{x}^2] = \hat{x}\,(i\hbar\,\hat{y}) + (i\hbar\,\hat{y})\,\hat{x} = 2i\hbar\,\hat{x}\hat{y}$. In the same way $[\hat{L}_z, \hat{y}^2] = -2i\hbar\,\hat{x}\hat{y}$. The sum is zero.

(c) $\hat{z}$ commutes with $\hat{L}_z$, so $\hat{r}^2 = \hat{x}^2 + \hat{y}^2 + \hat{z}^2$ commutes with it too. For $\hat{p}^2$ the steps are the same with the rules of (a). Neither $\hat{r}^2$ nor $\hat{p}^2$ prefers a direction. So you can move the letters on by one place, and the result holds for $\hat{L}_x$ and $\hat{L}_y$.

(d) Write it out:
$$ \hat{x}\,(\hat{y}\hat{p}_z - \hat{z}\hat{p}_y) + \hat{y}\,(\hat{z}\hat{p}_x - \hat{x}\hat{p}_z) + \hat{z}\,(\hat{x}\hat{p}_y - \hat{y}\hat{p}_x) = 0 . $$
Each product stands there twice, with opposite signs. For arrows a sum like this is the dot product $\mathbf{r} \cdot \mathbf{L}$, so $\mathbf{L}$ is at a right angle to $\mathbf{r}$. This is the same as in mechanics.
:::

::: answer exr:agm-card
(a) $0.070°$ and $0.44°$. (b) About 14. (c) A turn of $120°$ about a diagonal of a cube.
:::

::: solution exr:agm-card
(a) $\varepsilon = 2°$ is 0.0349 in radians. The square is 0.00122, and this is $0.070°$. For $5°$ you get $0.0873^2 = 0.00762$, or $0.44°$.

(b) The first two turns are "first $x$, then $y$". The last two undo "first $y$, then $x$". So one round leaves the difference of the two orders, a turn of $0.070°$ about $z$. You need $1/0.070 = 14$ rounds. If the satellite turns the wrong way, begin with $y$.

(c) Take a turn of $90°$ about $x$ that sends $y$ to $z$, and one about $y$ that sends $z$ to $x$. Follow the edge that points along $x$ at the start. First about $x$ and then about $y$ it ends along $-z$. In the other order it ends along $y$. The edge that points along $y$ ends along $x$ or along $z$, and the third one along $-y$ or along $x$. So the single turn sends $-z$ to $y$, $x$ to $z$ and $-y$ to $x$. The axes change places in a circle. This is a turn of $120°$ about a diagonal of a cube. For large angles the rule with $\varepsilon^2$ is only an estimate.
:::

::: hint exr:agm-two-particles
In (a) four commutators appear, and two of them are zero. In (d) let $\hat{J}_+$ act on the state, and use @eq:agm-down-up.
:::

::: answer exr:agm-two-particles
(b) $J^2 = j(j + 1)\hbar^2$ with $j = 0, \frac12, 1, \dots$, and $J_z$ goes from $-j\hbar$ to $j\hbar$ in steps of $\hbar$. (d) $J^2 = 6\hbar^2$.
:::

::: solution exr:agm-two-particles
(a) The operators of particle 1 commute with those of particle 2. So $[\hat{J}_x, \hat{J}_y] = [\hat{L}_{1x}, \hat{L}_{1y}] + [\hat{L}_{2x}, \hat{L}_{2y}] = i\hbar\,(\hat{L}_{1z} + \hat{L}_{2z}) = i\hbar\,\hat{J}_z$. The other two follow by moving the letters on.

(b) The ladder uses nothing but these three commutators. So the whole of @thm:agm-values holds for the sum, with a new number $j$.

(c) Now the minus sign appears twice in the second commutator, and it drops out. $[\hat{L}_{1x} - \hat{L}_{2x},\, \hat{L}_{1y} - \hat{L}_{2y}] = i\hbar\,(\hat{L}_{1z} + \hat{L}_{2z})$. On the right stands the sum and not the difference. So the difference is no angular momentum.

(d) Both particles are on their top rung, so $\hat{L}_{1+}$ and $\hat{L}_{2+}$ give zero, and $\hat{J}_+$ gives zero. $J_z$ is $\hbar + \hbar = 2\hbar$. By @eq:agm-down-up $\hat{J}^2 = \hat{J}_-\hat{J}_+ + \hat{J}_z^2 + \hbar\hat{J}_z$, and this is $0 + 4\hbar^2 + 2\hbar^2 = 6\hbar^2$. So $j = 2$. The state is the top of a ladder with five rungs.
:::

## The ladder

::: answer exr:agm-list
(a) From $-3\hbar$ to $3\hbar$ in steps of $\hbar$, and $\sqrt{12}\,\hbar = 3.46\,\hbar$. (b) $30.0°$, $54.7°$, $73.2°$, $90°$, $106.8°$, $125.3°$ and $150.0°$. (c) $\sqrt6$, $\sqrt{10}$, $\sqrt{12}$, $\sqrt{12}$, $\sqrt{10}$, $\sqrt6$ times $\hbar$. (d) For $m_l = 0$.
:::

::: solution exr:agm-list
(a) $m_l$ goes from $-3$ to 3, so there are seven values. The length is $\sqrt{3 \times 4}\,\hbar$.

(b) The cosine is $m_l/\sqrt{12}$. For $m_l = 3$ it is 0.866, for 2 it is 0.577, for 1 it is 0.289. The negative numbers give the angles below the plane.

(c) The factor is $\sqrt{12 - m_l(m_l + 1)}$. For $m_l = -3$ it is $\sqrt{12 - 6}$, for $-2$ it is $\sqrt{12 - 2}$, for $-1$ and 0 it is $\sqrt{12}$, and then it falls again. The steps in the middle are the largest.

(d) $L_x$ and $L_y$ share $(12 - m_l^2)\hbar^2$. This is largest for $m_l = 0$. There $\Delta L_x = \sqrt6\,\hbar$.
:::

::: answer exr:agm-one-half
(b) $\hat{L}_x$, $\hat{L}_y$ and $\hat{L}_z$ are $\frac{\hbar}{2}$ times $\hat{B}$, $\hat{C}$ and $\hat{A}$ of Chapter 6. (d) $\pm\frac{\hbar}{2}$, each with the chance $\frac12$. (e) Yes.
:::

::: solution exr:agm-one-half
(a) The only step up goes from $-\frac12$ to $\frac12$. Its factor is $\hbar\sqrt{\frac34 + \frac14} = \hbar$. With the upper state first
$$ \hat{L}_+ = \hbar\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} , \qquad \hat{L}_- = \hbar\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} . $$

(b) $\hat{L}_x$ is half the sum, and $\hat{L}_y = (\hat{L}_+ - \hat{L}_-)/2i$:
$$ \hat{L}_x = \frac{\hbar}{2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \quad \hat{L}_y = \frac{\hbar}{2}\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} , \quad \hat{L}_z = \frac{\hbar}{2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$

(c) They are the tables of the two crystals and of the quantity $\hat{C}$, each times $\frac{\hbar}{2}$. The photon and the column with one half have the same mathematics. In Chapter 9 you use it for the electron.

(d) The table of $\hat{L}_x$ has the values $\pm\frac{\hbar}{2}$ with the lists $(1, \pm1)/\sqrt2$. The upper state is $(1, 0)$, and both squares are $\frac12$.

(e) The mean of $L_x$ is zero and $L_x^2 = \hbar^2/4$ for sure. So both spreads are $\frac{\hbar}{2}$, and the product is $\hbar^2/4$. The limit is $\frac{\hbar}{2} \cdot \frac{\hbar}{2}$, which is the same.
:::

::: answer exr:agm-mixed-lines
(a) 48.99, 97.98, 146.97, 195.95, 244.94, 293.91 and 342.88; 88.63, 177.26, 265.89 and 354.51; 115.27, 230.54 and 345.80. (b) 1, 2, 3 and so on in each family. (c) $\qty{3.43e-46}{kg.m^2}$, $\qty{1.89e-46}{kg.m^2}$ and $\qty{1.46e-46}{kg.m^2}$. (d) CS, HCN, CO. (e) At $\qty{230.5}{GHz}$.
:::

::: solution exr:agm-mixed-lines
(a) The lines of one molecule stand at whole multiples of its first line. The lowest line of all is 48.99. Take away its multiples. The lowest one that is left is 88.63, and its multiples go next. Three lines are left, and they are multiples of 115.27.

(b) The upper level of the line number $l$ has the quantum number $l$. The step from $l - 1$ to $l$ takes $\frac{\hbar^2}{2I}\bigl(l(l + 1) - (l - 1)l\bigr) = \hbar^2 l/I$.

(c) For the first line $h\nu_1 = \hbar^2/I$, so $I = \hbar/(2\pi\nu_1)$. With $\nu_1 = \qty{48.99e9}{Hz}$ this is $\qty{3.43e-46}{kg.m^2}$. The other two follow in the same way.

(d) A heavy and long stick has the largest $I$ and the closest lines. Sulfur is the heaviest of the atoms, so the first family is CS. HCN has a CN stick, which is about as heavy as CO, and a hydrogen atom far outside. So its $I$ is a little larger than that of CO. The family with the widest steps is CO.

(e) If the line is the third one of CO, the second one must stand at two thirds of the frequency, at $\qty{230.5}{GHz}$. The other two molecules have no line there. One line is a guess, and two lines in the right ratio are close to a proof.
:::

::: answer exr:agm-middle-state
(a) $\hbar$ and $-\hbar$, each with the chance $\frac12$. Zero never comes out. (b) Both are $\hbar$. (c) $\hbar$, 0 and $-\hbar$ with the chances $\frac14$, $\frac12$ and $\frac14$. (d) No.
:::

::: solution exr:agm-middle-state
(a) The state is the list $(0, 1, 0)$. Its brackets with the three lists of @ex:agm-l-one are $\frac{1}{\sqrt2}$ for $+\hbar$, 0 for 0, and $-\frac{1}{\sqrt2}$ for $-\hbar$.

(b) The mean is zero, and the mean square is $\hbar^2$. So $\Delta L_x = \hbar$, and $\Delta L_y$ is the same because nothing prefers $x$. The product is $\hbar^2$, and the limit is $\frac{\hbar}{2}|\langle L_z\rangle| = 0$. The state is far from it.

(c) The new state is the list $(1, \sqrt2, 1)/2$. The squares are $\frac14$, $\frac12$ and $\frac14$. The sure zero along $z$ is gone.

(d) The means of all three components are zero. The component along any other axis is a sum of the three, with factors. So its mean is zero too. A sure value would be equal to the mean, so it could only be zero. The state $\lvert 1, 0\rangle$ is not a tilted $\lvert 1, 1\rangle$.
:::

::: answer exr:agm-any-spread
(c) Smallest for $m_l = \pm l$, largest for $m_l = 0$. (d) Only for $m_l = \pm l$. (e) $1/\sqrt2$.
:::

::: solution exr:agm-any-spread
(a) $\hat{L}_x$ is half the sum of $\hat{L}_+$ and $\hat{L}_-$. Each of them leads to another rung, and different rungs are orthogonal. So the bracket with the old state is zero. The same holds for $\hat{L}_y$.

(b) $\langle L_x^2\rangle + \langle L_y^2\rangle = \hbar^2\bigl(l(l + 1) - m_l^2\bigr)$. A turn about $z$ multiplies the state by a phase only, so both parts are equal. Since the means are zero, the root of one half is the spread.

(c) The larger $m_l^2$, the smaller the spread.

(d) The product is $\frac{\hbar^2}{2}\bigl(l(l + 1) - m_l^2\bigr)$, and the limit is $\frac{\hbar^2}{2}|m_l|$. They are equal if $l(l + 1) = |m_l|\,(|m_l| + 1)$, so $|m_l| = l$.

(e) For $m_l = 0$ the ratio is $\sqrt{l(l + 1)/2}/\sqrt{l(l + 1)} = 1/\sqrt2$. If an arrow lies flat and all directions are equally likely, the mean of $\cos^2\phi$ is $\frac12$. This gives the same $1/\sqrt2$. The wheel has a direction that we do not know. The state with $m_l = 0$ has none.
:::

## Angles

::: answer exr:agm-ring-functions
(a) $\pm\hbar$, each $\frac12$. (b) Not allowed. (c) 0 with $\frac23$, $\pm2\hbar$ with $\frac16$ each. (d) $2\hbar$ with $\frac15$, $-\hbar$ with $\frac45$. (e) Allowed. All values can come out, and 0 with the chance $\frac56$.
:::

::: solution exr:agm-ring-functions
(a) $\cos\phi = \frac12(e^{i\phi} + e^{-i\phi})$ has equal parts with $m_l = 1$ and $-1$.

(b) After a full turn $\frac{3\phi}{2}$ has grown by $3\pi$, and the sine has the opposite sign.

(c) $\cos^2\phi = \frac12 + \frac14e^{2i\phi} + \frac14e^{-2i\phi}$. The squares are $\frac14$, $\frac1{16}$ and $\frac1{16}$, so the ratio is 4 to 1 to 1.

(d) The squares are 1 and 4.

(e) At $\phi = 0$ and at $\phi = 2\pi$ the value is 0, so it closes. It has a kink there, like the tent of Chapter 2, and that is allowed for a state without a sharp energy. The part with $m_l = 0$ is the mean over the circle, $\frac23\pi^2$. Its square divided by the mean of the square, $\frac{8}{15}\pi^4$, is $\frac56$. All other whole numbers share the rest, and the chances fall as $1/m_l^4$.
:::

::: answer exr:agm-ring-electrons
(c) $\qty{323}{nm}$ and $\qty{582}{nm}$. (d) From $N = 14$ on. (e) See the full solution.
:::

::: solution exr:agm-ring-electrons
(a) The lowest level takes 2 electrons, and each higher one takes 4. The numbers are 2, 6, 10, 14 and 18.

(b) If the top full level has $|m_l| = k$, then $N = 2 + 4k$. The jump to $k + 1$ takes $(k + 1)^2 - k^2 = 2k + 1$ units, and this is $N/2$.

(c) The ring has the circumference $Nd = 2\pi R$, with $d = \qty{0.140}{nm}$. So the energy of the jump is
$$ E = \frac{N}{2} \cdot \frac{h^2}{2mN^2d^2} = \frac{h^2}{4md^2N} , \qquad \lambda = \frac{hc}{E} = \frac{4mcd^2}{h}\,N = \qty{32.3}{nm} \times N . $$
This gives 323 and $\qty{582}{nm}$. For $N = 6$ it gives 194 and not $\qty{212}{nm}$ as in @ex:agm-benzene. There the circle goes through the corners. It is a little longer than the six straight sides together.

(d) Visible light begins near $\qty{400}{nm}$, so $N$ must be larger than 12.4. The first ring with a full level is $N = 14$ with $\qty{452}{nm}$.

(e) Right are the trend and the size. A larger ring takes up longer waves, and a ring with 18 atoms has a colour. But the energies do not fit. The model gives $\qty{2.13}{eV}$, and the ring takes up light at 2.73 and $\qty{3.31}{eV}$. The model has one line, and the real ring has a weak one and a strong one. As in benzene, the electrons push each other, and the four equal jumps come apart.
:::

::: answer exr:agm-test-functions
(a) $2\hbar^2$, $l = 1$. (b) $6\hbar^2$, $l = 2$. (c) $L^2$ is not sharp. $\cos^2\theta = \frac13(3\cos^2\theta - 1) + \frac13$ is a sum of $l = 2$ and $l = 0$.
:::

::: solution exr:agm-test-functions
None of the functions depends on $\phi$, so only the first term of the operator counts.

(a) $\sin\theta$ times the derivative is $-\sin^2\theta$. Its derivative is $-2\sin\theta\cos\theta$. Divide by $\sin\theta$ and multiply by $-\hbar^2$: $2\hbar^2\cos\theta$. So $l(l + 1) = 2$.

(b) The derivative is $-6\cos\theta\sin\theta$. Times $\sin\theta$ this is $-6\cos\theta\sin^2\theta$, with the derivative $6\sin^3\theta - 12\cos^2\theta\sin\theta$. Divide by $\sin\theta$ and use $\sin^2\theta = 1 - \cos^2\theta$: $6 - 18\cos^2\theta$. Times $-\hbar^2$ this is $6\hbar^2(3\cos^2\theta - 1)$. So $l(l + 1) = 6$.

(c) The constant $-1$ in (b) gives nothing, so the operator makes $\frac13 \cdot 6\hbar^2(3\cos^2\theta - 1)$ of $\cos^2\theta$. This is not a multiple of it. The part $\frac13$ has $l = 0$, and the other part has $l = 2$.
:::

::: answer exr:agm-l-two
(a) $-4\hbar\sin\theta\cos\theta\,e^{i\phi}$, then $4\hbar^2(3\cos^2\theta - 1)$. (c) At $54.7°$ and $125.3°$. (d) 4 times.
:::

::: solution exr:agm-l-two
(a) For $\sin^2\theta\,e^{2i\phi}$ the bracket of @eq:agm-ladder-angles gives $-2\sin\theta\cos\theta$ from the first term. The second term gives $i \cdot \frac{\cos\theta}{\sin\theta} \cdot 2i\sin^2\theta = -2\sin\theta\cos\theta$. Together this is $-4\hbar\sin\theta\cos\theta\,e^{i\phi}$. For the next step apply $\hat{L}_-$ to $\sin\theta\cos\theta\,e^{i\phi}$:
$$ \hbar\,\bigl(-(\cos^2\theta - \sin^2\theta) - \cos^2\theta\bigr) = \hbar\,(1 - 3\cos^2\theta) . $$
Times $-4\hbar$ this is $4\hbar^2(3\cos^2\theta - 1)$.

(b) This is the function of @exr:agm-test-functions (b), with $6\hbar^2 = 2 \times 3\,\hbar^2$.

(c) $\cos^2\theta = \frac13$ gives $\theta = 54.7°$ and $125.3°$. These are two cones around the axis.

(d) At the poles the function is $3 - 1 = 2$, at the equator $-1$. The squares are 4 and 1.
:::

::: hint exr:agm-square-angles
The derivative of $\cot\theta$ is $-1/\sin^2\theta$, and $1 + \cot^2\theta = 1/\sin^2\theta$. In (b) the function that you step down from has the number $m_l + 1$.
:::

::: answer exr:agm-square-angles
(c) $\hat{L}^2\psi = \hbar^2\,\bigl(-\Theta'' - \cot\theta\,\Theta' + \frac{m_l^2}{\sin^2\theta}\,\Theta\bigr)\,e^{im_l\phi}$. (e) Step (c). There you must subtract $\hbar\hat{L}_z$.
:::

::: solution exr:agm-square-angles
(a) The derivative along $\phi$ brings down $im_l$, and $i \cdot i = -1$. The factor $e^{i\phi}$ raises the number by one.

(b) Call the bracket $\chi = \Theta' - m_l\cot\theta\,\Theta$. In $\hat{L}_-$ the derivative along $\phi$ now brings down $i(m_l + 1)$:
$$ \hat{L}_-\hat{L}_+\psi = \hbar^2\,\bigl(-\chi' - (m_l + 1)\cot\theta\,\chi\bigr)\,e^{im_l\phi} . $$
Put $\chi$ in. The terms with $m_l\cot\theta\,\Theta'$ cancel, and you get
$$ \hbar^2\Bigl(-\Theta'' - \cot\theta\,\Theta' - \frac{m_l}{\sin^2\theta}\,\Theta + m_l(m_l + 1)\cot^2\theta\,\Theta\Bigr)\,e^{im_l\phi} . $$

(c) $\hat{L}_z^2 + \hbar\hat{L}_z$ adds $\hbar^2m_l(m_l + 1)\,\Theta$. With $1 + \cot^2\theta = 1/\sin^2\theta$ the last terms become $\bigl(m_l(m_l + 1) - m_l\bigr)/\sin^2\theta = m_l^2/\sin^2\theta$.

(d) $\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\sin\theta\,\Theta' = \Theta'' + \cot\theta\,\Theta'$, and $\partial^2/\partial\phi^2$ gives $-m_l^2$.

(e) $\hat{L}_+\hat{L}_- = \hat{L}^2 - \hat{L}_z^2 + \hbar\hat{L}_z$. So in step (c) you must add $\hat{L}_z^2 - \hbar\hat{L}_z$. If you add the old sum, $2m_l\hbar^2\,\Theta$ too much stays in the result.
:::

## Pictures on a ball

::: answer exr:agm-read-balls
(a) A: $l = 2$, $|m_l| = 1$. B: $l = 3$, $|m_l| = 3$. C: $l = 3$, $|m_l| = 1$. D: $l = 4$, $|m_l| = 2$. (b) B and C. (c) $\sqrt6\,\hbar$, $\sqrt{12}\,\hbar$, $\sqrt{12}\,\hbar$, $\sqrt{20}\,\hbar$. (d) A and C.
:::

::: solution exr:agm-read-balls
(a) Circles through the poles give $|m_l|$. The circles around the axis give the rest, $l - |m_l|$. A has one of each kind. B has three through the poles and none around the axis. C has one through the poles and two around the axis. D has two and two.

(b) The sign is $(-1)^l$, so it changes for odd $l$.

(c) The length is $\sqrt{l(l + 1)}\,\hbar$.

(d) $l$ must change by one. That leaves A with B or C, and D with B or C. The factor $\cos\theta$ does not hold $\phi$, so the wave around the axis stays as it is, and $m_l$ does not change. Only A and C have the same $|m_l|$. Light with a field along $x$ holds the factor $\sin\theta\cos\phi$, and it changes $m_l$ by one.
:::

::: answer exr:agm-six-products
(a) The same sign, so $l$ is even: 0 or 2. (b) $\frac12\sin^2\theta\sin 2\phi$, with $L_z = \pm 2\hbar$, each $\frac12$. (c) $x^2 + y^2 + z^2$. (d) Five. (e) Ten products: seven states with $l = 3$ and three with $l = 1$.
:::

::: solution exr:agm-six-products
(a) Two factors change their signs, and the product does not. Two factors give at most $l = 2$.

(b) $\sin^2\theta\cos\phi\sin\phi = \frac12\sin^2\theta\sin 2\phi$. The sine has equal parts of $e^{2i\phi}$ and $e^{-2i\phi}$.

(c) $(x^2 + y^2 + z^2)/r^2 = 1$. This is the constant function.

(d) The six functions are independent. One sum of them has $l = 0$, so five are left for $l = 2$. This is $2l + 1$. Chemists use $xy$, $yz$, $zx$, $x^2 - y^2$ and $3z^2 - r^2$.

(e) There are ten: three of the kind $x^3$, six of the kind $x^2y$, and $xyz$. The sign on the opposite side changes, so $l$ is 3 or 1. The sums $x(x^2 + y^2 + z^2)$, and the same with $y$ and $z$ in front, are $x$, $y$ and $z$ in disguise. They have $l = 1$. Seven are left, and $2 \times 3 + 1 = 7$.
:::

## The distance

::: answer exr:agm-round-one
(d) 4.4934 and then 7.7253. (e) 2.046 and 6.047. These are 1p and 2p.
:::

::: solution exr:agm-round-one
(a) Write $\rho = kr$. The first derivative of $\sin\rho/\rho$ is $\cos\rho/\rho - \sin\rho/\rho^2$. The second one is $-\sin\rho/\rho - 2\cos\rho/\rho^2 + 2\sin\rho/\rho^3$. The second derivative of $-\cos\rho$ is $\cos\rho$. So
$$ u'' = k^2\left(\cos\rho - \frac{\sin\rho}{\rho} + \frac{2}{\rho^2}\Bigl(\frac{\sin\rho}{\rho} - \cos\rho\Bigr)\right) = -k^2u + \frac{2}{r^2}\,u . $$
Multiply by $-\hbar^2/2m$. The last term moves to the other side as the barrier with $l(l + 1) = 2$, and $E = \hbar^2k^2/2m$ is left.

(b) $\sin\rho/\rho \approx 1 - \rho^2/6$ and $\cos\rho \approx 1 - \rho^2/2$. The difference is $\rho^2/3$.

(c) $u(R) = 0$ means $\sin kR = kR\cos kR$.

(d) Start with 4.5. The steps give 4.4937, 4.4934 and 4.4934. For the next solution take $2\pi + \arctan kR$ and start with 7.8. It gives 7.7265 and 7.7253.

(e) $(4.4934/\pi)^2 = 2.046$ and $(7.7253/\pi)^2 = 6.047$.
:::

::: answer exr:agm-ball-or-cube
(a) $1.612\,R$. (b) Ball 1, cube 1.155. The ball. (c) Ball 2.046, cube 2.309, each with three states. (d) No.
:::

::: solution exr:agm-ball-or-cube
(a) $a = (4\pi/3)^{1/3}R = 1.612\,R$.

(b) For the ball @eq:agm-round-zero gives 1. For the cube $E = 3h^2/8ma^2$, and $3/1.612^2 = 1.155$. The wave must be zero on the whole wall. A ball has the smallest surface for its volume, and no corners in which the wave dies out. So the wave has more room and is less bent.

(c) The cube has $6/1.612^2 = 2.309$, with the states 211, 121 and 112. The ball has 1p, also with three states. In both shapes the wave has got one flat node, and this can lie in three directions.

(d) By @eq:agm-count the number of states below an energy depends on the volume. So the highest filled level is nearly the same. The small rest comes from the surface.
:::

::: answer exr:agm-sodium-clusters
(a) 2, 8, 18, 20, 34, 40, 58, 68, 90, 92. (b) The largest jumps come after 92, 58 and 8, then after 34 and 2. (c) 8, 58 and 92 fit well. 20 and 40 are full levels, but the jumps are not the largest. 34 should be seen and is not. (d) A large $l$. The gap gets smaller.
:::

::: solution exr:agm-sodium-clusters
(a) A level has room for $2(2l + 1)$ electrons: 2, 6, 10, 14, 18 and 22 for s, p, d, f, g and h. Add them in the order of the figure.

(b) In units of the lowest level the largest jump is 2.00 after 92. Then come 1.60 after 58, 1.32 after 8, 1.10 after 34 and 1.05 after 2. After 20 it is 0.95, and after 40 it is 0.74. A drop with a full level holds its last electron at a low energy. One more atom brings an electron that must go far up, and it is bound more weakly. So a drop stops growing there, or falls back to this size.

(c) All five measured numbers are full levels. That is much for such a simple model. But the order of the sizes is not right, and 34 does not appear in the measurement at all.

(d) The barrier keeps states with a large $l$ away from the centre, so they live near the rim. There the slow rise lifts them. States with a small $l$ and more nodes are often further inside. So 1f moves up towards 2p. The jump after 34 shrinks, and the one after 40 grows. In the same way 1d moves up towards 2s, and 18 gives way to 20. In a round spring, @exr:agm-spring-ball, these pairs even have equal energies.
:::

::: hint exr:agm-first-bound
At the edge $u$ and $u'$ must fit together (@sec:sst-finite-well). For $l = 1$ look at the product $r\,u$. What is its slope outside? For $E = 0$ the wave inside has $K^2 = 2mU_0/\hbar^2$.
:::

::: answer exr:agm-first-bound
(a) $u$ is constant outside, and $KR = \pi/2$. (c) $KR = \pi$, so $U_0 = \pi^2\hbar^2/2mR^2$. (d) No. It would take $\qty{93}{MeV}$.
:::

::: solution exr:agm-first-bound
(a) Outside $u'' = 0$, so $u$ is a straight line. A bound state must not grow, and a line that falls would cross zero and grow on the other side. So it is flat. A little below $E = 0$ it falls slowly. Inside $u = \sin Kr$. Its slope at $R$ must be zero, and the first time this happens is at $KR = \pi/2$. So $U_0 = \hbar^2K^2/2m = \pi^2\hbar^2/8mR^2$.

(b) $(1/r)'' = 2/r^3$, and this is $\frac{2}{r^2} \cdot \frac1r$. The factor 2 is $l(l + 1)$.

(c) Outside $r\,u$ is constant, so its slope is zero. Inside
$$ r\,u = \frac{\sin Kr}{K} - r\cos Kr , \qquad (r\,u)' = \cos Kr - \cos Kr + Kr\sin Kr = Kr\sin Kr . $$
At $R$ this is zero for the first time if $KR = \pi$. That is twice the value of (a), and the depth goes as its square.

(d) By (a) the smallest depth for $l = 0$ is $\qty{23}{MeV}$. For $l = 1$ it is $4 \times 23.2 = \qty{93}{MeV}$. The hole has only 34. Nobody has found a deuteron with $l = 1$.
:::

## Molecules

::: answer exr:agm-isotope
(a) 7.172 units. (b) $\qty{110.189}{GHz}$. (c) 7.200 units and $\qty{109.769}{GHz}$. (d) By 0.005 %, or $\qty{0.006}{pm}$. (e) About $\qty{13000}{km/s}$. No.
:::

::: solution exr:agm-isotope
(a) $13.003 \times 15.995/28.998 = 7.172$.

(b) The frequency goes as $1/\mu$. So $\nu = 115.271 \times 6.856/7.172 = \qty{110.19}{GHz}$, or 110.189 with more digits in the masses.

(c) $12.000 \times 17.999/29.999 = 7.200$, and $115.271 \times 6.856/7.200 = \qty{109.77}{GHz}$.

(d) $\nu$ goes as $1/(\mu r_0^2)$. The measured line of ${}^{13}$CO is higher by the factor $110.201/110.189 = 1.00011$. So $r_0$ is smaller by half of this, 0.005 %. The heavier molecule has a smaller step $\hbar\omega$, and in its lowest state it sits lower in the well. The well is wider on the outer side. So the mean distance is a little shorter, further down.

(e) The frequency is lower by the part $5.070/115.271 = 0.044$. So the simple rule for slow motion gives 4.4 % of the speed of light, about $\qty{13000}{km/s}$. The full rule of relativity gives 4.5 %. Clouds in our galaxy move at some hundred kilometres each second at most. There the two lines are never mixed up. For a distant galaxy one line is not enough.
:::

::: answer exr:agm-two-clouds
(a) A: $\qty{12}{K}$. B: about $\qty{40}{K}$. (b) $\qty{12}{K}$. (c) A: 5 %. B: about 20 %. Higher levels are better. (d) 28 %.
:::

::: solution exr:agm-two-clouds
(a) The ratio is $p_2/p_1 = \frac53e^{-11.06/T}$, with $T$ in kelvins. So $T = 11.06/\ln\frac{5p_1}{3p_2}$. For A: $0.268/0.404 = 0.663$, and $11.06/0.921 = 12.0$. For B: $0.223/0.177 = 1.26$, and $11.06/0.280 = 39.5$. The numbers in the figure are rounded, so 40 fits as well.

(b) $p_1/p_0 = 3e^{-5.53/T}$. $0.404/0.213 = 1.897$, so $T = 5.53/\ln(3/1.897) = 12.1$.

(c) An error of 5 % in the ratio changes the logarithm by 0.05. For A this is 0.05 of 0.92. For B it is 0.05 of 0.28, and the temperature can lie between 34 and $\qty{48}{K}$. The step between the two levels is small against $k_\mathrm{B}T$ there, so the ratio is nearly $\frac53$ and hardly depends on $T$. Take two levels that are further apart, for example 2 and 6.

(d) $p_1/p_0 = 3e^{-5.53/2.73} = 0.395$ and $p_2/p_0 = 5e^{-16.6/2.73} = 0.011$. So $p_1 = 0.395/1.406 = 0.28$. The glow of the sky keeps more than a quarter of the molecules turning.
:::

## Beams

::: answer exr:agm-three-magnets
(a) 0.5625, 0.375 and 0.0625. (b) $\frac38$, $\frac14$ and $\frac38$. (c) All atoms have $m_l = 1$. (d) 87 %. A single magnet gives 25 %.
:::

::: solution exr:agm-three-magnets
(a) Put $\beta = 60°$ into @eq:agm-tilted.

(b) The middle beam is the dumbbell $p_{\mathbf{n}} = \sin 60°\,p_x + \cos 60°\,p_z$. The chance for $m_l = 0$ is $\cos^2 60° = \frac14$. The part with $p_x$ has the chance $\frac34$, and it is made of $m_l = 1$ and $-1$ in equal parts. The second magnet asked a new question, and its answer is not compatible with the old one. The state after it is a new state and no longer remembers the first beam.

(c) With nobody looking, the three amplitudes add up again to the old state. This is the sum over a complete basis. So the third magnet finds $m_l = 1$ every time.

(d) For each magnet $P_+ = \cos^4 5° = 0.9849$. Nine of them give $0.9849^9 = 0.87$. A single magnet at $90°$ gives $\cos^4 45° = \frac14$. With many small steps you can turn the state along and lose almost nothing.
:::
