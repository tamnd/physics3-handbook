---
title: Solutions
---

## Check yourself

::: answer chk:fvc-ready
1. At $0.6c$, $\gamma = 1.25$ and $\beta\gamma = 0.75$, so $\Lambda(0.6)$ has the rows $(1.25, -0.75)$ and $(-0.75, 1.25)$.
2. $s^2 = 3^2 - 5^2 = -16$ square years. The pair is spacelike.
3. $5 \times 0.8 = 4$ years.
4. $(0.5 + 0.5)/(1 + 0.25) = 0.8$, so it moves at $0.8c$.
:::

::: answer chk:fvc-four-vectors
1. With $\gamma = 5/3$ and $\beta\gamma = 4/3$, the rows are $(\tfrac{5}{3}, -\tfrac{4}{3}, 0, 0)$, $(-\tfrac{4}{3}, \tfrac{5}{3}, 0, 0)$, $(0, 0, 1, 0)$ and $(0, 0, 0, 1)$.
2. $ct' = 1.25 \times (5 - 0.6 \times 3) = 4$ m, $x' = 1.25 \times (3 - 0.6 \times 5) = 0$, $y' = 2$ m and $z' = 0$. The interval is $25 - 9 - 4 = 12$ square metres in $S$ and $16 - 0 - 4 = 12$ in $S'$.
3. $x'^1 = \Lambda^1{}_0 x^0 + \Lambda^1{}_1 x^1 + \Lambda^1{}_2 x^2 + \Lambda^1{}_3 x^3 = -\beta\gamma x^0 + \gamma x^1 + 0 + 0$. This is $x' = \gamma(x - \beta ct)$.
4. No. The time $\Delta t$ is different in different frames, so the products do not change from frame to frame by the matrix.
:::

::: answer chk:fvc-scalar-product
1. $2 \times 3 - 1 \times 0 - 0 \times 1 - 0 \times 1 = 6$.
2. $25 - 9 - 16 = 0$. It is lightlike, and it is not zero.
3. $(1, 2, 0, 0)$, since $2 \times 1 - 1 \times 2 = 0$. Any multiple of it will also do.
4. No. In a frame that moves along with one of the balls, the kinetic energy has another value. It is conserved in each frame, with a value of its own in each.
:::

::: answer chk:fvc-four-velocity
1. $\gamma_u = 1.25$, so $U = (1.25c, 0.75c, 0, 0)$. Its norm is $(1.5625 - 0.5625)\,c^2 = c^2$.
2. $\gamma_u = 2$, so $u = c\sqrt{1 - 1/4} = 0.866c$.
3. No to both. The first has the norm 0 and the second $4c^2 - c^2 = 3c^2$, and every four-velocity has the norm $c^2$. The four-vector $(2c, \sqrt{3}\,c, 0, 0)$ is one, for a body at $0.866c$.
4. In $S'$ it is $(c, 0, 0, 0)$. The boost at $-\beta$ gives $U^0 = \gamma c$ and $U^1 = \beta\gamma c$, so $U = \gamma\,(c, v, 0, 0)$, as @eq:fvc-u-components gives for a body at $v$.
:::

::: answer chk:fvc-four-momentum
1. $\gamma = 1.25$, so $E = 1.25 \times 0.511 = \qty{0.639}{MeV}$ and $pc = 0.75 \times 0.511 = \qty{0.383}{MeV}$.
2. $mc^2 = \sqrt{25 - 16} = \qty{3}{GeV}$, and $\beta = pc/E = 0.8$.
3. No. Its norm is $m^2c^2$, which is positive for a particle with mass and zero for one without.
4. Only the sum of the energies. The masses add up to \qty{497.611}{MeV}/$c^2$ before and \qty{279.140}{MeV}/$c^2$ after, and the kinetic energies to 0 before and \qty{218.47}{MeV} after.
:::

::: answer chk:fvc-invariants
1. $U_1 \cdot U_2 = \gamma^2 (1 - 0.64)\,c^2 = c^2$, since $\gamma^2 = 1/0.36$. So $\gamma_\mathrm{rel} = 1$, and the electrons rest relative to each other.
2. In the frame of the pion, $P_\pi \cdot P_\mathrm{p} = m_\pi E_\mathrm{p} = 139.570 \times 1172.84 = 163\,693$ MeV$^2/c^2$.
3. Zero. Each photon has the norm zero, and $P_1 \cdot P_2 = E_1 E_2 (1 - \cos 0)/c^2 = 0$.
:::

