---
title: The third law
---

Push on a wall with your hand, and the wall pushes on your hand. You feel this push as a pressure on your palm. Pull a friend on a skateboard with a rope while you stand on a second skateboard, and both of you roll toward each other. Forces always come in pairs. Each force on a body comes from a second body, and the first body pushes or pulls back on the second. This section makes the idea exact and shows where it is easy to get wrong.

## The law

::: law law:newton-third (Newton's third law) {evidence=xp:lodestone-iron}
When a body A exerts a force $\mathbf{F}_{\text{A on B}}$ on a body B, the body B exerts on A a force of the same size and of the opposite direction, at the same time:
$$ \mathbf{F}_{\text{B on A}} = -\mathbf{F}_{\text{A on B}}. $$ {#eq:third-law}
:::

This statement is **Newton's third law**. The two forces of the law are an **interaction pair**. The forces of an interaction pair have four properties:

- they act on two different bodies, one force on each;
- they have the same size and opposite directions;
- they are of the same kind: two contact forces, two gravitational forces or two magnetic forces;
- they start and stop together.

The first property is the one that matters most. The two forces of a pair act on different bodies, so they never cancel each other. To cancel, two forces must act on the same body. The second law of a body adds only the forces on that body.

The law holds for each kind of force in this volume. The pull of the Earth on the Moon is equal and opposite to the pull of the Moon on the Earth. The push of a hammer on a nail is equal and opposite to the push of the nail on the hammer. For these forces the two arrows also lie on the line that joins the two bodies. Newton tested the law with the experiment below.

::: experiment xp:lodestone-iron (Newton's lodestone and iron)
Newton put a lodestone, a natural magnet, in one vessel and a piece of iron in a second vessel. The two vessels floated side by side on still water. If the lodestone pulled the iron harder than the iron pulled the lodestone, the pair would push itself along the water and speed up for ever. Neither vessel drove the other: the pair came to rest [@newton1999, Scholium to the laws]. Newton also let pendulums of 10 feet collide, and found that the changes of motion of the two bobs were equal and opposite to within the errors of his marks.
:::

@fig:magnet-and-nail shows a modern form of the experiment with two carts on a level table.

::: figure fig:magnet-and-nail {fig=m1-03-magnet-and-nail width=0.9 alt="Two carts on a level track. Cart A of 0.60 kilograms carries a magnet and cart B of 0.30 kilograms carries a nail. Equal and opposite force arrows act on the two carts. A second row shows the carts where they meet, one third of the gap from the start of cart A."}
A magnet and a nail on two carts. (a) The magnet pulls the nail to the left and the nail pulls the magnet to the right with a force of the same size. (b) Cart B has half the mass of cart A, so it has twice the acceleration at each instant. The carts meet at one third of the gap from cart A.
:::

The carts start at rest and are released together. At each instant the two forces have the same size $F$, so $m_\text{A}a_\text{A} = m_\text{B}a_\text{B}$. The force grows as the carts come closer, but the ratio of the accelerations stays $a_\text{B}/a_\text{A} = m_\text{A}/m_\text{B} = 2$. So each distance that cart B moves is twice the distance that cart A moves in the same time. For a gap of \qty{0.30}{m}, cart A moves \qty{0.10}{m} and cart B moves \qty{0.20}{m} before they meet. Chapter 5 shows that this result is the conservation of momentum.

## A book on a table

A book rests on a table. @fig:third-law-pairs shows the four forces of the problem. The Earth pulls the book down with the weight $\mathbf{F}_g$. The book pulls the Earth up with the force $-\mathbf{F}_g$, which acts on the Earth. The table pushes the book up with the normal force $\mathbf{F}_N$, and the book pushes the table down with $-\mathbf{F}_N$.

::: figure fig:third-law-pairs {fig=m1-03-third-law-pairs width=0.9 alt="A book on a table on the Earth with four force arrows in two colours. The weight of the book down and the pull of the book on the Earth up form one pair. The normal force of the table on the book up and the push of the book on the table down form the second pair."}
The two interaction pairs of a book on a table. Pair 1 (gravitational): the Earth pulls the book and the book pulls the Earth. Pair 2 (contact): the table pushes the book and the book pushes the table. Only two of the four forces act on the book: $\mathbf{F}_g$ and $\mathbf{F}_N$. They are equal and opposite here, but they are not a pair.
:::

On the book there are two forces, $\mathbf{F}_g$ and $\mathbf{F}_N$. The book does not accelerate, so the second law gives $F_N = F_g$. These two forces are equal and opposite, but they are not an interaction pair. They act on the same body, and they are of two kinds. The second law makes them equal, not the third law. Put the table in a lift that speeds up going up, and $F_N$ becomes larger than $F_g$, as in @ex:lift-scale. The forces of a pair stay equal in all cases.

## The horse and the cart

An old puzzle goes like this. A horse pulls a cart. By the third law, the cart pulls the horse back with a force of the same size. So the two forces cancel, and the horse can never start the cart. Where is the error?

The error is to add forces that act on two bodies. Draw one free-body diagram for each body, as in @fig:horse-and-cart. The cart feels the pull $F_T$ of the rope forward and a friction $F_f$ of the road back. The horse feels the pull $F_T$ of the rope back and the push $F_\text{h}$ of the ground on its hooves forward. The hooves push the ground back with $F_\text{h}$, and the ground pushes the horse forward with $F_\text{h}$: this is a third interaction pair.

::: figure fig:horse-and-cart {fig=m1-03-horse-and-cart width=1 alt="Top: a horse pulls a cart through a rope on a road. Below, three free-body diagrams. The cart has the rope pull forward and the road friction back. The horse has the rope pull back and the ground push forward, which is longer. The ground has the push of the hooves back and the friction of the cart wheels forward."}
The horse and the cart, with the horizontal forces only. (a) The set-up. (b) The cart: the rope pulls it forward with $F_T$ = \qty{450}{N} and the road holds it back with $F_f$ = \qty{300}{N}. (c) The horse: the rope pulls it back with \qty{450}{N} and the ground pushes it forward with $F_\text{h}$ = \qty{700}{N}. (d) The ground: the hooves push it back with \qty{700}{N} and the wheels push it forward with \qty{300}{N}. The two forces of each pair have the same colour.
:::

Take a horse of \qty{500}{kg}, a cart of \qty{300}{kg} and a friction of \qty{300}{N} on the cart, and let the two speed up at $a = \qty{0.50}{m/s^2}$. The second law for the cart gives $F_T - F_f = m_\text{cart}a$, so $F_T = \qty{300}{N} + \qty{300}{kg} \times \qty{0.50}{m/s^2} = \qty{450}{N}$. The second law for the horse gives $F_\text{h} - F_T = m_\text{horse}a$, so $F_\text{h} = \qty{450}{N} + \qty{250}{N} = \qty{700}{N}$. The horse moves because the ground pushes it forward harder than the rope pulls it back. The cart moves because the rope pulls it forward harder than the road holds it back. On ice the ground cannot push the hooves forward with \qty{700}{N}, and the horse slips.

## Walking

When you walk, your foot pushes back on the floor through friction. By the third law the floor pushes your foot forward with a force of the same size, and this forward force speeds you up. @fig:walking-forces shows the pair. You cannot walk on a floor with no friction, such as smooth ice: the foot slides back, and nothing pushes you forward. A car is the same. The wheels push the road back, and the road pushes the car forward. The engine is inside the car, and an internal force cannot speed up the car (@sec:free-body-diagrams).

::: figure fig:walking-forces {fig=m1-03-walking-forces width=0.85 alt="A person walks to the right on a floor. At the rear foot, a force arrow of the floor on the foot points forward and up, and a force arrow of the foot on the floor points back and down."}
Walking. The foot pushes the floor back and down, and the floor pushes the foot forward and up with a force of the same size. The forward part is a friction force. The pair acts on the walker and on the Earth, so the Earth gets an equal push back, and an acceleration $10^{23}$ times smaller than the walker.
:::

Your push on the floor speeds up the Earth too. A walker of \qty{70}{kg} who speeds up at \qty{1.0}{m/s^2} pushes the Earth back with \qty{70}{N}. The Earth has a mass of \qty{5.97e24}{kg}, so its acceleration is $\qty{70}{N} / (\qty{5.97e24}{kg}) = \qty{1.2e-23}{m/s^2}$. No instrument can measure this, but the law says that it is there.

## Where the law fails

Two electric charges at rest push or pull each other with equal and opposite forces, as the law requires. For two charges that move, the law can fail. A moving charge makes a magnetic field, and the magnetic forces between two charges that move at right angles to each other are not equal and opposite. The missing momentum is in the electromagnetic field between the charges. The total momentum of the charges and the field stays constant (volume E1). The third law is a special form of the conservation of momentum, and that law holds in all cases. In this volume the forces between bodies act through contact or through gravity, and for them the third law holds to the precision of each measurement.

::: check chk:third-law
1. A truck and a small car collide head-on. Which force is larger: the force of the truck on the car or the force of the car on the truck? Which body has the larger acceleration?
2. A book lies on a table. Name the pair of the normal force of the table on the book.
3. An apple falls from a tree. The Earth pulls the apple with \qty{1.5}{N}. With what force does the apple pull the Earth, and in which direction?
:::
