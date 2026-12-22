---
title: The shell theorem
---

An apple lies on the ground. The soil below it is a few centimetres away, and the far side of the Earth is two radii away, with a radius of \const{R_E_mean}. Each part of the Earth pulls the apple. Yet the Moon test used one distance only, the distance from the centre of the Earth, as if all its mass were there. This section shows that this is correct for a ball whose density depends only on the distance from its centre. Newton proved it in the [Principia]{.idx} [@newton1999, Book 1, Propositions 70 to 76], and it took him years to find the proof.

## The field of a thin shell

Take a thin spherical shell of radius $R$ and mass $M$, with the mass spread uniformly over its surface. The mass per unit area is $M/(4\pi R^2)$. We want the field at a point P at the distance $r$ from the centre O. By symmetry the field at P points along the line OP. For each small piece of the shell there is a piece in the mirror position across the line OP, and the parts of their pulls across the line cancel.

To add the pulls, cut the shell into rings around the line OP, as in @fig:shell-ring-slicing. Why rings? All the points of one ring are at the same distance $s$ from P. So a whole ring is as easy to add as one point.

::: figure fig:shell-ring-slicing {fig=m1-11-shell-ring-slicing width=0.85}
A thin shell of radius $R$ cut into rings around the line from its centre O to the point P. The ring at the angle $\theta$ has the radius $R\sin\theta$ and the width $R\,\mathrm{d}\theta$. Each point of the ring is at the distance $s$ from P, and the line to it makes the angle $\alpha$ with the line PO.
:::

::: derivation der:shell-theorem (The field of a thin uniform shell)
*Assumptions.* The shell is thin, its mass $M$ is spread uniformly over the sphere of radius $R$, and P is not on the shell, so $r \ne R$. Each small piece of the shell pulls as a point mass, by @eq:gravitation.

