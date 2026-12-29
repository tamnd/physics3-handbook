---
title: Solutions
---

## Check yourself

::: answer chk:sym-what
1. Everything that feels the weight: a pendulum, a glass of water, your own body. The Earth would have to be turned as well.
2. The turn $\hat{R}$. Three turns do nothing, and one is left.
3. The second one. The brackets stay, but the moved wave now ends outside the box on one side, or it has a jump at the wall. The law of the box is not the same for it.
:::

::: answer chk:sym-operators
1. Yes. Both columns have the length 1. With stars the first column is $(1, -i)/\sqrt2$, and the products are $\frac12$ and $(-i)(-i)/2 = -\frac12$. Their sum is zero.
2. Before, the mean along $z$ is $0.36 - 0.64 = -0.28$, and along $y$ it is $2 \times 0.6 \times 0.8 = 0.96$. Along $x$ it is zero. So the spin points almost along $+y$, a little below the equator. Afterwards the component along $y$ is $-0.96$, and the others are the same.
3. $\hat{A}\hat{U}$ is antiunitary, $\hat{A}\hat{U}\hat{B}$ is unitary, and $\hat{A}\hat{A}\hat{A}$ is antiunitary. Count the stars.
:::

::: answer chk:sym-wigner
1. Antiunitary. The images $y$, $x$, $z$ of the three axes are left-handed.
2. Unitary. The images $y$, $z$, $x$ are right-handed. It is a turn by $120°$ around the direction $(1, 1, 1)$.
3. No. The operator is fixed only up to a common factor, and $-1$ is such a factor. It does nothing to a state. It can be seen only when a turned part meets another part that was not turned.
:::

::: answer chk:sym-steps
1. $e^{-ib(\hat{p}_1 + \hat{p}_2)/\hbar}$, with the momentum operators of both particles. The total momentum is conserved. The momentum of one particle is not.
2. The law is the same after a shift along $x$ or $y$ and after a turn around $z$. So $\hat{p}_x$, $\hat{p}_y$ and $\hat{L}_z$ are conserved.
3. Only multiply it by a factor $e^{i\delta}$. The changed state has the same energy, and there is only one such state.
:::

::: answer chk:sym-parity
1. The torque is axial, for two signs cancel. In $\mathbf{p}\times\mathbf{B}$ only $\mathbf{p}$ changes its sign, so the product is polar. It must be, since it gives a force.
2. The first one and the third one. The first has four odd factors, three from $\hat{x}^3$ and one from $\lvert1\rangle$, and the third has two. The second one has three odd factors and is zero.
3. $2 \times 10 \times 6 = 120$.
:::

## What a symmetry is

::: answer exr:sym-square
(a) 8: four turns, by $0°$, $90°$, $180°$ and $270°$, and four mirrors. (b) 24. Exchange only the places 1 and 2, for example. (c) A mirror in a diagonal. In the other order it is the mirror in the other diagonal. (d) 4: nothing, the half turn, and two mirrors.
:::

::: solution exr:sym-square
(a) Two mirror lines run through the middles of opposite sides, and two run through opposite corners. There cannot be more than eight. The corner 1 can go to four places. Its neighbour 2 can then go to two places, on one side or on the other. After this the rest is fixed.

(b) The first atom has 4 places, the next one 3, and the next one 2: $4 \times 3 \times 2 = 24$. Exchange 1 and 2, and leave 3 and 4 where they are. Before, 1 and 3 were at the ends of a diagonal. Now 1 stands at the old place of 2, which is next to 3. So the distance from 1 to 3 was $\sqrt2$ sides before, and it is one side now.

(c) Use a point with the coordinates $(x, y)$ from the middle. The quarter turn makes $(-y, x)$ of it. The mirror then changes the sign of the first number, and we have $(y, x)$. This is the mirror in the diagonal from the lower left to the upper right. In the other order the mirror makes $(-x, y)$, and the turn makes $(-y, -x)$ of it. This is the mirror in the other diagonal.

(d) A quarter turn would put a long side on a short one, and the mirrors in the diagonals would do the same. What is left is to do nothing, to turn by $180°$, and the two mirrors through the middles of the sides. The fewer equal distances there are, the fewer symmetries are left.
:::

## Two kinds of operators

::: answer exr:sym-three-tables
(a) $\hat{A}$ and $\hat{B}$. (b) For example $-0.6i$ in place of $0.6i$. (c) $\hat{B}\hat{B}$ has the rows $(0, 1)$ and $(1, 0)$. Twice, it makes $\lvert{-z}\rangle$ of $\lvert{+z}\rangle$. Once, it gives a state with the probability $\frac12$ for each result.
:::

