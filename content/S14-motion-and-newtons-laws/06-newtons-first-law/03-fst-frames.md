---
title: Frames where the law holds
---

Newton's first law in @sec:fst-inertia has a condition: it holds in an inertial frame. This section says what an inertial frame is. It uses the bus of the opening, seen from the road and from a seat, and it ends with the answer to the question of the chapter.

## The bus from the road and from a seat

A bus drives along a straight level road at \qty{12}{m/s}. A toy cart stands on its floor, free to roll along the bus. Its wheels are light and turn freely, so the floor gives the cart almost no push or pull along the road. Then the driver brakes, and the bus slows down by \qty{3.0}{m/s} in each second (made up).

Watch from the road first, @fig:fst-bus-frames (a). Before the brakes act, the bus and the cart both move at \qty{12}{m/s}. When the bus brakes, the net force on the cart along the road stays zero. So the cart keeps its velocity of \qty{12}{m/s}, as the first law says. The bus slows to \qty{10.5}{m/s} after \qty{0.5}{s} and to \qty{9.0}{m/s} after \qty{1.0}{s}. The bus falls behind the cart, and the cart moves toward the front of the bus.

Now watch from a seat, @fig:fst-bus-frames (b). In the frame of the bus the cart starts at rest. Then it rolls toward the front, faster and faster. Nothing pushes it forward, and no body exerts a forward force on it. Yet its velocity changes. In the frame of the braking bus, the first law fails.

::: figure fig:fst-bus-frames {fig=s14-06-bus-frames width=1 interactive=fst-bus-frames}
A toy cart on the floor of a bus that brakes, drawn at equal times. (a) From the road: the cart keeps its velocity, and the bus slows down. (b) From a seat: the cart starts at rest and rolls forward, faster and faster, with no forward force on it. In the moving figure a switch changes the frame.
:::

::: example ex:fst-cart-bus (How far ahead the cart gets)
Use the bus and the cart above. How far does the cart move toward the front of the bus in the first \qty{1.0}{s} of braking?

Work in the frame of the road, with the positive direction forward. The bus starts at $v_0 = \qty{12}{m/s}$ with $a = \qty{-3.0}{m/s^2}$. By @eq:acc-x, in $t = \qty{1.0}{s}$ it moves
$$ \Delta x_\text{bus} = v_0 t + \tfrac12 a t^2 = \qty{12}{m/s} \times \qty{1.0}{s} + \tfrac12 \times (\qty{-3.0}{m/s^2}) \times (\qty{1.0}{s})^2 = \qty{10.5}{m} . $$
The cart keeps its velocity, so it moves
$$ \Delta x_\text{cart} = v_0 t = \qty{12}{m/s} \times \qty{1.0}{s} = \qty{12}{m} . $$
The cart moves $\qty{12}{m} - \qty{10.5}{m} = \qty{1.5}{m}$ toward the front of the bus.

Check: from a seat, the cart starts at rest and seems to speed up by \qty{3.0}{m/s} in each second. Then $\tfrac12 \times \qty{3.0}{m/s^2} \times (\qty{1.0}{s})^2 = \qty{1.5}{m}$ again.
:::

## Inertial frames

@sec:vel-position chose a frame of reference before it measured a position or a velocity. The bus shows that the first law holds in some frames and not in others. An **inertial frame** is a frame of reference in which Newton's first law holds: a body on which the net force is zero keeps its velocity. To test a frame, watch a body on which the net force is zero, such as a puck on smooth ice. If its velocity stays the same, the frame is inertial.

Take one inertial frame, and a second frame that moves relative to it at a steady velocity. By the rule of @sec:vel-relative, a velocity relative to the first frame is the velocity relative to the second frame plus the velocity of the second frame. When the velocity of the second frame does not change, a velocity that stays the same in one frame stays the same in the other. So the second frame is inertial too. In a train that moves at a steady velocity on a straight track, a toy cart on the floor stays where it is, and a dropped pen falls straight down.

A frame that accelerates relative to an inertial frame is not inertial. A bus that brakes or starts, a car in a bend and a lift that starts to move are not inertial frames. In each, a body on which the net force is zero seems to speed up, slow down or turn by itself.

## The ground as an inertial frame