::: answer chk:fvc-tracks-lab
1. The track of radius \qty{1}{m}, by a factor of 10, if the two charges are equal.
2. The force is at right angles to the velocity, so it does no work. The energy stays fixed, and so does the speed.
3. $r = 1/(0.2998 \times 1.7) = \qty{1.96}{m}$.
:::

## Exercises

::: answer exr:fvc-event
(a) $(8.67, -3.33, 3, 0)$ metres. (b) \qty{55}{m^2} in both frames.
:::

::: solution exr:fvc-event
(a) At $0.8c$, $\gamma = 5/3$ and $\beta\gamma = 4/3$. By @eq:fvc-boost, $ct' = \tfrac{5}{3} \times 10 - \tfrac{4}{3} \times 6 = \tfrac{50 - 24}{3} = \tfrac{26}{3} = \qty{8.67}{m}$. The space line gives $x' = -\tfrac{4}{3} \times 10 + \tfrac{5}{3} \times 6 = \tfrac{-40 + 30}{3} = -\tfrac{10}{3} = \qty{-3.33}{m}$. The boost leaves $y' = \qty{3}{m}$ and $z' = 0$. (b) In $S$ the interval is $100 - 36 - 9 = \qty{55}{m^2}$. In $S'$ it is $\tfrac{676}{9} - \tfrac{100}{9} - 9 = 64 - 9 = \qty{55}{m^2}$.
:::

::: answer exr:fvc-indices
(a) $x'^2 = x^2$; only the term $\Lambda^2{}_2 x^2$ is not zero. (b) 16 terms, of which at most 4 differ from zero. (c) $\Lambda^\mu{}_\nu x^\nu$ and $\eta_{\mu\nu} A^\nu$, each with the free index $\mu$. $A^\mu B^\mu$ does not.
:::

::: solution exr:fvc-indices
(a) $x'^2 = \Lambda^2{}_0 x^0 + \Lambda^2{}_1 x^1 + \Lambda^2{}_2 x^2 + \Lambda^2{}_3 x^3$. Row 2 of the matrix is $(0, 0, 1, 0)$, so $x'^2 = x^2$. The boost along $x$ leaves $y$ as it is. (b) Each of $\mu$ and $\nu$ takes four values, so there are 16 terms. The metric is zero off its diagonal, so only the 4 terms with $\mu = \nu$ can differ from zero: $A^0 B^0 - A^1 B^1 - A^2 B^2 - A^3 B^3$. (c) In $A^\mu B^\mu$ the index appears twice, but high both times, so the convention does not sum it. The sum $A^0 B^0 + A^1 B^1 + A^2 B^2 + A^3 B^3$ is not the same in every frame either. In $\Lambda^\mu{}_\nu x^\nu$ the index $\nu$ appears once high and once low, and it is summed. The index $\mu$ is free, and the expression stands for the four lines of @eq:fvc-transform. In $\eta_{\mu\nu} A^\nu$ the index $\nu$ is summed and $\mu$ is free. It is $A_\mu$ of @eq:fvc-lower.
:::

::: answer exr:fvc-two-boosts
(a) $(3.125, -0.875, 0, 0)$. (b) $0.882c$, with the same components. (c) 9 square years.
:::

::: solution exr:fvc-two-boosts
(a) The first boost gives $(3.25, 1.25, 0, 0)$, as in @ex:fvc-ship. The second boost, with $\gamma = 1.25$ and $\beta\gamma = 0.75$ again, gives the time component $1.25 \times 3.25 - 0.75 \times 1.25 = 4.0625 - 0.9375 = 3.125$ years. The space component is $-0.75 \times 3.25 + 1.25 \times 1.25 = -2.4375 + 1.5625 = -0.875$ light years. (b) By @eq:lrt-two-boosts, $\beta = (0.6 + 0.6)/(1 + 0.36) = 1.2/1.36 = 0.882$. By @der:lrt-two-boosts its $\gamma = 1.25^2 \times 1.36 = 2.125$ and its $\beta\gamma = 1.25^2 \times 1.2 = 1.875$. One boost gives $2.125 \times 5 - 1.875 \times 4 = 10.625 - 7.5 = 3.125$ and $-1.875 \times 5 + 2.125 \times 4 = -9.375 + 8.5 = -0.875$, the same as two. (c) $3.125^2 - 0.875^2 = 9.765625 - 0.765625 = 9$ square years, as in $S$. $S''$ moves faster than the ship, so in $S''$ the ship moves to $-x$.
:::

