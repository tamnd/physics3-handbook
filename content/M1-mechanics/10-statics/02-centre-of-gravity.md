---
title: The centre of gravity
---

Gravity pulls on every particle of a body, so the weight is not one force but a great many small ones. Each of them has its own torque. In @ex:sign-cable we put the whole weight of the rod at its middle. This section shows why that is right, finds the point for any body, and shows how to find it with a string or with two bathroom scales.

## One point for the whole weight

Near the ground the field of gravity $\mathbf{g}$ has the same size and direction at each point of a body of ordinary size. Then the torques of all the small weights add up to a simple result.

::: derivation der:weight-torque (The torque of the weight)
Let the particles of a body have the masses $m_i$ at the positions $\mathbf{r}_i$, in a uniform field $\mathbf{g}$. The weight of particle $i$ is $m_i\mathbf{g}$. The net torque of the weights about the origin is
$$ \boldsymbol{\tau}_g = \sum_i \mathbf{r}_i\times m_i\mathbf{g} = \Big(\sum_i m_i\mathbf{r}_i\Big)\times\mathbf{g} = M\mathbf{R}_\mathrm{cm}\times\mathbf{g} = \mathbf{R}_\mathrm{cm}\times M\mathbf{g} . $$
The second step takes the constant $\mathbf{g}$ out of the sum. The third step uses the definition of the centre of mass, $M\mathbf{R}_\mathrm{cm} = \sum_i m_i\mathbf{r}_i$ (@def:centre-of-mass).
:::

This is the torque of one force $M\mathbf{g}$ at the centre of mass. We could take any point as the origin, so it holds about every point. And the net force of the weights is $\sum_i m_i\mathbf{g} = M\mathbf{g}$ too. So for the force and for the torque, the many small weights act as one weight at one point.

::: definition def:centre-of-gravity (Centre of gravity)
The **centre of gravity** of a body is the point where its whole weight $M\mathbf{g}$ can act and give the same force and torque as the weights of all its parts, about every point. In a uniform field it is the centre of mass.
:::

All the bodies of this chapter, except in the last part of this section, are in a uniform field, so the two points are one. We keep two names because there are two ideas. The centre of mass belongs to the body itself: it moves as @der:cm-motion says, and it exists in space far from any planet. The centre of gravity belongs to the body in a field: it is where the weight acts.

## Finding it with a plumb line

Hang a flat body, such as a piece of card, from a pin through a point $A$ near its edge, so that it can turn freely. It swings, and comes to rest. At rest the net torque about the pin is zero. Two forces act: the force of the pin, which has no torque about the pin, and the weight at the centre of gravity. So the weight must have no torque either, and its line must pass through the pin. The centre of gravity lies on the vertical line through $A$.

Hang a [plumb line]{.idx}, a thread with a small weight, from the same pin, and draw its line on the card. Then hang the card from a second point $B$, and draw the second line. The centre of gravity lies on both lines, so it is the point where they cross, as @fig:plumb-line-cg shows. A third hanging gives a third line through the same point, and that is a check of the work.

::: figure fig:plumb-line-cg {fig=m1-10-plumb-line-cg width=1}
A card of irregular shape hangs from a pin, first through the point $A$, then through the point $B$. Each time a plumb line marks the vertical through the pin. The two lines cross at the centre of gravity G. The shape and the point G are computed: G is the centroid of the polygon, and in each panel the card is turned until G is straight below the pin.
:::

The same idea works on any body that you can hang or balance. Balance a phone on the edge of a pencil, as in @fig:phone-balance. When it rests, the contact force of the pencil and the weight act along one vertical line, so the centre of gravity is straight above the edge. Move the edge a few millimetres, and the weight gets a lever arm $d$ and a torque $Mgd$, and the phone tips toward its centre of gravity. On many phones the balance point is a few millimetres from the middle of the case, because the camera and the battery are not in the middle.

::: figure fig:phone-balance {fig=m1-10-phone-balance width=1}
(a) A phone rests on the edge of a pencil. The contact force $\mathbf{F}_N$ and the weight $M\mathbf{g}$ act along one vertical line, so their torques about the edge are zero. (b) The pencil is a distance $d$ to the left of the centre of gravity G. The weight now has the lever arm $d$ about the edge, and its torque $Mgd$ turns the phone clockwise, toward G.
:::

## Finding it with two scales

You cannot hang a person from a pin. Lay the person on a board that rests on two scales instead, as in @fig:board-two-scales. Two support forces and the weights act on the board, and the torques about one support give the position of the centre of gravity.