::: solution exr:sym-three-tables
(a) *$\hat{A}$.* The squares in each column are $\frac12$ and $\frac12$. The products of the columns are $\frac12$ and $-\frac12$. It is unitary.

*$\hat{B}$.* The size of $1 + i$ and of $1 - i$ is $\sqrt2$, so each entry has the square $\frac14 \times 2 = \frac12$. For the products put a star on the first column: $\frac14(1 - i)(1 - i) = -\frac{i}{2}$ and $\frac14(1 + i)(1 + i) = +\frac{i}{2}$. The sum is zero, and $\hat{B}$ is unitary.

*$\hat{C}$.* Both columns have the length 1. The products are $0.8 \times 0.6i$ and $0.6 \times 0.8i$, with the sum $0.96i$. It is not unitary.

(b) One of the products must change its sign. With $-0.6i$ in the first row they are $-0.48i$ and $+0.48i$.

(c) On the diagonal stands $\frac14\bigl((1 + i)^2 + (1 - i)^2\bigr) = \frac14(2i - 2i) = 0$. Beside it stands $\frac14 \times 2\,(1 + i)(1 - i) = 1$. So $\hat{B}\hat{B}$ exchanges the two amplitudes, as $\hat{\sigma}_x$ does. After one step $\lvert{+z}\rangle$ has become $\frac12(1 + i, 1 - i)$, and each number has the square $\frac12$. No operation of everyday life is like this: done once it leaves the result open, and done twice it reverses the spin for sure.
:::

::: answer exr:sym-four-maps
(a) R, for example with $\lvert{+x}\rangle$ and $\lvert{-x}\rangle$. (b) P and S are unitary, Q is antiunitary. (c) P: $x \to x$, $y \to -y$, $z \to -z$. Q: $x \to x$, $y \to y$, $z \to -z$. S: $x \to y$, $y \to -x$, $z \to z$. (d) Nothing.
:::

::: solution exr:sym-four-maps
(a) R makes $(1, 1)/\sqrt2$ both of $(1, 1)/\sqrt2$ and of $(1, -1)/\sqrt2$. The probability was 0 and becomes 1.

(b) P and S are tables. P has the rows $(0, 1)$ and $(1, 0)$, and S has 1 and $i$ on its diagonal. Both have the two marks. Q puts a star on the list and then uses the table of P.

(c) Let each change act on the lists of the three directions.

*P* is $\hat{\sigma}_x$. It leaves $(1, 1)$ as it is. It makes $(i, 1) = i\,(1, -i)$ of $(1, i)$, so $y$ goes to $-y$. It exchanges $(1, 0)$ and $(0, 1)$. This is a half turn around $x$.

*Q* first makes $-y$ of $y$, and P then makes $y$ of $-y$. So $x$ and $y$ stay, and $z$ goes to $-z$. This is a mirror in the plane of the equator.

*S* makes $(1, i)$ of $(1, 1)$, so $x$ goes to $y$. It makes $(1, -1)$ of $(1, i)$, so $y$ goes to $-x$. This is a quarter turn around $z$.

(d) $(b^*, a^*)$ becomes $(a, b)$ again. This is no surprise for a mirror. But do not rely on it. The change of @eq:sym-opposite, done twice, makes $(-a, -b)$, and this minus sign has consequences later in this volume.
:::

::: hint exr:sym-map
For (b), hold up three fingers for the three images, or take the cross product of the first two. For (c), ask first which direction stays.
:::

::: answer exr:sym-map
(a) A sends $x$ to $z$, $y$ to $y$ and $z$ to $-x$. B sends $x$ to $z$, $y$ to $y$ and $z$ to $x$. (b) B. (c) A turn by $-90°$ around $y$. Its table has the rows $(1, 1)/\sqrt2$ and $(-1, 1)/\sqrt2$. (d) Both send it to $(0, 1, 1)/\sqrt2$. (e) The field did A.
:::

::: solution exr:sym-map
(a) In each group only one bar is long. The small rest is the scatter of a measurement.

(b) For A the images are $z$, $y$, $-x$. Test them with the cross product: $\mathbf{z}\times\mathbf{y} = -\mathbf{x}$, and this is the third image. So they are right-handed, and A is a turn. For B the third image is $+\mathbf{x}$. So its images are left-handed, and B is antiunitary.

(c) $y$ stays, so it is the axis. A turn around $y$ by a positive angle takes $z$ towards $x$. Here $z$ goes to $-x$, so the angle is $-90°$. With $\cos45° = 0.707$ and $\sin(-45°) = -0.707$, @eq:spn-turn gives
$$ \cos\tfrac{\alpha}{2} - i\,\hat{\sigma}_y\sin\tfrac{\alpha}{2} = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} . $$
Test it with $(1, 1)/\sqrt2$. It gives $(1, 0)$, as it must.