::: answer exr:fvc-turn
(a) The rows $(1, 0, 0, 0)$, $(0, \cos\theta, \sin\theta, 0)$, $(0, -\sin\theta, \cos\theta, 0)$ and $(0, 0, 0, 1)$. (b) $\Delta x'^2 + \Delta y'^2 = \Delta x^2 + \Delta y^2$, and $t$ and $z$ do not change. (c) The rows $(\gamma, 0, -\beta\gamma, 0)$, $(0, 1, 0, 0)$, $(-\beta\gamma, 0, \gamma, 0)$ and $(0, 0, 0, 1)$. The event becomes $(3.25, 0, 1.25, 0)$.
:::

::: solution exr:fvc-turn
(a) Each line of the change of frame gives one row: $ct' = ct$, then $x'$, $y'$ and $z' = z$. The matrix has the rows $(1, 0, 0, 0)$, $(0, \cos\theta, \sin\theta, 0)$, $(0, -\sin\theta, \cos\theta, 0)$ and $(0, 0, 0, 1)$. (b) The differences between two events change in the same way. So $\Delta t' = \Delta t$ and $\Delta z' = \Delta z$. Square the other two lines and add them:

$$
\Delta x'^2 + \Delta y'^2 = \Delta x^2 \cos^2\theta + 2\,\Delta x\,\Delta y \sin\theta\cos\theta + \Delta y^2 \sin^2\theta + \Delta x^2 \sin^2\theta - 2\,\Delta x\,\Delta y \sin\theta\cos\theta + \Delta y^2 \cos^2\theta .
$$

The cross terms cancel, and $\cos^2\theta + \sin^2\theta = 1$ leaves $\Delta x^2 + \Delta y^2$. So $s'^2 = s^2$. (c) A boost along $y$ mixes $x^0$ with $x^2$ as the boost along $x$ mixes $x^0$ with $x^1$. Its rows are $(\gamma, 0, -\beta\gamma, 0)$, $(0, 1, 0, 0)$, $(-\beta\gamma, 0, \gamma, 0)$ and $(0, 0, 0, 1)$. At $0.6c$, $ct' = 1.25 \times 5 - 0.75 \times 4 = 3.25$ m and $y' = -0.75 \times 5 + 1.25 \times 4 = 1.25$ m, while $x' = 0$ and $z' = 0$. These are the numbers of the ship, with $y$ in the place of $x$.
:::

::: answer exr:fvc-sort
(a) $A$: 1, timelike. $B$: $-8$, spacelike. $C$: 0, lightlike. $D$: 1, timelike. (b) $A$ and $C$. (c) $A \cdot B = -3$, $A \cdot C = 1$ and $C \cdot D = -17$.
:::

::: solution exr:fvc-sort
(a) $A \cdot A = 9 - 4 - 4 - 0 = 1$, so $A$ is timelike. $B \cdot B = 1 - 9 = -8$, so $B$ is spacelike. $C \cdot C = 25 - 9 - 16 = 0$, so $C$ is lightlike. $D \cdot D = 4 - 1 - 1 - 1 = 1$, so $D$ is timelike. (b) $A^0 = 3$ and $C^0 = 5$ are positive, so $A$ and $C$ point into the upper half of the cone. $D^0 = -2$ is negative, so $D$ points into the lower half. The question does not apply to the spacelike $B$. (c) $A \cdot B = 3 \times 1 - 2 \times 3 - 2 \times 0 - 0 = -3$. $A \cdot C = 15 - 6 - 8 - 0 = 1$. $C \cdot D = 5 \times (-2) - 3 \times 1 - 4 \times 1 - 0 \times 1 = -10 - 3 - 4 = -17$.
:::

::: answer exr:fvc-beacon
(a) $0.5c$ along $x$, and 3.46 light years. (b) The frames that move along $+x$ at more than $0.5c$.
:::

