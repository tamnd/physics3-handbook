---
title: Free-body diagrams and systems
---

The second law needs the net force on one body, and the third law gives forces in pairs on two bodies. So it is easy to put a force on the wrong body, to forget one, or to draw one that is not there at all. Most errors in force problems are one of these three. A **free-body diagram** prevents these errors. It is a drawing of only one body, as a dot or a box, with one arrow for each force that another body exerts on it. This section gives the method in five steps and uses it for systems of connected bodies.

## The method in five steps

@fig:fbd-method shows the five steps for a block that a string pulls along a table.

::: figure fig:fbd-method {fig=m1-03-fbd-method width=1 alt="A strip of five panels. One: a block on a table pulled by a string, with a dashed outline around the block. Two: only the block, with the string and the table marked as its contacts. Three: the block as a dot with four arrows for the weight, the normal force, the tension and the friction. Four: the same dot with x and y axes. Five: two equations for the x and y components."}
The five steps for a block that a string pulls along a rough table. (a) Choose the body. (b) Find its contacts: the string and the table. (c) Draw one arrow for each force: the weight, the normal force, the tension and the friction. (d) Choose the axes. (e) Write the second law for each component. The horizontal arrows are drawn 1.6 times larger than the vertical ones.
:::

1. **Choose the body.** Draw a closed line around it in your sketch. Everything inside the line is the body, and everything outside acts on it.
2. **Find the contacts.** Go around the closed line. Each place where another body touches the body gives a [contact force]{.idx}: a normal force, a friction force, the tension of a string, or a push. Then add the forces that act at a distance. In this volume these are the weight and, rarely, a magnetic or an electric force.
3. **Draw the forces.** Draw the body as a dot or a box, and draw each force as an arrow from it. Give each force a name that says which body exerts it. Each arrow must have a body that exerts it. An arrow with no such body is wrong.
4. **Choose the axes.** If you know the direction of the acceleration, put one axis along it. Then the other component of the acceleration is zero.
5. **Write the second law for each component.** Add the constraints between the bodies, count the unknowns and the equations, and solve. Check the units and the limits.

Two arrows must never be on a free-body diagram. The first is an arrow for $m\mathbf{a}$. The product $m\mathbf{a}$ is the result of the forces, not one of them, and it goes on the other side of the equation. The second is a "force of motion" along the velocity. A body that moves needs no force to keep moving (@sec:first-law), and no other body exerts such a force. @fig:fbd-block-on-table shows a correct diagram and the two errors.

::: figure fig:fbd-block-on-table {fig=m1-03-fbd-block-on-table width=0.9 alt="Two free-body diagrams of a block pulled along a table. Left, correct: the weight down, the normal force up, the tension to the right and the friction to the left. Right, wrong: the same four forces plus an arrow labelled m a and an arrow labelled force of motion, both crossed out in red."}
A block of \qty{2.0}{kg} pulled along a table by a string with \qty{10}{N}, with a friction of \qty{4.0}{N}. (a) The correct free-body diagram. The net force is \qty{6.0}{N} to the right, so $a = \qty{3.0}{m/s^2}$. The horizontal arrows are drawn 1.6 times larger than the vertical ones. (b) Two common errors. No body exerts the "force of motion", and $m\mathbf{a}$ is not a force on the block. Both arrows must go.
:::

## Internal and external forces

Sit in a car and push on the dashboard as hard as you can: the car does not drive off. Your push acts inside the car, and so does its pair. To use this idea we need a name for "the car and all that is in it". A system is a set of bodies that you choose to treat together, for example a train of three wagons. A force between two bodies of the system is an **internal force**. A force on a body of the system from a body outside it is an **external force**.

