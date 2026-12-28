---
title: Two conditions for balance
---

A bookshelf, a bridge and a cat asleep on a wall all stay where they are. No part of them starts to move, and no part starts to turn. In this section we find the two rules that every body at rest obeys. Then we use them to balance a seesaw and to lift a heavy stone with a bar.

## Zero net force is not enough

In S14 a body was in equilibrium when the net force on it was zero, @sec:inr-equilibrium. Then its centre of mass does not speed up, slow down or change direction. But zero net force does not stop a body from turning. Lay a ruler flat on a table. Push one end away from you and pull the other end toward you with an equal force, @fig:trq-couple. The two forces cancel, so the net force is zero, yet the ruler spins.

The two forces act along different lines, so their torques do not cancel. Take forces of \qty{5.0}{N} at the two ends of a bar \qty{0.40}{m} long. About the middle, each force has a lever arm of \qty{0.20}{m} and a torque of \qty{1.0}{N m}. Both turn the bar counterclockwise, so the net torque is \qty{2.0}{N m}. About one end, the force at that end has no lever arm. The other force has a lever arm of \qty{0.40}{m}, and the net torque is again \qty{2.0}{N m}. A pair of forces like this turns a body but does not change the motion of its centre of mass.

::: figure fig:trq-couple {fig=s15-09-couple width=0.5}
Two equal and opposite forces on different lines. The net force is zero, but both forces turn the bar the same way.
:::

## The two conditions

