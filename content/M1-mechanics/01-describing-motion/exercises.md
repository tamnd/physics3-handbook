---
title: Problems
---

::: exercise exr:cyclist-graph (A ride to school) {level=1 kind=context}
@fig:exr-cyclist-graph is the $x$-$t$ graph of a cyclist on a straight road to school. Find her velocity in each of the three parts of the ride, her displacement, the distance that she travels and her average velocity for the whole ride.
:::

::: figure fig:exr-cyclist-graph {fig=m1-01-exr-cyclist-graph width=0.75}
The position of a cyclist against time. She rides 1200 m in 4 min, waits at a light for 2 min, rides back 300 m in 1 min to collect a book, and then stands still.
:::

::: exercise exr:stopping-distance-wet (Stopping on a wet road) {level=1 kind=context}
A car moves at 50 km/h on a wet road. The driver reacts after 1.2 s and then brakes at $-4.0\ \mathrm{m/s^2}$. Find the stopping distance. Compare it with a dry road, where the same car brakes at $-7.0\ \mathrm{m/s^2}$.
:::

::: exercise exr:integrate-6t (From acceleration to position) {level=1 kind=derivation}
A particle has the acceleration $a = 6t$, with $a$ in $\mathrm{m/s^2}$ and $t$ in seconds. At $t = 0$ it is at $x = 0$ with $v = -3\ \mathrm{m/s}$. Find $v(t)$ and $x(t)$. When and where does the particle turn?
:::

::: exercise exr:dimensions (Which formulas can be right?) {level=1 kind=derivation}
Here $x$ is a length, $v$ a velocity, $a$ an acceleration and $t$ a time. Use dimensions to decide which of these formulas cannot be right: (a) $x = v t^2$; (b) $v^2 = 2 a x$; (c) $t = \sqrt{2x/a}$; (d) $v = a x$; (e) $x = v^2 / a$. Can dimensions show that a formula is right?
:::

::: exercise exr:eyes-off-the-road (Eyes off the road) {level=1 kind=estimation}
A driver at 100 km/h reads a message on a phone. Estimate how far the car goes while the eyes of the driver are off the road. State your inputs.
:::

::: exercise exr:bolt-ends (The start and the end of a race) {level=1 kind=data}
Use the times of Bolt in the 2009 final (@fig:bolt-positions), from the gun. They are 1.89 s at 10 m, 2.88 s at 20 m, 7.92 s at 80 m and 9.58 s at 100 m. His reaction time was 0.146 s. Find his average velocity over the first 20 m of his motion and over the last 20 m. Why are the two so different?
:::

::: exercise exr:balcony-throw (A throw from a balcony) {level=2 kind=context}
You throw a ball straight up at 10 m/s from a balcony 15 m above the ground, as in @fig:exr-balcony-throw. The ball misses the balcony on the way down. Take $y = 0$ at the ground and $y$ up. When does the ball hit the ground, and at what speed? Sketch its $y$-$t$ and $v$-$t$ graphs.
:::

::: figure fig:exr-balcony-throw {fig=m1-01-exr-balcony-throw width=0.45}
A ball thrown straight up at 10 m/s from a balcony 15 m above the ground. The axis $y$ points up from the ground.
:::

::: exercise exr:two-trains (Two trains) {level=2 kind=context}
Two stations are 10.0 km apart on a straight line, as in @fig:exr-two-trains. Train A leaves station P toward Q at a constant 25 m/s. Train B leaves Q toward P at a constant 15 m/s, 60 s later. Where and when do they pass each other? Draw both motions on one $x$-$t$ graph.
:::

::: figure fig:exr-two-trains {fig=m1-01-exr-two-trains width=0.8}
Two stations P and Q, 10.0 km apart, with the axis $x$ from P to Q. Train A leaves P at 25 m/s; train B leaves Q at 15 m/s, 60 s later.
:::

::: exercise exr:lift-record (A lift from its record) {level=2 kind=context}
A phone in a lift records the acceleration of @fig:exr-lift-record, with the offset of the sensor already taken off and the axis up. The lift is at rest at the start. Find its top speed and the height that it climbs. Draw its $v$-$t$ and $y$-$t$ graphs.
:::

::: figure fig:exr-lift-record {fig=m1-01-exr-lift-record width=0.8}
The vertical acceleration of a lift: $+0.80\ \mathrm{m/s^2}$ for 2.5 s, zero for 10 s, and $-0.80\ \mathrm{m/s^2}$ for 2.5 s.
:::

::: exercise exr:ruler-drop (A reaction timer from a ruler) {level=2 kind=context}
A friend holds a ruler by its top end, with its zero mark between your open thumb and finger, as in @fig:exr-ruler-drop. She lets go without a warning, and you close your fingers as fast as you can. (a) You catch the ruler at the 18 cm mark. What is your reaction time? (b) Where on the ruler do you write the marks 0.10 s, 0.15 s and 0.20 s? (c) Why are the marks not equally spaced?
:::

