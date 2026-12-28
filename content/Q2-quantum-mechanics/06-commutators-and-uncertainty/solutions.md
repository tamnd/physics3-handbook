---
title: Solutions
---

## Check yourself

::: answer chk:cmt-order
1. If the film at $0°$ comes first, a half passes it, and a half of these passes the film at $45°$: one quarter. In the other order all photons pass the film at $45°$, and a half passes the film at $0°$: one half. The numbers have changed their places.
2. It is zero. Diagonal tables multiply entry with entry, so they always commute.
3. It is right if $\hat{B}$ commutes with $[\hat{A}, \hat{B}]$, for example if the commutator is a number. In general the product rule gives $[\hat{A}, \hat{B}]\,\hat{B} + \hat{B}\,[\hat{A}, \hat{B}]$.
:::

::: answer chk:cmt-xp
1. $[\hat{p}, \hat{x}] = -i\hbar$ by @eq:cmt-rules. $[\hat{x}, \hat{x}^3] = 0$. The product rule gives $[\hat{x}, \hat{p}^2] = 2i\hbar\,\hat{p}$.
2. The function at the right end is missing. The derivative acts on $x\psi$, and not only on $x$. The right result is $\hat{p}\hat{x} = -i\hbar + \hat{x}\hat{p}$.
3. Five times 1 and then $-5$. The trace is zero again.
:::

::: answer chk:cmt-compatible
1. The first and the second pair. The commutator of $x$ and $p_x^2$ is $2i\hbar\,\hat{p}_x$, and it is not zero.
2. The states of the lower row fit, with $E = 0$ and $E = +2$. You need the value of $M_1$ as well: $+1$ means 0, and $-1$ means $+2$.
3. No. $\hat{x}$ commutes with $\hat{y}$, and $\hat{y}$ commutes with $\hat{p}_x$. But $\hat{x}$ and $\hat{p}_x$ do not commute.
:::

::: answer chk:cmt-robertson
1. The two components have the same size, so $\langle A\rangle = 0$ and $\Delta A = 1$. A film at $45°$ lets a half through, so $\langle B\rangle = 0$ and $\Delta B = 1$. The limit is $|\langle C\rangle| = 1$. The product is at the limit.
2. In step 1, where the bracket moves from the bra to the ket, and again in step 4.
3. It says $\Delta A\,\Delta B \ge 0$, and this is no limit at all. They do not have to be sharp. A sum of two common states has a spread in both. But for compatible quantities you can find states where both are sharp.
:::

::: answer chk:cmt-least
1. $\Delta x$ is halved and $\Delta p$ doubles. So $\gamma$ becomes four times as large.
2. Now $\Delta p = 0.5/0.35 = 1.4$ in units of $\hbar/x_0$. After a quarter of a period the two have changed their roles: $\Delta x = 1.4\,x_0$ and $\Delta p = 0.35\,\hbar/x_0$.
3. The wavelength is halved. The best slit goes with the root of it, so it is narrower by the factor 0.71.
:::

::: answer chk:cmt-conserved
1. Only the energy. The weight is a force, so the momentum changes. The energy $mgx$ has no mirror.
2. No. In a state with a sharp energy all mean values are constant. Take a packet that flies to and fro in the box: its momentum changes at each wall.
3. $-1$ again, as long as nothing from outside disturbs the ion. After the first measurement it is in an odd state, and the parity is conserved.
:::

::: answer chk:cmt-energy-time
1. It is infinite. $\Delta E = 0$, and no mean value moves at all.
2. $t_A = \hbar/(2\,\Delta E) = \qty{6.58e-16}{eV.s}/\qty{2.0}{eV} = \qty{0.33}{fs}$.
3. The line of the first nucleus is half as wide.
:::

::: answer chk:cmt-lab
1. In the time $L/v$ the molecule moves sideways by $q$. So its sideways velocity is $qv/L$, and the momentum is $mvq/L$. The angle must be small, and here it is about $3 \times 10^{-5}$.
2. The slit would have $\qty{0.037}{\micro m}$. The beam is as wide as before, so $\Delta p$ stays, and the product falls from 0.93 to 0.5.
3. Narrower ones, because then the beam is much wider than the shadow. But fewer molecules get through. And the width of so narrow a slit must be known to 5 %, a few millionths of a millimetre.
:::

## The order of two instructions

::: answer exr:cmt-half-turns
(a) $(-x, y, -z)$. (b) They commute, and the result is a half turn about $z$. (c) No: $(0, 1, 0)$ in one order and $(0, -1, 0)$ in the other.
:::

::: solution exr:cmt-half-turns
(a) The axis $y$ stays, and the other two coordinates change their signs: $(-x, y, -z)$.

(b) First about $x$: $(x, -y, -z)$. Then about $y$: the first and the third coordinate change their signs, $(-x, -y, z)$. The other order changes the same signs, so the result is the same. $(-x, -y, z)$ is a half turn about $z$.

(c) First the half turn about $x$: $(1, 0, 0)$ lies on the axis and stays. Then the quarter turn makes $(0, 1, 0)$ of it. In the other order the quarter turn comes first, to $(0, 1, 0)$, and then the half turn, to $(0, -1, 0)$. The two results are opposite to each other.

(d) For (b) turn the book over once about an axis from left to right, and once about an axis from front to back. In both orders it lies on the table with the cover up, turned by $180°$.
:::

::: answer exr:cmt-two-films
(a) The rows are $(0.750, 0.433)$ and $(0.433, 0.250)$. (b) The rows are $(0, 0.433)$ and $(-0.433, 0)$. (c) 0.5625 if the film at $0°$ comes first, and 0.75 if it comes second. (d) Only for $0°$ and $90°$.
:::

::: solution exr:cmt-two-films
(a) $\cos^2 30° = 0.75$, $\sin^2 30° = 0.25$ and $\sin 30°\cos 30° = 0.433$.

(b) $\hat{P}_0$ from the left keeps the first row of $\hat{P}_{30}$ and makes the second one zero. From the right it keeps the first column. The difference has the rows $(0, 0.433)$ and $(-0.433, 0)$.