(d) The image of a sum of directions is the sum of the images. Both changes make $z + y$ of $x + y$. With this one direction you could not tell A and B apart.

(e) A magnetic field acts in the course of time, so it can do only the unitary change A. For B somebody has prepared a second set of spins, and then compared the two sets.
:::

## Small steps

::: answer exr:sym-step-count
(a) See the solution. (b) 124 steps. (c) See the solution. (d) $89.8°$.
:::

::: solution exr:sym-step-count
(a) One step has the length $\sqrt{1 + \theta^2/N^2}$. $N$ steps multiply $N$ such factors. For a small $u$ the power $(1 + u)^{N/2}$ is about $1 + Nu/2$, and with $u = \theta^2/N^2$ this is $1 + \theta^2/2N$.

(b) $\theta = \pi/2$ gives $\theta^2 = 2.47$. From $2.47/2N = 0.01$ follows $N = 123.4$, so you need 124 steps. The error falls only as $1/N$. For 0.01 percent you would need more than 12 000 steps.

(c) The number above the line and the number below it are stars of each other. So they have the same size, and the quotient has the length 1. Such a step is unitary for every size, also for a large one. Programs that follow a wave function use it for this reason.

(d) The upper number has the angle $-\arctan(\theta/2N)$, and the lower one has the opposite angle. So one step turns the hand by $2\arctan(\theta/2N)$. For $N = 10$ and $\theta = 1.5708$ this is $2\arctan0.07854 = 0.15676$. Ten steps give 1.5676, or $89.8°$. The length is exact, and the angle is wrong by only $0.2°$.
:::

::: hint exr:sym-kick
For (a), let the operator act on the wave $e^{ipx/\hbar}$. For (c), write down what each order makes of $\psi(x)$, one step at a time. For (e), ask which number the shift by $b$ gives for a wave with the momentum $p$.
:::

::: answer exr:sym-kick
(a) $p$ becomes $p + q$, and the generator is $-\hat{x}$. (b) It passes the first test and fails the second one. (c) See the solution. (d) For $qb = nh$ with a whole number $n$. The smallest kick is $q = \qty{1.33e-24}{kg.m/s}$, for an electron $\qty{1.45e6}{m/s}$. (e) The crystal can change the momentum of an electron along the row only in steps of $h/b$.
:::

::: solution exr:sym-kick
(a) $e^{iqx/\hbar}\,e^{ipx/\hbar} = e^{i(p + q)x/\hbar}$. Each wave with a sharp momentum gets the momentum $p + q$. Compare $e^{iq\hat{x}/\hbar}$ with $e^{-iq\hat{G}/\hbar}$. So $\hat{G} = -\hat{x}$. The place makes kicks as the momentum makes shifts.

(b) A factor of the size 1 at every place leaves all brackets as they are, so the first test is passed. For the second one the generator must commute with $\hat{H} = \hat{p}^2/2m$. But $[\hat{x}, \hat{H}] = i\hbar\hat{p}/m$ is not zero (@eq:cmt-energy). Kicked and unkicked packets part from each other as time goes on. A change to a moving point of view is still a symmetry of nature, but it needs a kick and a growing shift together.

(c) Let $\hat{W}\hat{T}$ act on $\psi$. The shift gives $\psi(x - b)$, and the kick makes $e^{iqx/\hbar}\,\psi(x - b)$ of it. In the other order the kick gives $e^{iqx/\hbar}\,\psi(x)$, and the shift replaces $x$ by $x - b$ everywhere. The result is $e^{iq(x - b)/\hbar}\,\psi(x - b)$. The first one is $e^{iqb/\hbar}$ times the second one.

(d) The factor is 1 if $qb/\hbar$ is a multiple of $2\pi$, so $qb = nh$. For $n = 1$ and $b = \qty{0.50}{nm}$ this is $q = \qty{6.626e-34}{J.s}/\qty{5.0e-10}{m} = \qty{1.33e-24}{kg.m/s}$. Divide by the mass of the electron to get $\qty{1.45e6}{m/s}$.

(e) The step $\hat{T}(b)$ is a symmetry of the crystal, so its value $e^{-ipb/\hbar}$ is conserved. The momentum itself may change, but only by amounts that leave this number the same. These are $q = nh/b$, the kicks of (d). In Q1 you found the same directions with the waves that are scattered by a row of atoms.
:::

