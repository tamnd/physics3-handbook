---
title: Stability
---

A body in equilibrium can lose it after a small push. A pencil balanced on its point falls; the same pencil on its side rolls a little and stops; a box tilted a little falls back. The three equations of @eq:three-equations do not tell these cases apart, because they describe the position of equilibrium only, not the positions near it. To decide what happens after the push, look at the energy, as in @sec:energy-diagrams.

## The energy of the centre of gravity

In a uniform field the potential energy of a body is $U = Mgy_\mathrm{cg}$, where $y_\mathrm{cg}$ is the height of its centre of gravity: the sum of $m_i g y_i$ over the parts is $Mg$ times the mean height. So the energy diagram of a body that you tilt is the graph of the height of its centre of gravity against the tilt angle. An equilibrium is a point where this graph is level.

::: definition def:stability-of-equilibrium (Stability of equilibrium)
The **stability of an equilibrium** tells what happens to a body after a small push. The equilibrium is stable if the body comes back toward it, [unstable]{.idx key="equilibrium!unstable"} if the body moves away from it, and [neutral]{.idx key="equilibrium!neutral"} if the body stays in the new position. For a rigid body in a uniform field, the height of the centre of gravity decides. The equilibrium is stable where this height has a minimum, unstable where it has a maximum, and neutral where it does not change.
:::

A cone on its base is stable, because each tilt lifts its centre of gravity. A cone on its point is unstable, because each tilt lowers it. A cone on its side is neutral: it rolls, and its centre of gravity stays at one height. These are the three cases of @sec:energy-diagrams, with the height of the centre of gravity as the potential energy.

## The tipping angle of a box

A box of width $b$ and height $h$, with its centre of gravity at its centre, stands on a floor. Tilt it by the angle $\phi$ about its lower right edge, as @fig:stability-energy shows. The centre of gravity is at the distance $\tfrac12\sqrt{b^2 + h^2}$ from the edge, along a line at the angle $\arctan(b/h)$ to the vertical when $\phi = 0$. So its height is
$$ y_\mathrm{cg}(\phi) = \frac{h}{2}\cos\phi + \frac{b}{2}\sin\phi . $$
At $\phi = 0$ the slope of this graph is $b/2 > 0$: a small tilt lifts the centre of gravity, and the box falls back. The height grows until the centre of gravity is right above the edge, and then it falls. The box tips when you tilt it past that point.

