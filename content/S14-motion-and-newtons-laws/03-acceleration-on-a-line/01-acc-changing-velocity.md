---
title: Changing velocity
---

Chapter 2 measured how fast the position of an object changes. This section measures, in the same way, how fast its velocity changes, with a sign.

## The rate of change of velocity

In @fig:acc-opening the speedometer reading grows by \qty{18}{km/h}, which is \qty{5}{m/s}, in each two seconds. So the velocity of the car grows by \qty{2.5}{m/s} in each second. @fig:acc-velocity-steps shows the velocity at each whole second: each bar is \qty{2.5}{m/s} taller than the one before it.

::: figure fig:acc-velocity-steps {fig=s14-03-velocity-steps width=0.9}
The velocity of the car of @fig:acc-opening at each whole second. The steps between the bars are all the same.
:::

The **acceleration** of an object that moves along a line is the rate at which its velocity changes. Let the velocity be $v_\text{initial}$ at the start of an interval $\Delta t$ and $v_\text{final}$ at its end. The change of velocity is $\Delta v = v_\text{final} - v_\text{initial}$, and the acceleration is
$$ a = \frac{\Delta v}{\Delta t}. $$ {#eq:acc-definition}
Its unit is the unit of velocity divided by the unit of time, (m/s)/s, which is written m/s² and read "metres per second squared". An acceleration of \qty{2.5}{m/s^2} means that the velocity changes by \qty{2.5}{m/s} in each second.

The velocity of the car in @fig:acc-velocity-steps changes by equal amounts in equal times. Its acceleration is then *constant*, and @eq:acc-definition gives the same value for any interval. If the velocity changes by unequal amounts in equal times, $\Delta v / \Delta t$ is only the average acceleration over the interval, as $\bar v$ was the average velocity in @sec:vel-average. @sec:acc-velocity-graphs finds the acceleration at one instant.

In everyday speech "to accelerate" means "to go faster". In physics an acceleration is any change of velocity. Slowing down is an acceleration too, and so is a change of direction, which Chapter 5 treats for motion in a plane.

::: example ex:acc-car (A car leaves a red light)
A car starts from rest at a red light and reaches \qty{20}{m/s} in \qty{8}{s} on a straight road. Its velocity grows at a steady rate. Take the direction of the motion as positive. Find the acceleration of the car and the distance that it covers in the \qty{8}{s}.

The change of velocity is $\Delta v = \qty{20}{m/s} - \qty{0}{m/s} = \qty{20}{m/s}$ in $\Delta t = \qty{8}{s}$, so
$$ a = \frac{\Delta v}{\Delta t} = \qty{2.5}{m/s^2}. $$
For the distance, use the average velocity. The velocity grows evenly from 0 to \qty{20}{m/s}, so its average over the \qty{8}{s} is the value halfway between them, $\bar v = \qty{10}{m/s}$. @sec:acc-area shows why this holds for any constant acceleration. The car moves in one direction only, so the distance is the size of the displacement:
$$ \Delta x = \bar v\,\Delta t = \qty{80}{m}. $$

Check: halfway through, at \qty{4}{s}, the car has $\qty{2.5}{m/s^2} \times \qty{4}{s} = \qty{10}{m/s}$, the average velocity. At a steady \qty{20}{m/s} the car would cover \qty{160}{m} in \qty{8}{s}. It starts from rest and is slower than that at each instant before the end, so it must cover less, and \qty{80}{m} is less.
:::

## The sign of the acceleration

On a line an acceleration has a sign, as a velocity has. Its sign is the sign of $\Delta v$, because $\Delta t$ is always positive. A positive acceleration means that the velocity changes toward the positive direction: a positive velocity grows, or a negative velocity becomes less negative. A negative acceleration means that the velocity changes toward the negative direction.

Whether an object speeds up or slows down depends on the signs of both $v$ and $a$, @fig:acc-signs. To speed up means that the speed, the size of $v$, grows.

- $v > 0$ and $a > 0$: the positive velocity grows, so the object speeds up in the positive direction.
- $v > 0$ and $a < 0$: the positive velocity falls toward zero, so the object slows down.
- $v < 0$ and $a < 0$: the velocity becomes more negative and its size grows, so the object speeds up in the negative direction.
- $v < 0$ and $a > 0$: the negative velocity rises toward zero, so the object slows down.

::: figure fig:acc-signs {fig=s14-03-signs width=1 interactive=acc-signs}
The four cases of the signs of the velocity $v$ (open arrow) and the acceleration $a$ (thin arrow) of a car on a road, with the axis $x$ to the right. Compare the two arrows in each panel with the words above them.
:::

The rule is: an object speeds up when $v$ and $a$ have the same sign, and it slows down when they have opposite signs. The rule holds at each instant at which $v$ is not zero. At an instant with $v = 0$, the object is at rest for that instant, and the sign of $a$ tells in which direction it starts to move.

So a negative acceleration does not always mean slowing down. This answers the Predict box at the start of the chapter. Car A drives east, in the positive direction, and slows down: its velocity falls toward zero, and its acceleration is negative. Car B drives west: its velocity is negative, and as the car slows down the velocity rises toward zero, so its acceleration is positive. The sign of an acceleration depends on the positive direction that you choose. The words "speeds up" and "slows down" do not.

::: example ex:acc-cyclist (A cyclist brakes)
A cyclist rides along a straight road at \qty{8}{m/s} and brakes to rest in \qty{2}{s}, @fig:acc-cyclist. Take the direction of the ride as positive, and suppose that the acceleration is constant. Find the acceleration and the distance that the cyclist covers while braking.

The velocity goes from $v_\text{initial} = \qty{8}{m/s}$ to $v_\text{final} = \qty{0}{m/s}$, so $\Delta v = \qty{0}{m/s} - \qty{8}{m/s} = \qty{-8}{m/s}$ in $\Delta t = \qty{2}{s}$, and
$$ a = \frac{\Delta v}{\Delta t} = \qty{-4}{m/s^2}. $$
The velocity falls evenly from \qty{8}{m/s} to 0, so its average over the \qty{2}{s} is $\bar v = \qty{4}{m/s}$, and the distance is
$$ \Delta x = \bar v\,\Delta t = \qty{8}{m}. $$

Check: $v$ is positive and $a$ is negative, so the cyclist slows down, as the rule says. The velocity falls by \qty{4}{m/s} in each second: from 8 to \qty{4}{m/s} in the first second and from 4 to \qty{0}{m/s} in the second. The average velocities of the two seconds are 6 and \qty{2}{m/s}, so the cyclist covers \qty{6}{m} and then \qty{2}{m}, \qty{8}{m} in all.
:::

::: figure fig:acc-cyclist {fig=s14-03-cyclist width=0.9}
The cyclist of @ex:acc-cyclist at 0, 1 and 2 s, at the places to scale along the road. The velocity arrow shrinks by the same amount in each second, while the acceleration arrow keeps its length and its direction.
:::

::: check chk:acc-changing-velocity
1. A train speeds up along a straight track from \qty{10}{m/s} to \qty{16}{m/s} in \qty{12}{s}. Find its acceleration.
2. An object has $v = \qty{-5}{m/s}$ and $a = \qty{2}{m/s^2}$. Does it speed up or slow down?
3. Say in words what an acceleration of \qty{-3}{m/s^2} means for an object whose velocity is positive.
:::
