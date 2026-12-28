---
title: Beams and arms
---

A builder needs to know how hard each support of a beam pushes. A carpenter needs to know how hard a screw must hold, and a doctor how hard a muscle pulls. All three answers come from the two conditions of @sec:trq-balance, and the method is the same each time:

1. Draw the body and every force on it, each force at its point of action.
2. Put the axis where an unknown force acts.
3. Use the torque balance, @eq:trq-torque-balance, to find one unknown.
4. Use the force balance, @eq:trq-force-balance, to find the rest.

We follow these steps for three bodies, from a plank to your own arm.

## A plank on two supports

A painter stands on a plank that rests on two trestles, and each trestle pushes up on the plank. The weight of the plank acts at its middle. The painter pushes down where he stands, with a force equal to his weight. @fig:trq-plank shows the plank and its free-body diagram. Why put the axis at a support? The push of that support is unknown, and with the axis there it drops out. The torque balance then holds only one unknown, the push of the other support.

::: example ex:trq-plank (A painter on a plank)
A uniform plank \qty{4.0}{m} long, of mass \qty{20}{kg}, rests on supports at its two ends. A painter of \qty{70}{kg} stands \qty{1.0}{m} from the left end. Find the upward push of each support.

Inputs: $L = \qty{4.0}{m}$; the plank $M = \qty{20}{kg}$; the painter $m = \qty{70}{kg}$ at $x = \qty{1.0}{m}$ from the left end; $g = \const{g}$.

Estimate: each support carries half of the plank, about \qty{100}{N}. The painter stands a quarter of the way along, so the nearer support carries about three quarters of his weight, about \qty{520}{N}. Expect about \qty{620}{N} on the left and \qty{270}{N} on the right.

*The weights.* The plank weighs $Mg = \qty{196}{N}$, at its middle, and the painter $mg = \qty{687}{N}$.

*The axis at the left support.* The push $F_\text{L}$ of the left support then has no torque. Seen from the front, the push $F_\text{R}$ of the right support turns the plank counterclockwise, and both weights turn it clockwise:
$$ F_\text{R} L - Mg\, \frac{L}{2} - mg\, x = 0 , $$
$$ F_\text{R} = \frac{Mg\, L/2 + mg\, x}{L} = \frac{\qty{1079}{N m}}{\qty{4.0}{m}} = \qty{270}{N} . $$

*The force balance.* The pushes up add up to the weights:
$$ F_\text{L} = Mg + mg - F_\text{R} = \qty{613}{N} . $$

Units: $\mathrm{N\,m} \div \mathrm{m} = \mathrm{N}$.

Check: take the axis at the right support instead. Then $F_\text{L} \times \qty{4.0}{m} = \qty{687}{N} \times \qty{3.0}{m} + \qty{196}{N} \times \qty{2.0}{m}$, and $F_\text{L}$ is \qty{613}{N} again. The support nearer the painter pushes harder. With the painter at the middle, each support would carry half of the total, \qty{441}{N}.
:::

::: figure fig:trq-plank {fig=s15-09-plank width=0.9}
(a) The painter on the plank. (b) The free-body diagram of the plank, with the axis at the left support.
:::

The same steps work for a bridge on two piers or a table on its legs. A heavy lorry near one end of a bridge loads the nearer pier the most, as the painter loads the nearer support.

## A shelf on a bracket

A shelf on a wall rests on brackets shaped like an L. Each bracket is screwed to the wall at the top, and its lower end presses on the wall, @fig:trq-shelf. The load on the shelf tries to turn the bracket about its lower end, away from the wall. So the top screw must pull the bracket toward the wall, while the wall pushes out on the lower end.

Take a light bracket that carries a load of \qty{40}{N}, \qty{0.15}{m} from the wall. The top screw is \qty{0.10}{m} above the lower end. Put the axis at the lower end, where the push of the wall acts. The screw also holds the bracket up, but that force acts along the wall, through the axis, so it has no torque. The load gives a torque of \qty{6.0}{N m}, and the pull $F_T$ of the screw must balance it:
$$ F_T = \frac{\qty{40}{N} \times \qty{0.15}{m}}{\qty{0.10}{m}} = \qty{60}{N} . $$
The screw pulls harder than the load pushes down. By @eq:trq-force-balance, the wall pushes out on the lower end with \qty{60}{N} too. With the screw only half as high, the pull doubles to \qty{120}{N}. So a tall bracket is kinder to the screws and to the wall. A door on its hinges shows the same pair of forces. Its weight pulls the top hinge away from the frame and pushes the bottom hinge into it.