(c) Film at $0°$ first: $\cos^2 30° = 0.75$ pass it. They have the direction $0°$ now, and 0.75 of them pass the film at $30°$: together 0.5625. Film at $30°$ first: all of them pass it, and then 0.75 pass the film at $0°$.

(d) The commutator has the entries $\pm\sin\theta\cos\theta$. They are zero for $\theta = 0$ and $\theta = 90°$. Two films with the same axis ask the same question. Two crossed films let nothing through, in either order. In all other cases the first film turns the photons away from the direction that the second one asks for, and the order matters.
:::

::: answer exr:cmt-unknown-films
(a) $F$: $35°$ or $-35°$. $G$: $65°$ or $-65°$. (b) $30°$, so they are on the same side. (c) About 39 photons, and about $0.3°$. (d) $50°$ or $140°$ (or the mirror images). The films do not commute.
:::

::: solution exr:cmt-unknown-films
(a) Malus's law gives $\cos^2\alpha = 0.6686$, so $\alpha = \pm35.1°$ for $F$. For $G$ it is $\cos^2\beta = 0.1826$ and $\beta = \pm64.7°$. A film at an angle on the other side of $0°$ gives the same counts.

(b) $5014/6686 = 0.750$ and $1373/1826 = 0.752$. Both give the angle $30°$ between the axes. If the two were on different sides, the angle would be $99.8°$, and only 3 % would pass the second film. So they are on the same side.

(c) By the rule of @ex:brk-count, the spread is $\sqrt{10000 \times 0.183 \times 0.817} = 39$. This is 0.0039 of all photons. $\cos^2\beta$ changes by $\sin 2\beta = 0.77$ for each radian. So the error of $\beta$ is $0.0039/0.77 = 0.005$, or $0.3°$.

(d) The second film passes 0.75 in both orders. So the first films must pass the same part, and the photons must make the same angle with both axes. This is $50°$, in the middle between $35°$ and $65°$, or $140°$, at a right angle to it. If both axes lie on the other side of $0°$, it is $-50°$ or $40°$. The films do not commute, although the counts agree. In one order the photons leave with the direction of $G$, and in the other one with the direction of $F$.
:::

## Position and momentum

::: answer exr:cmt-momentum-commutators
(a) $2i\hbar\,\hat{p}$ and $3i\hbar\,\hat{p}^2$. (b) $i\hbar\,n\,\hat{p}^{n-1}$. (c) $\hbar k\,e^{ikx}$. (d) $p_0 + \hbar k$.
:::

::: solution exr:cmt-momentum-commutators
(a) $[\hat{x}, \hat{p}\hat{p}] = [\hat{x}, \hat{p}]\,\hat{p} + \hat{p}\,[\hat{x}, \hat{p}] = 2i\hbar\,\hat{p}$. For the third power take $\hat{p}^2\hat{p}$: $2i\hbar\,\hat{p}\,\hat{p} + \hat{p}^2\,i\hbar = 3i\hbar\,\hat{p}^2$.

(b) Each factor $\hat{p}$ costs one $i\hbar$, so $i\hbar\,n\,\hat{p}^{n-1}$. This is $i\hbar$ times the derivative of $p^n$ with respect to $p$.

