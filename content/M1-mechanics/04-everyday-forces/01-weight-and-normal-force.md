---
title: Weight and the normal force
---

Every body near the Earth has a weight, and every body that rests on something has a normal force on it. These two forces appear in almost every free-body diagram of this volume. They often have the same size, and this makes them easy to confuse. This section shows that they are different forces, with different causes, and that the normal force changes with the motion while the weight does not.

## Weight

Drop a stone, a book or a ball in still air, and each one falls with the same acceleration $\mathbf{g}$, of size about $\const{g}$, toward the ground. Chapter 1 measured this acceleration. By Newton's second law (Chapter 3), a body of mass $m$ that falls with acceleration $\mathbf{g}$ has a net force $m\mathbf{g}$ on it. In free fall the only force is the pull of the Earth, so this pull is $m\mathbf{g}$.

::: definition def:weight (Weight)
The **weight** of a body is the gravitational force of the Earth on it:
$$ \mathbf{F}_g = m\mathbf{g}. $$
It points down, toward the centre of the Earth, and its size is $F_g = mg$. Its unit is the newton.
:::

<!-- phb:allow U008 9.81 N is the weight of the bag of 1.0 kg, not the constant g -->
Weight is a force, and mass is not. A bag of sugar of mass 1.0 kg has a weight of $\qty{1.0}{kg} \times \const{g} = \qty{9.81}{N}$. On the Moon its mass is still 1.0 kg, but its weight is about one sixth as large, because the Moon pulls less than the Earth. In everyday speech "weight" often means mass, as on a label that says "weight 1 kg". In this book weight is always a force, in newtons.

The weight acts on every part of the body. In a free-body diagram we draw it as one arrow from the centre of the body. Chapter 5 shows that this is correct for the motion of the centre of mass. Chapter 8 shows that it is also correct for the torque, when $\mathbf{g}$ is the same at every point of the body.

The value of $g$ changes a little from place to place on the Earth, by less than 1 percent. Chapter 11 explains the change with height, and Chapter 13 explains the part that comes from the rotation of the Earth. In this chapter we use $g = \qty{9.81}{m/s^2}$.

## The normal force

A book lies at rest on a table. Its weight pulls it down, and yet it does not accelerate. So by Newton's second law some other force on the book must cancel the weight. The table provides this force. @fig:weight-and-normal shows the book, its free-body diagram, and the force of the book on the table.

::: figure fig:weight-and-normal {fig=m1-04-weight-and-normal width=1.0}
(a) A book at rest on a table. (b) The free-body diagram of the book: its weight $\mathbf{F}_g$ and the normal force $\mathbf{F}_N$ of the table. They have the same size because the book does not accelerate. (c) The book pushes down on the table with $-\mathbf{F}_N$. This force, not the weight, is the third-law partner of $\mathbf{F}_N$.
:::

::: definition def:normal-force (Normal force)
The **normal force** $\mathbf{F}_N$ is the force that a surface exerts on a body that touches it, at a right angle to the surface. "Normal" means perpendicular. A surface can push a body, but it cannot pull it, so $F_N \ge 0$.
:::

How does a table know how hard to push? The table is not rigid. Under the book its top bends by a small amount, far too small to see, and the atoms of its surface move closer to the atoms below them. The bent table pushes back, as a compressed spring does. The table bends until its push equals what the book needs to stay at rest. A stiff surface reaches this push with a small bend, and a soft cushion with a large one, but the push is the same.

So the normal force has no formula of its own. It is a [constraint force]{.idx}: it takes the value that keeps the body from moving into the surface. You find it from Newton's second law, after you know the motion. @fig:normal-adjusts shows three cases for a book of mass 1.0 kg. The book is at rest each time, so the net force is zero, and the normal force changes from case to case.

::: figure fig:normal-adjusts {fig=m1-04-normal-adjusts width=1.0}
<!-- phb:allow U008 9.81 N is the weight of the book of 1.0 kg, not the constant g -->
The normal force on a book of 1.0 kg at rest on a table, drawn to scale. (a) No other force: $F_N = F_g = \qty{9.81}{N}$. (b) A hand presses down with 5.0 N: $F_N = \qty{14.81}{N}$. (c) A string pulls up with 5.0 N: $F_N = \qty{4.81}{N}$. The weight is the same each time.
:::

<!-- phb:allow U008 9.81 N is the weight of the book of 1.0 kg, not the constant g -->
If the string of @fig:normal-adjusts pulls up with more than 9.81 N, the equation gives a negative $F_N$. A surface cannot pull, so the book leaves the table instead. The same test tells you when a car leaves the road at the top of a hill, and when a cart leaves the track at the top of a loop (Section 4.7).