::: figure fig:trq-shelf {fig=s15-09-shelf width=0.6}
A bracket under a shelf, seen from the side, with the forces that turn it. The axis is at the lower end of the bracket.
:::

## The forearm and the biceps

Hold a bag in your hand with your forearm level. The forearm is then a lever of the third kind. The elbow is the pivot, the load is in the hand, and the biceps pulls between them. The biceps joins the forearm only a few centimetres from the elbow [@urone2022, Section 9.6]. Its lever arm is short, so its pull must be large. Our model is simple: one muscle pulls straight up, and the numbers are typical of an adult.

::: example ex:trq-biceps (The biceps)
The forearm is level and holds a bag of \qty{5.0}{kg} in the hand, \qty{0.35}{m} from the elbow, @fig:trq-forearm. The biceps pulls straight up, \qty{0.040}{m} from the elbow. The forearm and hand have a mass of \qty{1.5}{kg}, with their centre of gravity \qty{0.15}{m} from the elbow. Find the pull of the biceps and the force at the elbow.

Inputs: the bag $m = \qty{5.0}{kg}$ at $r = \qty{0.35}{m}$; the forearm $m_\text{a} = \qty{1.5}{kg}$ at $r_\text{a} = \qty{0.15}{m}$; the biceps at $r_\text{B} = \qty{0.040}{m}$; $g = \const{g}$.

Estimate: the bag is about 9 times as far from the elbow as the biceps. So the biceps must pull with about 9 times the weight of the bag, about \qty{450}{N}, and a little more for the forearm.

*The axis at the elbow.* The force of the elbow on the forearm then has no torque. Seen as in @fig:trq-forearm, the pull $F_\text{B}$ of the biceps turns the forearm counterclockwise, and the two weights turn it clockwise:
$$ F_\text{B}\, r_\text{B} = m g\, r + m_\text{a} g\, r_\text{a} , $$
$$ F_\text{B} = \frac{(m r + m_\text{a} r_\text{a})\, g}{r_\text{B}} = \qty{484}{N} . $$

*The force balance.* The biceps pulls up with much more than the two weights, which add up to \qty{63.8}{N}. So the elbow must push down on the forearm:
$$ F_\text{E} = F_\text{B} - (m + m_\text{a})\, g = \qty{421}{N} . $$

Units: $\mathrm{kg\,m} \times \mathrm{m/s^2} \div \mathrm{m} = \mathrm{N}$.

Check: the biceps pulls with about 10 times the weight of the bag. With an empty hand it would pull only \qty{55}{N}. A biceps that joined the forearm further from the elbow would need less force.
:::

::: figure fig:trq-forearm {fig=s15-09-forearm width=0.6}
The forearm held level, seen from the side, with the elbow as the axis. The arrows are not drawn to scale.
:::

The forearm looks like a poor lever, but it buys speed. The hand is about 9 times as far from the elbow as the biceps. So when the biceps shortens by \qty{1}{cm}, the hand rises by about \qty{9}{cm} in the same time. A short pull of a strong muscle gives a fast, wide swing of the hand. Your jaw and a fishing rod held in two hands are levers of the same kind, and they trade force for speed too.

Every body in this section stays at rest, because the net force and the net torque on it are zero. When the net torque is not zero, a body starts to turn faster or slower. Chapter 10 of this volume takes up this turning motion. At university level, M1 Mechanics treats torque in Chapter 8 and statics in Chapter 10, with vectors.

::: check chk:trq-beams
1. A light plank \qty{3.0}{m} long rests on supports at its two ends, with a load of \qty{600}{N} at its middle. Find the push of each support.
2. The same load now sits \qty{1.0}{m} from the left end. Find the push of each support.
3. A light bracket holds a load of \qty{40}{N}, \qty{0.15}{m} from the wall. Its top screw is \qty{0.20}{m} above its lower end. Find the pull of the screw.
4. Why does the biceps pull with a force much larger than the weight in the hand?
5. A light forearm holds a mass of \qty{2.0}{kg} in the hand, \qty{0.30}{m} from the elbow. The biceps pulls straight up, \qty{0.040}{m} from the elbow. Find its pull.
:::
