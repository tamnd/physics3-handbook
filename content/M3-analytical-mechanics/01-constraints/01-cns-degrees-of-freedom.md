---
title: Counting the ways to move
---

Before you write any equation for a system, it pays to know how many numbers its motion needs. A bead on a hoop needs one; a fly in a room needs three. The count tells you how many equations of motion to expect, and it warns you when a set of coordinates has too many or too few. This section learns to count.

## One number or three

Look at the systems of @fig:cns-count-gallery. A bead threaded on a straight wire can only slide along it, so one number, its distance from one end, fixes its place. A pendulum that swings in a plane needs one number too, the angle of the string. A door on its hinges needs one, the angle by which it is open. A fly in a room needs three, its $x$, $y$ and $z$.

::: figure fig:cns-count-gallery {fig=m3-01-count-gallery width=1}
Systems with the number of coordinates that fix them. (a) A bead on a straight wire: one. (b) A pendulum in a plane: one. (c) A double pendulum in a plane: two. (d) A dumbbell, two balls joined by a rod, free in space: five. (e) A rigid body free in space: six, from three points of it.
:::

The bead, the pendulum and the door are not free. The wire, the string and the hinges stop most of the motions that a free body could make. In the words of M1, each of them is a [[constraint]] (@sec:free-body-diagrams). A constraint is a limit on the motion that the forces of some part of the system enforce. M1 used constraints to link the accelerations of bodies, as for the two masses of the Atwood machine. Here we use them to count.

## The count

Take a system of $N$ particles. Free, each particle needs three coordinates, so the system needs $3N$. Each constraint that can be written as one equation between the coordinates removes one of them. The **number of degrees of freedom** of the system is the number of coordinates that remain free to change: with $k$ independent equations of constraint,

$$
n = 3N - k .
$$ {#eq:cns-count}

For particles that stay in one plane, start from $2N$ in place of $3N$. A pendulum in a plane has $N = 1$ and one equation, $x^2 + y^2 = l^2$ for the length $l$ of the string, so $n = 2 - 1 = 1$. A pendulum free to swing in any direction, a spherical pendulum, has $n = 3 - 1 = 2$.

::: example ex:cns-double-pendulum-count (The double pendulum)
*Problem.* A double pendulum is a pendulum that hangs from the bob of another, as in @fig:cns-count-gallery(c). Both swing in one vertical plane. How many degrees of freedom does it have?

*Solution.* Two bobs in space need $3N = 6$ coordinates. The plane gives one equation for each bob, $z_1 = 0$ and $z_2 = 0$. The upper rod fixes the distance of bob 1 from the pivot, $x_1^2 + y_1^2 = l_1^2$. The lower rod fixes the distance between the bobs, $(x_2 - x_1)^2 + (y_2 - y_1)^2 = l_2^2$. So $k = 4$ and $n = 6 - 4 = 2$.

*Check.* Count in the plane from the start: $2N = 4$ coordinates and two rods, $4 - 2 = 2$. Two angles, one for each rod, fix the shape, and the count agrees.
:::

## A rigid body has six

A [[rigid-body|rigid body]] is a set of particles whose distances from one another never change. A brick has about $10^{25}$ atoms, yet it does not need $3 \times 10^{25}$ numbers. How many does it need?

Pick three points of the body that do not lie on one line (@fig:cns-rigid-points). They need nine coordinates, and their three distances $AB$, $BC$ and $CA$ are fixed: $9 - 3 = 6$. Any other point P of the body is fixed by its three distances to A, B and C. It adds three coordinates and three constraints, and so nothing to the count. A rigid body free in space has six degrees of freedom: three for the place of one point, and three for the way the body is turned about it.

::: figure fig:cns-rigid-points {fig=m3-01-rigid-points width=0.8}
Three points of a rigid body that do not lie on one line, A, B and C, and their three fixed distances. Any fourth point P is fixed by its distances to A, B and C.
:::

A dumbbell, two small balls on a thin rod, has $6 - 1 = 5$. All its mass lies on the line of the rod, so it has no third point off that line. A turn about the rod moves neither ball, and the sixth number has nothing to describe.

## Triangles and squares

Why are bridges and cranes built of triangles? The count of degrees of freedom gives the answer (@fig:cns-frames). Take rods joined at their ends by pins that let them turn, all in one plane. A triangle has three joints, $2 \times 3 = 6$ coordinates, and three rods: $6 - 3 = 3$. Those three are the motions of the whole triangle in the plane: two shifts and one turn. So the triangle cannot change its shape.

::: figure fig:cns-frames {fig=m3-01-frames width=0.9}
Frames of rods joined by pins, in a plane. (a) A triangle: three joints, three rods, three degrees of freedom, all of them motions of the whole frame. (b) A square: four joints, four rods, four degrees of freedom. The fourth is a shear that turns the square into a rhombus. (c) A diagonal rod removes the shear.
:::

A square has four joints and four rods: $8 - 4 = 4$. That is one more than the three motions of the whole frame. The extra degree of freedom is a shear, which leans the square over into a rhombus while every rod keeps its length. A fifth rod along one diagonal removes it, and the frame becomes two triangles.

A second diagonal adds a sixth rod, and @eq:cns-count would give $8 - 6 = 2$. But a frame in a plane can always shift and turn, so it has at least three degrees of freedom. The second diagonal adds nothing new. Its length is already fixed by the other five rods, and its equation follows from theirs. In @eq:cns-count only independent constraints count.

::: check chk:cns-count
1. How many degrees of freedom does a bead on a circular hoop have? What about a bead on a hoop that you hold in your hand and wave about?
2. Three balls are joined in a row by two rods with pins at the joints, all on a smooth table. Count the degrees of freedom.
3. A molecule of water is three atoms held in a bent shape that does not change. Count its degrees of freedom.
4. Why does a pair of scissors lying flat on a table have four degrees of freedom?
:::
