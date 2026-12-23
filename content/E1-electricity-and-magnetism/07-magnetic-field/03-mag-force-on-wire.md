---
title: The force on a current
---

Lay a finger lightly on the cone of a loudspeaker that plays a low note, and you feel the cone shake. Behind the cone a coil of wire carries the current of the music through a magnetic field, and the field pushes the wire. This force also drives every [electric motor]{.idx}. It is not a new force. A current in a wire is a flow of charges, so the wire feels the sum of the forces on them. [Ampère]{.idx key="Ampère, André-Marie"} found the forces on currents in the autumn of 1820, within weeks of the news of Oersted's needle. This section finds the force on a short piece of wire, then on a straight wire, a curved wire and a closed loop.

## The force on a piece of wire

Hang a short piece of wire between the poles of a magnet, as in @fig:mag-jumping-wire, and connect its ends to a battery. The wire jumps sideways. Reverse the current, or turn the magnet over, and it jumps the other way. A wire along the field does not move. The force is at a right angle to the wire and to the field, as the force on a single charge is.

::: figure fig:mag-jumping-wire {fig=e1-07-jumping-wire width=0.9}
A wire hangs between the poles of a horseshoe magnet, where the field $\mathbf{B}$ points from N to S, toward the bottom of the drawing. (a) With no current the wire hangs straight down. (b) With a current $I$ out of the page the wire swings to the right, along $I\boldsymbol{\ell}\times\mathbf{B}$. With the current reversed, it swings to the left.
:::