Is the ground an inertial frame? The Earth turns once about its axis in \qty{86164}{s}, a little less than a day. So a point on the ground moves in a circle, and its velocity changes direction all the time. The ground accelerates. The question is how much.

::: example ex:fst-earth-spin (The acceleration of the ground at the equator)
Estimate the acceleration of a point on the equator as the Earth turns.

In one turn the point moves once round the equator, a distance $2\pi \times \const{R_E} = \qty{4.01e7}{m}$. Its speed is
$$ v = \frac{\qty{4.01e7}{m}}{\qty{86164}{s}} = \qty{465}{m/s} . $$
In a quarter turn the velocity turns through a right angle and keeps its size. The change of velocity goes from the head of the first velocity to the head of the second, as in @sec:tdm-vectors. The two velocities are at a right angle, so by @eq:tdm-pythagoras
$$ \Delta v = \sqrt{(\qty{465}{m/s})^2 + (\qty{465}{m/s})^2} = \qty{658}{m/s} . $$
A quarter turn takes $\Delta t = \qty{86164}{s} / 4 = \qty{21541}{s}$. The average acceleration in this time is
$$ a = \frac{\Delta v}{\Delta t} = \frac{\qty{658}{m/s}}{\qty{21541}{s}} = \qty{0.031}{m/s^2} . $$

Check: the speed is large, but it changes direction slowly. It takes six hours to turn through a right angle.
:::

The acceleration of the ground is about \qty{0.03}{m/s^2}, @fig:fst-frame-sizes. The braking bus has an acceleration of \qty{3.0}{m/s^2}, about 100 times more. Free fall has \qty{9.81}{m/s^2}, about 300 times more. The Earth also goes round the Sun, with an acceleration about 6 times smaller than that of its turn. The speed of the ground does not matter here, only its acceleration.

::: figure fig:fst-frame-sizes {fig=s14-06-frame-sizes width=1}
The accelerations of some frames, on a scale where each step is ten times the one before. The turn of the Earth and its orbit round the Sun are small next to a braking bus and next to free fall.
:::

So the ground is an inertial frame to a good approximation. This holds for motions that last seconds or minutes and cover metres or kilometres, as in this volume. Over hours and hundreds of kilometres, the turn of the Earth shows. It turns the paths of long-range shells and of the winds round large storms. It also turns the plane of a long pendulum slowly through the day, as [Léon Foucault]{.idx key="Foucault, Léon"} showed in Paris in 1851.

## The lurch explained

Now the question of the chapter: why do passengers lurch forward when a bus brakes? Answer it from the road, an inertial frame, where the first law holds.

Before the brakes act, a standing passenger moves with the bus at a steady velocity. When the bus brakes, the floor slows down. Friction of the floor on the shoes pulls the feet back, so the feet slow down with the bus, @fig:fst-lurch. At first nothing pulls back on the upper body. So the upper body keeps its velocity and moves ahead of the feet. The passenger leans forward. A hand on a rail, or the back of the seat in front, then gives the backward force that slows the rest of the body.

No forward force acts on the passenger. From a seat, the passenger seems to be pushed forward. But try to name the body that pushes, as in @sec:fst-force. There is none. The lurch comes from the inertia of the passenger in a frame that is not inertial.

::: figure fig:fst-lurch {fig=s14-06-lurch width=1}
A standing passenger in a bus that brakes, seen from the road. The floor pulls back on the feet, and they slow down with the bus. The upper body keeps its velocity, so the passenger leans forward. No forward force acts on the passenger.
:::

::: check chk:fst-frames
1. Which of these are inertial frames, to a good approximation? (a) A train at a steady speed on a straight track. (b) A car that turns a corner. (c) A lift that starts to go up. (d) A classroom.
2. An aircraft flies level at a steady velocity. A passenger drops a pen. Where does it land, relative to the point below the hand?
3. A bus starts with a jerk. Which way do standing passengers lean? Explain from the frame of the road.
4. In the bus of @ex:fst-cart-bus, the cart starts \qty{6.0}{m} behind the front wall. Seen from a seat, it seems to speed up by \qty{3.0}{m/s} in each second. When does it reach the wall? The bus is still moving then.
5. A friend says: "The ground moves at \qty{465}{m/s} at the equator, so it cannot be an inertial frame." What is wrong with this argument?
:::
