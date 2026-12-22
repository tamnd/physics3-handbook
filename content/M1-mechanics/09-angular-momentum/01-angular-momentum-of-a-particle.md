---
title: Angular momentum of a particle
---

Tie a ball to a string and swing it round your head. Your hand pulls the ball toward the centre, and the ball keeps going round. Now slide a puck on ice past a post at a distance $d$. Nothing turns it, and it moves on a straight line. The two motions look different, but seen from your hand and from the post they have something in common. A body goes past on one side, at some distance and with some momentum. This section builds one quantity from the distance and the momentum, the angular momentum. We shall see that a torque changes it as a force changes the momentum.

## The definition

@fig:l-of-a-particle shows a particle of mass $m$ at the position $\mathbf{r}$ relative to a point $O$. It moves with the velocity $\mathbf{v}$, so its momentum is $\mathbf{p} = m\mathbf{v}$ ([[momentum]], Chapter 5).

::: figure fig:l-of-a-particle {fig=m1-09-l-of-a-particle width=0.9}
(a) A particle at $\mathbf{r}$ relative to the point $O$, with the momentum $\mathbf{p}$. The vectors $\mathbf{r}$ and $\mathbf{p}$ span a parallelogram, and its area is the size of $\mathbf{L} = \mathbf{r}\times\mathbf{p}$. The lever arm $r_\perp$ is the distance from $O$ to the line of $\mathbf{p}$. (b) The same vectors in space. $\mathbf{L}$ is at right angles to the plane of $\mathbf{r}$ and $\mathbf{p}$, in the direction of the right-hand rule.
:::