::: example ex:person-cg (The centre of gravity of a person)
A uniform board of length $\ell = \qty{2.00}{m}$ and mass $\qty{6.0}{kg}$ rests on two bathroom scales, one under each end. Each scale reads $\qty{3.0}{kg}$. A person of $\qty{70.0}{kg}$ and height $\qty{1.75}{m}$ lies on the board with the soles of the feet over the scale at the foot end. The scale at the head end now reads $\qty{37.3}{kg}$, and the scale at the foot end reads $\qty{38.7}{kg}$. How far from the soles is the centre of gravity of the person?

*Estimate.* The scale at the head reads a little less than the scale at the feet. So the centre of gravity is a little nearer the feet than the middle of the board: a little under $\qty{1.00}{m}$.

*Solution.* A bathroom scale shows the force on it divided by $g$, so the head scale pushes up with $F_1 = \qty{37.3}{kg} \times g$. Take the torques about the scale at the foot end, where the unknown position $x$ of the centre of gravity of the person is measured from:
$$ F_1 \ell - m_b g\,\tfrac12 \ell - m_p g\,x = 0 , $$
so
$$ x = \frac{F_1/g - \tfrac12 m_b}{m_p}\,\ell = \frac{37.3 - 3.0}{70.0} \times \qty{2.00}{m} = \qty{0.98}{m} . $$
This is $0.98/1.75 = 0.56$, or 56 percent, of the height of the person, measured from the soles.

*Check.* The two readings add up to $\qty{76.0}{kg}$, the mass of the board and the person, as the force equation needs. A value near 55 percent is usual for an adult who lies straight, so the result is reasonable.
:::

::: figure fig:board-two-scales {fig=m1-10-board-two-scales width=1}
(a) A person lies on a board that rests on two bathroom scales. (b) The free-body diagram of the board and the person together. The scale at the head end pushes up with $F_1$, and the scale at the foot end with $F_2$. The weight $m_b g$ of the board acts at its middle, and the weight $m_p g$ of the person at the unknown distance $x$ from the soles.
:::

The point moves when the body changes its shape. Lift your arms over your head, and the centre of gravity rises by a few centimetres. A high jumper who bends over the bar can have the centre of gravity below the bar, outside the body, as Chapter 5 showed for the centre of mass.

## When the field is not uniform

A tall body feels a slightly weaker field at its top than at its foot, because $g$ falls as $1/r^2$ with the distance $r$ from the centre of the Earth. The upper parts then weigh a little less, and the centre of gravity lies a little below the centre of mass. How much?

Take a uniform tower of height $H$ on the ground, and tilt it by a small angle $\theta$, as in @fig:cg-tall-building. Take the weights of all the slices as vertical and parallel, and let only their size change with the height. A slice at the height $z$ has the weight $\mathrm{d}F = (M/H)\,g(z)\,\mathrm{d}z$ and the lever arm $z\sin\theta$ about the foot. The net torque is the torque of the whole weight $F = \int\mathrm{d}F$ at the height
$$ z_\text{cg} = \frac{\int_0^H z\,g(z)\,\mathrm{d}z}{\int_0^H g(z)\,\mathrm{d}z} . $$
With $g(z) = g_0 R^2/(R + z)^2 \approx g_0(1 - 2z/R)$, where $R$ is the radius of the Earth, the integrals give $z_\text{cg} \approx \tfrac12 H - H^2/(6R)$ to first order in $H/R$. For a uniform tower of $\qty{830}{m}$, about the height of the tallest building, the field at the top is $0.026$ percent weaker than at the foot, and $H^2/(6R) = (\qty{830}{m})^2/(6 \times \const{R_E_mean}) = \qty{1.8}{cm}$. The centre of gravity is $\qty{1.8}{cm}$ below the centre of mass, at $\qty{415}{m}$.

::: figure fig:cg-tall-building {fig=m1-10-cg-tall-building width=1}
A uniform tower in the field of the Earth, tilted, not to scale. The arrows show the weights of equal slices, which get shorter toward the top because the field gets weaker. The centre of mass CM is at half the height. The centre of gravity G, where the whole weight acts, is a little lower. For a tower of $\qty{830}{m}$ the gap is $\qty{1.8}{cm}$; the drawing makes it much larger.
:::

The gap is less than the width of a brick, so engineers ignore it. It matters for a long satellite in orbit. There the small difference of the weights at its two ends gives a torque, and this torque turns the satellite until its long axis points at the Earth. In a [field that is not uniform]{.idx key="centre of gravity!in a field that is not uniform"} the centre of gravity also depends on how the body is turned, so it is a useful point only when the field is nearly uniform.

::: check chk:centre-of-gravity
1. Where is the centre of gravity of a uniform ring? Of a uniform L made of two equal rods?
2. In the plumb-line method, why must the card be free to turn on the pin?
3. In @ex:person-cg the person moves the arms from the sides to above the head. Which scale reading grows?
4. The centre of mass and the centre of gravity of a body on the Moon: are they the same point? Explain.
:::
