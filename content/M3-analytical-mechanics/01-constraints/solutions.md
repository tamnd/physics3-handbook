---
title: Solutions
---

## Check yourself

::: answer chk:cns-ready
1. The distance is $\sqrt{0.12^2 + 0.16^2} = \qty{0.20}{m}$. The angle from the downward vertical has the tangent $0.12/0.16 = 0.75$, so it is $36.9^\circ$, toward $+x$.
2. The angle grows at a steady rate, so $\ddot\theta = 0$ and only the part $-r\dot\theta^2$ along $\hat{\mathbf{r}}$ is left. Its size is $0.20 \times 3.0^2 = \qty{1.8}{m/s^2}$, toward the centre.
3. By @eq:atwood-a, $a = (0.5/2.5)\,g = \qty{1.96}{m/s^2}$. The tension is $m_1(g + a) = \qty{11.8}{N}$.
4. $\dot x = R\cos\theta\,\dot\theta = 0.20 \times 0.866 \times 2.0 = \qty{0.346}{m/s}$.
5. $v_\mathrm{cm} = \omega R = \qty{0.60}{m/s}$. Ten turns carry the centre ten rims along, $10 \times 2\pi \times \qty{0.30}{m} = \qty{18.8}{m}$.
:::

::: answer chk:cns-count
1. One, the angle round the hoop. Waving the hoop does not change the count. Your hand fixes where the hoop is at each instant, so the hoop is a constraint that moves, and the place of the bead on it is still the only free number.
2. Six coordinates on the table and two rods: $6 - 2 = 4$. For example, the place of the middle ball and the angles of the two rods.
3. Nine coordinates and three fixed distances: six, as for any rigid body whose points do not lie on one line.
4. Each blade by itself has three on the table, two for its place and one for its heading. The pin holds one point of each blade together, which is two equations: $6 - 2 = 4$. They are the place and heading of one blade, and the angle by which the scissors are open.
:::

::: answer chk:cns-coordinates
1. On the wire, $y = x^2/(2a)$, so $\dot y = x\dot x/a$. Then $K = \tfrac12 m(\dot x^2 + \dot y^2) = \tfrac12 m(1 + x^2/a^2)\,\dot x^2$.
2. The bob of a spherical pendulum can be anywhere on a sphere, so its configuration space is a sphere. Two beads that pass through each other have one angle each, and the configuration space is a torus, as for the double pendulum.
3. With $\theta_1 = \theta_2 = \theta$, @eq:cns-double-pendulum-k becomes $\tfrac12 m_1 l_1^2\dot\theta^2 + \tfrac12 m_2 (l_1^2 + l_2^2 + 2l_1 l_2)\dot\theta^2$. The second bob then moves on a circle of radius $l_1 + l_2$, and its part is $\tfrac12 m_2 (l_1 + l_2)^2\dot\theta^2$, as it should be.
4. At the bottom, where it is lowest and its energy is all kinetic. There $R\dot\theta^2 = 4g$, so $v = \sqrt{4gR} = \qty{2.80}{m/s}$.
:::

::: answer chk:cns-holonomic
1. The bead on a fixed wire, the rod and the pulled pendulum are holonomic. The pulled pendulum has $x^2 + y^2 = l(t)^2$. The ball on a table is holonomic while it touches, $z = r$; it is a constraint that can let go.
2. Only the pendulum whose string is pulled up. Its length is a given function of time.
3. The string pulls up on each mass with the same force, and the two masses move by equal distances in opposite directions. With a heavy pulley the tensions on the two sides differ, and the work of the string on the masses no longer cancels. The difference goes into the kinetic energy of the turning pulley. The energy is still constant if you add $\tfrac12 I\omega^2$ for the pulley.
4. An inequality: the bowl can push the ball but not pull it. It matters when the ball moves fast enough on the upper part of the bowl that the push would have to become negative. Then the ball leaves the surface.
:::