Add the second law for all the bodies of a system. Each internal force has its pair inside the system, and by the third law the two forces of the pair add to zero. Only the external forces are left:
$$ \mathbf{F}_\text{ext} = m_1\mathbf{a}_1 + m_2\mathbf{a}_2 + \dots + m_N\mathbf{a}_N. $$ {#eq:system-force}
When all the bodies have the same acceleration $\mathbf{a}$, the right side is $M\mathbf{a}$ with the total mass $M$. Then the system obeys the second law as one body. This is why the engine of a car cannot speed up the car: the forces of the engine on the other parts of the car are internal. Chapter 5 shows that the left side of @eq:system-force moves the centre of mass of the system in all cases.

::: example ex:two-blocks (Two blocks pushed together)
Two blocks touch each other on a level table with no friction. Block 1 has a mass $m_1 = \qty{3.0}{kg}$ and block 2 a mass $m_2 = \qty{1.0}{kg}$. A hand pushes block 1 toward block 2 with a horizontal force $F = \qty{8.0}{N}$. Find the acceleration of the blocks and the force of block 1 on block 2. Then the hand pushes block 2 toward block 1 with the same force. What changes?

Take the two blocks as one system. The weights and the normal forces cancel in the $y$ direction. The only horizontal external force is the push $F$ of the hand, so $a = F/(m_1 + m_2) = \qty{8.0}{N}/\qty{4.0}{kg} = \qty{2.0}{m/s^2}$.

Now draw the free-body diagram of block 2 only, as in @fig:connected-blocks. The only horizontal force on it is the push $F_\text{c}$ of block 1. So $F_\text{c} = m_2 a = \qty{1.0}{kg} \times \qty{2.0}{m/s^2} = \qty{2.0}{N}$. Check with block 1: it feels $F$ forward and $F_\text{c}$ back, and $F - F_\text{c} = \qty{6.0}{N} = m_1 a$.

When the hand pushes block 2, the contact force must speed up block 1, which has the larger mass. Then $F_\text{c} = m_1 a = \qty{6.0}{N}$. The acceleration is the same, but the contact force is three times as large. The contact force speeds up only the block that the hand does not touch, so its size depends on the mass of that block.
:::

::: figure fig:connected-blocks {fig=m1-03-connected-blocks width=1 alt="Top: a hand pushes a block of 3 kilograms to the right against a block of 1 kilogram on a table. Below: the free-body diagram of each block. Block 1 has the push of 8 newtons to the right and the contact force of 2 newtons to the left. Block 2 has the contact force of 2 newtons to the right. Both have the weight and the normal force."}
Two blocks pushed together with \qty{8.0}{N}. (a) The set-up. (b) Block 1: the hand pushes it with \qty{8.0}{N} and block 2 pushes it back with \qty{2.0}{N}. (c) Block 2: block 1 pushes it with \qty{2.0}{N}. The two contact forces are an interaction pair and have the same colour. The horizontal arrows are drawn six times larger than the vertical ones, and (c) is drawn at twice the scale of (b).
:::

## Constraints

When the engine of a train moves by one metre, each wagon behind it must move by one metre too. Connected bodies do not move freely. A string, a rod or a surface links their motions, and the links are **constraints**. Each constraint gives one equation between the accelerations, and the equations of the second law are not enough without them. Three constraints come up often:

- a body on a fixed level table has $a_y = 0$;
- two bodies that touch and move together have the same acceleration;
- two bodies joined by a string that does not stretch, over a pulley, have accelerations of the same size, one up and one down.

For an ideal string, the total length is constant. If one end goes down by \qty{1}{cm}, the other end goes up by \qty{1}{cm}. With a $y$ axis up for each body, $y_1 + y_2$ is constant, so $v_1 = -v_2$ and $a_1 = -a_2$. A string with no mass has the same tension along its length, and a pulley with no mass and no friction keeps it the same on both sides.

## The Atwood machine

The [Atwood machine]{.idx} is two masses on the ends of a string over a pulley, as in @fig:atwood-machine. George Atwood built it in the 1780s to slow down free fall, so that a clock could time it. When the two masses are nearly equal, the acceleration is a small part of $g$.

::: figure fig:atwood-machine {fig=m1-03-atwood-machine interactive=atwood-machine width=1 alt="Left: a pulley with a string over it and two hanging masses of 1.0 and 1.2 kilograms, with acceleration arrows. Centre: the free-body diagrams of the two masses, each with the tension up and the weight down. Right: for three pairs of masses, the tension as a mark between the two weights."}
The Atwood machine. (a) Masses of \qty{1.0}{kg} and \qty{1.2}{kg} on a string over a pulley. (b) The free-body diagrams: the tension $F_T$ = \qty{10.70}{N} up on each mass, the weights $m_1g$ and $m_2g$ down. (c) For three pairs of masses (\qty{1.0}{kg} with 1.2, 2.0 and \qty{4.0}{kg}), the tension always lies between the two weights. In the moving figure, you set the two masses.
:::

::: derivation der:atwood (The acceleration of the Atwood machine)
Take a string with no mass that does not stretch, and a pulley with no mass and no friction. Then the tension $F_T$ is the same on both sides. Take a $y$ axis up for each mass and let $m_2 > m_1$, so that mass 1 goes up with $a$ and mass 2 goes down with $a$. The second law for each mass is
$$ F_T - m_1 g = m_1 a, \qquad m_2 g - F_T = m_2 a. $$
Add the two equations. The tension cancels, and $(m_2 - m_1)g = (m_1 + m_2)a$, so
$$ a = \frac{m_2 - m_1}{m_1 + m_2}\,g. $$ {#eq:atwood-a}
Put $a$ back into the first equation:
$$ F_T = m_1(g + a) = \frac{2m_1m_2}{m_1 + m_2}\,g. $$ {#eq:atwood-t}
Both results have the right units: $a$ is a number times $g$, and $F_T$ is a mass times $g$.
:::

The results pass three checks. When $m_1 = m_2$, $a = 0$ and $F_T = m_1 g$: the masses balance. When $m_2 \gg m_1$, $a \to g$ and mass 2 falls freely, while $F_T \to 2m_1g$ speeds mass 1 up at $g$. The tension is always between the two weights, $m_1g < F_T < m_2g$: it must be larger than $m_1 g$ to lift mass 1, and smaller than $m_2 g$ to let mass 2 fall. @fig:atwood-a-vs-mass-ratio shows the acceleration and the tension against the ratio of the masses.

::: example ex:atwood (An Atwood machine with 1.0 kg and 1.2 kg)
Masses of $m_1 = \qty{1.0}{kg}$ and $m_2 = \qty{1.2}{kg}$ hang on a light string over a light pulley with no friction. Find the acceleration, the tension, and the time for the masses to move \qty{1.0}{m} from rest.

The free-body diagrams are in @fig:atwood-machine. With $g = \const{g}$, @eq:atwood-a gives $a = (m_2 - m_1)g/(m_1 + m_2) = \qty{0.892}{m/s^2}$, and @eq:atwood-t gives $F_T = 2m_1m_2g/(m_1 + m_2) = \qty{10.70}{N}$. This value lies between the weights $m_1g$ and $m_2g = \qty{11.77}{N}$. From $d = \tfrac{1}{2}at^2$, the masses move $d = \qty{1.0}{m}$ in $t = \sqrt{2d/a} = \qty{1.50}{s}$. A free fall of \qty{1.0}{m} takes \qty{0.45}{s}. The machine makes the motion more than three times slower, and a hand stopwatch can time it.
:::

::: figure fig:atwood-a-vs-mass-ratio {fig=m1-03-atwood-a-vs-mass-ratio width=0.85 alt="Two curves against the mass ratio m2 over m1 from 1 to 10. The acceleration over g rises from 0 toward 1. The tension over m1 g rises from 1 toward 2. Dots mark the ratios 1.2, 2 and 4."}
The acceleration $a/g$ and the tension $F_T/(m_1g)$ of the Atwood machine against the mass ratio $m_2/m_1$. The dots are the three pairs of @fig:atwood-machine.
:::

A real pulley has a mass and some friction, and the string has a mass. Each effect makes the acceleration smaller than @eq:atwood-a. Chapter 8 adds the mass of the pulley.

::: check chk:free-body-diagrams
1. A ball flies through the air after a kick. Neglect the air. Draw its free-body diagram. Is there a force along its velocity?
2. In @ex:two-blocks, what is the force of block 2 on block 1 when the hand pushes block 1?
3. An Atwood machine has masses of \qty{2.0}{kg} and \qty{3.0}{kg}. Find its acceleration and the tension of the string.
:::
