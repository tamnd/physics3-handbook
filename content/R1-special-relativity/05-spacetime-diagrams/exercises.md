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