::: answer chk:cns-rolling
1. $22/(2\pi \times 0.35) = 10.0$ turns. On a straight line the turns depend only on the distance, because the wheel is a holonomic system.
2. No. The turns of the coin are the length of its path divided by $2\pi R$, and paths with the same ends can have different lengths.
3. The coordinates are the place $(x, y)$ of the blade and its heading $\psi$. The constraint is @eq:cns-no-sideslip, $\dot x\sin\psi - \dot y\cos\psi = 0$. The skate has two independent velocities: it can glide along the blade and it can turn.
4. The constraint $a\,\dot x + b\,\dot y = 0$ is the differential equation $\mathrm{d}y/\mathrm{d}x = -a/b$. Through each point passes one solution curve, and the curves are the level lines of some function $g(x, y)$ (math3:N4). So the constraint is $g(x, y) = \text{const}$, which is holonomic.
:::

## Exercises

::: answer exr:cns-count-systems
(a) 1. (b) 2. (c) 3. (d) 5. (e) 3.
:::

::: solution exr:cns-count-systems
(a) The helix is a curve in space: two equations remove two of the three coordinates, $3 - 2 = 1$. (b) The sphere is one equation, $3 - 1 = 2$. (c) Two ends on the table, four coordinates, and one fixed length: $4 - 1 = 3$, two for the place and one for the heading. (d) $6 - 1 = 5$, as for the dumbbell of @sec:cns-degrees-of-freedom. (e) Three bobs in a plane need six coordinates, and three rods fix three distances: $6 - 3 = 3$, the three angles.
:::

::: answer exr:cns-molecule
(a) 5. (b) 6. (c) Four for carbon dioxide and three for water.
:::

::: solution exr:cns-molecule
(a) A rigid body has six degrees of freedom, three for its place and three for its turns. For atoms on one line, a turn about that line moves no atom, so it does not count: $6 - 1 = 5$. (b) The atoms of water are not on one line, so all six count. (c) Of the nine, the rigid motions take five for carbon dioxide and six for water. That leaves $9 - 5 = 4$ and $9 - 6 = 3$ motions that change the shape.
:::

::: answer exr:cns-linkage
(a) 1. (b) 2.
:::

::: solution exr:cns-linkage
(a) The moving joints A and B need four coordinates in the plane. The rods OA, AB and BC fix three distances: $4 - 3 = 1$. (b) The joints A, B and D need six coordinates, and the four rods OA, AB, BD and DC fix four distances: $6 - 4 = 2$. (c) With one degree of freedom, one angle fixes the whole linkage. A single motor that turns the crank OA then drives every point on a path set by the design.
:::

::: answer exr:cns-helix
(a) $K = \tfrac12 m(\rho^2 + c^2)\dot\phi^2$ and $U = mgc\phi$. (b) $\ddot z = -g/(1 + 4\pi^2) = -\qty{0.242}{m/s^2}$. (c) The same.
:::

::: solution exr:cns-helix
(a) The velocity is $(-\rho\sin\phi\,\dot\phi, \rho\cos\phi\,\dot\phi, c\dot\phi)$, and its square is $(\rho^2 + c^2)\dot\phi^2$. The height is $z = c\phi$, so $U = mgc\phi$. (b) The time derivative of $K + U$ is $m(\rho^2 + c^2)\dot\phi\ddot\phi + mgc\dot\phi = 0$. So $\ddot\phi = -gc/(\rho^2 + c^2)$ and $\ddot z = c\ddot\phi = -gc^2/(\rho^2 + c^2)$. The rise per radian is $c = 5.0/(2\pi) = 0.796$, in centimetres. Then $c/\rho = 1/(2\pi)$, and $c^2/(\rho^2 + c^2) = 1/(1 + 4\pi^2) = 0.0247$. (c) The wire climbs at the angle $\alpha$ with $\tan\alpha = c/\rho = 0.159$, or $9.04^\circ$. A block on such a slope has the acceleration $g\sin\alpha$ along it, and the downward part is $g\sin^2\alpha = g\tan^2\alpha/(1 + \tan^2\alpha)$. That is the same value: the helix is a slope wound round a cylinder.
:::