::: answer exr:sym-hexagon
(a) $-2A$, $-A$, $-A$, $+A$, $+A$, $+2A$. (b) See the solution. (c) The two at $-A$ and the two at $+A$, because of the mirror. (d) By $2A$.
:::

::: solution exr:sym-hexagon
(a) Now $\hat{R}^6 = 1$, so the values of $\hat{R}$ are $e^{-2\pi ik/6}$ with $k = 0, \pm1, \pm2, 3$. As in the ring of three, $\hat{H} = -A(\hat{R} + \hat{R}^\dagger)$, and the energy is $-2A\cos(60°k)$. The cosines are $1$, $\frac12$, $-\frac12$ and $-1$.

(b) The corners of the hexagon lie at the angles $60°k$ from the bottom. The height of such a corner above the middle is $-2A\cos(60°k)$. The six values of $\hat{R}$ are themselves the corners of a hexagon, and the energy only asks for their shadow on one axis.

(c) The mirror exchanges $k$ and $-k$, an electron that runs to the left and one that runs to the right. For $k = 0$ and $k = 3$ this is the same state, so each of these two levels has one state only.

(d) Two electrons go into $-2A$ and four into $-A$. Together this makes $-8A$. A pair of atoms has the table with $-A$ beside the diagonal, and its lower level is $-A$. Two electrons in it have $-2A$, and three pairs have $-6A$. So the ring lies lower by $2A$. This is why chemists do not draw benzene with three double bonds that stay where they are.
:::

::: hint exr:sym-flux
For (b), use that $\lvert k\rangle$ is a state of $\hat{R}$ with a known number. For (c), look at the slopes of the two curves at $\varphi = 0$.
:::

::: answer exr:sym-flux
(a) The three turns. (b) $E_k = -2A\cos(\varphi - 120°k)$. At $\varphi = 0$ the lowest curve is $k = 0$. The curve that falls first is $k = +1$, and the one that rises is $k = -1$. (c) By about $2\sqrt3\,A\varphi$. (d) At $60°$, $120°$ and $180°$. (e) See the solution.
:::

::: solution exr:sym-flux
(a) $\hat{H}$ contains only $\hat{R}$ and $\hat{R}^\dagger$, so it commutes with the turns. A mirror exchanges $\hat{R}$ and $\hat{R}^\dagger$. For $\varphi \ne 0$ they have different factors, and the mirrors are lost. You can see it with the current that makes the field: in a mirror it runs the other way.

(b) $\hat{R}$ gives $e^{-2\pi ik/3}$. So the bracket is $e^{i(\varphi - 120°k)}$ plus its star, twice the cosine. For a small $\varphi$ and $k = +1$ the angle is $-120° + \varphi$. Its cosine grows, and the energy falls.

(c) The mirror was the reason for the shared energy, and it is gone. The derivative of $-2A\cos(\varphi \mp 120°)$ at $\varphi = 0$ is $\mp2A\sin120° = \mp\sqrt3\,A$. So the two levels part by $2\sqrt3\,A\varphi = 3.46\,A\varphi$, with $\varphi$ in radians. An electron that runs to the left and one that runs to the right are two small magnets with opposite directions.

(d) At $60°$ the two lower levels meet at $-A$. At $120°$ the two upper ones meet at $+A$. At $180°$ the lower ones meet again.

(e) The levels depend only on the three numbers $e^{i\varphi}e^{-2\pi ik/3}$. For $\varphi = 120°$ the factor $e^{i\varphi}$ is a third root of 1 itself. It exchanges the three roots among each other, and the set is the old one. An electron that goes once around the ring gets the phase $3\varphi = 360°$, and a full turn of the hand cannot be noticed. Chapter 6 returns to this phase.
:::

## Parity

::: answer exr:sym-signs
(b), (c), (f) and (g) change their sign. (a), (d) and (e) do not. (h) Only (d) and (e).
:::

::: solution exr:sym-signs
(a) $\mathbf{r}\times\mathbf{F}$ has two odd factors, so it stays. (b) and (c) are velocities or flows of charge, and they turn round. (d) Both $\mathbf{d}$ and $\mathbf{E}$ change their signs, and the product stays. (e) Both $\boldsymbol{\mu}$ and $\mathbf{B}$ are axial, and the product stays. (f) $\mathbf{S}$ stays and $\mathbf{E}$ changes, so the product changes. (g) $\mathbf{L}$ stays and $\mathbf{r}$ changes, so the product changes. For a real orbit it is zero anyway, because $\mathbf{L}$ is at right angles to $\mathbf{r}$.

