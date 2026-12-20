---
title: Accelerated frames
---

::: figure fig:opening-bus-pendulum {fig=m1-13-opening-bus-pendulum width=1.0}
A strap hangs from the roof of a bus. (a) The bus moves to the right with the velocity $\mathbf{v}$ and brakes with the acceleration $\mathbf{A}$, which points to the rear. The strap leans forward by the angle $\theta$. (b) The angle of the strap against time, from a model of a strap 0.30 m long. The bus brakes at 3.0 m/s² from $t = 0.5\ \mathrm{s}$ to $t = 3.5\ \mathrm{s}$, and it takes \qty{0.3}{s} to start and to stop braking. The shaded band covers this time, from \qty{0.5}{s} to \qty{3.8}{s}. The strap swings about the dashed line at $\arctan(A/g) = 17.0^\circ$, and the air and the pivot slowly damp the swing. When the bus stops, the strap swings back about the vertical. The record is a model, not a measurement.
:::

You stand in a bus and hold a strap that hangs from the roof. When the bus brakes, the strap swings forward, toward the driver, and you lean forward too. @fig:opening-bus-pendulum shows the angle of the strap in a model of such a stop. For as long as the bus brakes, the strap swings about a tilt of 17 degrees. When the bus stops, the tilt goes away.

Look at the strap from your seat. In the bus it hangs still at 17 degrees, as if a force pushed it forward. But nothing touches the strap except its pivot and the air, and no body pulls it toward the front. Look at the same strap from the road. Now there is no puzzle: the strap slows down with the bus, and a force must point to the rear to slow it down. The tension of the tilted strap gives that force.

So the two views disagree about the forces. Newton's laws hold in an inertial frame (Chapter 3), and the braking bus is not an inertial frame. This chapter shows how to use Newton's second law in a frame that accelerates or turns: you add forces that no body exerts, the inertial forces. These forces are proportional to the mass of the body, as gravity is. That fact leads to the equivalence principle and to general relativity. The part of gravity that the equivalence principle cannot remove gives the tides. In a frame that turns, the inertial forces are the centrifugal force and the Coriolis force. The Coriolis force pushes a falling stone to the east, turns the winds around a low, and turns the plane of a pendulum in Paris. At the end of the chapter we say where Newtonian mechanics fails, and by how much.

## Goals

After this chapter you can:

- write Newton's second law in a frame that accelerates in a line, and find the tilt of a pendulum in a braking bus, 17.0 degrees at 3.0 m/s²;
- say what an accelerometer measures, and why a phone in free fall reads zero;
- state the equivalence principle, and read its tests from Newton to MICROSCOPE, which found the free fall of titanium and platinum equal to a few parts in $10^{15}$;
- compute the tidal accelerations of the Moon and the Sun at the Earth, with a ratio of 2.2, and find the spring and the neap tides in the record of a tide gauge;
- derive the acceleration in a rotating frame, with its centrifugal, Coriolis and Euler terms, and use it on a turntable and on the Earth;
- compute the deflection of a falling stone and the turn rate of a Foucault pendulum at any latitude, and say where Newtonian mechanics fails and by how much.

## Are you ready?

1. A train moves at 20 m/s on a straight track. A passenger walks toward the front of the train at 1.5 m/s relative to the train. What is the velocity of the passenger relative to the ground? Chapter 2 has the rule for velocities in two frames.
2. A vector of the constant length 0.50 m turns in a plane at 2.0 rad/s. How fast does its tip move, and in which direction? Chapter 2 has the derivative of a turning vector.
3. Find $\mathbf{a} \times \mathbf{b}$ for $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (0, 2, 0)$. Read math3:A1, Chapter 1, on the cross product.
4. The Moon has the mass parameter $GM = 4.90 \times 10^{12}\ \mathrm{m^3/s^2}$ and is $3.844 \times 10^8\ \mathrm{m}$ from the Earth. Find the acceleration that the Moon gives to the centre of the Earth. Chapter 11 has the law of gravitation.

The answers are 21.5 m/s toward the front; 1.0 m/s, at right angles to the vector; $(0, 0, 2)$; $3.32 \times 10^{-5}\ \mathrm{m/s^2}$, toward the Moon.

## Predict

::: figure fig:predict-tower-drop {fig=m1-13-predict-tower-drop width=0.55}
A stone is let go from rest at the top of a tower 100 m tall on the equator. Does it land to the west of the point straight below, on that point, or to the east of it?
:::

Look at @fig:predict-tower-drop. You let a stone go from rest at the top of a tower 100 m tall on the equator. There is no wind. Does the stone land exactly below the point of release, a little to the east, or a little to the west? Write down your answer and a reason before you read on. Section 13.6 gives the answer and its size.
