---
title: Exercises
---

## Adding vectors

::: exercise exr:vec-predict-check {level=1 kind=computation}
Two pulls of the same size $F$ act on a ring at the angle $\theta$ to each other, as in @fig:vec-predict. (a) Show with components that the size of their sum is $2F\cos(\theta/2)$. (b) Find the sum for $F = \qty{30}{N}$ and $\theta = 0^\circ$, $90^\circ$, $120^\circ$ and $180^\circ$, and compare with your predictions.
:::

::: exercise exr:vec-hiker {level=1 kind=computation}
A hiker walks \qty{2.0}{km} to the north, then \qty{3.0}{km} at $30^\circ$ south of east, then \qty{1.5}{km} to the west. Find the size and the direction of her displacement from the start. Draw the three legs head to tail and check your answer on the drawing.
:::

::: exercise exr:vec-sign {level=1 kind=computation}
A shop sign of weight \qty{120}{N} hangs at rest from two cables (@fig:vec-exr-sign). One cable makes $30^\circ$ with the horizontal and goes up to the left; the other makes $45^\circ$ and goes up to the right. Find the tension in each cable. Which cable carries more, and why?
:::

::: figure fig:vec-exr-sign {fig=f3-01-exr-sign width=0.7}
A sign of weight \qty{120}{N} held by two cables at $30^\circ$ and $45^\circ$ to the horizontal.
:::

::: exercise exr:vec-plane-wind {level=1 kind=computation}
An aircraft flies at \qty{250}{km/h} through the air. A wind blows from the west at \qty{60}{km/h} (@fig:vec-exr-plane). (a) In which direction must the pilot point the aircraft to fly due north? (b) Find its speed over the ground, and the time for a flight of \qty{500}{km} to the north.
:::

::: figure fig:vec-exr-plane {fig=f3-01-exr-plane width=0.6}
An aircraft that points a little west of north, in a wind from the west, so that it flies due north over the ground.
:::

::: exercise exr:vec-slope-push {level=1 kind=computation}
A box of \qty{20}{kg} rests on a slope of $20^\circ$ with no friction. You hold it in place with a horizontal push $P$. Take axes along the slope and at a right angle to it. (a) Write the components of the weight, of the push and of the normal force. (b) Find $P$ and the normal force. Use $g = \qty{9.81}{m/s^2}$.
:::

## The dot product and the cross product

::: exercise exr:vec-work-components {level=1 kind=computation}
A constant force $\mathbf{F} = (4,\ -2,\ 1)\ \mathrm{N}$ acts on a body that moves through $\mathbf{d} = (3,\ 1,\ 2)\ \mathrm{m}$. Find the work done by the force, and the angle between the force and the displacement.
:::

::: exercise exr:vec-cube-angles {level=1 kind=computation}
In a cube, find the angle (a) between a diagonal through the centre and an edge, (b) between two diagonals through the centre, (c) between a diagonal through the centre and a diagonal of a face that meets it at a corner. Use vectors from one corner.
:::

::: exercise exr:vec-door {level=1 kind=computation}
A door \qty{0.90}{m} wide turns on hinges at its left edge (@fig:vec-exr-door, seen from above). (a) Find the torque about the hinges of a push of \qty{30}{N} at a right angle to the door at its free edge, and at the middle of the door. (b) Find the torque of the same push at the free edge, but at $60^\circ$ to the door. (c) What is the shortest distance from the hinges at which a push of \qty{30}{N} gives \qty{20}{N m}? In each case give the direction of the torque.
:::

::: figure fig:vec-exr-door {fig=f3-01-exr-door width=0.7}
A door seen from above, with its hinges at the left. Three pushes of \qty{30}{N}: at the free edge at a right angle, at the middle at a right angle, and at the free edge at $60^\circ$ to the door.
:::

::: exercise exr:vec-cross-check {level=1 kind=computation}
Take $\mathbf{a} = (2,\ 1,\ -1)$ and $\mathbf{b} = (1,\ -1,\ 3)$. (a) Find $\mathbf{a} \times \mathbf{b}$ and check that it is at a right angle to $\mathbf{a}$ and to $\mathbf{b}$. (b) Find the area of the triangle with the sides $\mathbf{a}$ and $\mathbf{b}$. (c) Find $\mathbf{b} \times \mathbf{a}$ without a second computation.
:::