::: figure fig:exr-ruler-drop {fig=m1-01-exr-ruler-drop width=0.5}
A dropped ruler as a reaction timer. The zero mark starts between the thumb and the finger, and the ruler falls a distance $d$ before the fingers close.
:::

::: exercise exr:central-difference-exact (When the central difference is exact) {level=2 kind=derivation}
Let $x(t) = x_0 + v_0 t + \tfrac12 a t^2$. Show that the central difference $[x(t + \Delta t) - x(t - \Delta t)]/(2\,\Delta t)$ equals $v(t)$ for each $\Delta t$, and that the forward difference $[x(t + \Delta t) - x(t)]/\Delta t$ is larger than $v(t)$ by $\tfrac12 a\,\Delta t$. At which time does the forward difference give the exact velocity?
:::

::: exercise exr:galileo-odd (Galileo's odd numbers) {level=2 kind=data}
On a page of his notes, folio 107v, Galileo wrote the distances that a ball rolled down a slope from rest in eight equal intervals of time. The total distances from the start, in his unit the punto, are 33, 130, 298, 526, 824, 1192, 1620 and 2104 [@drake1978]. (a) Find the distance in each interval and divide it by the first one. What numbers do you find? (b) Divide each total distance by $n^2$, where $n$ is the number of intervals. (c) What law of motion do the numbers support?
:::

::: exercise exr:trapezoid-program (Integrate a record in Go) {level=2 kind=computation}
Write a Go program that makes the samples of $a(t) = 2\cos(2\pi t)$, in $\mathrm{m/s^2}$, at 50 Hz for 10 s, and integrates them twice by the trapezoid rule from rest at $x = 0$. (a) Compare $x$ at 10 s with the exact $x(t) = (2/4\pi^2)(1 - \cos 2\pi t)$. (b) Add an offset of $0.01\ \mathrm{m/s^2}$ to each sample and run the program again. How large is the error of $x$ at 10 s? Does it agree with $\tfrac12\,\delta a\,t^2$?
:::

::: exercise exr:throw-in-the-hand (A throw, inside the hand) {level=2 kind=estimation}
When you throw a ball hard, your hand moves it over about 1 m and it leaves at about 20 m/s. Estimate the average acceleration of the ball in your hand, in $\mathrm{m/s^2}$ and as a multiple of $g$. State the model that you use.
:::

::: exercise exr:phone-on-the-floor (A result that is far off) {level=2 kind=context}
A reader does @lab:free-fall-g in Hanoi, where $g = 9.787\ \mathrm{m/s^2}$, but puts the phone on the floor beside the board. The table gives the mean time of five drops from each height. The times are simulated.

| $H$ (m) | 0.400 | 0.700 | 1.000 | 1.250 | 1.500 |
| --- | --- | --- | --- | --- | --- |
| $t$ (s) | 0.291 | 0.380 | 0.454 | 0.508 | 0.553 |

(a) Fit the line $t = \beta\sqrt{H} + \tau$ of @lab:free-fall-g to the data, and find $g$ with its standard uncertainty. (b) Does it agree with the local value? (c) Find the cause of the difference. Correct each time for it, and fit again.
:::

::: exercise exr:mean-speed-of-a-fall (Two averages of one fall) {level=3 kind=derivation}
A stone falls from rest through a height $h$ and reaches the speed $v_\mathrm{f}$. (a) Show that the average of its speed over the time of the fall is $\tfrac12 v_\mathrm{f}$. (b) Find the average of its speed over the height, $\frac1h \int_0^h v\,\mathrm{d}y$. (c) Why do the two averages differ? Which of them is the average velocity of @eq:average-velocity?
:::

::: exercise exr:best-step (The best step for a derivative) {level=3 kind=computation}
A cart moves as $x(t) = A \sin \omega t$, with $A = 0.10\ \mathrm{m}$ and $\omega = 2\pi\ \mathrm{rad/s}$. A video gives its position at 240 frames per second with a random error of 1 mm. You find the velocity with the central difference over a step of $\pm m$ frames. (a) Write a Go program that finds the root-mean-square error of the velocity for $m = 1, 2, \dots, 40$, over one period. (b) Find the best $m$. (c) Explain the result: one part of the error grows with the step and one part falls.
:::

::: exercise exr:window (A ball past a window) {level=3 kind=context}
A ball thrown straight up passes a window 1.5 m tall in 0.20 s on its way up, as in @fig:exr-window. How far above the top of the window does it go?
:::

::: figure fig:exr-window {fig=m1-01-exr-window width=0.45}
A ball on its way up passes a window 1.5 m tall in 0.20 s. Its highest point is a height $H$ above the top of the window.
:::