::: solution exr:fvc-beacon
(a) In a frame that moves at $\beta c$ along $x$, the time component is $B'^0 = \gamma\,(2 - 4\beta)$. It is zero for $\beta = 0.5$, where $\gamma = 1.1547$. The space component there is $B'^1 = 1.1547 \times (4 - 0.5 \times 2) = 1.1547 \times 3 = 3.46$ light years. The norm gives it at once: $B \cdot B = 4 - 16 = -12$ in every frame, and with $B'^0 = 0$ it is $-(B'^1)^2$, so $B'^1 = \sqrt{12} = 3.46$ light years. (b) $B'^0 = \gamma\,(2 - 4\beta)$ is negative when $\beta > 0.5$. The frames that move along $+x$ at more than $0.5c$ find the beacon first. The frame at $0.6c$ of @fig:fvc-opening is one of them, with $B'^0 = -0.5$ years. All the other frames find the departure first, or the two at once.
:::

::: answer exr:fvc-polar
(a) The two norms differ by $4\,A \cdot B$. (b) The matrix keeps the norms of $A + B$ and $A - B$. (c) $(-15 - 9)/4 = -6$.
:::

::: solution exr:fvc-polar
(a) The scalar product is linear in each factor and symmetric. So $(A + B) \cdot (A + B) = A \cdot A + 2\,A \cdot B + B \cdot B$, and $(A - B) \cdot (A - B) = A \cdot A - 2\,A \cdot B + B \cdot B$. Their difference is $4\,A \cdot B$. (b) Let a matrix $\Lambda$ keep the norm of every four-vector. The matrix is linear, so it takes $A + B$ to $\Lambda A + \Lambda B$ and $A - B$ to $\Lambda A - \Lambda B$. The norms of these two are those of $A + B$ and $A - B$. By (a), the scalar product of $\Lambda A$ and $\Lambda B$ is that of $A$ and $B$. (c) $A + B = (7, 8, 0, 0)$, with the norm $49 - 64 = -15$. $A - B = (3, 0, 0, 0)$, with the norm 9. Then $(-15 - 9)/4 = -6$, the $A \cdot B$ of @ex:fvc-three-arrows.
:::

::: answer exr:fvc-orthogonal
(a) In the frame in which the timelike four-vector has no space components, the other one has $B^0 = 0$. (b) No. (c) $L_1 \cdot L_2$ is zero only when the two point along one ray.
:::

::: hint exr:fvc-orthogonal
Work in the frame in which the timelike four-vector has no space components, and say why that frame exists. For (c), write each lightlike four-vector as $a\,(1, \mathbf{n})$, with $\mathbf{n}$ an arrow of length 1 in space.
:::

::: solution exr:fvc-orthogonal
(a) Let $T$ be timelike, so that the size of its space part is less than $|T^0|$. A frame that moves at the velocity $c\,(T^1, T^2, T^3)/T^0$, whose speed is below $c$, sees the space components of $T$ vanish. This is the frame of @sec:std-interval in which a timelike pair of events happens at one place. In it, $T = (T^0, 0, 0, 0)$ with $T^0 \neq 0$, and $T \cdot B = T^0 B^0$. If $T \cdot B = 0$, then $B^0 = 0$ and $B \cdot B = -(B^1)^2 - (B^2)^2 - (B^3)^2$. This is negative unless $B$ is zero. The norm is the same in every frame, so $B$ is spacelike in all of them. (b) No. By (a), a four-vector orthogonal to a timelike one is spacelike or zero, never timelike. (c) For a lightlike four-vector the size of the space part equals $|A^0|$. So $L_1 = a\,(1, \mathbf{n}_1)$ and $L_2 = b\,(1, \mathbf{n}_2)$, with $a$ and $b$ not zero and $\mathbf{n}_1$, $\mathbf{n}_2$ of length 1. Then $L_1 \cdot L_2 = ab\,(1 - \mathbf{n}_1 \cdot \mathbf{n}_2)$. The dot product of two arrows of length 1 is at most 1, and it is 1 only when they point the same way. So $L_1 \cdot L_2 = 0$ only when $\mathbf{n}_1 = \mathbf{n}_2$, and then $L_2 = (b/a)\,L_1$. Two rays of light that leave one event in opposite directions are not orthogonal: $(1, 1, 0, 0) \cdot (1, -1, 0, 0) = 1 + 1 = 2$.
:::

::: answer exr:fvc-gps
(a) $8.35 \times 10^{-11}$, or \qty{7.2}{\micro s} a day. (b) \qty{3.2e-7}{m/s}. The time component, through the rate of the clock.
:::