::: exercise exr:vec-lagrange {level=2 kind=derivation}
(a) Show that $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 + (\mathbf{a} \cdot \mathbf{b})^2 = a^2 b^2$ for all vectors $\mathbf{a}$ and $\mathbf{b}$, from the definitions with the angle. (b) Check it with the components of @exr:vec-cross-check. (c) Use it to find $\lvert \mathbf{a} \times \mathbf{b} \rvert$ for two vectors of lengths 3 and 4 with $\mathbf{a} \cdot \mathbf{b} = 6$, and the angle between them.
:::

::: exercise exr:vec-copper-cell {level=2 kind=computation}
The atoms of a copper crystal sit on a cubic lattice with the edge $a = \qty{0.3615}{nm}$, at the corners of each cube and at the centres of its faces. The smallest cell that repeats has the edges $\mathbf{e}_1 = \tfrac{a}{2}(0,\ 1,\ 1)$, $\mathbf{e}_2 = \tfrac{a}{2}(1,\ 0,\ 1)$ and $\mathbf{e}_3 = \tfrac{a}{2}(1,\ 1,\ 0)$, and holds one atom (@fig:vec-exr-cell). (a) Find the volume of this cell with the triple product. (b) A copper atom has the mass \qty{1.0552e-25}{kg}. Find the density of copper, and compare it with the measured \qty{8960}{kg/m^3}.
:::

::: figure fig:vec-exr-cell {fig=f3-01-exr-cell width=0.6}
A cube of the copper lattice with the three edges $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$ from one corner to the centres of three faces. The box that they make is the smallest cell that repeats.
:::

## Complex numbers and oscillations

::: exercise exr:vec-complex-sums {level=1 kind=computation}
Take $z_1 = 3 + 4i$ and $z_2 = 1 - 2i$. (a) Find $z_1 + z_2$, $z_1 z_2$ and $z_1/z_2$. (b) Find the modulus and the argument of $z_1$, $z_2$ and $z_1 z_2$, and check that the moduli multiply and the arguments add. (c) Write $1 + i\sqrt{3}$ in the polar form, and use it to find $(1 + i\sqrt{3})^6$.
:::

::: exercise exr:vec-speakers {level=1 kind=computation}
Two loudspeakers play the same note. At a point in the room, each by itself gives a pressure oscillation of amplitude \qty{0.20}{Pa}, and the wave from the second arrives later by the phase $\delta$. Find the amplitude of the total pressure for $\delta = 60^\circ$, $120^\circ$ and $180^\circ$, by adding arrows. For which $\delta$ is the amplitude the same as for one speaker?
:::

::: exercise exr:vec-lab-calibrate {level=2 kind=data}
Use your readings of @lab:vec-phone-vectors, or the simulated readings. A sixth reading, with the phone flat and screen down, gives $(0.03,\ -0.05,\ -9.77)\ \mathrm{m/s^2}$. Model the $z$ axis of the phone by $a_{z,\text{read}} = s_z a_z + b_z$, with a scale $s_z$ and an offset $b_z$. (a) From P1 and the sixth reading, find $s_z$ and $b_z$ for $g = \qty{9.81}{m/s^2}$. (b) The readings of P2 and P3 give $b_x$, $b_y$ and $s_y$ in the same way. Find $b_y$ from P1 and P2, and $s_y$ from P3. (c) Correct the readings of P4 and find the tilt $\alpha$ from $\tan\alpha = a_y/a_z$, before and after the correction. Compare both with the protractor, $30.5^\circ$.
:::

::: exercise exr:vec-de-moivre {level=2 kind=derivation}
(a) Write $(e^{i\theta})^3 = e^{3i\theta}$ with @eq:vec-euler on both sides, and expand the left side. Compare the real parts to show that $\cos 3\theta = 4\cos^3\theta - 3\cos\theta$, and the imaginary parts to find $\sin 3\theta$. (b) Check both at $\theta = 60^\circ$.
:::