::: derivation der:mag-wire-force (The force on a current element)
Take a short piece of wire of length $\mathrm{d}\ell$ and cross-section $A$, in a field $\mathbf{B}$. It holds $n$ carriers per volume, each with the charge $q$, and they move along the wire with the mean velocity $\mathbf{v}_\mathrm{d}$, the drift velocity of Chapter 6. Each carrier feels the force $q\mathbf{v}_\mathrm{d}\times\mathbf{B}$ on average. The piece holds $nA\,\mathrm{d}\ell$ carriers, so the force on all of them is
$$ \mathrm{d}\mathbf{F} = nA\,\mathrm{d}\ell\; q\mathbf{v}_\mathrm{d}\times\mathbf{B} . $$
The current in the wire is $I = nqv_\mathrm{d}A$ (Chapter 6). Let $\mathrm{d}\boldsymbol{\ell}$ be the vector of length $\mathrm{d}\ell$ along the wire, in the direction of the current. For positive carriers it points along $\mathbf{v}_\mathrm{d}$, so $nAq\,\mathrm{d}\ell\,\mathbf{v}_\mathrm{d} = I\,\mathrm{d}\boldsymbol{\ell}$, and
$$ \mathrm{d}\mathbf{F} = I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B} . $$ {#eq:mag-wire-element}
For negative carriers, $q$ and $\mathbf{v}_\mathrm{d}$ both change sign, and $q\mathbf{v}_\mathrm{d}$ is the same. So @eq:mag-wire-element holds for either sign of the carriers.
:::

The force acts on the moving carriers. They cannot leave the wire, so they push on the metal, and the whole wire moves. @eq:mag-wire-element does not show the sign of the carriers: a current of electrons to the left and a current of positive charges to the right feel the same force. A later section of this chapter, on the Hall effect, finds a small effect that does show the sign.

For a straight wire of length $\ell$ in a uniform field, all the pieces feel the same force, and they add:
$$ \mathbf{F} = I\,\boldsymbol{\ell}\times\mathbf{B} , \qquad F = I\ell B\sin\theta , $$ {#eq:mag-wire-force}
where the vector $\boldsymbol{\ell}$ has the length of the wire and the direction of the current, and $\theta$ is the angle between the wire and the field (@fig:mag-wire-element). The second form of the tesla in @eq:mag-tesla comes from here: a wire one metre long with one ampere at a right angle to a field of one tesla feels a force of one newton.

::: figure fig:mag-wire-element {fig=e1-07-wire-element width=0.8}
A straight wire with the current $I$ makes the angle $\theta$ with a uniform field $\mathbf{B}$. Each element $\mathrm{d}\boldsymbol{\ell}$ feels the force $I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B}$, out of the page here. The forces on all the elements are equal, and the force on the whole wire is $I\ell B\sin\theta$.
:::

::: example ex:mag-wire-earth (A wire in the field of the Earth)
A straight wire of length $\ell = \qty{1.0}{m}$ carries a current $I = \qty{10}{A}$ at a right angle to the field of the Earth, $B = \qty{50}{\mu T}$. Find the force on it.

By @eq:mag-wire-force,
$$ F = I\ell B = \qty{10}{A} \times \qty{1.0}{m} \times \qty{50e-6}{T} = \qty{0.50}{mN} . $$
This is the weight of about 50 mg, two grains of rice. A metre of household wire has a mass of some tens of grams, so you do not see the wire move.
:::

::: example ex:mag-power-line (A transmission line)
A line for direct current runs from west to east and carries $I = \qty{1000}{A}$ toward the east. At its place the field of the Earth has a part $B_\mathrm{N} = \qty{20}{\mu T}$ toward the north and a part $B_\mathrm{d} = \qty{45}{\mu T}$ straight down. Find the force on a span of length $\ell = \qty{100}{m}$.

Take $x$ to the east, $y$ to the north and $z$ up. Then $\boldsymbol{\ell} = \ell\hat{\mathbf{x}}$ and $\mathbf{B} = B_\mathrm{N}\hat{\mathbf{y}} - B_\mathrm{d}\hat{\mathbf{z}}$. With $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$ and $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$,
$$ \mathbf{F} = I\ell B_\mathrm{N}\,\hat{\mathbf{z}} + I\ell B_\mathrm{d}\,\hat{\mathbf{y}} . $$
The part toward the north is $F_\mathrm{N} = I\ell B_\mathrm{d} = \qty{4.5}{N}$, and the upward part is $F_\mathrm{up} = I\ell B_\mathrm{N} = \qty{2.0}{N}$. The span has a mass of a few hundred kilograms, so these forces are tiny next to its weight.
:::

## A wire between the poles of a magnet

With a kitchen scale you can measure a magnetic field. Put a magnet on the scale. Hold a straight wire fixed in the gap between its poles, at a right angle to the field, as in @fig:mag-balance. When a current flows, the field pushes the wire up or down with the force $I\ell B$. By Newton's third law the wire pushes the magnet the other way with the same force, and the reading of the scale changes.

::: figure fig:mag-balance {fig=e1-07-balance width=0.85}
A magnet stands on a scale, and a wire held by a stand passes through the gap between its poles, at a right angle to the field. (a) The forces: the field pushes the wire up with $I\boldsymbol{\ell}\times\mathbf{B}$, and the wire pushes the magnet down with an equal force. (b) The change of the reading against the current, for $B = \qty{0.20}{T}$ over $\ell = \qty{4.0}{cm}$. It is a straight line through zero.
:::

::: example ex:mag-balance (A field from a scale)
In the set-up of @fig:mag-balance the field fills a length $\ell = \qty{4.0}{cm}$ of the wire, and the field in the gap is $B = \qty{0.20}{T}$. A current $I = \qty{1.5}{A}$ flows. By how much does the reading of the scale change?

The force on the wire is
$$ F = I\ell B = \qty{12}{mN} . $$
A scale shows a force as the mass whose weight it is, so the reading changes by $\Delta m = F/g = \qty{1.22}{g}$. A kitchen scale with a resolution of $\qty{0.01}{g}$ sees this well. Turn the question round: from the change of the reading, the current and the length, $B = g\,\Delta m/(I\ell)$ gives the field.
:::

## A curved wire and a closed loop

A wire need not be straight. In a uniform field, add the forces @eq:mag-wire-element along a curved wire from the point $a$ to the point $b$:
$$ \mathbf{F} = \int_a^b I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B} = I\left(\int_a^b \mathrm{d}\boldsymbol{\ell}\right)\times\mathbf{B} = I\,\boldsymbol{\ell}_{ab}\times\mathbf{B} , $$ {#eq:mag-curved-wire}
where $\boldsymbol{\ell}_{ab}$ is the vector from $a$ to $b$. The current $I$ and the field $\mathbf{B}$ are the same at every piece, so they come out of the integral. The sum of the small steps $\mathrm{d}\boldsymbol{\ell}$ along the wire is the single step from $a$ to $b$. In a uniform field, a curved wire feels the same force as a straight wire between the same ends (@fig:mag-curved-wire).

::: figure fig:mag-curved-wire {fig=e1-07-curved-wire width=0.8}
A curved wire and a straight wire join the same points $a$ and $b$ in a uniform field out of the page, and carry the same current. The forces on the small pieces of the curved wire point in many directions, but their sum is the force on the straight wire, $I\boldsymbol{\ell}_{ab}\times\mathbf{B}$.
:::

Now close the wire into a loop, so that $b = a$. The vector from $a$ to $a$ is zero.

::: proposition prop:mag-closed-loop (No net force on a loop in a uniform field)
A closed loop of wire with a steady current $I$, of any shape, in a uniform field $\mathbf{B}$ feels no net force:
$$ \mathbf{F} = I\left(\oint \mathrm{d}\boldsymbol{\ell}\right)\times\mathbf{B} = \mathbf{0} . $$ {#eq:mag-closed-loop}
:::

::: proof
The loop starts and ends at the same point, so the steps $\mathrm{d}\boldsymbol{\ell}$ add to zero, $\oint \mathrm{d}\boldsymbol{\ell} = \mathbf{0}$, and @eq:mag-curved-wire with $\boldsymbol{\ell}_{ab} = \mathbf{0}$ gives $\mathbf{F} = \mathbf{0}$.
:::

For a rectangular loop the result is easy to see (@fig:mag-loop-uniform). The two sides with opposite currents feel equal and opposite forces. In panel (a), with $\mathbf{B}$ in the plane of the loop, the two sides along $\mathbf{B}$ feel no force, and the other two feel forces out of the page and into the page. These forces add to zero, but they do not act along one line, so they make a torque that turns the loop. The next section of the chapter computes this torque, the torque that turns a compass needle and a motor. In panel (b), with $\mathbf{B}$ at a right angle to the loop, all four forces lie in the plane of the loop and point outward. They stretch the loop, but they make no net force and no torque.

::: figure fig:mag-loop-uniform {fig=e1-07-loop-uniform width=0.95}
A rectangular loop with the current $I$ in a uniform field. (a) $\mathbf{B}$ lies in the plane of the loop, toward the right. The sides along $\mathbf{B}$ feel no force. The left side feels a force out of the page and the right side a force into the page. The net force is zero, but the two forces turn the loop. (b) $\mathbf{B}$ points out of the page, at a right angle to the loop. The four forces point outward in the plane and add to zero.
:::

In a field that is not uniform, the forces on the two sides of a loop are not equal, and a net force is left. This is how a magnet pulls on a loop, and on another magnet. Chapter 9 uses it to explain why a magnet picks up iron.

## The loudspeaker

A [loudspeaker]{.idx} turns a current into a force. A coil of thin wire, the [voice coil]{.idx}, sits in the narrow gap of a ring-shaped magnet (@fig:mag-loudspeaker). In the gap the field points out from the centre, along the radius, at each point of the coil. Each piece of the coil runs round the circle, at a right angle to the field. So @eq:mag-wire-element gives each piece a force along the axis of the coil, and all these forces point the same way. With $N$ turns of radius $a$, the length of wire in the field is $\ell = 2\pi aN$, and the force on the coil is
$$ F = I\ell B = 2\pi a N I B . $$ {#eq:mag-loudspeaker}
The coil is glued to a light cone of paper. When the current of the music changes, the force changes with it, and the cone pushes the air.

::: figure fig:mag-loudspeaker {fig=e1-07-loudspeaker width=0.95}
(a) A loudspeaker cut in half. A ring-shaped magnet with an iron core makes a field along the radius in a narrow gap. The voice coil sits in the gap and is fixed to the cone. (b) The coil seen from the front. The field points outward at each point, the current goes round the coil in the sense of a clock, and $I\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{B}$ points out of the page at every piece. The forces add to a force along the axis.
:::

::: example ex:mag-loudspeaker (The force on a voice coil)
A voice coil has $N = 50$ turns of radius $a = \qty{1.25}{cm}$ in a gap where $B = \qty{1.0}{T}$. Find the force for a current $I = \qty{0.50}{A}$.

By @eq:mag-loudspeaker,
$$ F = 2\pi aNIB = \qty{1.96}{N} . $$
This is the weight of about $\qty{200}{g}$, but the coil and the cone have a mass of some grams. So the force gives them a large acceleration, and the cone can move back and forth thousands of times each second.
:::

::: check chk:mag-force-on-wire
1. A wire runs north and south and carries a current toward the north. The field points straight down. Which way is the force on the wire?
2. A wire of length $\qty{0.20}{m}$ carries $\qty{3.0}{A}$ at the angle $30^\circ$ to a field of $\qty{0.40}{T}$. Find the size of the force.
3. A wire bent into a half circle of radius $R$ joins two points at the distance $2R$. The field is uniform and at a right angle to the plane of the half circle. Find the force on it.
4. A coil of any shape carries a current in a uniform field. Can it move off along a straight line? Can it turn?
:::