*The ring.* The ring at the angle $\theta$ from the line OP has the radius $R\sin\theta$ and the width $R\,\mathrm{d}\theta$. Its area is $2\pi R\sin\theta \cdot R\,\mathrm{d}\theta$, so its mass is
$$ \mathrm{d}M = \frac{M}{4\pi R^2}\, 2\pi R^2 \sin\theta\,\mathrm{d}\theta = \frac{M}{2}\sin\theta\,\mathrm{d}\theta . $$
By the law of cosines in the triangle O, P and a point of the ring,
$$ s^2 = R^2 + r^2 - 2Rr\cos\theta . $$ {#eq:shell-cosine}

*The pull of one ring.* Each piece of the ring pulls P toward itself with the field $G\,\mathrm{d}m/s^2$. The parts across the line OP cancel around the ring. The part along PO is the field times $\cos\alpha$, where $\alpha$ is the angle at P between the line to the piece and the line PO. From the triangle, $s\cos\alpha = r - R\cos\theta$. So the ring gives the field toward O
$$ \mathrm{d}g = \frac{G\,\mathrm{d}M}{s^2}\cos\alpha = \frac{G M}{2}\,\frac{(r - R\cos\theta)\sin\theta\,\mathrm{d}\theta}{s^3} . $$

*The change of variable.* Use $s$ in place of $\theta$. The derivative of @eq:shell-cosine gives $2s\,\mathrm{d}s = 2Rr\sin\theta\,\mathrm{d}\theta$, so $\sin\theta\,\mathrm{d}\theta = s\,\mathrm{d}s/(Rr)$. The same equation gives $R\cos\theta = (R^2 + r^2 - s^2)/(2r)$, so $r - R\cos\theta = (r^2 - R^2 + s^2)/(2r)$. Put both into $\mathrm{d}g$:
$$ \mathrm{d}g = \frac{GM}{2}\,\frac{r^2 - R^2 + s^2}{2r}\,\frac{s\,\mathrm{d}s}{Rr\,s^3} = \frac{GM}{4Rr^2}\left(1 + \frac{r^2 - R^2}{s^2}\right)\mathrm{d}s . $$

*Outside, $r > R$.* As $\theta$ goes from 0 to $\pi$, $s$ goes from $r - R$ to $r + R$. The two integrals are
$$ \int_{r-R}^{r+R} \mathrm{d}s = 2R , \qquad \int_{r-R}^{r+R} \frac{\mathrm{d}s}{s^2} = \frac{1}{r - R} - \frac{1}{r + R} = \frac{2R}{r^2 - R^2} . $$
So the bracket gives $2R + (r^2 - R^2)\cdot 2R/(r^2 - R^2) = 4R$, and
$$ g = \frac{GM}{4Rr^2}\cdot 4R = \frac{GM}{r^2} . $$

*Inside, $r < R$.* Now $s$ goes from $R - r$ to $R + r$. The integrals are $2r$ and $1/(R - r) - 1/(R + r) = 2r/(R^2 - r^2)$. The bracket gives $2r + (r^2 - R^2)\cdot 2r/(R^2 - r^2) = 2r - 2r = 0$, so $g = 0$.
:::

::: lean der:shell-theorem
Lean checks @der:shell-theorem from the field of the rings after the change of variable: it takes $g = \frac{GM}{4Rr^2} \int_{|r-R|}^{r+R} \left(1 + \frac{r^2 - R^2}{s^2}\right) \mathrm{d}s$, with $R > 0$ and $r > 0$, and shows that $g = GM/r^2$ for $r > R$ and $g = 0$ for $r < R$. The case $r = R$, a point on the shell, is left out, as in the derivation.
:::

This result is the **shell theorem**:
$$ \mathbf{g}(\mathbf{r}) = \begin{cases} -\dfrac{GM}{r^2}\,\hat{\mathbf{r}} & \text{for } r > R, \\[1ex] \mathbf{0} & \text{for } r < R . \end{cases} $$ {#eq:shell-theorem}
Outside, a uniform shell pulls as if all its mass were at its centre. Inside, it does not pull at all, at any point, not only at the centre. @fig:shell-field-vs-r shows the field against $r$, and checks the result with a sum over 2000 rings done by a computer.

::: figure fig:shell-field-vs-r {fig=m1-11-shell-field-vs-r width=0.85 interactive=shell-field-vs-r}
The field of a thin uniform shell against the distance from its centre, in units of $GM/R^2$. The line is @eq:shell-theorem: zero inside, $GM/r^2$ outside, with a jump at the shell. The dots are sums of the pulls of 2000 rings, one dot for each position of the test mass. They lie on the line.
:::

## Why the field is zero inside

The integral gives zero, but it does not show why. Newton had a short picture for that. Put P anywhere inside the shell and draw a thin double cone with its tip at P, as in @fig:inside-shell-cones. The cone cuts two small patches out of the shell, at the distances $r_1$ and $r_2$ from P. The area of each patch is proportional to the square of its distance, so the masses of the patches are in the ratio $r_1^2 : r_2^2$. The pull of each patch is its mass divided by the square of its distance. So the two pulls are equal, and they point in opposite directions. Every double cone through P gives such a pair, so the whole shell gives zero.

::: figure fig:inside-shell-cones {fig=m1-11-inside-shell-cones width=0.5}
A thin double cone from a point P inside a shell. The near patch is small and close; the far patch is large and far. Their masses are in the ratio $r_1^2 : r_2^2$, and their pulls on P are equal and opposite.
:::

The two patches cut the shell at angles that are equal, because the chord through P makes the same angle with the shell at its two ends. That is why the areas are exactly in the ratio $r_1^2 : r_2^2$. The argument uses the [inverse square law]{.idx} at one step: with a force like $1/r^3$ the near patch would win, and the field inside would not be zero.

::: example ex:shell-field (The field of a shell outside and inside)
A thin uniform spherical shell has the mass $M = \qty{5.00e3}{kg}$ and the radius $R = \qty{2.00}{m}$. Find the field at $r = \qty{3.00}{m}$ and at $r = \qty{1.00}{m}$ from its centre.

*Solution.* With $G = \const[3]{G}$, at $r = \qty{3.00}{m}$ the point is outside, and by @eq:shell-theorem
$$ g = \frac{GM}{r^2} = \qty{3.71e-8}{m/s^2} , $$
toward the centre. At $r = \qty{1.00}{m}$ the point is inside, and $g = 0$.

*Check.* At the surface of the shell, outside it, the field is $GM/R^2 = \qty{8.34e-8}{m/s^2}$. At $r = \qty{3.00}{m}$ it must be smaller by the factor $(2.00/3.00)^2 = 4/9$, and $8.34 \times 4/9 = 3.71$.
:::

## The solid ball

Think of an onion. A solid ball is a set of thin shells, one inside the other. If the density depends only on the distance from the centre, each shell is uniform, and the shell theorem holds for each one. Add the fields of all the shells.

- At a point outside the ball, every shell pulls as if its mass were at the centre. So the ball pulls as if its whole mass $M$ were at the centre: $g = GM/r^2$.
- At a point inside the ball, at the distance $r$ from the centre, the shells outside $r$ give zero. The shells inside $r$ pull as if their mass were at the centre. So
$$ g(r) = \frac{G\,m(r)}{r^2} , $$ {#eq:field-inside-ball}
where $m(r)$ is the mass inside the radius $r$.

The first result justifies the Moon test and the planets of Chapter 12: for the Earth, the Moon and the Sun, $r$ is the distance between the centres. It also holds between two balls, because each ball pulls on each shell of the other ball as on a point at the centre of that shell.

For a uniform ball of density $\rho$, the mass inside $r$ is $m(r) = \tfrac43\pi\rho r^3 = M r^3/R^3$. By @eq:field-inside-ball,
$$ g(r) = \frac{GM}{R^3}\,r = g_\text{s}\,\frac{r}{R} \qquad (r \le R) , $$ {#eq:field-uniform-ball}
where $g_\text{s} = GM/R^2$ is the field at the surface. Inside a uniform ball the field grows in proportion to the distance from the centre. It is zero at the centre and largest at the surface.

## The field inside the Earth

The Earth is not uniform. Its mean density is \qty{5513}{kg/m^3}, but the rocks at the surface have about \qty{2700}{kg/m^3}. The waves of earthquakes that pass through the Earth show that the density rises with depth, and that it jumps at the boundary of the iron core, \qty{3480}{km} from the centre. The [Preliminary Reference Earth Model]{.idx}, PREM, gives the density as a function of $r$ [@dziewonski1981]. With @eq:field-inside-ball we can find $g(r)$ from it: add up the mass of the shells to get $m(r)$, and divide by $r^2$.

You may expect the field to fall as you go down from the surface, as in a uniform ball. In @fig:field-inside-earth it does not. It stays near \qty{10}{m/s^2} through the mantle and reaches its largest value, \qty{10.7}{m/s^2}, at the top of the core. The cause is the dense core, which holds 32 percent of the mass of the Earth in 16 percent of its volume. As you go down through the mantle, $r^2$ gets smaller faster than $m(r)$, so the field grows a little. Only inside the core does the field fall to zero at the centre.

::: figure fig:field-inside-earth {fig=m1-11-field-inside-earth width=0.9}
The field $g$ against the distance $r$ from the centre of the Earth. Dashed: a uniform ball with the mass and the radius of the Earth, @eq:field-uniform-ball inside. Solid: the density of PREM [@dziewonski1981] put into @eq:field-inside-ball. Outside the Earth the two are the same, $GM_\oplus/r^2$. The peak of PREM, \qty{10.7}{m/s^2}, is at the boundary of the core and the mantle.
:::

## The tunnel through the Earth

Now we can answer the question of the opening. Dig a straight [tunnel]{.idx key="tunnel through the Earth"} through the centre of the Earth and drop a ball into it, with no air and no friction. Let $x$ be the position of the ball along the tunnel, from the centre. For a uniform Earth, @eq:field-uniform-ball gives the force on the ball
$$ F_x = -\frac{m g_\text{s}}{R}\,x . $$ {#eq:tunnel-force}
This is the force of a spring with the constant $k = m g_\text{s}/R$, and the second law gives @eq:oscillator of Chapter 4. So by @der:oscillator-solution the ball moves in simple harmonic motion, $x = R\cos(\omega t)$ when it starts from rest at $x = R$, with the angular frequency $\omega = \sqrt{k/m}$ and the period
$$ \omega = \sqrt{\frac{g_\text{s}}{R}} , \qquad T = 2\pi\sqrt{\frac{R}{g_\text{s}}} . $$ {#eq:tunnel-period}
So the pull is largest at the ends of the tunnel and zero at the centre. But the ball does not stop there. It speeds up all the way to the centre, passes it at its largest speed, slows down, and stops at the far end. Then it comes back. Without friction it moves to and fro for ever.

A tunnel that misses the centre gives the same period. Let $d$ be the distance of the tunnel from the centre, and $x$ the position along the tunnel from its middle. The field points to the centre with the size $g_\text{s} r/R$. Its part along the tunnel is $g_\text{s} (r/R)(x/r) = g_\text{s} x/R$, the same as in @eq:tunnel-force. @fig:tunnel-components shows the two parts of the field. The walls of the tunnel take the part across it. So every straight tunnel through a uniform Earth takes the same time, whatever its length. @fig:tunnel-through-earth shows such a tunnel.

::: figure fig:tunnel-components {fig=m1-11-tunnel-components width=1.0 alt="(a) A cross-section of the Earth with a straight tunnel at the distance d above the centre O. A ball at the point P in the tunnel, at the distance x from the middle M of the tunnel and r from the centre. The field at P, g s r over R, points to the centre. Drawn with the length R for g s, it is the arrow from P to O, the sum of the arrow from P to M along the tunnel, g s x over R, and the arrow from M to O across it, g s d over R. (b) A graph of the position along the tunnel, in units of R, against the time in minutes, for three tunnels at d = 0, 0.6 R and 0.8 R. The three cosine curves have different heights, but each reaches the far end after 42.2 minutes."}
The field in a tunnel that does not go through the centre. (a) The field at P points to the centre O. Its part along the tunnel, $g_\text{s} x/R$, depends only on the distance $x$ from the middle M, as in a tunnel through the centre. The walls take the part across the tunnel. (b) The position along the tunnel against the time for three tunnels. The amplitudes are different, but each ball reaches the far end after 42.2 minutes.
:::

::: example ex:tunnel-period (The tunnel through a uniform Earth)
Take a uniform Earth with $R = \const{R_E_mean}$ and $g_\text{s} = \qty{9.82}{m/s^2}$. Find the time to fall through the tunnel, and the speed at the centre.

*Solution.* By @eq:tunnel-period,
$$ T = 2\pi\sqrt{\frac{R}{g_\text{s}}} = \qty{5.06e3}{s} , $$
about 84 minutes. The ball reaches the far side after half a period, about 42 minutes. In simple harmonic motion the largest speed is $\omega$ times the amplitude, so at the centre
$$ v = \omega R = \sqrt{g_\text{s} R} = \qty{7.91e3}{m/s} . $$

*Check.* These are the period and the speed of a satellite in a circular orbit close above the ground, from @sec:law-of-gravitation. That is no accident: the motion of the satellite, seen from the side, is the same simple harmonic motion along one line.
:::

::: figure fig:tunnel-through-earth {fig=m1-11-tunnel-through-earth width=1 interactive=tunnel-through-earth}
A ball dropped into a tunnel through the Earth, with no friction. (a) A tunnel at the distance $d$ from the centre. The dots show the ball at equal times, $T/16$ apart, in a uniform Earth: close together near the ends, where the ball is slow, and far apart in the middle. (b) The position $x$ along a tunnel through the centre, in units of $R$, against the time. For a uniform Earth the ball reaches the far side after 42.2 minutes. For the Earth of PREM it arrives after 38.2 minutes.
:::

Through the real Earth the trip is shorter. With the field of PREM the pull stays near \qty{10}{m/s^2} far down, so the ball gains more speed. A computer that steps the motion forward in time, with the field of @eq:field-inside-ball, finds that the ball reaches the far side after 38.2 minutes, and passes the centre at \qty{9.9}{km/s}.

::: remark rem:gauss-gravity (The field equation)
The shell theorem has a short local form. For any distribution of mass with the density $\rho(\mathbf{r})$, the field obeys
$$ \nabla\cdot\mathbf{g} = -4\pi G\rho . $$
With Gauss's theorem (math3:N2, Chapter 15), the flux of $\mathbf{g}$ out of a sphere of radius $r$ is $-4\pi G$ times the mass inside. For a spherical body the field on the sphere has one size, so $4\pi r^2 g = 4\pi G\,m(r)$, which is @eq:field-inside-ball. Electric fields obey the same law with a charge in place of the mass, and E1 uses it many times.
:::

::: check chk:shell-theorem
1. A test mass is inside a thin uniform shell, halfway between the centre and the shell. What is the field of the shell there?
2. A planet is a uniform ball with the field $g_\text{s}$ at its surface. What is the field at the distance $R/2$ from its centre, and at $2R$?
3. A second planet is a uniform ball with the same density as the first and twice its radius. How does the period of a tunnel through it compare with the period for the first planet?
4. Why does the field of the real Earth grow a little as you go down through the mantle, while the field of a uniform ball falls?
:::
