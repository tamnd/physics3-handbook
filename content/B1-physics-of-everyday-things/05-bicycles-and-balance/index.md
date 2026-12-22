---
title: Bicycles and balance
---

::: figure fig:bik-opening {fig=b1-05-opening width=1}
The tracks of a bicycle that rode from left to right over wet ground, seen from above. The track of the back wheel is the smooth curve. The track of the front wheel swings farther to each side and crosses it again and again. The picture is drawn from a model of the two tracks, not a photograph.
:::

Ride a bicycle across a wet road and look back at the tracks (@fig:bik-opening). There are two lines, not one. The back wheel leaves a smooth curve. The front wheel leaves a line that winds around it, first to one side and then to the other. Each swing of the front track is a small turn of the handlebars that kept the bicycle up.

The question of this chapter is: why does a moving bicycle stay up, and a still one fall? A bicycle stands on two thin wheels in a line, so its base is a line with no width. Let go of a still bicycle and it falls over in about a second. Yet a child can ride one, and a bicycle pushed along with no rider can roll a long way before it falls. The answer is in the steering. A rider keeps the bicycle up by steering the wheels back under the centre of mass, and at some speeds the bicycle steers itself.

The chapter goes in this order. First we treat a still bicycle as an upside down pendulum and find how fast it falls, and how steering brings it back. Then we find the lean in a turn and the limit that friction puts on it, and we see why you must first steer to the right to turn to the left. Then we look at the geometry of the fork, the head angle and the trail, and at the torques that turn the front wheel. Then we meet the bicycle that rides on its own above a speed, and the measured model of it. Last we find the power to ride at a speed and the hardest stop before the bicycle tips over the front wheel. A lab pushes a bicycle with no rider at five speeds.

## Goals

After this chapter you can:

- explain that a rider balances a bicycle by steering the wheels under the centre of mass, and estimate how fast a still bicycle falls;
- find the lean angle in a steady turn from the speed and the radius, and the smallest radius that friction allows, and explain countersteering;
- describe the steering geometry, the head angle, the fork offset and the trail, and find the trail and the torques that it gives;
- explain self-stability, and say what the gyroscope of the front wheel and the trail add to it and what they do not;
- find the power to ride at a speed from the rolling resistance and the drag, and the largest deceleration before the bicycle tips over.

## Are you ready?

This chapter uses the centripetal acceleration, static friction and the torque from M1. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:bik-ready
1. A rider moves at $\qty{5.0}{m/s}$ on a circle of radius $\qty{10}{m}$. What is the centripetal acceleration? (M1, @eq:centripetal-acceleration)
2. The coefficient of static friction between a tyre and a road is 0.80, and the normal force on the tyre is $\qty{785}{N}$. What is the largest friction force that the road can give? (M1, @eq:static-friction)
3. A force of $\qty{300}{N}$ acts on a body at a perpendicular distance of $\qty{0.050}{m}$ from an axis. What is the size of its torque about the axis? (M1, @eq:torque)
4. Find $\tan 20°$, and the angle whose tangent is 0.50.
5. Write $\qty{20}{km/h}$ in metres per second.
:::

## Predict

@fig:bik-predict shows two questions. On the left, a rider stops at a red light and does not put a foot down. On the right, a rider on a straight road wants to turn to the left.

::: figure fig:bik-predict {fig=b1-05-predict width=0.85}
Left: a bicycle and its rider, seen from behind, at rest and leaning by 5°. How long does it take to fall? Right: a rider seen from above, on a straight road before a bend to the left. Which way does the rider first turn the handlebars? The drawing is not to scale.
:::

Before you read on, write down your answers. Does the still bicycle fall in a tenth of a second, in about a second or in ten seconds? To start the turn to the left, does the rider first turn the handlebars to the left or to the right? @sec:bik-balance-by-steering answers the first question, and @sec:bik-turning answers the second.