::: exercise exr:vec-go-forces {level=2 kind=computation}
Write a short program, in Go or in any language, that reads $N$ forces in the plane, each as a size and an angle, and prints the force that holds the ring at rest: its size and its angle from $0^\circ$ to $360^\circ$. Use components and the function `atan2`. (a) Test it on @ex:vec-third-rope. (b) Test it on $N$ forces of \qty{1}{N} at the angles $360^\circ k/N$ for $k = 0, 1, \dots, N - 1$, for $N = 3$, $7$ and $100$. What should it print, and how small is the result? (c) Find the holding force for the pulls of \qty{10}{N} at $0^\circ$, \qty{20}{N} at $90^\circ$, \qty{30}{N} at $200^\circ$ and \qty{15}{N} at $300^\circ$, and check the answer with a drawing.
:::

::: exercise exr:vec-three-phase {level=2 kind=context}
The mains of many countries come as three phases: three voltages of the same amplitude $V_0 = \qty{325}{V}$ and the same frequency, each a third of a period behind the one before (@fig:vec-exr-three-phase). (a) Write the three complex amplitudes. (b) Show with arrows that the three voltages add to zero at every time. (c) The voltage between two of the lines is the difference of two of them. Find its amplitude, and its value divided by $\sqrt{2}$, which is the value that the label of a socket gives.
:::

::: figure fig:vec-exr-three-phase {fig=f3-01-exr-three-phase width=0.9}
(a) The complex amplitudes of the three phases of the mains, of equal length at $120^\circ$ to each other. (b) The three voltages against time.
:::

## Problems with data and more steps

::: exercise exr:vec-earth-area {level=2 kind=data}
<!-- phb:allow U008 the semi-major axis of the orbit of the Earth, not the constant au -->
Use the result of @ex:vec-earth-orbit, $h = \qty{4.4551e15}{m^2/s}$. (a) Find the area that the line from the Sun to the Earth sweeps in one day. (b) Find the area that it sweeps in one year of \qty{365.256}{d}. (c) The orbit is an ellipse with the semi-major axis $a = \qty{1.49598e11}{m}$ and the eccentricity $e = 0.0167$, so its area is $\pi a b$ with $b = a\sqrt{1 - e^2}$. Compare with (b).
:::

::: exercise exr:vec-slow-boat {level=3 kind=derivation}
A boat moves at $v$ through the water of a river of width $w$ that flows at $u$, with $v < u$, so that the boat cannot cross straight (@ex:vec-boat). (a) Show with a drawing that the velocities over the bed that the boat can have end on a circle of radius $v$ round the tip of $\mathbf{u}$. (b) Show that the path with the least drift downstream makes the angle $\phi$ with the bank, where $\sin\phi = v/u$, and that the boat must point at a right angle to this path. (c) Take $v = \qty{1.0}{m/s}$, $u = \qty{2.0}{m/s}$ and $w = \qty{80}{m}$. Find the least drift and the time of the crossing, and compare with a boat that points straight across (@fig:vec-exr-slow-boat).
:::

::: figure fig:vec-exr-slow-boat {fig=f3-01-exr-slow-boat width=0.85}
A boat slower than the current. The tip of its velocity over the bed lies on the circle of radius $v$ round the tip of the velocity $\mathbf{u}$ of the water. The path with the least drift touches the circle.
:::

::: exercise exr:vec-hanoi-latitude {level=2 kind=estimation}
Estimate how far the ground under you moves in one second because of the rotation of the Earth, at your own latitude. Then estimate how far your town moves in one second because of the orbit of the Earth round the Sun. Which is larger, and by what factor? Why do you feel neither motion?
:::

::: exercise exr:vec-rotation-two-ways {level=3 kind=derivation}
(a) A vector $(a_x, a_y)$ in the plane is turned by the angle $\varphi$ counterclockwise. Write the turned vector as the product $(a_x + ia_y)e^{i\varphi}$, and read off its components. (b) Show that a turn by $\alpha$ and then by $\beta$ is the turn by $\alpha + \beta$, first with complex numbers and then with the rule of (a) used twice. (c) Show that the turn keeps the length and keeps the dot product of two vectors. What does this say about angles?
:::