::: pitfall
The weight and the normal force on a book at rest have the same size and opposite directions, but they are not a pair of forces of Newton's third law. They act on the same body, the book, and they have different causes. The partner of the weight is the pull of the book on the Earth. The partner of the normal force is the push of the book on the table, panel (c) of @fig:weight-and-normal. The two forces on the book cancel because the book does not accelerate, not because of the third law.
:::

## Apparent weight

You cannot feel your weight. You feel the forces of the surfaces that hold you up: the floor on your feet, the chair on your body. A [bathroom scale]{.idx} measures the same thing. A spring inside it is compressed by the force on its plate, and the display shows this force divided by $g$, in kilograms. So the scale measures the normal force on you, not your weight.

::: definition def:apparent-weight (Apparent weight)
The **apparent weight** of a body is the size of the force with which a support holds it up. For a body on a scale it is the normal force $F_N$ of the scale.
:::

In a room at rest the two are equal. In a [lift]{.idx sub="apparent weight in a"} that accelerates they are not. Take the axis $y$ up, and let the lift have the acceleration $a_y$. The forces on you are your weight $-mg$ and the normal force $F_N$ of the scale, so Newton's second law gives $F_N - mg = m a_y$, or
$$ F_N = m\,(g + a_y). $$ {#eq:apparent-weight}
When the lift speeds up on its way up, $a_y > 0$ and the scale reads more than your mass. When it slows down on its way up, $a_y < 0$ and the scale reads less. @fig:lift-scale shows the record of a ride.

::: figure fig:lift-scale {fig=m1-04-lift-scale width=1.0}
The reading of a bathroom scale during a ride up, for a person of mass 70 kg. The lift speeds up at $\qty{1.2}{m/s^2}$, moves at a constant speed, and slows at $\qty{1.5}{m/s^2}$. The reading is $F_N/g$ from @eq:apparent-weight. This is a simulated run with a noise of 0.3 kg, not a measurement.
:::

::: example ex:lift (A lift that slows down)
A person of mass 70 kg stands on a bathroom scale in a lift. The lift moves up and slows down at $\qty{1.5}{m/s^2}$. What does the scale read? What does it read when the lift moves down and slows down at the same rate?

@fig:ex-lift-fbd shows the free-body diagram. The lift moves up and slows down, so its acceleration points down: $a_y = \qty{-1.5}{m/s^2}$. From @eq:apparent-weight,
$$ F_N = \qty{70}{kg} \times (\const{g} - \qty{1.5}{m/s^2}) = \qty{581.7}{N}. $$
The scale shows $\qty{581.7}{N} / \const{g} = \qty{59.3}{kg}$. The person seems to be 10.7 kg lighter.

When the lift moves down and slows down, the acceleration points up: $a_y = \qty{+1.5}{m/s^2}$. Then $F_N = \qty{70}{kg} \times \qty{11.31}{m/s^2} = \qty{791.7}{N}$, and the scale shows 80.7 kg. Only the direction of the acceleration counts, not the direction of the motion.
:::

::: figure fig:ex-lift-fbd {fig=m1-04-ex-lift-fbd width=0.8}
@ex:lift. (a) The lift moves up, with the velocity $\mathbf{v}$, and slows down, so its acceleration $\mathbf{a}$ points down. (b) The free-body diagram of the person, to scale: the weight of 686.7 N and the normal force of 581.7 N. The net force of 105 N points down, along $\mathbf{a}$.
:::

If the cable of the lift breaks, the lift and the person fall together with $a_y = -g$. Then $F_N = 0$, and the scale reads zero. The person still has a weight of 686.7 N, but nothing holds the person up. This is the state of an astronaut in orbit. At a height of 400 km the weight is about 89 percent of its value on the ground. But the apparent weight is zero, because the astronaut and the station fall together (Chapter 12).

::: check chk:weight-and-normal-force
1. A box of 2.0 kg rests on the floor, and you push down on it with 15 N. What is the normal force of the floor on the box?
2. A lift moves down and speeds up at $\qty{2.0}{m/s^2}$. What does a bathroom scale show for a person of 60 kg?
3. A book rests on a table. Name the third-law partner of its weight, and the third-law partner of the normal force on it.
4. A child of 30 kg stands on a scale in a lift. The scale shows 33 kg. Can you tell whether the lift moves up or down? What can you tell?
:::
