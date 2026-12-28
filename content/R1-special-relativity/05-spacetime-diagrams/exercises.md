---
title: Exercises
---

## World lines

::: exercise exr:std-read-lines {level=1 kind=computation}
@fig:std-exr-lines shows four lines on the spacetime diagram of a frame $S$, with $x$ and $ct$ in metres. Line A is upright at $x = \qty{1}{m}$. Line B passes $(x, ct) = (0, 0)$ and $(\qty{1.5}{m}, \qty{3}{m})$. Line C passes $(\qty{3}{m}, 0)$ and $(0, \qty{4}{m})$. Line D passes $(\qty{-1}{m}, 0)$ and $(\qty{3}{m}, \qty{2}{m})$. (a) Find the speed of each line as a fraction of $c$, and the way it moves. (b) Which line cannot be the world line of a body? (c) Where and when do the bodies B and C meet?
:::

::: figure fig:std-exr-lines {fig=r1-05-exr-lines width=0.7}
The four lines of @exr:std-read-lines on the diagram of $S$, in metres. The dashed lines are rays of light from the origin.
:::

::: exercise exr:std-train-tilt {level=1 kind=estimation}
A train runs at \qty{300}{km/h}. (a) By what angle does its world line lean from the vertical on a spacetime diagram with $x$ and $ct$ in metres? (b) The diagram is drawn with one scale on both axes. How tall must it be for the world line to move \qty{1}{mm} sideways?
:::

::: exercise exr:std-echo {level=2 kind=computation}
A ship leaves the Earth at $0.6c$, and the clocks of both read zero at the departure. One year later by the clocks of the Earth, the Earth sends a radio signal after the ship, and the ship sends it back at once. Use years and light years. (a) Where and when does the signal reach the ship, in the frame of the Earth? (b) What does the clock of the ship read then? (c) When does the echo reach the Earth? (d) Without any clock out in space, the Earth takes the half sum of the times of sending and return as the time of the meeting, and half their difference times $c$ as its distance. Show that this gives the answer of (a). Which rule of Chapter 2 is this?
:::

## The axes of a moving frame

::: exercise exr:std-axes-angle {level=1 kind=computation}
(a) Find the angle by which each axis of $S'$ turns on the diagram of $S$, and the angle between the two axes of $S'$, at $0.5c$ and at $0.9c$. (b) At what speed do the two axes of $S'$ meet at $60^\circ$?
:::

::: exercise exr:std-unit-marks {level=2 kind=derivation}
(a) Show that the unit mark of the $ct'$ axis lies $\sqrt{(1 + \beta^2)/(1 - \beta^2)}$ times as far from the origin on the paper as the unit mark of the $ct$ axis. (b) Find this factor at $0.5c$, and check it against the coordinates of the unit event. (c) At what speed are the marks of $S'$ twice as far apart on the paper as those of $S$?
:::

::: exercise exr:std-read-event {level=1 kind=computation}
An event has $x = \qty{4}{m}$ and $ct = \qty{5}{m}$ in $S$. A frame $S'$ moves at $0.6c$. (a) Sketch the axes of $S'$ with their first metres, and estimate $ct'$ and $x'$ of the event from the sketch. (b) Find $ct'$ and $x'$ from @eq:lrt-boost. (c) Check that $c^2t^2 - x^2$ is the same in both frames.
:::

::: exercise exr:std-tangent {level=3 kind=derivation}
(a) Show that the tangent to the hyperbola $x^2 - c^2t^2 = \qty{1}{m^2}$ at the unit event of the $x'$ axis is parallel to the $ct'$ axis. (b) Which line of $S'$ is this tangent? (c) Use the result to explain why a rod of one metre at rest in $S'$ is shorter than a metre in $S$.
:::

## Reading the diagram

::: exercise exr:std-lightning {level=2 kind=context}
Two bolts of lightning strike a straight railway \qty{6.0}{km} apart, at the same time by the clocks of the ground. A rocket flies along the railway at $0.6c$, in the direction from the first strike toward the second. (a) Draw both strikes on the diagram of the ground, with the $x'$ axis of the rocket. Which strike comes first for the rocket? (b) How much earlier? (c) Is there a frame in which the other strike comes first? (d) How far apart are the strikes in the frame of the rocket?
:::

::: exercise exr:std-which-frame {level=2 kind=computation}
An event $A$ has $x = 4$ light years and $ct = 2$ years in $S$. The event $O$ is the origin. (a) Find the frame, moving along $x$, in which $A$ and $O$ happen at the same time. (b) How far apart are they in that frame? (c) Show that no frame finds $A$ and $O$ at the same place. (d) Check that $c^2t^2 - x^2$ has the same value in $S$ and in the frame of (a).
:::

