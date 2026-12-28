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