::: solution exr:fvc-gps
(a) With $2c^2 = \qty{1.79751e17}{m^2/s^2}$, $u^2/2c^2 = 3874^2/(1.79751 \times 10^{17}) = 8.349 \times 10^{-11}$. $U^0 = \gamma_u c$ exceeds $c$ by this fraction. In a day of \qty{86400}{s} the clock of the satellite falls behind by $8.349 \times 10^{-11} \times 86\,400 = \qty{7.214e-6}{s}$, the \qty{7.2}{\micro s} of @sec:twn-clocks-flown. (b) The space part is $\gamma_u u$, which exceeds $u$ by $8.349 \times 10^{-11} \times 3874 = \qty{3.2e-7}{m/s}$, a third of a micrometre per second. The orbit follows Newton's laws to far better than that. The time component matters, since a lag of \qty{7.2}{\micro s} a day would move a position found with the signals by $c \times \qty{7.2e-6}{s}$, about \qty{2}{km}, each day.
:::

::: answer exr:fvc-probe-across
(a) $(\tfrac{5}{3}c, 0, \tfrac{4}{3}c, 0)$. (b) $(2.083c, 1.25c, 1.333c, 0)$. (c) $(0.6c, 0.64c, 0)$, the speed $0.877c$, and $\gamma_u = 2.083$.
:::