::: definition def:angular-momentum (Angular momentum of a particle)
A particle with the momentum $\mathbf{p}$ at the position $\mathbf{r}$ relative to a point $O$ has the **angular momentum** about $O$
$$ \mathbf{L} = \mathbf{r}\times\mathbf{p} = m\,\mathbf{r}\times\mathbf{v} . $$ {#eq:angular-momentum}
Its SI unit is $\mathrm{kg\,m^2/s}$.
:::

The cross product (math3:A1, Chapter 1) gives $\mathbf{L}$ a size and a direction. Its size is
$$ L = r p \sin\phi = r_\perp\, p , $$ {#eq:l-lever-arm}
where $\phi$ is the angle between $\mathbf{r}$ and $\mathbf{p}$. The length $r_\perp = r\sin\phi$ is the [[lever-arm]] of the momentum: the distance from $O$ to the line along which the particle moves. It is the same lever arm as that of a force in Chapter 8, with the momentum in the place of the force. Curl the fingers of your right hand from $\mathbf{r}$ to $\mathbf{p}$. Your thumb then points along $\mathbf{L}$, at right angles to both. A particle that goes round $O$ counterclockwise, seen from above, has $\mathbf{L}$ up.

The definition always names a point, because the angular momentum about one point is not the same as that about another. When the particle moves in the $x$-$y$ plane, $\mathbf{r} = (x, y, 0)$ and $\mathbf{p} = (p_x, p_y, 0)$. Then $\mathbf{L}$ has only a $z$ part:
$$ L_z = x\,p_y - y\,p_x . $$ {#eq:l-plane}
A positive $L_z$ means a motion counterclockwise about $O$, and a negative $L_z$ a motion clockwise.

## A body need not turn

The puck of the opening moves on a straight line at constant velocity. Does it have angular momentum about the post? Its lever arm about the post is the distance $d$ from the post to the line of motion, and that distance does not change. So $L = d\,p$, and the size and the direction of $\mathbf{L}$ stay the same along the whole line. @fig:l-straight-line shows the meaning of this. The line from $O$ to the puck sweeps triangles. In equal times the puck moves equal distances along its line, and each triangle has the same base and the same height $d$. So the triangles have equal areas.

::: figure fig:l-straight-line {fig=m1-09-l-straight-line width=1 interactive=l-straight-line}
A puck moves at constant velocity on a straight line, at the distance $d$ from the point $O$. Its positions at four equal steps of time are marked. The line from $O$ to the puck sweeps four triangles with the same base and the same height $d$, so they have equal areas. On the site you move the puck along its line, and the triangle and the value of $L = d\,p$ follow it: $L$ stays the same.
:::

So a body does not need to turn to have angular momentum. It needs only to pass the point at a distance. About a point on its line of motion the lever arm is zero, and so is $\mathbf{L}$.

The triangles of @fig:l-straight-line hold a rule that is true for any motion. In a short time $\mathrm{d}t$ the particle moves through $\mathbf{v}\,\mathrm{d}t$. The line from $O$ sweeps a thin triangle with the sides $\mathbf{r}$ and $\mathbf{v}\,\mathrm{d}t$. Its area is half the area of their parallelogram, $\mathrm{d}A = \tfrac12\lvert\mathbf{r}\times\mathbf{v}\rvert\,\mathrm{d}t$. With @eq:angular-momentum,
$$ \frac{\mathrm{d}A}{\mathrm{d}t} = \frac{L}{2m} . $$ {#eq:area-rate}
The rate at which the line from $O$ sweeps area is the angular momentum about $O$ divided by $2m$. @fig:area-swept shows the thin triangle on a curved path. When $L$ is constant, the line [sweeps equal areas in equal times]{.idx key="law of areas!from angular momentum"}. Kepler found this rule for the planets, as Chapter 12 shows ([[law-of-areas>]]).

::: figure fig:area-swept {fig=m1-09-area-swept width=0.8}
A particle on a curved path moves through $\mathbf{v}\,\mathrm{d}t$ in a short time $\mathrm{d}t$. The line from $O$ sweeps the thin shaded triangle with the sides $\mathbf{r}$ and $\mathbf{v}\,\mathrm{d}t$. Its area is $\tfrac12\lvert\mathbf{r}\times\mathbf{v}\rvert\,\mathrm{d}t = (L/2m)\,\mathrm{d}t$.
:::

::: example ex:earth-orbital-l (The angular momentum of the Earth in its orbit)
The Earth, of mass $M_\mathrm{E} = \qty{5.97e24}{kg}$, goes round the Sun on a near circle of radius $r = \const[4]{au}$ at $v = \qty{29.78}{km/s}$. Find its angular momentum about the Sun.

*Estimate.* Round the mass to $\qty{6e24}{kg}$ and the speed to $\qty{3e4}{m/s}$. Then $L \approx \qty{6e24}{kg}\times\qty{3e4}{m/s}\times\qty{1}{au} \approx \qty{3e40}{kg m^2/s}$.

*Solution.* On a circle the velocity is at right angles to the radius, so $\phi = 90^\circ$ and $L = M_\mathrm{E} v r$:
$$ L = M_\mathrm{E} v r = \qty{5.97e24}{kg}\times\qty{2.978e4}{m/s}\times\qty{1}{au} = \qty{2.66e40}{kg m^2/s} . $$
The Earth goes round counterclockwise when you look down on the plane of the orbit from the north. So $\mathbf{L}$ points to the north side of that plane.

*Check.* The unit is kg times m/s times m, which is $\mathrm{kg\,m^2/s}$. The orbit is an ellipse with $e = 0.017$, and the exact formula of Chapter 12 gives the same value to three figures.
:::

## Torque changes the angular momentum

Chapter 5 showed that a force changes the momentum, $\mathrm{d}\mathbf{p}/\mathrm{d}t = \mathbf{F}$. Chapter 8 defined the [[torque]] of a force $\mathbf{F}$ that acts at the point $\mathbf{r}$ about $O$: $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$. The torque changes the angular momentum in the same way.

::: derivation der:torque-angular-momentum (The rate of change of angular momentum)
A particle of mass $m$ moves in an inertial frame under the net force $\mathbf{F}$. Take its angular momentum about a point $O$ that is at rest in the frame, $\mathbf{L} = \mathbf{r}\times m\mathbf{v}$. Differentiate with the product rule for the cross product (math3:N2, Chapter 3). The rule keeps the order of the factors, because $\mathbf{a}\times\mathbf{b} = -\mathbf{b}\times\mathbf{a}$:
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \frac{\mathrm{d}\mathbf{r}}{\mathrm{d}t}\times m\mathbf{v} + \mathbf{r}\times m\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t} . $$
$O$ is at rest, so $\mathrm{d}\mathbf{r}/\mathrm{d}t = \mathbf{v}$. The first term is $\mathbf{v}\times m\mathbf{v}$, the cross product of two parallel vectors, which is zero. In the second term, $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = \mathbf{F}$ by Newton's second law. So
$$ \frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \mathbf{r}\times\mathbf{F} = \boldsymbol{\tau} . $$ {#eq:torque-angular-momentum}
:::

::: lean der:torque-angular-momentum
Lean checks @eq:torque-angular-momentum for a particle of mass $m$ on a twice differentiable path $\mathbf{r}(t)$ in space, with $O$ at rest in an inertial frame. At each time $t$ the derivative of $\mathbf{L} = \mathbf{r}\times m\mathbf{v}$ is $\mathbf{r}\times m\mathbf{a}$. When the particle obeys the second law, $m\mathbf{a} = \mathbf{F}$, this derivative is the torque $\mathbf{r}\times\mathbf{F}$.
:::

We call @eq:torque-angular-momentum the **angular momentum theorem**: the torque about a fixed point is the rate of change of the angular momentum about the same point. It contains no new physics. It is the second law, multiplied on the left by $\mathbf{r}$ with the cross product. But it puts the second law in a form that fits turning motion, as @fig:torque-changes-l shows. In a short time $\mathrm{d}t$ the torque adds the small vector $\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t$ to $\mathbf{L}$. A torque along $\mathbf{L}$ makes $\mathbf{L}$ longer. A torque at right angles to $\mathbf{L}$ turns $\mathbf{L}$ and does not change its size. Section 9.4 uses that second case to explain the wheel of @fig:predict-wheel.

::: figure fig:torque-changes-l {fig=m1-09-torque-changes-l width=1}
The torque adds $\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t$ to $\mathbf{L}$ in each short time, as a force adds $\mathbf{F}\,\mathrm{d}t$ to the momentum. (a) A torque along $\mathbf{L}$ makes $\mathbf{L}$ longer: the particle goes round faster. (b) A torque against $\mathbf{L}$ makes it shorter. (c) A torque at right angles to $\mathbf{L}$ turns $\mathbf{L}$ and, to first order in $\mathrm{d}t$, keeps its size.
:::

Two conditions of the derivation matter. The point $O$ is at rest in an inertial frame, and the torque and the angular momentum are taken about the same point. Section 9.2 shows that the centre of mass of a body is a second point for which the theorem holds, even when the centre of mass accelerates. For other moving points, the theorem gets an extra term.

## Central forces

A force that always points along the line from the particle to $O$ has no lever arm about $O$. Its torque about $O$ is zero, because $\mathbf{r}\times\mathbf{F} = \mathbf{0}$ when $\mathbf{F}$ is parallel to $\mathbf{r}$. So the angular momentum about $O$ stays the same. The pull of the Sun on a planet and the pull of a string on a ball that turns about a fixed nail are such forces. Chapter 12 calls them [central forces]{.idx key="central force!and angular momentum"} and derives the result for them as @der:angular-momentum-conservation. Because $\mathbf{L}$ stays fixed and $\mathbf{r}$ is always at right angles to $\mathbf{L}$, the orbit stays in one plane. Because $L$ stays fixed, the line from the Sun sweeps equal areas in equal times, by @eq:area-rate. @fig:kepler-areas-teaser shows the equal areas on the orbit of a comet.

::: figure fig:kepler-areas-teaser {fig=m1-09-kepler-areas-teaser width=1}
The orbit of comet Halley, drawn to scale from its elements, with its positions at twelve equal steps of time. Each shaded sector is swept in the same time, and the sectors have equal areas: long and thin far from the Sun, short and wide near it. The comet is about 61 times faster at its nearest point than at its farthest point. Chapter 12 derives the shape of the orbit.
:::

::: example ex:halley-speeds (The fastest and the slowest point of a comet)
[Comet Halley]{.idx key="comet!Halley"} comes to $r_\mathrm{p} = \qty{0.575}{au}$ from the Sun at its nearest point and goes out to $r_\mathrm{a} = \qty{35.3}{au}$ at its farthest point [@sbdb2026]. How much faster does it move at the nearest point than at the farthest point?

*Estimate.* The comet comes about 60 times closer to the Sun, so it moves about 60 times faster.

*Solution.* At the nearest and the farthest points the comet moves at right angles to the line from the Sun, so $\phi = 90^\circ$ and $L = m r v$. The pull of the Sun is central, so $L$ is the same at the two points:
$$ m\,r_\mathrm{p}v_\mathrm{p} = m\,r_\mathrm{a}v_\mathrm{a} , \qquad \frac{v_\mathrm{p}}{v_\mathrm{a}} = \frac{r_\mathrm{a}}{r_\mathrm{p}} = \frac{35.3}{0.575} = 61.4 . $$
*Check.* The ratio has no unit, and the mass of the comet cancels. The energy of Chapter 12 gives the speeds themselves, $\qty{55.1}{km/s}$ and $\qty{0.898}{km/s}$, and their ratio is 61.4.
:::

The conservation of angular momentum gives the ratio of the speeds, but not the speeds themselves. For those you need a second law of conservation, the energy of Chapter 6, and the law of the force.

::: check chk:l-particle
1. A ball of $\qty{0.20}{kg}$ moves at $\qty{3.0}{m/s}$ in the direction $+x$ along the line $y = \qty{2.0}{m}$. Find $\mathbf{L}$ about the origin, and about the point $(0, \qty{2.0}{m}, 0)$.
2. A particle moves on a circle of radius $r$ at constant speed $v$. What is the size of its angular momentum about the centre? About a point on the circle, what is $L$ when the particle is at the opposite end of the diameter?
3. A stone on a string turns in a horizontal circle about a nail. You let the string slide round the nail and slowly pull it, so that the radius halves. By what factor does the speed change?
4. Show that the unit $\mathrm{kg\,m^2/s}$ of angular momentum is the same as $\mathrm{J\,s}$.
:::