A body is in **static equilibrium** when it is at rest and stays at rest: it does not move, and it does not turn. For a rigid body with all its forces in one plane, two conditions must hold:
$$ F_\text{net} = 0 $$ {#eq:trq-force-balance}
$$ \tau_\text{net} = 0 $$ {#eq:trq-torque-balance}
The first condition holds in each direction. The forces up balance the forces down, and the forces to the left balance the forces to the right. In the second condition we add the torques about one axis with their signs. Seen from the front, a counterclockwise torque is positive and a clockwise torque is negative, as in @sec:trq-turning-effect.

The weight of a body acts at its centre of gravity, @sec:cmo-balance. So the lever arm of a weight is the distance from the axis to the vertical line through that point. Which axis must we use for the torques? Any axis will do. If the net force is zero and the net torque is zero about one axis, then the net torque is zero about every axis. We do not prove this fact here, but the bar of @fig:trq-couple shows a part of it. There the torque was the same about the middle and about one end.

## Choosing the axis

The free choice of the axis is a tool. Put the axis where an unknown force acts. That force then has no lever arm and no torque, so it drops out of @eq:trq-torque-balance. The torque balance then has fewer unknowns, often only one. After that, @eq:trq-force-balance gives the force at the axis. In a new problem, first mark the unknown forces on a free-body diagram, @sec:trd-fbd. Then put the axis on one of them.

## The seesaw

In @ex:cmo-seesaw the pivot stood under the centre of mass of the two children, and torques show why that works. The weight of each child turns the board about the pivot, one counterclockwise and one clockwise. The board balances when the two torques are equal in size:
$$ F_{g1} r_1 = F_{g2} r_2 , $$
where $r_1$ and $r_2$ are the distances of the children from the pivot. The weight of a uniform board acts at its middle. With the pivot at the middle, that weight has no lever arm, so it adds nothing to the torques.

Many students think that a body balances at the point with equal masses on its two sides. A study of more than a thousand university students found this idea in many of them [@ortiz2005]. The seesaw shows that the lever arms count as much as the masses.

::: example ex:trq-seesaw (Balancing a seesaw)
A uniform board \qty{5.0}{m} long, of mass \qty{20}{kg}, turns about a pivot at its middle, @fig:trq-seesaw. A child of \qty{40}{kg} sits \qty{1.8}{m} to the left of the pivot. Where must a child of \qty{30}{kg} sit on the right, so that the board balances? What force does the pivot exert on the board? Take the axis at the pivot, with counterclockwise positive seen from the front.

Inputs: $m_1 = \qty{40}{kg}$ at $r_1 = \qty{1.8}{m}$; $m_2 = \qty{30}{kg}$; the board $m_\text{b} = \qty{20}{kg}$; $g = \const{g}$.

Estimate: the lighter child must sit further out, by the ratio of the masses. Four thirds of \qty{1.8}{m} is about \qty{2.4}{m}.

*The first child.* Her weight is $F_{g1} = m_1 g = \qty{392}{N}$. It acts to the left of the pivot and turns the board counterclockwise:
$$ \tau_1 = F_{g1} r_1 = \qty{392}{N} \times \qty{1.8}{m} = \qty{706}{N m} . $$

*The second child.* His weight $F_{g2} = m_2 g = \qty{294}{N}$ turns the board clockwise, with the torque $-F_{g2} r_2$. By @eq:trq-torque-balance the two torques add to zero, so
$$ r_2 = \frac{\tau_1}{F_{g2}} = \frac{\qty{706}{N m}}{\qty{294}{N}} = \qty{2.4}{m} . $$
He sits \qty{2.4}{m} to the right of the pivot, inside the half of the board, which is \qty{2.5}{m} long.

*The pivot.* The weight of the board acts at the pivot, so it has no torque about it. By @eq:trq-force-balance the pivot pushes up with the total weight:
$$ F_\text{P} = (m_1 + m_2 + m_\text{b})\, g = \qty{883}{N} . $$

Units: $\mathrm{N\,m} \div \mathrm{N} = \mathrm{m}$.

Check: $\qty{40}{kg} \times \qty{1.8}{m} = \qty{72}{kg m}$ and $\qty{30}{kg} \times \qty{2.4}{m} = \qty{72}{kg m}$, the rule of @ex:cmo-seesaw. Equal children would sit at equal distances. With a light board, the pivot would carry only the children, \qty{687}{N}.
:::

In the moving version of @fig:trq-seesaw you can place the two children anywhere on the board and watch the torques and the tilt change.

::: figure fig:trq-seesaw {fig=s15-09-seesaw width=0.9 interactive=trq-seesaw}
The seesaw of the example in balance. Each weight acts straight down through the centre of its child, and the axis is at the pivot.
:::

## Levers

A **lever** is a rigid bar that turns about a pivot. A small force, the effort, can balance a large force, the load, when the effort has the longer lever arm. Levers come in three kinds, by the order of the pivot, the load and the effort along the bar, @fig:trq-levers. In the first kind the pivot is between the load and the effort, as in a seesaw, a crowbar or a pair of scissors. In the second kind the load is between, as in a wheelbarrow or a nutcracker. In the third kind the effort is between, as in your forearm or a pair of tweezers.

Take a crowbar with a stone on it that pushes down with \qty{800}{N}, \qty{0.15}{m} from the pivot. About the pivot, the load gives a torque of \qty{120}{N m}. An effort \qty{1.2}{m} from the pivot then needs only \qty{100}{N} to balance it. The lever gives nothing for free, though. When the bar turns, the effort end moves 8 times as far as the load end. A lever of the third kind works the other way round: the effort is larger than the load, but the load moves further and faster.

::: figure fig:trq-levers {fig=s15-09-levers width=1}
The three kinds of lever. Each kind is named by the part that sits between the other two.
:::

::: check chk:trq-balance
1. Two forces of \qty{3.0}{N}, equal and opposite, act on a ruler along lines \qty{0.20}{m} apart. Find the net force and the net torque.
2. A child of \qty{30}{kg} sits \qty{2.0}{m} from the middle of a seesaw with its pivot at the middle. Where must a child of \qty{40}{kg} sit to balance her?
3. Why do we often put the axis at a point where an unknown force acts?
4. Name the kind of lever in a pair of scissors, in a wheelbarrow and in a pair of tweezers.
5. A crowbar lifts a load of \qty{600}{N} that sits \qty{0.10}{m} from the pivot. Find the effort needed \qty{1.5}{m} from the pivot.
:::
