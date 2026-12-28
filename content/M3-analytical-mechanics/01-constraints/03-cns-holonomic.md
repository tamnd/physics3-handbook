---
title: Constraints as equations
---

The hoop, the string of a pendulum and the rods of a frame all fix a relation between positions. Such a relation is an equation, and each equation removes one coordinate. Not every constraint is that kind, and the ones that are come in several sorts. A hoop may turn, and a ball may leave the dome it rolls on. This section sorts the constraints that are equations, and works the Atwood machine of M1 in the new way.

## Holonomic constraints

A constraint that can be written as an equation between the positions of the particles, and perhaps the time,

$$
f(\mathbf{r}_1, \mathbf{r}_2, \ldots, \mathbf{r}_N, t) = 0 ,
$$ {#eq:cns-holonomic}

is a **holonomic constraint**. Hertz gave the name in 1894, from the Greek for "whole law" [@hertz1894]. The hoop, $x^2 + y^2 - R^2 = 0$, is holonomic. So is a rod between two particles, $\lvert\mathbf{r}_2 - \mathbf{r}_1\rvert - l = 0$, and a plane, $z = 0$. Each independent equation of this kind removes one coordinate, and that is how @eq:cns-count counted.

With $k$ holonomic constraints you can, in principle, solve the $k$ equations for $k$ of the coordinates. The other $3N - k$ are then free, and they make a set of generalized coordinates. In practice you seldom solve anything. You choose coordinates in which the equations hold by themselves, as the angle did for the hoop.

## The Atwood machine, the new way

M1 found the acceleration of the Atwood machine with a free-body diagram for each mass and the tension of the string (@eq:atwood-a). The string is a holonomic constraint. If $y_1$ and $y_2$ are the heights of the two masses, the length of the string fixes their sum: $y_1 + y_2 = \text{const}$. So the machine has one degree of freedom.

::: example ex:cns-atwood (The Atwood machine, two ways)
*Problem.* Two masses, $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{1.5}{kg}$, hang from a light string over a light, smooth pulley. Find the acceleration of mass 1, and then the tension.

*Solution by Newton's laws.* The free-body diagrams of @fig:cns-atwood (left) give $F_\mathrm{T} - m_1 g = m_1 a$ for mass 1, going up, and $m_2 g - F_\mathrm{T} = m_2 a$ for mass 2, going down. Two equations, two unknowns. Their sum removes $F_\mathrm{T}$ and gives @eq:atwood-a, $a = (m_2 - m_1)g/(m_1 + m_2) = \qty{1.96}{m/s^2}$.

*Solution with one coordinate.* Take $y = y_1$, the height of mass 1, as the coordinate (@fig:cns-atwood, right). Then $y_2 = h - y$ with a constant length $h$, and both masses move at the speed $\lvert\dot y\rvert$. The energies are

$$
K = \tfrac12 (m_1 + m_2)\,\dot y^2 , \qquad U = m_1 g y + m_2 g (h - y) = (m_1 - m_2)\, g y + m_2 g h .
$$

The string pulls up on both masses with the same $F_\mathrm{T}$. When mass 1 rises by $\mathrm{d}y$, mass 2 falls by $\mathrm{d}y$, so the tension does the work $F_\mathrm{T}\,\mathrm{d}y - F_\mathrm{T}\,\mathrm{d}y = 0$. So $K + U$ stays constant. Its time derivative is $(m_1 + m_2)\dot y\ddot y + (m_1 - m_2)g\dot y = 0$, which gives

$$
\ddot y = \frac{m_2 - m_1}{m_1 + m_2}\, g ,
$$

the same as @eq:atwood-a, with no tension in sight. With the masses given, $\ddot y = \qty{1.96}{m/s^2}$.

*Check.* If you want the tension, put the motion back into the equation for mass 1: $F_\mathrm{T} = m_1(g + \ddot y) = \qty{11.8}{N}$. It lies between the two weights, \qty{9.81}{N} and \qty{14.7}{N}, as it must.
:::

::: figure fig:cns-atwood {fig=m3-01-atwood width=0.85}
The Atwood machine, two ways. Left: two free-body diagrams with the tension $F_\mathrm{T}$ in each. Right: one coordinate, the height $y$ of mass 1; mass 2 is at $h - y$, and the string appears only as that relation.
:::

The tension did zero net work, and that made the energy method work. The same was true of the wire of the hoop. Is it a coincidence? The second half of this chapter shows that it is not: the forces of constraints of this kind do no work in any motion that the constraints allow.

## Constraints that move

What changes when the wire itself moves? Mount the hoop on a vertical axle and let a motor turn it at a steady rate $\Omega$ about its vertical diameter (@fig:cns-turning-hoop). The bead still lies on a circle, but the circle moves. With the angle $\theta$ from the bottom and the axle along $z$, the position of the bead is

$$
\mathbf{r} = R\,(\sin\theta\cos\Omega t,\ \sin\theta\sin\Omega t,\ -\cos\theta) .
$$ {#eq:cns-turning-hoop}

One coordinate, $\theta$, still fixes the bead, so it has one degree of freedom. But the time now appears in @eq:cns-turning-hoop, as @eq:cns-positions allowed. Such a constraint is [rheonomic]{.idx}, from the Greek for "flowing law"; a constraint with no time in it is [scleronomic]{.idx}.

::: figure fig:cns-turning-hoop {fig=m3-01-turning-hoop width=0.68}
A hoop turned by a motor at the rate $\Omega$ about its vertical diameter. The bead slides on the hoop at the angle $\theta$, and the hoop carries it round the axle. The hoop pushes the bead sideways, along the direction in which the bead moves round.
:::

A moving constraint can do work. The turning hoop pushes the bead sideways, round the axle, and the bead moves that way. As the bead climbs from the bottom, its distance $R\sin\theta$ from the axle grows. So does its speed round the axle, $R\Omega\sin\theta$, and the motor supplies that energy. For the bead on the turning hoop, $K + U$ is not constant. Chapter 4 finds the quantity that stays constant in its place.

## Constraints that can let go

A wire holds a bead from both sides, so it can push the bead in or out. A surface can only push. Put a small block of ice at the top of a smooth dome of radius $R$ and give it a tiny push (@fig:cns-dome). While it stays on the dome, $\lvert\mathbf{r}\rvert = R$. But the dome can only push outward, so the true constraint is $\lvert\mathbf{r}\rvert \ge R$, an inequality.

::: figure fig:cns-dome {fig=m3-01-dome width=0.65}
A block of ice slides from the top of a smooth dome of radius $R$. It stays on the dome while the dome pushes on it. It leaves at $48.2^\circ$ from the top, at a height of $2R/3$ above the centre, and then flies on a parabola.
:::

The motion on the dome is the motion of the bead on the upper half of the hoop. With the angle $\phi$ from the top, the bead of @ex:cns-hoop-two-ways felt an outward push $mg(3\cos\phi - 2)$. The dome gives the same push as long as it is positive. At $\cos\phi = 2/3$, or $48.2^\circ$, the push falls to zero. The bead stays on its wire, because the wire pulls it in from there. The ice has no wire to pull it, and it leaves the dome.

Such a constraint holds as an equation over part of the motion and then lets go. Before you use $\lvert\mathbf{r}\rvert = R$ to remove a coordinate, check the sign of the force that keeps it. When the force would have to change sign, the constraint ends there. This volume treats constraints that are equations, and says so when one can let go.

::: check chk:cns-holonomic
1. Which of these constraints are holonomic? A bead on a fixed wire, a ball on a table, two particles joined by a rod, and a pendulum whose string is pulled up through a hole at a steady rate.
2. Which of the constraints in question 1 contain the time?
3. In @ex:cns-atwood, why does the work of the tension cancel? Would it cancel if the pulley had mass and turned?
4. A ball sits in a smooth bowl. Is the constraint an equation or an inequality? When does that matter?
:::