(c) $-i\hbar\,(e^{ikx}\psi)' = -i\hbar\,(ik\,e^{ikx}\psi + e^{ikx}\psi')$. Take away $e^{ikx}(-i\hbar\psi')$, and $\hbar k\,e^{ikx}\psi$ is left.

(d) By (c), $\hat{p}\,e^{ikx}\psi = e^{ikx}\hat{p}\,\psi + \hbar k\,e^{ikx}\psi = (p_0 + \hbar k)\,e^{ikx}\psi$. The factor $e^{ikx}$ gives the particle a push of $\hbar k$.
:::

::: answer exr:cmt-any-function
(b) $i\hbar\,k\,\hat{x}$. (c) $i\hbar\,mg$. (d) No, for no state. (e) The commutator is an operator, and it could be zero for a state. But no state of the spring does this.
:::

::: solution exr:cmt-any-function
(a) $f\hat{p}\,\psi = -i\hbar f\psi'$. In the other order $\hat{p}f\,\psi = -i\hbar\,(f\psi)' = -i\hbar f'\psi - i\hbar f\psi'$. The difference is $i\hbar f'\psi$, for every $\psi$.

(b) Only $U$ counts, and $U' = kx$. So $[\hat{H}, \hat{p}] = i\hbar\,k\,\hat{x}$.

(c) $U' = mg$, so the commutator is the number $i\hbar\,mg$.

(d) If both were sharp, the commutator would turn the state into zero. A number that is not zero never does this. In a constant force no state has a sharp energy and a sharp momentum. The force changes the momentum all the time.

(e) $i\hbar\,k\,\hat{x}\,\lvert\psi\rangle = 0$ would need $x\,\psi(x) = 0$ everywhere. Then $\psi$ is zero at every place but $x = 0$, and this is not a wave function. So there is no such state either, but one has to look.
:::

::: answer exr:cmt-nested
(c) $d$ times the exponential, which is the operator $\hat{D}$ of the move. (d) $-\hat{a}$ and $+\hat{a}^\dagger$. (e) It has the level $n - 1$.
:::

::: solution exr:cmt-nested
(a) $[\hat{A}, \hat{B}\hat{B}] = c\hat{B} + \hat{B}c = 2c\,\hat{B}$. One more factor gives $2c\,\hat{B}\hat{B} + \hat{B}^2c = 3c\,\hat{B}^2$. In the same way every new factor adds one $c$, and $[\hat{A}, \hat{B}^n] = nc\,\hat{B}^{n-1}$.

(b) Take the series term by term. The number $f_0$ commutes. The term $f_n\hat{B}^n$ gives $c\,f_n\,n\,\hat{B}^{n-1}$. This is $c$ times the derivative of the term.

(c) Here $\hat{A} = \hat{x}$, $\hat{B} = \hat{p}$ and $c = i\hbar$. The derivative of $e^{-ipd/\hbar}$ is $-\frac{id}{\hbar}$ times the same function, and $i\hbar \cdot (-id/\hbar) = d$. So the commutator is $d\,e^{-i\hat{p}d/\hbar}$. This is @eq:cmt-shift with $\hat{D} = e^{-i\hat{p}d/\hbar}$. The operator @eq:cmt-small-move is the beginning of its series.

(d) $[\hat{a}^\dagger\hat{a}, \hat{a}] = \hat{a}^\dagger[\hat{a}, \hat{a}] + [\hat{a}^\dagger, \hat{a}]\,\hat{a} = -\hat{a}$. In the same way $[\hat{a}^\dagger\hat{a}, \hat{a}^\dagger] = \hat{a}^\dagger[\hat{a}, \hat{a}^\dagger] = \hat{a}^\dagger$.

(e) $\hat{a}^\dagger\hat{a}\,\hat{a}\,\lvert n\rangle = \hat{a}\,\hat{a}^\dagger\hat{a}\,\lvert n\rangle - \hat{a}\,\lvert n\rangle = (n - 1)\,\hat{a}\,\lvert n\rangle$. From the commutator you see that $\hat{a}$ leads one step down. In Chapter 7 you use the same trick for the angular momentum.
:::

::: answer exr:cmt-grid
(b) 3, 2.5 and 1.5, where $\psi$ is 4, 3 and 1. (c) $-3$, 2.5 and $-1.5$, where $\psi$ is 4, $-3$ and 1. (d) It has $\frac12 i\hbar$ at both sides of the diagonal and zeros on it. The trace is zero. (e) Take a step ten times smaller.
:::

::: solution exr:cmt-grid
(a) $x_j(\hat{p}\psi)_j - (\hat{p}x\psi)_j$ is $-i\hbar/(2h)$ times
$$ x_j\psi_{j+1} - x_j\psi_{j-1} - x_{j+1}\psi_{j+1} + x_{j-1}\psi_{j-1} = -h\,\psi_{j+1} - h\,\psi_{j-1} . $$
The step $h$ cancels, and the result of the text is left. The value $\psi_j$ itself does not appear in it.

(b) The mean of the two neighbours is $(3 + 3)/2 = 3$ at the place 0, $(4 + 1)/2 = 2.5$ at 1, and $(3 + 0)/2 = 1.5$ at 2. The function has 4, 3 and 1 there. The commutator is roughly $i\hbar\,\psi$, but the step is still coarse.

(c) At 0 the neighbours are both $-3$, so the result is $-3$ instead of 4. At 1 it is $(4 + 1)/2 = 2.5$ instead of $-3$, and at 2 it is $-1.5$ instead of 1. The sign is wrong. For a function that jumps from place to place the commutator is nearly $-i\hbar$. The grid has functions for which its momentum operator makes no sense.

(d) By (a), row $j$ has $\frac12 i\hbar$ in the columns $j - 1$ and $j + 1$, and zeros elsewhere. The diagonal is empty. So the trace is zero, as @der:cmt-trace demands of every finite table.

(e) For a smooth function the mean of the neighbours is $\psi + \frac12h^2\psi''$. The error goes with $h^2$. A step of $h/10$ makes it 100 times smaller.
:::

::: hint exr:cmt-scale
For (b) write each product with the product rule, and use only $[\hat{x}, \hat{p}] = i\hbar$. For (d) let $\hat{H}$ act once to the right and once to the left.
:::

::: answer exr:cmt-scale
(a) Yes. (c) $2i\hbar\,\hat{T} - i\hbar\,n\,\hat{U}$. (d) $2\langle T\rangle = n\,\langle U\rangle$. (e) The oscillator has equal shares. For $U = cx^4$ two thirds are kinetic.
:::

::: solution exr:cmt-scale
(a) Mirrored and starred, $\hat{x}\hat{p}$ becomes $\hat{p}\hat{x}$. So the sum of both stays the same, and $\hat{S}$ is Hermitian. Each product by itself is not.

(b) $[\hat{x}\hat{p}, \hat{x}] = \hat{x}\,[\hat{p}, \hat{x}] = -i\hbar\,\hat{x}$, and $[\hat{p}\hat{x}, \hat{x}] = [\hat{p}, \hat{x}]\,\hat{x} = -i\hbar\,\hat{x}$. Half of the sum is $-i\hbar\,\hat{x}$. With $\hat{p}$ both products give $+i\hbar\,\hat{p}$ in the same way.

(c) Each factor $\hat{p}$ gives $+i\hbar$, and each factor $\hat{x}$ gives $-i\hbar$. So $[\hat{S}, \hat{p}^2] = 2i\hbar\,\hat{p}^2$ and $[\hat{S}, \hat{x}^n] = -i\hbar\,n\,\hat{x}^n$. Together $[\hat{S}, \hat{H}] = 2i\hbar\,\hat{T} - i\hbar\,n\,\hat{U}$.

(d) Let $\hat{H}\,\lvert\psi\rangle = E\,\lvert\psi\rangle$. In $\langle\psi\rvert\,\hat{S}\hat{H}\,\lvert\psi\rangle$ the energy acts to the right and gives $E\langle S\rangle$. In $\langle\psi\rvert\,\hat{H}\hat{S}\,\lvert\psi\rangle$ it acts to the left and gives the same. The difference is zero, so $2\langle T\rangle = n\,\langle U\rangle$. We have found the shares without knowing a single wave function.

(e) For the oscillator $n = 2$, so $\langle T\rangle = \langle U\rangle$, as in Chapter 4. For $n = 4$ it is $\langle T\rangle = 2\langle U\rangle$, so two thirds of the energy are kinetic.

This rule is called the virial theorem. It holds for planets and for stars as well.
:::

## Sharp together

::: answer exr:cmt-pairs
Yes for (a), (c) and (f). No for (b), (d) and (e).
:::

::: solution exr:cmt-pairs
(a) Yes. $\hat{H} = \hat{p}^2/2m$ commutes with $\hat{p}$. The plane waves are common to both.

(b) No. $[\hat{H}, \hat{x}] = -i\hbar\,\hat{p}/m$.

(c) Yes. The crystal at $90°$ has the table of the crystal at $0°$ with the opposite sign. It asks the same question and gives the two answers other names.

(d) No. $\hat{A}\hat{C}$ has the rows $(0, -i)$ and $(-i, 0)$, and $\hat{C}\hat{A}$ has the rows $(0, i)$ and $(i, 0)$. The difference is $-2i\hat{B}$.

(e) No. $\hat{M}$ makes $-x\,\psi(-x)$ of $x\,\psi(x)$. In the other order it is $+x\,\psi(-x)$. A particle that is at $x = 1$ for sure is at $x = -1$ after the mirror.

(f) Yes. $x^2$ has the same value on both sides, so $\hat{M}x^2\,\psi$ and $x^2\hat{M}\,\psi$ are equal. If you know the distance from the middle, the sign of the mirror is still open.
:::

::: answer exr:cmt-cube
(a) $-3$, $-1$, $-1$ and $+3$. (b) The first, the second and the fourth. (c) $E = -(M_1 + M_2 + M_3)$, with 1, 3, 3 and 1 states for $-3$, $-1$, $+1$ and $+3$. (d) Two states. Measure $M_2$ or $M_3$ as well.
:::

::: solution exr:cmt-cube
(a) In (a) each corner has three neighbours with $+1$. The operator makes $-3$ of it, so $E = -3$. In (b) each corner has two equal neighbours and one opposite one. The sum is $+1$ times its own sign, and $E = -1$. In (c) a corner with $+1$ has the neighbours $+1$, 0 and 0, and it gets $-1$. A corner with 0 has one plus, one minus and one 0, and it stays 0. So $E = -1$ again. In (d) all three neighbours are opposite, and $E = +3$.

(b) In (a) all three values are $+1$. In (b) left and right have opposite signs: $M_1 = -1$, $M_2 = M_3 = +1$. In (d) all three are $-1$. The list (c) has a sharp $M_3 = +1$. But $M_1$ makes another list of it, which is not a multiple of the old one. The list (c) is half of the sum of the list (b) and of a list with plus above and minus below.

(c) A neighbour across a mirror with the value $+1$ lowers the energy by 1, and with $-1$ it raises the energy by 1. So $E = -(M_1 + M_2 + M_3)$. There are $2 \times 2 \times 2 = 8$ triples of values. One has $E = -3$, three have $-1$, three have $+1$, and one has $+3$.

(d) $E = -1$ needs two values $+1$ and one value $-1$. With $M_1 = +1$ the pair $(M_2, M_3)$ is $(+1, -1)$ or $(-1, +1)$. These are two states. One more mirror decides, and then all is known. The three quantities $E$, $M_1$ and $M_2$ give each state its own name.
:::

::: answer exr:cmt-after
(b) $-2$ and $+2$ with one quarter each, and 0 with one half. (c) $(1, 0, 0, -1)/\sqrt2$ in the order upper left, upper right, lower left, lower right. The electron is in the upper left or in the lower right well. (d) 0 again, for sure. The state is $\frac12(1, 1, -1, -1)$. (e) The energy is open again, as in (b).
:::

::: solution exr:cmt-after
Write the wells in the order upper left, upper right, lower left, lower right. The four states of the figure are $\frac12(1, 1, 1, 1)$, $\frac12(1, -1, 1, -1)$, $\frac12(1, 1, -1, -1)$ and $\frac12(1, -1, -1, 1)$, with the energies $-2$, 0, 0 and $+2$.

(a) The electron has the list $(1, 0, 0, 0)$. Its bracket with each of the four states is $\frac12$. So it is the sum of the four, each with the factor $\frac12$.

(b) Each state comes with the probability $\frac14$. Two of them have $E = 0$. So $-2$ comes with one quarter, 0 with one half, and $+2$ with one quarter.

(c) Keep the two parts with $E = 0$: $\frac14(1, -1, 1, -1) + \frac14(1, 1, -1, -1) = \frac12(1, 0, 0, -1)$. Stretched to the length 1 it is $(1, 0, 0, -1)/\sqrt2$. The electron is found in the upper left or in the lower right well, with equal chances, and never in the other two.

(d) The value $M_1 = +1$ keeps the part $\frac12(1, 1, -1, -1)$. Its energy is 0. So the energy is 0 for sure, and the mirror has not spoilt it. Now the name $\lvert0, +1\rangle$ is complete.

(e) The place does not commute with the energy. After the electron is found in the upper left well, its list is $(1, 0, 0, 0)$. We are back at the beginning, and $-2$, 0 and $+2$ are possible.
:::

::: hint exr:cmt-ring
For (b) let both products act on $(u, v, w)$ and compare the two lists. For (c) suppose that each energy has one state only, and use the proof in @der:cmt-common. For (e) try lists $(1, z, z^2)$ with $z^3 = 1$.
:::

::: answer exr:cmt-ring
(b) Only the lists $(u, u, u)$. (d) $E = -2$ for $(1, 1, 1)/\sqrt3$, and $E = +1$ for $(1, -1, 0)/\sqrt2$ and $(1, 1, -2)/\sqrt6$. (e) $(1, 1, 1)/\sqrt3$ and $(1, z, z^2)/\sqrt3$ with $z = e^{\pm2\pi i/3}$. $\hat{R}$ gives 1 and $e^{\mp2\pi i/3}$.
:::

::: solution exr:cmt-ring
(a) $\hat{H}$ makes of each amplitude the sum of the other two, with a minus. If you name the wells in another way, this rule stays the same. So it does not matter whether you turn first or apply $\hat{H}$ first, and the same is true for the mirror.

(b) First $\hat{M}$ and then $\hat{R}$: $(u, v, w)$ becomes $(v, u, w)$ and then $(w, v, u)$. First $\hat{R}$ and then $\hat{M}$: it becomes $(w, u, v)$ and then $(u, w, v)$. The two agree only for $u = w$ and $v = w$. So only $(u, u, u)$ passes the test of @eq:cmt-one-state.

(c) Suppose each energy had one state only. By the first case of @der:cmt-common this state would be an eigenvector of $\hat{R}$, and also of $\hat{M}$. Then the three states would be a common basis for $\hat{R}$ and $\hat{M}$, and the two would commute. They do not. So at least one energy has two states. When a system has two mirrors or turns that do not commute, some of its levels must share.

(d) $(1, 1, 1)$ gives $-2$ times itself. For a list with the sum zero, the sum of the other two is minus the amplitude itself, so $E = +1$. Among these lists $(1, -1, 0)$ has the mirror value $-1$, and $(1, 1, -2)$ has $+1$. They are orthogonal.

(e) $\hat{R}$ makes $(z^2, 1, z)$ of $(1, z, z^2)$. With $z^3 = 1$ this is $z^2(1, z, z^2)$. So the list is an eigenvector with the number $z^2 = 1/z$. The three solutions are $z = 1$ and $z = e^{\pm2\pi i/3}$. The last two have the sum $1 + z + z^2 = 0$, so $E = +1$. The numbers of $\hat{R}$ are complex, because a turn is not an observable. It is unitary, and the theorem holds for such operators too. In one of the two states the electron goes around the ring to the left, in the other one to the right.
:::

## The limit

::: answer exr:cmt-three-limits
(a) $\Delta x\,\Delta(p^2) \ge \hbar\,|\langle p\rangle|$. (b) Zero. (c) $\qty{0.33}{eV}$. (d) $\Delta A = 0.96$, $\Delta B = 1$, and the limit is 0.96.
:::

::: solution exr:cmt-three-limits
(a) $[\hat{x}, \hat{p}^2] = 2i\hbar\,\hat{p}$. Half of the size of its mean is $\hbar\,|\langle p\rangle|$.

(b) In a box $\langle p\rangle = 0$, so the relation says nothing. The energy is sharp, $\Delta(p^2) = 0$, and $\Delta x$ is not zero.

(c) Divide (a) by $2m$. With $\langle p\rangle = mv$ it is $\Delta x\,\Delta T \ge \hbar v/2$. So $\Delta T \ge \qty{1.055e-34}{J.s} \times \qty{1.0e6}{m/s}/(2 \times \qty{1.0e-9}{m}) = \qty{5.3e-20}{J}$, which is $\qty{0.33}{eV}$. The kinetic energy itself is about $\qty{2.8}{eV}$.

(d) $\langle A\rangle = 0.36 - 0.64 = -0.28$, so $\Delta A = \sqrt{1 - 0.0784} = 0.96$. $\langle B\rangle$ is twice the real part of $0.6 \times 0.8i$, which is zero. So $\Delta B = 1$. $\langle C\rangle$ is twice the imaginary part, 0.96. The product and the limit are equal.
:::

::: answer exr:cmt-groups
(b) B. (c) A, and perhaps F. (d) D has the lowest state in a box of $\qty{5.5}{nm}$. E has the second state in a box of $\qty{7.5}{nm}$. (e) No. The limit is inside the errors.
:::

::: solution exr:cmt-groups
(a) In the units of the figure $\hbar/2$ is 0.527. So the line goes through the points $(0.1, 5.27)$ and $(1, 0.527)$. If $\Delta x$ grows by a factor, $\Delta p$ falls by the same factor. With scales in equal factors this is a straight line, and it falls with the slope $-1$.

(b) The products in units of $\hbar$ are A 0.50, B 0.28, C 1.90, D 0.57, E 1.67 and F 0.48. B lies far below $\frac12$. Two errors of 10 % change a product by about 14 %, and this is not enough.

(c) Only the Gaussian reaches $0.50$. A has it, and F may have it within its errors. But 0.52 or 0.55 would also fit, so the shape is not sure.

(d) By @eq:cmt-box the products of the box are 0.568 and 1.67. So D has $n = 1$ and E has $n = 2$. The formula for $\Delta x$ gives $0.181\,a$ and $0.266\,a$. So the widths are $1.0/0.181 = \qty{5.5}{nm}$ and $2.0/0.266 = \qty{7.5}{nm}$. The momenta agree, $\Delta p = n\pi\hbar/a$.

(e) No. The product is $0.48 \pm 0.07$, and $0.50$ is inside. A measured product may lie a little below the limit by chance. The true one may not.
:::

::: answer exr:cmt-peak
(a) $\Delta x = 1/(\sqrt2\,\kappa)$. (b) $\langle p^2\rangle = \hbar^2\kappa^2$, and the product is $\hbar/\sqrt2 = 0.707\,\hbar$. (c) $\qty{0.20}{nm}$ and $\qty{3.8e-25}{kg.m/s}$. (d) A mean of squares cannot be negative. The peak was overlooked.
:::

::: solution exr:cmt-peak
(a) The density $\kappa e^{-2\kappa|x|}$ is symmetric, so $\langle x\rangle = 0$. Both halves together give $\langle x^2\rangle = 2\kappa/(4\kappa^3) = 1/(2\kappa^2)$.

(b) $\psi' = \mp\kappa\psi$ at the two sides, so $|\psi'|^2 = \kappa^2|\psi|^2$. The integral is $\kappa^2$. With $\langle p\rangle = 0$ this gives $\Delta p = \hbar\kappa$. The product is $\hbar\kappa/(\sqrt2\,\kappa) = 0.707\,\hbar$.

(c) $\kappa = \sqrt{2m \times \qty{0.50}{eV}}/\hbar = \qty{3.62e9}{m^{-1}}$. So $\Delta x = \qty{1.95e-10}{m}$ and $\Delta p = \qty{3.82e-25}{kg.m/s}$.

(d) $p^2$ is never negative, so its mean cannot be negative. The equation $\psi'' = \kappa^2\psi$ holds at the two sides. At the peak the slope jumps from $+\kappa\psi(0)$ to $-\kappa\psi(0)$. There $\psi''$ is a delta function with the area $-2\kappa\psi(0)$. It adds $\hbar^2 \cdot 2\kappa\,\psi(0)^2 = 2\hbar^2\kappa^2$, and the sum is $+\hbar^2\kappa^2$ again.
:::

::: hint exr:cmt-sum-of-squares
For (a) start with $(\Delta A - \Delta B)^2$. For (b) call the components $a$ and $b$. Then $\langle B\rangle$ and $\langle C\rangle$ are twice the real and twice the imaginary part of $a^*b$.
:::

::: answer exr:cmt-sum-of-squares
(c) It is $1 + \langle C\rangle^2$, and so at least 1. (d) $0 + 1$, and $\frac12 + \frac12$. (e) For the two circular states, where it is 2.
:::

::: solution exr:cmt-sum-of-squares
(a) A square is not negative, so $(\Delta A)^2 + (\Delta B)^2 \ge 2\,\Delta A\,\Delta B$. By @eq:cmt-robertson the right side is at least $|\langle[\hat{A}, \hat{B}]\rangle|$.

(b) With the components $a$ and $b$ the means are $\langle A\rangle = |a|^2 - |b|^2$ and $\langle B\rangle + i\langle C\rangle = 2a^*b$. So $\langle B\rangle^2 + \langle C\rangle^2 = 4|a|^2|b|^2$. Together with $(|a|^2 - |b|^2)^2$ this is $(|a|^2 + |b|^2)^2 = 1$.

(c) The squares of all results are 1. So $(\Delta A)^2 = 1 - \langle A\rangle^2$, and the same for $B$. The sum is $2 - \langle A\rangle^2 - \langle B\rangle^2 = 1 + \langle C\rangle^2$. It is never smaller than 1. This is stronger than (a), which gives only $2|\langle C\rangle|$.

(d) At $0°$, $A$ is sharp and $\Delta B = 1$. At $22.5°$ both means are $\cos 45° = 0.707$, so both squares of the spreads are $\frac12$. The sum is 1 both times. What the square of one spread loses, the square of the other one gains.

(e) For $\langle C\rangle = \pm1$. In the circular states both quantities are as uncertain as they can be.
:::

::: hint exr:cmt-stronger
$|z|^2$ is the square of the real part plus the square of the imaginary part. The real part is $\frac12(z + z^*)$. For (c) ask how many directions are at a right angle to $\lvert\psi\rangle$.
:::

::: answer exr:cmt-stronger
(b) $0.750^2 + 0.2165^2 = 0.609 = 0.7806^2$. (c) Both parts across lie on one line. (d) Step 2.
:::

::: solution exr:cmt-stronger
(a) Step 2 says $(\Delta A)^2(\Delta B)^2 \ge |z|^2$. The imaginary part is known from step 4. The real part is $\frac12(z + z^*)$ with $z = \langle\hat{A}\hat{B}\rangle - \langle A\rangle\langle B\rangle$ and $z^* = \langle\hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle$. This is the second bracket.

(b) For the two crystals $\hat{A}\hat{B} + \hat{B}\hat{A} = 0$, see @ex:cmt-crystals. So the real part is $-\langle A\rangle\langle B\rangle$. The means are $\langle A\rangle = 0.75 - 0.25 = 0.5$ and $\langle B\rangle = 2 \times 0.866 \times 0.5 \times \cos 60° = 0.433$. Their product is 0.2165. And $0.5625 + 0.0469 = 0.609$. The root is 0.781, as in the figure.

(c) $\lvert f\rangle$ and $\lvert g\rangle$ are both orthogonal to $\lvert\psi\rangle$. For a photon there is only one such state, apart from a factor. So the two arrows lie on one line, and step 2 loses nothing. The new relation keeps all of step 3. So nothing is lost at all.

(d) For a real $\psi$ the mean momentum is zero, and $\langle\hat{x}\hat{p}\rangle = -i\hbar\int x\psi\psi'\,\mathrm{d}x$ is an imaginary number. The mean of $\hat{p}\hat{x}$ is its star. So the sum of both is zero, and the new term too. Step 3 costs nothing, and the box loses only in step 2: $x\psi$ and $\psi'$ are not multiples of each other. For which functions are they? This is the way to the state of the least spread.
:::

## The least spread

::: answer exr:cmt-atom-beam
(a) $\qty{37}{\micro m}$. (b) $\qty{6.1}{\micro m}$. (c) $s = \qty{4.3}{\micro m}$, and yes. (d) $\qty{2.4}{mm}$.
:::

::: solution exr:cmt-atom-beam
(a) The limit @eq:cmt-two-places is $\hbar t/2m = \qty{1.055e-34}{J.s} \times \qty{0.10}{s}/\qty{2.88e-25}{kg} = \qty{3.66e-11}{m^2}$. Divide by $\qty{1.0e-6}{m}$: at least $\qty{37}{\micro m}$.

(b) Both spreads are the root of this, $\qty{6.1}{\micro m}$.

(c) The time from the middle to each end is $t/2$. So at both ends the square of the spread is $s^2 + (\hbar t/4ms)^2$. The two terms have a constant product, and their sum is smallest when they are equal. This gives $s^2 = \hbar t/4m$, so $s = \qty{4.3}{\micro m}$. The sum is then $2s^2 = \hbar t/2m$. This is exactly the limit.

(d) The mass is smaller by the factor $1.6 \times 10^5$, and the spread is larger by its root, 400. The electron needs at least $\qty{2.4}{mm}$.
:::

::: answer exr:cmt-breathing
(a) $\qty{2.0}{MHz}$. (b) A: 0.35 and 1.41, B: 0.50 and 2.0. The momentum has 1.41 and 2.0. (c) A, but not all the time. (d) A and B. (e) 1.1 and 2.1. (f) The level $n = 1$.
:::

::: solution exr:cmt-breathing
(a) The curves repeat after $\qty{0.25}{\micro s}$. This is half a period, for the packet is equally wide on both sides of the turn. So the period is $\qty{0.50}{\micro s}$ and the frequency $\qty{2.0}{MHz}$.

(b) A has 0.35 and 1.41, B has 0.50 and 2.0. In a quarter of a period the momentum becomes the place. So the momentum at the narrowest moment, in units of $\hbar/x_0$, is the number that the place shows a quarter of a period later: 1.41 for A and 2.0 for B.

(c) A has $0.35 \times 1.41 = 0.49$, which is $\frac12$ within the reading. B has 1.0, twice the limit. A quarter of a period later A is at the limit again. In between its ellipse is tilted, and the product is larger.

(d) In the lowest state both spreads are 0.71. A and B have spreads below this number, so both are squeezed. A squeezed state need not be at the limit.

(e) The mean place rests at zero, so the mean momentum is zero too. Then the energy is $\frac12\bigl((\Delta p)^2 + (\Delta x)^2\bigr)$ in these units. For A this is $\frac12(1.99 + 0.12) = 1.1$, for B it is $\frac12(4.0 + 0.25) = 2.1$.

(f) A level curve needs equal spreads of place and momentum. C reads 1.22, and $1.22^2 = 1.5 = n + \frac12$. So it can be the level $n = 1$. It is at 1.5 and not at the limit $\frac12$. Other states with a level curve are possible.
:::

## Constant or not

::: answer exr:cmt-which-constant
(a) All three. (b) Energy and parity. (c) Energy. (d) Energy. (e) Energy and parity. (f) All of them.
:::

::: solution exr:cmt-which-constant
Nothing outside changes in time, so the energy is conserved in all cases.

(a) There is no force, and empty space has a mirror everywhere. Momentum and parity are conserved.

(b) The spring pulls, so the momentum changes. $U = \frac12m\omega^2x^2$ has its mirror at $x = 0$, and the parity is conserved.

(c) The potential energy is a straight slope. There is a force and no mirror.

(d) The walls turn the momentum round. The box has a mirror, but it stands at $x = a/2$. The mirror at $x = 0$ would put the box on the other side of zero, so this parity is not conserved.

(e) As in (b): there are forces, and there is the mirror at $x = 0$.

(f) A level is a state with a sharp energy. The mean value of every quantity is constant, for example $\langle x\rangle = 0$, $\langle p\rangle = 0$ and $\langle x^2\rangle = 3.5\,x_0^2$. Still the momentum of the ion is not a conserved quantity.
:::

::: answer exr:cmt-wells-in-time
(a) $\qty{10}{ps}$. (b) $\frac14$, $\frac12$, $\frac14$. (c) $\qty{2.1e-4}{eV}$. (d) 0 and 0.71. (e) $\qty{2.3}{ps}$ and $\hbar/2$. (f) 0 at all times.
:::

::: solution exr:cmt-wells-in-time
(a) At $\qty{10}{ps}$ the probability of the right well is 1.

(b) The first entry of each state is its amplitude. The states are $(1, \sqrt2, 1)/2$, $(1, 0, -1)/\sqrt2$ and $(1, -\sqrt2, 1)/2$. The squares are $\frac14$, $\frac12$ and $\frac14$.

(c) Let the step be $\hbar\omega$. The hands of the three states turn with the frequencies $-\omega$, 0 and $+\omega$. After the time $t$ with $\omega t = \pi$ the outer hands have made half a turn. The list is then $-(0, 0, 1)$, the right well. So $\hbar\omega = \pi\hbar/\qty{10}{ps} = h/\qty{20}{ps} = \qty{2.1e-4}{eV}$.

(d) At $\qty{5}{ps}$ the probabilities are $\frac14$, $\frac12$ and $\frac14$. So $\langle X\rangle = 0$ and $\langle X^2\rangle = \frac12$. The spread is 0.71.

(e) $t_X = 0.707 \times \qty{10}{ps}/\pi = \qty{2.25}{ps}$. The energies are $-\hbar\omega$, 0, $\hbar\omega$ with the probabilities from (b), so $\Delta E = \hbar\omega/\sqrt2 = \qty{1.46e-4}{eV}$. The product is $\qty{3.3e-16}{eV.s}$, and that is $\hbar/2$. The place $X$ moves as fast as the spread of the energy allows.

(f) At the start the mirror image is the right well, and it has no overlap with the left one. So $\langle M\rangle = 0$. The mirror commutes with $\hat{H}$, and its mean stays zero for ever. You can also use (b): the outer two states have $M = +1$ and together the probability $\frac12$, and the middle one has $M = -1$ and also $\frac12$.
:::

::: hint exr:cmt-falling-packet
With @eq:cmt-rate an operator has the pace $\frac{i}{\hbar}[\hat{H}, \hat{A}]$. Start with $\hat{p}$. For (b) remember what a constant does to a spread.
:::

::: answer exr:cmt-falling-packet
(d) The packet gets narrower first. It is narrowest at $t = -mK/(\Delta p)^2$. (e) $\qty{3.1}{mm}$, after $\qty{4.9}{m}$.
:::

::: solution exr:cmt-falling-packet
(a) $[\hat{H}, \hat{p}] = -F\,[\hat{x}, \hat{p}] = -i\hbar F$, so the pace of the momentum is $\frac{i}{\hbar}(-i\hbar F) = F$. This is a number, and it adds up to $\hat{p}_t = \hat{p} + Ft$. The pace of the place is $\hat{p}_t/m = \hat{p}/m + Ft/m$. Add it up over the time, and you get the formula for $\hat{x}_t$.

(b) The force comes in only through the number $Ft^2/2m$. It moves all results by the same length, and that does not change their scatter.

(c) So take $\hat{x} + \hat{p}\,t/m$. Its square is $\hat{x}^2 + (\hat{x}\hat{p} + \hat{p}\hat{x})\,t/m + \hat{p}^2t^2/m^2$. Take the mean and subtract the square of the mean, $(\langle x\rangle + \langle p\rangle t/m)^2$. Sort by powers of $t$.

(d) If $K$ is negative, the parts of the packet run together: what stands on the right moves to the left, compared with the mean. The square of the width is a parabola in $t$. Its derivative $2K/m + 2(\Delta p)^2t/m^2$ is zero at $t = -mK/(\Delta p)^2$. After that the packet gets wider for ever. A lens for atoms makes such a $K$.

(e) @eq:cmt-two-places gives $\hbar t/2m = \qty{1.055e-34}{J.s} \times \qty{1.0}{s}/\qty{3.35e-27}{kg} = \qty{3.15e-8}{m^2}$. Divide by $\qty{10}{\micro m}$: at least $\qty{3.1}{mm}$. The neutron falls by $\frac12gt^2 = \qty{4.9}{m}$, and by (b) this has no effect on the spread.
:::

## Energy and time

::: answer exr:cmt-widths
(a) $\qty{5.6e-24}{s}$ and $\qty{1.7}{fm}$. (b) $\qty{3.0e-10}{eV}$. (c) $\qty{1.3}{Hz}$. (d) The width for (a), a clock for (b) and (c).
:::

::: solution exr:cmt-widths
(a) $\tau = \hbar/\Gamma = \qty{6.58e-22}{MeV.s}/\qty{117}{MeV} = \qty{5.6e-24}{s}$. Light gets $\qty{1.7}{fm}$ far, about the diameter of a proton.

(b) $\Gamma = \qty{6.58e-16}{eV.s}/\qty{2.2e-6}{s} = \qty{3.0e-10}{eV}$. This is $3 \times 10^{-18}$ of the rest energy. The mass of the muon is as good as sharp.

(c) $\Gamma/h = 1/(2\pi\tau) = 1/(2\pi \times \qty{0.12}{s}) = \qty{1.3}{Hz}$.

(d) No clock can follow $\qty{5.6e-24}{s}$, but a width of $\qty{117}{MeV}$ is easy to see. For the muon it is the other way round: microseconds are long for a clock, and nobody can see a width of $\qty{3.0e-10}{eV}$ in $\qty{105.7}{MeV}$. The lifetime of 0.12 s is easy for a clock too. The width of 1.3 Hz is hard to see, though the best lasers are sharp enough.
:::

::: answer exr:cmt-line-shape
(a) $\qty{2.0}{MHz}$. (b) 0.10 and almost 0. The line with the long sides belongs to the atoms at rest. (c) $\qty{80}{ns}$. (d) It is infinite. (e) No.
:::

::: solution exr:cmt-line-shape
(a) Both are at half height at $\qty{1.0}{MHz}$ on each side, so the width is $\qty{2.0}{MHz}$.

(b) At $\qty{3}{MHz}$ one line still has 0.10 of its height. @eq:cmt-line gives $1/(1 + 3^2) = 0.10$. So this is the line of the atoms at rest. The other one is a Gaussian, because the velocities in a gas are spread like that. It has $2^{-9} = 0.002$ there.

(c) $\tau = 1/(2\pi \times \qty{2.0}{MHz}) = \qty{80}{ns}$.

(d) The mean square grows with the window, without end. So the standard deviation is infinite, and no measurement would find a fixed number: whoever looks further out gets a larger one. The width at half height does not have this problem.

(e) No. Its width tells how fast the atoms move. You can only say that the natural width is much smaller than $\qty{2}{MHz}$, so the lifetime is much longer than $\qty{80}{ns}$.
:::

::: hint exr:cmt-speed-limit
A projection satisfies $\hat{A}^2 = \hat{A}$. For (b) put (a) into the inequality of @der:cmt-energy-time. For (c) differentiate $\cos^2\varphi$.
:::

::: answer exr:cmt-speed-limit
(d) $h/(4\,\Delta E)$. (e) The atom takes exactly this time, $\qty{20.9}{ps}$. The electron needs $\qty{10}{ps}$, and the limit is $\qty{7.1}{ps}$. (f) About $10^{15}$ times.
:::

::: solution exr:cmt-speed-limit
(a) $\langle A^2\rangle = \langle A\rangle = P$, because a second projection changes nothing. So $(\Delta A)^2 = P - P^2$.

(b) The inequality in @der:cmt-energy-time is $\frac{\hbar}{2}\,|\mathrm{d}P/\mathrm{d}t| \le \Delta E\,\Delta A$. Put in (a).

(c) $\mathrm{d}P/\mathrm{d}t = -2\cos\varphi\sin\varphi\,\mathrm{d}\varphi/\mathrm{d}t$, and $\sqrt{P(1 - P)} = \cos\varphi\sin\varphi$ for angles up to $90°$. The factor cancels, and $|\mathrm{d}\varphi/\mathrm{d}t| \le \Delta E/\hbar$ is left. At the start $\varphi = 0$. So $\varphi \le \Delta E\,t/\hbar$, and $P \ge \cos^2(\Delta E\,t/\hbar)$ until the angle is $90°$.

(d) Orthogonal means $\varphi = \pi/2$. This takes at least $t = \pi\hbar/(2\,\Delta E) = h/(4\,\Delta E)$.

(e) For ammonia $\Delta E = \Delta/2$, so the limit is $h/(2\Delta)$. This is $t_\mathrm{over}$ in @eq:brk-above. For the three wells $\Delta E = \qty{1.46e-4}{eV}$ and $h/(4\,\Delta E) = \qty{7.1}{ps}$. The electron needs $\qty{10}{ps}$, because it has to cross the middle well.

(f) $h/(4\,\Delta E) = \qty{4.14e-15}{eV.s}/\qty{4.0}{eV} = \qty{1.0e-15}{s}$. So it can switch at most $10^{15}$ times in a second. Real chips are more than $10^5$ times slower.
:::

::: answer exr:cmt-loan
(a) $\qty{1.4}{fm}$. (b) That energy is borrowed. (c) $\qty{0.20}{nm}$. (d) $\qty{0.20}{nm}$. (e) Because there is only one length to be had.
:::

::: solution exr:cmt-loan
(a) $\hbar c/\qty{140}{MeV} = \qty{197.3}{MeV.fm}/\qty{140}{MeV} = \qty{1.41}{fm}$.

(b) That the energy is borrowed. $\hat{H}$ commutes with itself, and the probability of each energy is constant at every moment. There is no short time in which this is different. And @eq:cmt-energy-time speaks about the pace of changes, not about a debt.

(c) The time is $\qty{6.58e-16}{eV.s}/\qty{2.0}{eV} = \qty{0.33}{fs}$. The speed is $\sqrt{2 \times \qty{1.602e-19}{J}/\qty{9.11e-31}{kg}} = \qty{5.93e5}{m/s}$. So the electron gets $\qty{0.20}{nm}$ deep.

(d) $1/\kappa = \hbar/\sqrt{2m \times \qty{1.0}{eV}} = \qty{0.20}{nm}$. Here nothing was borrowed. The tail belongs to a state with one sharp energy.

(e) Out of $\hbar$, the mass and one energy you can make only one length, up to a factor. For the electron this is $\hbar/\sqrt{2mE}$, and for the pion $\hbar/mc$. Any story with these three quantities must arrive there. The right story for the pion is like (d): its field falls as a tail with this length. That the numbers fit does not show that the story is true.
:::
