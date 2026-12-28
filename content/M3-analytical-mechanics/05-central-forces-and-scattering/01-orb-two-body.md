---
title: Two bodies become one
---

A planet and its star, the Earth and the Moon, a proton and an electron: each is a pair of bodies that pull on each other along the line between them. The force depends only on their distance. M1 reduced such a pair to one body with Newton's laws (@sec:two-bodies). This section does it with the Lagrangian. The reduction then comes out of the symmetries of Chapter 4. The shift of both bodies keeps the momentum of the pair, and the turn keeps the angular momentum of their relative motion.

## The Lagrangian of two bodies

Take two bodies of masses $m_1$ and $m_2$ at the places $\mathbf{r}_1$ and $\mathbf{r}_2$ (@fig:orb-two-body). Their potential energy $U$ depends only on their distance $r = |\mathbf{r}_2 - \mathbf{r}_1|$, so

$$ \mathcal{L} = \tfrac12 m_1\dot{\mathbf{r}}_1^2 + \tfrac12 m_2\dot{\mathbf{r}}_2^2 - U(|\mathbf{r}_2 - \mathbf{r}_1|) . $$ {#eq:orb-two-lagrangian}

The six coordinates of $\mathbf{r}_1$ and $\mathbf{r}_2$ are a poor choice, because $U$ ties all six together. Change to the centre of mass $\mathbf{R}$ and the relative place $\mathbf{r}$:

$$ \mathbf{R} = \frac{m_1\mathbf{r}_1 + m_2\mathbf{r}_2}{M} , \qquad \mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1 , \qquad M = m_1 + m_2 . $$ {#eq:orb-cm-coordinates}

These are six coordinates too. Solve for the old ones: $\mathbf{r}_1 = \mathbf{R} - (m_2/M)\,\mathbf{r}$ and $\mathbf{r}_2 = \mathbf{R} + (m_1/M)\,\mathbf{r}$, as in @eq:two-body-positions.

::: figure fig:orb-two-body {fig=m3-05-two-body width=1}
(a) Two bodies of masses $m_1$ and $m_2$. The centre of mass is at $\mathbf{R}$, on the line between them and nearer the heavier body, and $\mathbf{r}$ points from body 1 to body 2. (b) The Sun and Jupiter seen from above, to scale near the Sun. Their centre of mass, the barycentre, lies a little outside the Sun, and the Sun's centre goes round it at \qty{12.5}{m/s}.
:::

Put these into the kinetic energy. The cross terms $\pm(m_1 m_2/M)\,\dot{\mathbf{R}}\cdot\dot{\mathbf{r}}$ cancel, and

$$ \mathcal{L} = \tfrac12 M\dot{\mathbf{R}}^2 + \tfrac12\mu\dot{\mathbf{r}}^2 - U(r) , \qquad \mu = \frac{m_1 m_2}{m_1 + m_2} . $$ {#eq:orb-split}

The [[reduced-mass]] $\mu$ is the one of @eq:reduced-mass. It is less than both masses. When one body is much heavier, $\mu$ is close to the lighter mass: for the Earth and the Moon, with $m_\mathrm{M}/m_\mathrm{E} = 0.012300$ [@pitjeva2009], $\mu = m_\mathrm{M}/1.0123 = 0.98785\,m_\mathrm{M}$.

## The centre of mass drops out

The three coordinates of $\mathbf{R}$ are missing from @eq:orb-split; only their rates appear. So they are cyclic, and by @eq:noe-cyclic their momenta are constant:

$$ \mathbf{P} = \frac{\partial\mathcal{L}}{\partial\dot{\mathbf{R}}} = M\dot{\mathbf{R}} = \text{constant} . $$ {#eq:orb-cm-momentum}

This is the conservation of momentum of @sec:noe-translations: a shift of both bodies leaves $U$ unchanged. The centre of mass moves in a straight line at a steady speed. Choose the frame in which it is at rest. Then the term $\tfrac12 M\dot{\mathbf{R}}^2$ is a constant, and a constant in $\mathcal{L}$ changes no equation of motion. What is left is

$$ \mathcal{L} = \tfrac12\mu\dot{\mathbf{r}}^2 - U(r) , $$ {#eq:orb-one-body}

the Lagrangian of one body of mass $\mu$ at the place $\mathbf{r}$, pulled towards a fixed centre. The two-body problem has become a one-body problem. Solve it for $\mathbf{r}(t)$, and @eq:two-body-positions gives both bodies. Each body moves on a copy of the orbit of $\mathbf{r}$, shrunk by $m_2/M$ or $m_1/M$, on opposite sides of the centre of mass.

The body of mass $\mu$ is not a real body, and nothing sits at the centre of the force. It is a way to write the motion of the line from body 1 to body 2.

## The motion stays in a plane

The potential energy $U(r)$ does not change when $\mathbf{r}$ turns about any axis through the origin. By @sec:noe-rotations, each such turn keeps one part of the angular momentum, so all of

$$ \boldsymbol{\ell} = \mathbf{r}\times\mu\dot{\mathbf{r}} $$ {#eq:orb-ell-vector}

is constant. The place $\mathbf{r}$ and the velocity $\dot{\mathbf{r}}$ are always at right angles to the fixed vector $\boldsymbol{\ell}$, so the motion stays in the plane through the origin at right angles to $\boldsymbol{\ell}$. If $\boldsymbol{\ell} = 0$, the body moves along a line through the centre. In both cases two coordinates are enough.

In the plane of the motion, use the polar coordinates $r$ and $\phi$:

$$ \mathcal{L} = \tfrac12\mu\left(\dot r^2 + r^2\dot\phi^2\right) - U(r) . $$ {#eq:orb-polar-lagrangian}

This is the Lagrangian of @ex:lag-polar, with $\mu$ in the place of $m$. Two quantities are kept:

- The angle $\phi$ is cyclic, so its momentum is constant:
  $$ \ell = \frac{\partial\mathcal{L}}{\partial\dot\phi} = \mu r^2\dot\phi . $$ {#eq:orb-ell}
  This is the length of $\boldsymbol{\ell}$. It gives Kepler's law of equal areas: the line from the centre sweeps area at the rate $\tfrac12 r^2\dot\phi = \ell/(2\mu)$.
- The time is missing from $\mathcal{L}$, and the constraints do not move, so by @sec:noe-energy the energy is kept:
  $$ E = \tfrac12\mu\left(\dot r^2 + r^2\dot\phi^2\right) + U(r) . $$ {#eq:orb-energy}

The count works out. The two bodies have six coordinates. The momentum $\mathbf{P}$ fixes three of them. The direction of $\boldsymbol{\ell}$ fixes two more by putting the motion in a plane. Then $\ell$ and $E$ are two constants for the two coordinates $r$ and $\phi$ that remain. The next section uses $\ell$ and $E$ to solve the motion.

::: example ex:orb-sun-jupiter (The Sun and Jupiter)
*Problem.* Treat the Sun and Jupiter as a pair with no other bodies, on a circular orbit of radius $a = \qty{5.2029}{au}$ [@standish1992]. The mass of the Sun is 1047.35 times that of Jupiter [@jplplanphys2026]. Find the reduced mass, the place of the centre of mass, the speed of the Sun round it, and the period.

*Solution.* With $q = m_\mathrm{J}/M_\odot = 1/1047.35$, the reduced mass is $\mu = m_\mathrm{J}/(1 + q) = 0.99905\,m_\mathrm{J}$. The centre of mass lies on the line between them at the distance

$$ d_\odot = \frac{m_\mathrm{J}}{M}\,a = \frac{a}{1048.35} = \qty{7.42e8}{m} $$

from the Sun's centre, 1.07 times the radius of the Sun, \const{R_sun}. On a circular orbit the relative motion has the speed $v$ with $\mu v^2/a = GM_\odot m_\mathrm{J}/a^2$, so

$$ v^2 = \frac{G(M_\odot + m_\mathrm{J})}{a} = \frac{\const{GM_sun}\,(1 + q)}{a} , \qquad v = \qty{13.06}{km/s} . $$

The Sun moves on a circle of radius $d_\odot$, the fraction $m_\mathrm{J}/M$ of the relative orbit, at the speed $v/1048.35 = \qty{12.5}{m/s}$. The period is $2\pi a/v = \qty{3.74e8}{s} = \qty{11.9}{yr}$.

*Check.* The two bodies pull on each other equally hard, but the lighter one does almost all the moving: Jupiter goes round at $v\,M_\odot/M = \qty{13.05}{km/s}$, a thousand times faster than the Sun. A star that wobbles at about \qty{10}{m/s} with a period of years is what astronomers look for in the light of other stars, to find planets like Jupiter.
:::

The barycentre of the Sun and Jupiter lies outside the Sun (@fig:orb-two-body b). The Earth and the Moon have theirs inside the Earth, at \qty{4671}{km} from its centre (@sec:barycentre).

::: check chk:orb-two-body
1. Find the reduced mass of two equal masses $m$. Where is their centre of mass, and how large are their orbits compared with the orbit of $\mathbf{r}$?
2. Show that in the frame of the centre of mass the total angular momentum of the two bodies, $m_1\mathbf{r}_1'\times\dot{\mathbf{r}}_1' + m_2\mathbf{r}_2'\times\dot{\mathbf{r}}_2'$, is $\boldsymbol{\ell}$ of @eq:orb-ell-vector.
3. Two charged balls are far apart in space, one fixed to a heavy frame. Can you use the reduced mass for the other one? Which mass do you use?
4. A body moves under a force that pulls towards the $z$ axis and depends only on the distance from it. Which of $\mathbf{P}$, $\boldsymbol{\ell}$ and $E$ are kept, and does the motion stay in a plane?
:::