::: solution exr:fvc-probe-across
(a) In the frame of the rocket the probe moves at $0.8c$ along $y$, with $\gamma_{u'} = 5/3$. By @eq:fvc-u-components, $U' = \tfrac{5}{3}\,(c, 0, 0.8c, 0) = (\tfrac{5}{3}c, 0, \tfrac{4}{3}c, 0)$. (b) The boost back at $-0.6$ has $\gamma = 1.25$ and $\beta\gamma = 0.75$. It gives $U^0 = 1.25 \times \tfrac{5}{3}c = 2.083c$ and $U^1 = 0.75 \times \tfrac{5}{3}c = 1.25c$. The $y$ component stays $U^2 = 1.333c$. (c) The velocity is $c$ times each space component over $U^0$: $u_x = 1.25/2.083\,c = 0.6c$ and $u_y = 1.333/2.083\,c = 0.64c$. The speed is $\sqrt{0.36 + 0.4096}\,c = \sqrt{0.7696}\,c = 0.877c$. Its Lorentz factor is $1/\sqrt{1 - 0.7696} = 1/0.48 = 2.083$, which is $U^0/c$. @eq:fvc-gamma-product with $u'_x = 0$ gives $1.25 \times \tfrac{5}{3} = 2.083$ too. In units of $c^2$ the norm is $\tfrac{625}{144} - \tfrac{225}{144} - \tfrac{256}{144} = 1$.
:::

::: answer exr:fvc-acceleration
(a) $2\,U \cdot a = 0$. (b) $a^0 = 0$; $a$ is spacelike or zero. (c) \qty{1.10e19}{m/s^2}, or $1.1 \times 10^{18}\,g$.
:::

::: hint exr:fvc-acceleration
In (a) the product rule works for the scalar product, since $\eta_{\mu\nu}$ is constant. In (c), $\gamma_u$ is constant because the speed is, so $dU^i/d\tau = \gamma_u\,dU^i/dt$.
:::

::: solution exr:fvc-acceleration
(a) $U \cdot U = \eta_{\mu\nu} U^\mu U^\nu$, and the entries of $\eta_{\mu\nu}$ are constants. By the product rule, $d(U \cdot U)/d\tau = a \cdot U + U \cdot a = 2\,U \cdot a$. The left side is the derivative of the constant $c^2$, which is zero. So $U \cdot a = 0$. (b) In a frame in which the body is at rest at one moment, $U = (c, 0, 0, 0)$ at that moment. Then $U \cdot a = c\,a^0 = 0$, so $a^0 = 0$. By (a) of @exr:fvc-orthogonal, $a$ is orthogonal to the timelike $U$, so it is spacelike or zero. (c) The speed does not change, so $\gamma_u$ is constant and $a^0 = c\,d\gamma_u/d\tau = 0$. For the space part, $U^i = \gamma_u u_i$, and $d/d\tau = \gamma_u\,d/dt$. So the space part of $a$ is $\gamma_u^2$ times the acceleration $d\mathbf{u}/dt$, which points to the centre with the size $u^2/r$. Its size is $\gamma_u^2 u^2/r = (\gamma_u^2 - 1)\,c^2/r = 859.25 \times (2.998 \times 10^8)^2/7.0 = \qty{1.10e19}{m/s^2}$. Divided by $g = \qty{9.81}{m/s^2}$, this is $1.1 \times 10^{18}\,g$. It is the acceleration of about $10^{18}\,g$ that the muons feel in their own frame, as @sec:tdl-storage-ring said.
:::

::: answer exr:fvc-electron-energy
$E = \qty{1.511}{MeV}$, $pc = \qty{1.422}{MeV}$, $\gamma = 2.957$ and $u = 0.9411c$.
:::

::: solution exr:fvc-electron-energy
The energy is the rest energy plus the kinetic energy, $E = 0.511 + 1.000 = \qty{1.511}{MeV}$. By @eq:fvc-energy-momentum, $pc = \sqrt{1.511^2 - 0.511^2} = \sqrt{2.283121 - 0.261121} = \sqrt{2.022} = \qty{1.422}{MeV}$, so $p = \qty{1.422}{MeV}/c$. The Lorentz factor is $E/mc^2 = 1.511/0.511 = 2.957$. The speed is $\beta = pc/E = 1.422/1.511 = 0.9411$. With $\tfrac{1}{2}mu^2 = \qty{1}{MeV}$, Newton would give $u = \sqrt{2/0.511}\,c = 1.98c$.
:::

::: answer exr:fvc-boost-momentum
(a) $E' = \qty{1016.47}{MeV}$, $p'c = \qty{-390.95}{MeV}$. (b) \qty{938.28}{MeV}. (c) $-0.3846c$.
:::

::: solution exr:fvc-boost-momentum
(a) At $0.8c$, $\gamma = 5/3$. The boost of @eq:fvc-boost acts on $(E/c, p)$ as on $(ct, x)$. So $E' = \tfrac{5}{3}(1172.84 - 0.8 \times 703.70) = \tfrac{5}{3} \times 609.88 = \qty{1016.47}{MeV}$ and $p'c = \tfrac{5}{3}(703.70 - 0.8 \times 1172.84) = \tfrac{5}{3} \times (-234.57) = \qty{-390.95}{MeV}$. (b) $1016.47^2 - 390.95^2 = 1\,033\,211 - 152\,842 = 880\,369$, whose root is \qty{938.28}{MeV}, the rest energy \qty{938.272}{MeV} to the rounding of the components. (c) The velocity is $p'c^2/E'$, so $\beta' = -390.95/1016.47 = -0.3846$. In @eq:lrt-add put $u' = 0.6c$ and $v = -0.8c$, the velocity of $S$ in the new frame. It gives $(0.6 - 0.8)/(1 - 0.48) = -0.2/0.52 = -0.3846$, the same.
:::

::: answer exr:fvc-photon-pair
Before, the norm is 0. After, it is at least $(2m_\mathrm{e}c)^2 > 0$. The norm is an invariant and the four-momentum is conserved, so the two cannot be equal.
:::

::: solution exr:fvc-photon-pair
The photon has no mass, so the norm of its four-momentum is zero (@sec:fvc-four-momentum). Look at the pair in the frame in which its total momentum is zero. There each particle has at least its rest energy, so the total energy is at least $2m_\mathrm{e}c^2$ and the norm of the sum is at least $(2m_\mathrm{e}c)^2$. The norm is the same in every frame. If the four-momentum were conserved, the norm before would equal the norm after, and $0 \neq (2m_\mathrm{e}c)^2$. Near a nucleus the nucleus takes up some momentum, so the photon and the nucleus together can have the norm the pair needs.
:::

::: answer exr:fvc-energy-every-frame
(a) $\Delta P'^0 = -\gamma\beta\,\Delta P^1 = 0$, so $\Delta P^1 = 0$. (b) The same with boosts along $y$ and $z$.
:::

::: hint exr:fvc-energy-every-frame
Write the time line of the boost for the difference $\Delta P$ between after and before.
:::

::: solution exr:fvc-energy-every-frame
(a) Let $\Delta P^\mu$ be the sum of the four-momenta after minus the sum before. Energy is conserved in $S$, so $\Delta P^0 = 0$. In $S'$, which moves at $\beta c$ along $x$, the time line of @eq:fvc-boost gives $\Delta P'^0 = \gamma\,(\Delta P^0 - \beta\,\Delta P^1) = -\gamma\beta\,\Delta P^1$. Energy is conserved in $S'$ as well, so $\Delta P'^0 = 0$. Since $\gamma\beta \neq 0$, $\Delta P^1 = 0$. (b) A boost along $y$ mixes the time component with the $y$ component in the same way, $\Delta P'^0 = \gamma\,(\Delta P^0 - \beta\,\Delta P^2)$. The same steps give $\Delta P^2 = 0$, and a boost along $z$ gives $\Delta P^3 = 0$. So energy conserved in every frame brings the conservation of momentum with it, as momentum brought energy in @der:fvc-conservation.
:::

::: answer exr:fvc-two-ships
$U_A \cdot U_B = 2.0833\,c^2$, so B moves at $0.8773c$ in the frame of A.
:::

::: solution exr:fvc-two-ships
At $0.8c$, $\gamma = 5/3$, and at $0.6c$, $\gamma = 1.25$. So $U_A = \tfrac{5}{3}(c, 0.8c, 0, 0)$ and $U_B = 1.25\,(c, 0, 0.6c, 0)$. The space parts are at right angles, so only the time components add to the product: $U_A \cdot U_B = \tfrac{5}{3} \times 1.25\,c^2 = 2.0833\,c^2$. By @eq:fvc-relative, $\gamma_\mathrm{rel} = 2.0833$, and $\beta_\mathrm{rel} = \sqrt{1 - 1/2.0833^2} = \sqrt{0.7696} = 0.8773$.
:::

::: answer exr:fvc-two-photons
(a) $45.9°$. (b) \qty{400}{MeV}.
:::

::: solution exr:fvc-two-photons
(a) Photons have no mass, and $p_1 c = E_1$, $p_2 c = E_2$. So @eq:fvc-pair-mass reads $(Mc^2)^2 = 2E_1E_2\,(1 - \cos\theta)$. Then $1 - \cos\theta = 134.977^2/(2 \times 100 \times 300) = 18\,218.8/60\,000 = 0.30365$, so $\cos\theta = 0.69635$ and $\theta = 45.9°$. (b) The energy is conserved, so the pion had $100 + 300 = \qty{400}{MeV}$.
:::

::: answer exr:fvc-muon-track
(a) \qty{1.668}{m}. (b) \qty{7.67}{cm}. (c) $\gamma = 9.517$, $u = 0.99446c$.
:::

::: solution exr:fvc-muon-track
(a) By @eq:fvc-track, $r = p/(0.2998\,B) = 1/(0.2998 \times 2) = \qty{1.668}{m}$. (b) Solve $(r - s)^2 + (L/2)^2 = r^2$ for $s$: $s = r - \sqrt{r^2 - L^2/4} = 1.6678 - \sqrt{2.7815 - 0.25} = 1.6678 - 1.5911 = \qty{0.0767}{m}$. The first term of @eq:fvc-sagitta, $L^2/8r = \qty{0.0750}{m}$, is close to it. (c) $p/mc = 1000/105.66 = 9.4643$, so $\gamma = \sqrt{1 + 9.4643^2} = 9.5170$ and $\beta = 9.4643/9.5170 = 0.99446$.
:::

::: answer exr:fvc-beam-sagitta
(a) \qty{47.09}{m}. (b) \qty{0.66}{mm}. (c) About $\qty{16}{GeV}/c$.
:::

::: solution exr:fvc-beam-sagitta
(a) By @eq:fvc-track, $r = 24/(0.2998 \times 1.7) = 24/0.50966 = \qty{47.09}{m}$. (b) Over the chord $L = \qty{2}{m}$, $s = L^2/8r = 4/(8 \times 47.09) = \qty{0.01062}{m}$. The print is $2/0.125 = 16$ times smaller, so the sagitta on it is $10.62/16 = \qty{0.66}{mm}$. (c) A sagitta of \qty{1}{mm} on the print is \qty{16}{mm} in the chamber. By @eq:fvc-sagitta, $r = 4/(8 \times 0.016) + 0.008 = \qty{31.26}{m}$, and $p = 0.2998 \times 1.7 \times 31.26 = \qty{15.9}{GeV}/c$.
:::