::: answer exr:cns-cone
(a) See the solution. (b) $L_z = mr^2\sin^2\alpha\,\dot\phi$ stays constant, and it keeps the bead away from the tip unless $L_z = 0$.
:::

::: solution exr:cns-cone
(a) The bead is at the distance $r\sin\alpha$ from the axis and at the height $r\cos\alpha$ above the tip. Its position is $(r\sin\alpha\cos\phi, r\sin\alpha\sin\phi, r\cos\alpha)$. The square of its velocity is $\dot r^2 + r^2\sin^2\alpha\,\dot\phi^2$, and $U = mgr\cos\alpha$. (b) With no torque about the axis, the angular momentum about the axis is constant: $L_z = m(r\sin\alpha)^2\dot\phi$. Its part of the kinetic energy is $L_z^2/(2mr^2\sin^2\alpha)$, which grows without limit as $r$ falls to zero. The energy is fixed, so the bead turns back at a smallest $r$ above zero.
:::

::: answer exr:cns-config-paths
(a) A: small swings of both rods. B: both rods swing together, the lower one further. C: the lower rod goes over the top. (b) C. (c) B.
:::

::: solution exr:cns-config-paths
(a) Path A stays near the centre, so both angles stay small. Its loop shows that the two angles do not keep a fixed ratio. Path B is a straight line through the centre, with $\theta_2 = \sqrt2\,\theta_1$: the rods swing to the same side at each instant. Path C reaches the top edge, where $\theta_2 = \pi$ and the lower rod points straight up. (b) Path C leaves through the edge $\theta_2 = \pi$ and comes back at $\theta_2 = -\pi$. These are the same position, so the lower rod has passed over the top and made a full turn. (c) Path B: on a straight line through the centre the ratio $\theta_2/\theta_1$ is fixed. For equal bobs and rods, the slow mode has the ratio $\sqrt2$.
:::

::: answer exr:cns-sliding-support
(a) 2, for example $x$ and $\theta$. (c) $p = (M + m)\dot x + ml\cos\theta\,\dot\theta$, the horizontal momentum.
:::

::: hint exr:cns-sliding-support
Write the bob at $(x + l\sin\theta, -l\cos\theta)$ and differentiate. For (c), ask which outside forces act along the rail.
:::

::: answer exr:cns-predict-check
(a) \qty{1.98}{m/s} and \qty{2.80}{m/s}. (b) \qty{0.196}{N} and \qty{0.491}{N}, both toward the centre. (c) \qty{0.133}{m}.
:::

::: solution exr:cns-predict-check
(a) With $\theta$ from the bottom, the constancy of $K + U$ gives $v^2 = 2gR(1 + \cos\theta)$. At the side $v^2 = 2gR$, so $v = \qty{1.98}{m/s}$. At the bottom $v^2 = 4gR$, so $v = \qty{2.80}{m/s}$. (b) From @sec:cns-generalized-coordinates, $F_\mathrm{N} = mg(2 + 3\cos\theta)$, toward the centre when it is positive. At the side it is $2mg = \qty{0.196}{N}$, and at the bottom $5mg = \qty{0.491}{N}$. (c) The push is zero where $\cos\theta = -2/3$, at the height $2R/3 = \qty{0.133}{m}$ above the centre.
:::

::: answer exr:cns-atwood-unequal
(a) \qty{1.09}{m/s^2}, upward. (b) \qty{1.04}{m/s}. (c) \qty{21.8}{N}.
:::

::: solution exr:cns-atwood-unequal
(a) With $y$ the height of the lighter mass $m_1$, the heavier mass is at $-y$ plus a constant. Then $K = \tfrac12(m_1 + m_2)\dot y^2$ and $U = (m_1 - m_2)gy$. The time derivative of $K + U$ is zero, so $\ddot y = (m_2 - m_1)g/(m_1 + m_2) = (0.5/4.5)\,g = \qty{1.09}{m/s^2}$. (b) The energy gives $\tfrac12 (4.5) v^2 = (0.5)(9.81)(0.50)$. So $v^2 = 2(0.5)(9.81)(0.50)/4.5 = 1.090$, and $v = \qty{1.04}{m/s}$. (c) For the lighter mass, $F_\mathrm{T} - m_1 g = m_1\ddot y$, so $F_\mathrm{T} = 2.0 \times (9.81 + 1.090) = \qty{21.8}{N}$.
:::