(h) If the inversion is a symmetry, $\hat{H}$ must commute with $\hat{\Pi}$. So each term must stay as it is. The products (d) and (e) pass. The product (f) is the energy of a spin that carries an electric dipole. People have looked for it for more than 70 years, and nobody has found it.
:::

::: answer exr:sym-coil
(a) In the opposite sense. (b) In the same direction as the real needle. (c) In the opposite direction. (d) No. See the solution.
:::

::: solution exr:sym-coil
(a) The mirror is parallel to the axis. The front of the ring stays in front in the image, but left and right are exchanged. So a current that runs to the right in front runs to the left in the image.

(b) An arrow parallel to the mirror has an image that points the same way.

(c) The current of the image runs in the other sense, so its field points the other way. A needle would have to follow it.

(d) A needle is not a painted arrow. Inside a magnet electrons spin and go around, and they make its field. In the image all these small currents run in the other sense. So the end that was a north pole is a south pole in the image, although the paint on it looks the same. A needle that is *built* like the image has its north pole at the other end, and it points exactly as the law demands. The names "north" and "south" are only labels, and the law of the magnetic field keeps the mirror. The mistake was to take the axial vector $\boldsymbol{\mu}$ for a polar one. Wu's cobalt is different. There the electrons fly out as real particles on real paths, and you cannot repair the picture by painting.
:::

::: answer exr:sym-zero
(a) The first and the second one. (b) $\langle0\rvert\,\hat{x}^2\,\lvert4\rangle$. (c) For all answers of (a).
:::

::: solution exr:sym-zero
(a) Count the odd factors. $\langle0\rvert\,\hat{x}^3\,\lvert0\rangle$ has 3: zero. $\langle1\rvert\,\hat{x}\hat{p}\,\lvert2\rangle$ has 1, 1 and 1, together 3: zero. $\langle1\rvert\,\hat{p}\,\lvert2\rangle$ has 2: allowed. $\langle3\rvert\,\hat{x}^4\,\lvert1\rangle$ has 6: allowed. $\langle0\rvert\,\hat{x}^2\,\lvert4\rangle$ has 2: allowed.

(b) $\hat{x}$ is a sum of one step up and one step down the ladder. $\hat{x}^2$ makes at most two steps. From 4 it reaches 2, 4 and 6, and never 0.

(c) The new force is also the same on both sides, so its states are even or odd in turn. The zeros by parity stay zeros. But there is no ladder of equal steps any more, and the bracket in (b) need not be zero now.
:::

::: hint exr:sym-four-wells
The mirror exchanges the wells 1 and 4, and the wells 2 and 3. For (b), let $\hat{H}$ act on each of your four basis states.
:::

::: answer exr:sym-four-wells
(a) $(1, 0, 0, 1)/\sqrt2$, $(0, 1, 1, 0)/\sqrt2$, $(1, 0, 0, -1)/\sqrt2$ and $(0, 1, -1, 0)/\sqrt2$. (b) Two blocks, see the solution. (c) $-1.618$, $-0.618$, $0.618$ and $1.618$. (d) C, A, D, B in the order of growing energy. (e) Even, odd, even, odd.
:::

::: solution exr:sym-four-wells
(b) $\hat{H}$ makes $-(0, 1, 1, 0)$ of $(1, 0, 0, 1)$. It makes $-(1, 1, 1, 1)$ of $(0, 1, 1, 0)$, which is minus the sum of both even states. For the odd ones it makes $-(0, 1, -1, 0)$ of $(1, 0, 0, -1)$, and $(-1, 1, -1, 1)$ of $(0, 1, -1, 0)$. So the blocks are
$$ \text{even:}\;\begin{pmatrix} 0 & -1 \\ -1 & -1 \end{pmatrix} , \qquad \text{odd:}\;\begin{pmatrix} 0 & -1 \\ -1 & 1 \end{pmatrix} . $$

(c) For the even block $E(E + 1) = 1$, so $E = \frac12(-1 \pm \sqrt5)$. These are $0.618$ and $-1.618$. For the odd block $E(E - 1) = 1$, with $E = 1.618$ and $E = -0.618$. You have solved two equations with squares in place of one with a fourth power.

(d) In the state with the energy $E$ the first amplitude is $-1/E$ times the second one, by the first row of $\hat{H}$. For the lowest level this is 0.618, and all amplitudes have one sign: picture C. For $-0.618$ the outer amplitudes are the larger ones, and the state is odd: picture A. For $0.618$ the outer ones are the larger ones with the opposite sign, and the state is even: picture D. For $1.618$ the sign changes from well to well: picture B.

(e) Each step up the ladder adds one change of sign, and even and odd take turns. You know this from the wells of Q2 (@sec:sst-shape).
:::
