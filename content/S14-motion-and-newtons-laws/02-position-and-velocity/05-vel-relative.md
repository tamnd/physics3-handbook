---
title: Velocity relative to what?
---

A passenger who sits in a train at \qty{20}{m/s} has a velocity of zero relative to the train and of \qty{20}{m/s} relative to the ground. Both answers are right, because a velocity is always measured in a frame of reference, as a position is (@sec:vel-position). This section finds the velocity of one motion in two frames, on one straight line.

## A walker on a train

A train moves along a straight track at a steady \qty{20}{m/s}. A passenger walks along the aisle toward the back of the train at \qty{1.5}{m/s}, measured by a passenger who sits. How fast does the walker move for a person who stands beside the track?

Take one line along the track and one positive direction for both frames: the direction in which the train moves. Write $v_\text{WT}$ for the velocity of the walker relative to the train and $v_\text{TG}$ for that of the train relative to the ground. Then $v_\text{WG}$ is the velocity of the walker relative to the ground. In each second, the train carries the walker \qty{20}{m} forward over the ground, and the walker moves \qty{1.5}{m} back along the train. So the walker moves \qty{18.5}{m} forward over the ground in each second, @fig:vel-train-walker.

The rule in general: for two frames on one line with the same positive direction,
$$ v_\text{WG} = v_\text{WT} + v_\text{TG}. $$
Each velocity has its sign, and the rule holds at each instant, also while the train speeds up or slows down. It needs all three velocities along the same line, and all much smaller than the speed of light. At speeds close to that of light the rule fails, and relativity replaces it. In Chapter 5 the same rule works with arrows, for motions that are not on one line.

::: figure fig:vel-train-walker {fig=s14-02-train-walker width=0.9 interactive=vel-train-walker}
A walker moves toward the back of a train at \qty{1.5}{m/s}, while the train moves forward at \qty{20}{m/s}. The arrows show the velocity of the train relative to the ground, the velocity of the walker relative to the train, and their sum, the velocity of the walker relative to the ground. The arrows are not to scale.
:::

::: example ex:vel-train-walker (A walker toward the back of a train)
Find the velocity of the walker of @fig:vel-train-walker relative to the ground, in m/s and in km/h.

The positive direction is the direction of the train. The walker moves toward the back, so $v_\text{WT} = \qty{-1.5}{m/s}$, and the train has $v_\text{TG} = \qty{20}{m/s}$. Then
$$ v_\text{WG} = v_\text{WT} + v_\text{TG} = \qty{18.5}{m/s}. $$
That is $v_\text{WG} = \qty{66.6}{km/h}$, from $18.5 \times 3.6$. The walker moves forward over the ground, a little slower than the train.

Check: if the walker stood still, $v_\text{WG}$ would be the \qty{20}{m/s} of the train. Walking back takes away the walking speed, so the answer is less than \qty{20}{m/s}. A walker toward the front would move at $\qty{20}{m/s} + \qty{1.5}{m/s} = \qty{21.5}{m/s}$.
:::

A moving walkway at an airport works the same way. A passenger who stands on it moves at the speed of the belt. A passenger who walks on it in the same direction moves at the walking speed plus the speed of the belt. A passenger who walks against the belt moves at the difference, and goes nowhere if the two speeds are equal.

## Two cars on one road

Two cars on a straight road drive toward each other, and in the frame of the road each has its own velocity. In the frame of one car, that car is at rest, and the other car comes toward it at the *closing speed*. For two objects that move toward each other on one line, the closing speed is the sum of their speeds. For two objects that move the same way, it is the difference.

::: example ex:vel-cars-meet (When do two cars meet?)
Car A leaves a town at \qty{20}{m/s}. At the same moment, car B is \qty{900}{m} along the same straight road and drives toward A at \qty{25}{m/s}. When and where do the cars meet?

Put the origin at the town, with the positive direction toward B. Then $v_\text{A} = \qty{20}{m/s}$ and $v_\text{B} = \qty{-25}{m/s}$, and the gap at the start is $d = \qty{900}{m}$. Relative to car B, car A moves at
$$ v_\text{A} - v_\text{B} = \qty{45}{m/s}, $$
so the gap closes by \qty{45}{m} in each second. The cars meet after
$$ t = \frac{d}{v_\text{A} - v_\text{B}} = \qty{20}{s}. $$
In that time car A moves $x = v_\text{A} t = \qty{400}{m}$ from the town, so the cars meet \qty{400}{m} from the town.

Check: car B moves $\qty{25}{m/s} \times \qty{20}{s} = \qty{500}{m}$ toward the town, from \qty{900}{m} to \qty{400}{m}, the same place. At the meeting the two cars have the same position, but their velocities differ, \qty{20}{m/s} and \qty{-25}{m/s}.
:::

@fig:vel-cars-meet shows the two cars on one position-time graph. The point where the two lines cross gives the time and the place of the meeting.

::: figure fig:vel-cars-meet {fig=s14-02-cars-meet width=0.9}
The positions of car A and car B of @ex:vel-cars-meet against the time. The lines cross at \qty{20}{s} and \qty{400}{m}, where the cars meet. Line A slopes up and line B slopes down: at the crossing the cars have the same position and different velocities.
:::

::: check chk:vel-relative
1. A passenger walks toward the front of a bus at \qty{1.0}{m/s}, and the bus moves at \qty{12}{m/s}. Find the velocity of the passenger relative to the road. What is it if the passenger walks toward the back?
2. Two runners are \qty{90}{m} apart and run toward each other at \qty{4}{m/s} and \qty{5}{m/s}. After how long do they meet?
:::