::: answer exr:cns-classify
(a) Holonomic, no time, does not let go. (b) Holonomic, with time. (c) Holonomic, no time, can let go. (d) Nonholonomic. (e) Holonomic.
:::

::: solution exr:cns-classify
(a) The wire gives two equations among the coordinates, fixed in time, and a threaded bead cannot leave it. (b) The rod gives $x^2 + (y - h(t))^2 = l^2$, with the height $h(t)$ of the pivot set by the motor. (c) The bowl gives an inequality: the marble stays on the surface or above it. (d) The skate obeys @eq:cns-no-sideslip, a constraint on velocities that no equation among the coordinates replaces. (e) On a straight line, rolling gives $x = R\phi$ plus a constant, as for the wheel of @sec:cns-rolling. Neither (d) nor (e) contains the time, and both fail if the blade or the can slips.
:::

::: answer exr:cns-dome-ice
(a) \qty{0.333}{m}. (b) \qty{1.81}{m/s}, along the dome, $48.2^\circ$ below the horizontal.
:::

::: solution exr:cns-dome-ice
(a) As in @sec:cns-holonomic, the block leaves where $\cos\theta = 2/3$, with $\theta$ measured from the top. That is at the height $2R/3 = \qty{0.333}{m}$. (b) It has fallen $R/3$, so $v^2 = 2gR/3 = 3.27$ in square metres per square second, and $v = \qty{1.81}{m/s}$. It moves along the tangent of the dome, which makes the angle $\theta = 48.2^\circ$ with the horizontal.
:::

::: answer exr:cns-ladder
(a) 1, the angle $\theta$. (b) and (c): see the hint.
:::

::: hint exr:cns-ladder
The top is at $(0, l\cos\theta)$ and the foot at $(l\sin\theta, 0)$, so the centre moves on a circle of radius $l/2$. Add the kinetic energy of the centre and that of the turn, with $I = ml^2/12$. For (c), the wall gives the only horizontal force, so its push is $m\ddot x_\mathrm{cm}$. Find $\dot\theta^2$ and $\ddot\theta$ from the energy, and ask when $\ddot x_\mathrm{cm}$ turns negative.
:::

::: answer exr:cns-coin-circle
(a) 6.67 turns. (b) $240^\circ$ round the rim from the top. (c) A multiple of \qty{1.2}{cm}, for example \qty{7.2}{cm} or \qty{8.4}{cm}.
:::

::: solution exr:cns-coin-circle
(a) The rim rolls along the whole path, so the turns are the length of the path over the rim: $80/12 = 6.67$. (b) The mark has gone two thirds of a turn past the top, $240^\circ$ round the rim. (c) The turns are a whole number when the radius of the circle is a whole multiple of \qty{12}{mm}.
:::

::: answer exr:cns-parking
(b) \qty{0.341}{m} sideways and \qty{2.59}{m} backward.
:::

::: solution exr:cns-parking
(a) On an arc of radius $\rho$ that turns by $\alpha$, the axle moves $\rho\sin\alpha$ along the first heading and $\rho(1 - \cos\alpha)$ across it. The second arc turns back by $\alpha$. It is the first arc turned through half a turn, so it adds the same two shifts in the same directions. The heading ends where it began. (b) $10 \times (1 - 0.9659) = \qty{0.341}{m}$ and $10 \times 0.2588 = \qty{2.59}{m}$. (c) The axle never moved sideways relative to the car, but the car changed its heading between the moves. A velocity constraint limits the directions of motion at each place, not the places that the car can reach.
:::
