---
title: Four-velocity
---

@sec:fvc-four-vectors found that the four numbers $(c, u_x, u_y, u_z)$ are not a four-vector. The culprit is the time $\Delta t$ of a frame. The velocity is a displacement divided by $\Delta t$, and $\Delta t$ changes from frame to frame. The proper time along the world line of the body is the same in every frame (@sec:twn-proper-time). Divide by it, and a four-vector comes out.

## The definition

Take two nearby events on the world line of a body. Their displacement is $dx^\mu$, and the proper time between them is $d\tau$.

::: definition def:fvc-four-velocity (Four-velocity)
The **four-velocity** of a body is the displacement along its world line per unit of its proper time:

$$
U^\mu = \frac{dx^\mu}{d\tau} .
$$ {#eq:fvc-four-velocity}
:::

The displacement $dx^\mu$ is a four-vector, and $d\tau$ is a Lorentz invariant. A four-vector divided by an invariant is a four-vector, so $U$ is one.

The components follow from @eq:twn-proper-time. Let the body move at the velocity $\mathbf{u} = (u_x, u_y, u_z)$ in $S$, with the speed $u$. Write $\gamma_u = 1/\sqrt{1 - u^2/c^2}$ for the Lorentz factor of the body, to keep it apart from the $\gamma$ of a boost. Then $d\tau = dt/\gamma_u$, so $dt/d\tau = \gamma_u$. The time component is $U^0 = c\,dt/d\tau = \gamma_u c$. The $x$ component is $U^1 = (dx/dt)(dt/d\tau) = \gamma_u u_x$, and the $y$ and $z$ components follow in the same way. Together,

$$
U^\mu = \gamma_u\,(c, u_x, u_y, u_z) .
$$ {#eq:fvc-u-components}

This is the column $(c, u_x, u_y, u_z)$ of @sec:fvc-four-vectors, times $\gamma_u$. The factor $\gamma_u$ is the common factor that was missing there. For the body at $0.8c$, $\gamma_u = 5/3$ and $U = (\tfrac{5}{3}c, \tfrac{4}{3}c, 0, 0)$. The boost at $0.6c$ gives $U'^0 = 1.25 \times (\tfrac{5}{3} - 0.6 \times \tfrac{4}{3})\,c = \tfrac{13}{12}c$ and $U'^1 = 1.25 \times (\tfrac{4}{3} - 0.6 \times \tfrac{5}{3})\,c = \tfrac{5}{12}c$. In $S'$ the body moves at $u' = 5/13 = 0.385c$, with $\gamma_{u'} = 1/\sqrt{1 - 25/169} = 13/12$. So $\gamma_{u'}(c, u') = (\tfrac{13}{12}c, \tfrac{5}{12}c)$, which is what the boost gave.

## The norm is $c^2$

The four components of $U$ are not free. Its norm is fixed.

::: derivation der:fvc-norm (The norm of the four-velocity)
By @eq:fvc-scalar and @eq:fvc-u-components,

$$
U \cdot U = \gamma_u^2 c^2 - \gamma_u^2 \left( u_x^2 + u_y^2 + u_z^2 \right) = \gamma_u^2 \left( c^2 - u^2 \right) .
$$

Take $c^2$ out of the bracket. What is left is $\gamma_u^2 (1 - u^2/c^2)$, which is 1 by the definition of $\gamma_u$. So

$$
U \cdot U = c^2 .
$$ {#eq:fvc-u-norm}
:::

Every body has a four-velocity of norm $c^2$, in every frame. A body at rest in $S$ has $U = (c, 0, 0, 0)$, and every other four-velocity is this one in another frame. The four-velocity is timelike, and $U^0 = \gamma_u c$ is positive, so it points into the upper half of the light cone. A body has three components of velocity, and its four-velocity has four components bound by one condition.

For a body that moves along $x$, divide $U$ by $c$. The arrow $U/c = (\gamma_u, \beta_u\gamma_u)$, with $\beta_u = u/c$, then ends on the hyperbola

$$
\left( \frac{U^0}{c} \right)^2 - \left( \frac{U^1}{c} \right)^2 = 1 .
$$

It is the hyperbola of @eq:std-hyperbola. The arrow $U/c$ ends at the event $(\beta_u\gamma_u, \gamma_u)$, the first mark on the time axis of the frame in which the body rests. So the four-velocity points along the world line of the body, and its tip marks one unit of the body's own time. As the speed grows, the tip slides up the hyperbola toward the ray of light, but it never reaches it (@fig:fvc-hyperbola). With the rapidity of @eq:lrt-rapidity, the tip is the point $(\sinh\phi, \cosh\phi)$.

::: figure fig:fvc-hyperbola {fig=r1-07-hyperbola width=0.75 interactive=fvc-hyperbola}
Four-velocities of bodies that move along $x$, divided by $c$, with $U^1/c$ across and $U^0/c$ up. A body at rest has the arrow $(0, 1)$. Bodies at $0.6c$ and $0.8c$ have the arrows to $(0.75, 1.25)$ and $(1.33, 1.67)$. All the tips lie on the hyperbola $(U^0/c)^2 - (U^1/c)^2 = 1$, which comes close to the dashed ray of light but never meets it.
:::

The space part of $U$ can be larger than $c$. A body at $0.8c$ has $U^1 = \tfrac{4}{3}c$. This breaks no law, since $U^1 = dx/d\tau$ is not a speed. It divides a distance in $S$ by a time on the clock of the body. The speed in $S$ is $u = c\,U^1/U^0$, and it is always below $c$.

::: example ex:fvc-muon (The four-velocity of a muon in a ring)
*Problem.* Muons with $\gamma_u = 29.33$ circle in the ring of @sec:tdl-storage-ring. Find the four-velocity of a muon at a moment when it moves along $x$, and a quarter of a turn later, when it moves along $y$. Check its norm. How far does the muon go in the frame of the ring during one mean life on its own clock, $\tau_\mu = \qty{2.197}{\micro s}$?

*Solution.* The space part of $U$ has the size $\gamma_u u = c\sqrt{\gamma_u^2 - 1}$, since $\gamma_u^2 u^2/c^2 = \gamma_u^2 - 1$. With $\gamma_u^2 = 860.25$, this is $c\sqrt{859.25} = 29.313c$. When the muon moves along $x$, $U = (29.33c, 29.313c, 0, 0)$. A quarter of a turn later $U = (29.33c, 0, 29.313c, 0)$. The norm is $(860.25 - 859.25)\,c^2 = c^2$ both times. The space components turn with the motion, and the norm stays. On its own clock, the muon advances $U^i\,d\tau$ in each short time $d\tau$. In one mean life it covers $29.313 \times c\,\tau_\mu = 29.313 \times \qty{658.6}{m} = \qty{19.3}{km}$ in the frame of the ring.

*Check.* @ex:tdl-ring found the same 19.3 km from the dilated life, $\gamma_u \tau_\mu = \qty{64.44}{\micro s}$, and the speed. The time component gives that life here: the clocks of the ring advance $U^0 \tau_\mu / c = 29.33 \times 2.197 = \qty{64.44}{\micro s}$. The speed is $c\,U^1/U^0 = 29.313/29.33 = 0.99942c$, as in @ex:tdl-ring.
:::

## Velocities added by the matrix

The four-velocity turns the addition of velocities into one product of a matrix and a column.

::: derivation der:fvc-add (Adding velocities with four-velocities)
Let $S'$ move at $v = \beta c$ along the $x$ axis of $S$, with the Lorentz factor $\gamma$. A body moves in $S'$ with the velocity $(u'_x, u'_y, 0)$ and the Lorentz factor $\gamma_{u'}$. By @eq:fvc-u-components its four-velocity in $S'$ is

$$
U'^\mu = \gamma_{u'}\,(c, u'_x, u'_y, 0) .
$$

The way back from $S'$ to $S$ is the boost at $-\beta$, by @eq:lrt-inverse. It changes only the time and the $x$ components:

$$
U^0 = \gamma\,(U'^0 + \beta U'^1) = \gamma\gamma_{u'}\,c\left(1 + \frac{u'_x v}{c^2}\right) , \qquad U^1 = \gamma\,(U'^1 + \beta U'^0) = \gamma\gamma_{u'}\,(u'_x + v) ,
$$

and $U^2 = U'^2 = \gamma_{u'} u'_y$. By @eq:fvc-u-components, each component of the velocity in $S$ is $c$ times a space component of $U$, divided by $U^0$. Divide, and the factors $\gamma_{u'}$ cancel:

$$
u_x = \frac{u'_x + v}{1 + u'_x v/c^2} , \qquad u_y = \frac{u'_y}{\gamma\,(1 + u'_x v/c^2)} .
$$

These are the rules of @eq:lrt-add-across. The time component gives one more result, since $U^0 = \gamma_u c$:

$$
\gamma_u = \gamma\,\gamma_{u'} \left( 1 + \frac{u'_x v}{c^2} \right) .
$$ {#eq:fvc-gamma-product}
:::

The Lorentz factor of the sum is the product of the two factors, times a correction for the direction. For two speeds of $0.5c$ along one line, $1.1547^2 \times 1.25 = 1.667$, the factor of $0.8c$ found in @ex:lrt-two-halves. For a velocity across the motion, $u'_x = 0$, the factors multiply exactly. @sec:lrt-velocities followed two events through the transformation to find the same rules. Here one boost of one column does it, and the four-vector carries the bookkeeping.

::: check chk:fvc-four-velocity
1. Find the four-velocity of a body that moves at $0.6c$ along $x$, and check its norm.
2. A body has $U^0 = 2c$. How fast does it move?
3. Can $(c, c, 0, 0)$ be a four-velocity? Can $(2c, c, 0, 0)$?
4. A body rests in a frame $S'$ that moves at $\beta c$ along $S$. Use the boost back to $S$ to find its four-velocity in $S$.
:::