::: definition def:tipping-angle (Tipping angle)
The **tipping angle** of a body that stands on a level surface is the tilt at which its centre of gravity is right above the edge about which it turns. For a box of width $b$ and height $h$ with its centre of gravity at its centre,
$$ \tan\phi_\text{tip} = \frac{b}{h} . $$ {#eq:tipping-angle}
:::

::: figure fig:stability-energy {fig=m1-10-stability-energy width=1 interactive=stability-energy}
A box of width $b = \qty{0.40}{m}$ and height $h = \qty{0.80}{m}$ tilted about its lower right edge. (a) The box at the tilts $0^\circ$, $15^\circ$ and $26.6^\circ$, with its centre of gravity and the vertical through it. (b) The height of the centre of gravity against the tilt. It rises from $\qty{0.40}{m}$ to a maximum of $\qty{0.447}{m}$ at the tipping angle $\phi_\text{tip} = 26.6^\circ$, and then falls. Left of the maximum the box falls back; right of it the box falls over. In the moving version the reader tilts the box.
:::

The rise of the centre of gravity is the energy barrier that a push must give: $Mg\,(\tfrac12\sqrt{b^2 + h^2} - \tfrac12 h)$. A wide, low box has a large tipping angle and a high barrier. A tall, narrow box has a small tipping angle, and a small push tips it. The tipping angle depends on the shape only, not on the mass. The barrier grows with the mass, so a heavy box needs a larger push to tip, but it tips at the same angle.

The rule holds for any body. The **base of support** of a body is the area on the ground inside the line around its points of contact. For a box it is the area of its bottom face, for a stool the triangle of its feet, and for a person the area of the two feet and the ground between them. A body on a level surface stands as long as the vertical line through its centre of gravity passes inside its base of support. It tips when the line passes the edge, and the angle at which this happens is its tipping angle. A person who carries a heavy bag in one hand leans the other way to keep the line inside the base. A robot that walks slowly keeps the point under its centre of gravity inside the area of the foot that stands on the ground.

::: example ex:bus-tipping (The tipping angle of a bus)
A bus has its centre of gravity $\qty{1.2}{m}$ above the road, halfway between the wheels, and the track, the distance between the left and right wheels, is $\qty{2.5}{m}$. On a platform that tilts sideways, at what angle does it tip?

*Solution.* The bus turns about the line of contact of its lower wheels, $\qty{1.25}{m}$ to the side of its centre of gravity. As for the box, it tips when the centre of gravity is above that line: $\tan\phi_\text{tip} = 1.25/1.2 = 1.04$, so $\phi_\text{tip} = 46^\circ$. A real bus tips at a smaller angle. Its springs and tyres let the body lean toward the low side, and this moves the centre of gravity toward the edge. Buses are tested on such a platform for this reason. A load on the roof raises the centre of gravity and lowers the tipping angle. @fig:tipping-angle (b) shows the bus at its tipping angle.
:::

::: figure fig:tipping-angle {fig=m1-10-tipping-angle width=1}
Three bodies at their tipping angles, each with its centre of gravity right above the edge of its base. (a) The box of @fig:stability-energy, $26.6^\circ$. (b) The bus of @ex:bus-tipping, $46^\circ$. (c) The Tower of Pisa as a rigid body on rigid ground, with its centre of gravity $\qty{22.6}{m}$ up and a base of $\qty{19.6}{m}$, $23^\circ$. Not to scale between the panels.
:::

## A stack of books

You can stack books so that the top one sticks out past the edge of the table. Each book must have the centre of gravity of all the books above it over its own surface, and the whole stack must have its centre of gravity over the table. Build from the top down, as the next example does.

::: example ex:book-stack (The overhang of a stack of books)
You have four equal books of length $\ell = \qty{20}{cm}$. How far past the edge of the table can the top book stick out?

*Solution.* Let the top book be book 1. Each set of the top $k$ books has its centre of gravity at the edge of book $k + 1$ below it, or of the table for $k = 4$, at the limit. Book 1 sticks out $\ell/2$ past book 2. The top two books have their centre of gravity at the edge of book 3. Put the origin there. Book 1 has its centre at $x_1$, book 2 at $x_2 = x_1 - \ell/2$, and $(x_1 + x_2)/2 = 0$ gives $x_2 = -\ell/4$: book 2 sticks out $\ell/4$ past book 3. In the same way book $k$ sticks out $\ell/(2k)$ past the book or table below it. The reason is that $k - 1$ books at the edge and one book with its centre $\ell/2$ inside must have their centre of gravity at the new edge. The total [overhang]{.idx} is
$$ \frac{\ell}{2}\left(1 + \frac12 + \frac13 + \frac14\right) = \frac{\ell}{2} \times 2.083 = 1.04\,\ell = \qty{21}{cm} . $$
With four books the top book lies past the edge of the table by more than its own length. In practice you leave a few millimetres of margin at each book.
:::

For $n$ books the overhang is $\tfrac{\ell}{2}\sum_{k=1}^{n} 1/k$. The sum grows without limit as $n$ grows, slowly, like $\ln n$ (math3:N1, Chapter 4). So a tall enough stack sticks out as far as you like, but an overhang of $2\ell$ needs $31$ books.

## The Tower of Pisa

The [Tower of Pisa]{.idx} is a tower of masonry nearly $\qty{60}{m}$ high, on a ring foundation of $\qty{19.6}{m}$ diameter. It started to lean during its construction, which began in 1173, and the lean grew for eight centuries. In 1993 the tower weighed $\qty{142}{MN}$, its centre of gravity was $\qty{22.6}{m}$ above the foundation, and it leaned at $5.5^\circ$ [@burland2009]. As a rigid body on rigid ground it would tip at $\arctan(9.8/22.6) = 23^\circ$, as @fig:tipping-angle (c) shows. Yet in 1990 the tower was closed, because its lean grew faster each year and its foundation was close to failure [@burland2009]. The ground under the tower is soft clay and silt. As the tower leans, the pressure under its south side grows, the soil there gives way, and the tower leans more. Engineers call this leaning instability. The rigid model of this chapter puts the limit at $23^\circ$; the soil put it much lower, only a little above the tilt that the tower had reached. @fig:pisa-tower shows the tower, its centre of gravity and its base, and @lab:leaning-tower takes the numbers further.

::: figure fig:pisa-tower {fig=m1-10-pisa-tower width=1}
The Tower of Pisa in the plane of its tilt, after the published values [@burland2009]. (a) The tower at $5.5^\circ$, as in 1993, with its centre of gravity $\qty{22.6}{m}$ above the foundation and $\qty{2.2}{m}$ to the south of the centre of the base, which is $\qty{19.6}{m}$ wide. (b) The tilt of $23^\circ$ at which a rigid tower on rigid ground would tip. The vertical through the centre of gravity then passes the south edge of the base.
:::

::: check chk:stability
1. A round pencil stands on its flat end, lies on its side, or stands on its point. Which equilibrium is stable, which is neutral and which is unstable?
2. A box is $\qty{0.30}{m}$ wide and $\qty{0.90}{m}$ high. What is its tipping angle? Does it change if you fill the box with sand to the top?
3. A person stands with the feet together and then with the feet apart. Which stance has the larger base of support, and why does a person on a moving bus stand with the feet apart?
4. Five equal books of length $\ell$ are stacked as in @ex:book-stack. What is the largest overhang?
:::
