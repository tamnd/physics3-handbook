---
title: The turning effect of a force
---

Push a door open with one finger: at the handle, the door swings with ease. Halfway to the hinge you must push harder, and at the hinge the door does not turn at all. The same force has a different effect at a different place, and this section puts a number on that effect.

## Torque and lever arm

Look at a door from above, @fig:trq-door. It turns about a fixed line through its hinges, the axis. In a drawing seen along the axis, a small circle with a dot marks it. We treat the door as a rigid body: it does not bend, so all its points turn together.

Push with \qty{20}{N} at right angles to the door. At the handle, \qty{0.75}{m} from the hinge, the door swings fast. At the middle, \qty{0.40}{m} from the hinge, the same push turns it more slowly. At the hinge, the push only presses the door against its hinges. The hinges push back on the door, but their lines pass through the axis too.

::: figure fig:trq-door {fig=s15-09-door width=0.85 interactive=trq-door}
A door seen from above, pushed with the same force at the handle, at the middle and at the hinge. Look at how the turning effect shrinks as the push moves toward the hinge.
:::

The turning effect of a force about an axis is its **torque** $\tau$, the Greek letter tau. Draw the line of the force: the straight line through its point, along its direction. The distance from the axis to this line, measured at right angles to the line, is the **lever arm** $r_\perp$ of the force. The torque is the force times its lever arm [@urone2022, Section 9.2]:
$$ \tau = F r_\perp . $$ {#eq:trq-torque}
At the handle of the door, $\tau = \qty{20}{N} \times \qty{0.75}{m} = \qty{15}{N m}$. At the middle, $\tau = \qty{20}{N} \times \qty{0.40}{m} = \qty{8.0}{N m}$.

At the hinge, the line of the push passes through the axis. Its lever arm is zero, so its torque is zero. A force whose line passes through the axis cannot turn the body about that axis, however large the force is. In the moving version of the figure, you can slide the push along the door and turn its direction, and watch the torque change.

Many tools use this rule. A long spanner, a door handle far from the hinge and the arms of a tap all keep the hand far from the axis. With a long lever arm, a small force gives a large torque. A torque wrench is a spanner with a scale that reads the torque in N m. A car maker states the torque for each wheel nut, so that a mechanic can make it tight but not too tight.

## The sign of a torque

A force can turn a body one way or the other way, so a torque has a sign, as a velocity on a line has. Choose the side from which you look along the axis, and name it. Seen from that side, a counterclockwise torque is positive and a clockwise torque is negative. The pushes on the door in @fig:trq-door turn it counterclockwise, seen from above, so their torques are positive. Seen from below, the same turn is clockwise, so the sign belongs to the sense of the turn and to the side you look from. When two or more forces act on one body, add their torques with their signs, as you add forces along a line.

::: example ex:trq-spanner (A spanner)
You turn a nut with a spanner, @fig:trq-spanner (a). Your hand pushes down at right angles to the handle, \qty{0.25}{m} from the axis of the nut, with a force of \qty{40}{N}. Find the torque about the axis, seen from the front.

Inputs: $F = \qty{40}{N}$, at right angles to the handle, so the lever arm is $r_\perp = \qty{0.25}{m}$.

Estimate: a quarter of 40 is 10, so the torque is about \qty{10}{N m}.

*The torque.* By @eq:trq-torque,
$$ \tau = F r_\perp = \qty{40}{N} \times \qty{0.25}{m} = \qty{10}{N m} . $$
Seen from the front, the push turns the nut counterclockwise, so the torque is positive, $\tau = +\qty{10}{N m}$.

Units: $\mathrm{N} \times \mathrm{m} = \mathrm{N\,m}$.

Check: hold the spanner halfway along, at \qty{0.125}{m}. The same push then gives half the torque, \qty{5.0}{N m}, and you need \qty{80}{N} for the same \qty{10}{N m}. A push up at the end turns the nut the other way, @fig:trq-spanner (b), so $\tau = -\qty{10}{N m}$.
:::

::: figure fig:trq-spanner {fig=s15-09-spanner width=0.9}
A spanner on a nut, seen from the front. (a) A push down at the end turns the nut counterclockwise, and the torque is positive. (b) A push up at the end turns it clockwise, and the torque is negative.
:::

## The line of the force

The lever arm is not always the distance to the point where the force acts. Look at the pedal crank of a bicycle, @fig:trq-crank. The foot pushes straight down on the pedal. When the crank points forward and a little up, the line of the push passes beside the axis. Its lever arm is the level distance from the axis to that line, a little less than the length of the crank.

At the bottom of the turn, the crank points straight down. The line of the push now passes through the axis, the lever arm is zero, and the push cannot turn the crank. Riders call this the dead spot. A cyclist gets the most torque from a push when the crank is near level.

To find a lever arm, draw the line of the force long enough to pass the axis. Then draw the shortest line from the axis to it, which meets it at right angles. Its length is the lever arm, so a force that slides along its own line keeps its torque. The axis need not be a hinge, either. For a body at rest, you may choose any line as the axis, and the next sections use this freedom.

::: figure fig:trq-crank {fig=s15-09-crank width=0.85}
A pedal crank pushed straight down. (a) The line of the push passes beside the axis, and the lever arm is the distance from the axis to this line. (b) The line of the push passes through the axis, so the push has no torque.
:::

## Torque is not work

Why do we not write the newton metre of a torque as a joule? In @sec:wrk-force-and-distance, work is also a force times a distance, and \qty{1}{J} is \qty{1}{N m} (@eq:wrk-joule). For work, the distance is along the force, as in $W = Fd$ (@eq:wrk-along). For torque, the distance is across the force, from the axis to its line. The two products measure different things, so we write the unit of torque as N m and never as J. A spanner can press on a stuck nut with \qty{10}{N m} while nothing moves, and then the push does no work at all.

::: check chk:trq-turning-effect
1. A force of \qty{30}{N} acts at right angles to a spanner, \qty{0.20}{m} from the axis of the nut. Find the torque.
2. You push on a door at its hinge with \qty{50}{N}. Find the torque about the hinge, and say why it has this value.
3. A bolt needs a torque of \qty{12}{N m} to turn. You push at right angles to the spanner, \qty{0.30}{m} from the axis. Find the least push that turns the bolt.
4. Seen from the front, a force of \qty{8.0}{N} with a lever arm of \qty{0.50}{m} turns a wheel clockwise. Give the torque with its sign.
5. A friend writes the torque of question 1 as \qty{6.0}{J}. Say what is wrong.
:::