::: exercise exr:std-lag-diagram {level=3 kind=derivation}
A rod of rest length $L_0$ rests in a frame $S'$ that moves at $\beta c$, from $x' = 0$ to $x' = L_0$. A clock at each end of the rod is set by Einstein's rule in $S'$, and the rear clock reads zero at the origin $O$. (a) Find the event on the diagram of $S$ where the front end crosses the $x$ axis. (b) Find the reading $ct'$ of the front clock there, and show that it lags the rear clock by $\beta L_0$, the lag of @eq:pst-lag with time in metres. (c) Find the event where the front clock reads zero, and its time in $S$. (d) Check that the front clock, which runs slow, goes from the reading of (b) to zero in the time of (c).
:::

## The interval

::: exercise exr:std-classify {level=1 kind=computation}
Find the interval between each pair of events in $S$, and its kind. For a timelike pair, find the frame that finds both events at one place and the time between them there. For a spacelike pair, find the frame that finds them at once and the distance between them there. (a) $\Delta x = \qty{3}{m}$ and $c\,\Delta t = \qty{5}{m}$. (b) $\Delta x = \qty{12}{m}$ and $\Delta t = \qty{20}{ns}$. (c) A lamp flashes at $x = 0$, $t = 0$, and a detector at $x = \qty{2.998}{m}$ catches the light at $t = \qty{10.0}{ns}$.
:::

::: exercise exr:std-moon-radar {level=2 kind=context}
An observatory sends a pulse of laser light to a reflector that astronauts left on the Moon. The echo returns \qty{2.564}{s} after the pulse left. Treat the Earth and the Moon as at rest in a frame $S$, and use seconds and light seconds. (a) How far away is the Moon? (b) Find the interval between the sending and the reflection, between the reflection and the return, and between the sending and the return. (c) A spacecraft passes the observatory at the moment of sending, at $0.5c$ toward the Moon. Find the time and the place of the reflection and of the return in its frame, and check the intervals of (b).
:::

::: exercise exr:std-proper-distance {level=2 kind=derivation}
Two events have $\Delta x > c\,|\Delta t|$ in $S$. (a) Show that the frame at $\beta = c\,\Delta t/\Delta x$ finds them at once, at the distance $\sqrt{\Delta x^2 - c^2\Delta t^2}$. (b) Show from the invariance of the interval that every other frame finds a larger distance between them. (c) Show in the same way that, for a timelike pair, the frame that finds both events at one place finds the shortest time between them.
:::

## Light cones and causality

::: exercise exr:std-two-stars {level=2 kind=computation}
Two stars A and B rest 6 light years apart in the frame of the Earth. Star A explodes, and star B explodes 4 years later by the clocks of that frame. (a) Could the explosion of A have caused the explosion of B? (b) In which frames does B explode first? (c) Answer (a) again if B explodes 8 years after A. Then find the frame that finds both explosions at one place, and the time between them there.
:::

::: exercise exr:std-garage {level=1 kind=computation}
A car \qty{5.0}{m} long drives into a garage \qty{4.0}{m} long. (a) How fast must the car go for the frame of the garage to find it shorter than the garage? (b) At $0.8c$, how long is the garage in the frame of the car? (c) At $0.8c$, take the event $R$ where the rear of the car passes the door and the event $F$ where the front reaches the back wall. Which comes first in the frame of the garage, and which in the frame of the car? Find the interval between them.
:::

::: exercise exr:std-ftl-paradox {level=3 kind=derivation}
A device sends a signal at a speed $u = Uc$ with $U > 1$ in the frame of the sender. A ship leaves the Earth at $\beta c$, and the clocks of both read zero as it goes. At the time $T$ of its clock, the Earth sends a signal after the ship. The ship answers at once, with the same device, back toward the Earth. (a) Show that a frame at $\beta c$ finds the signal of the Earth arrive before it is sent when $\beta > 1/U$. (b) Show that the answer reaches the Earth at the time $T U^2 (1 - \beta^2)/(U - \beta)^2$ of its clock. (c) Find this time for $U = 3$, $\beta = 0.8$ and $T = 1$ year. (d) Show that the answer arrives before the question leaves whenever $\beta > 2U/(1 + U^2)$.
:::

::: exercise exr:std-barn-stop {level=3 kind=derivation}
Take the pole and the barn of @ex:std-barn at $0.8c$, but with the back door shut and as strong as a wall. In the frame of the barn the front of the pole hits the back door at $x = \qty{6}{m}$, $ct = 0$, and stops there at once. (a) The news of the stop runs back along the pole no faster than light. Where and when can it reach the rear end at the earliest? (b) Until then the rear moves on at $0.8c$. How long is the pole at least when all of it has stopped, and is it inside the barn? (c) What does the answer say about a rigid body in relativity?
:::

## The lab

::: exercise exr:std-ride {level=2 kind=data}
A cyclist records a ride with the method of @lab:std-walk. The track shows \qty{2.4}{km} along a straight road in \qty{6.0}{min}, a stop of \qty{2.0}{min}, and the way back in \qty{8.0}{min}. (a) Find the two speeds, and the angle by which each leg leans on a diagram in metres. (b) How tall is that diagram for the whole ride, compared with the distance from the Earth to the Sun? (c) By how much does a clock on the bicycle fall behind a clock at the start, with the rule of @ex:std-walk-lean?
:::
