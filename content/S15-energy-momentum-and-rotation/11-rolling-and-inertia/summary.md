---
title: Summary
---

- Mass and where it is. A small body of mass $m$ at the distance $r$ from an axis has the moment of inertia $I = m r^2$ (@sec:moi-mass-and-place, @eq:moi-point). Its unit is kg m². For several small bodies, add the parts: $I = m_1 r_1^2 + m_2 r_2^2 + \dots$ (@eq:moi-sum). The distance counts as its square, so mass far from the axis counts most.
- A body and an axis. $I$ belongs to a body and an axis together. The dumbbell of @ex:moi-dumbbell has \qty{0.18}{kg m^2} about its middle and \qty{0.36}{kg m^2} about one end.
- The table. @tbl:moi-shapes gives $I$ for uniform bodies (@sec:moi-shapes). A thin ring has $m r^2$, a solid disc $\frac{1}{2} m r^2$, a solid sphere $\frac{2}{5} m r^2$ and a thin hollow sphere $\frac{2}{3} m r^2$. A thin rod has $\frac{1}{12} m L^2$ about its middle and $\frac{1}{3} m L^2$ about one end.
- The number $I/(m r^2)$. This number has no unit. It depends only on the way the mass is spread, not on the mass or the size. It is 1 for a ring and 0.4 for a solid ball. A full can of a thin drink has about 0.04, because the drink hardly turns.
- The second law for turning. A net torque gives a body the angular acceleration set by $\tau_\text{net} = I\alpha$ (@sec:moi-second-law, @eq:moi-second-law). The law holds for a rigid body that turns about a fixed axis, with $I$ and the torques taken about that same axis. $I$ plays the part that the mass plays in $F_\text{net} = m a$.
- A wheel and a hanging mass. A mass $m$ on a string wound on a wheel of radius $R$ falls with $a = m g/(m + I/R^2)$ (@eq:moi-pulley). The term $I/R^2$ acts as an extra mass that the weight must also speed up. The tension $F_T$ is less than $m g$ while the mass speeds up.
- Rolling. A body rolls without slipping when $v = \omega r$, and then its bottom point is at rest for an instant (@sec:moi-rolling, @eq:moi-rolling). A turning body has $K_\text{rot} = \frac{1}{2} I\omega^2$ (@eq:moi-krot), and a rolling body has $K = \frac{1}{2} m v^2 (1 + I/(m r^2))$.
- The speed at the bottom. From rest down a height $h$, a rolling body reaches $v = \sqrt{2 g h/(1 + I/(m r^2))}$ (@der:moi-rolling-speed, @eq:moi-rolling-speed). The mass and the radius cancel, and only $I/(m r^2)$ is left. On a slope at the angle $\theta$, $a = g\sin\theta/(1 + I/(m r^2))$ (@eq:moi-slope-a).
- The race. The smallest $I/(m r^2)$ wins. The full can comes first and the solid ball second; the empty can and the ring come last, close together. Two cans with the mass spread in the same way tie, whatever their masses.
- The lab. Bodies raced in pairs down a board and timed from a video come in the order of $I/(m r^2)$, not of mass (@sec:moi-race-lab, @lab:moi-race). From the time $t$ over the distance $d$, @eq:moi-lab-ratio gives $I/(m r^2) = g\sin\theta\, t^2/(2 d) - 1$. One frame at 30 frames per second lasts \qty{0.033}{s}. Small losses of rolling and the drag of the air make every measured value high, and the light empty can even gives more than 1.
- Misconceptions. A heavier body does not roll faster, and two bodies of the same mass can have different values of $I$ (@sec:moi-misconceptions). A rolling body also has kinetic energy of turning, and the bottom point of a rolling wheel is at rest for an instant.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I$ | the moment of inertia of a body about an axis, in kg m² | @sec:moi-mass-and-place |
| $m$, $M$ | the mass of a small body or a whole body, and the mass of a wheel, in kg | @sec:moi-mass-and-place |
| $r$, $R$ | the distance from the axis, or the radius of a body, and the radius of a wheel, in m | @sec:moi-mass-and-place |
| $L$ | the length of a thin rod or of a board, in m | @sec:moi-shapes |
| $\tau_\text{net}$ | the net torque of the outside forces about the axis, in N m | @sec:moi-second-law |
| $\alpha$ | the angular acceleration, in rad/s² | @sec:moi-second-law |
| $a$ | the acceleration of a hanging mass, or of the centre of a rolling body, in m/s² | @sec:moi-second-law |
| $F_T$ | the tension in the string, in N | @sec:moi-second-law |
| $g$ | the acceleration of free fall, \qty{9.81}{m/s^2} | @sec:moi-second-law |
| $v$, $\omega$ | the speed of the centre of a rolling body, in m/s, and its angular velocity, in rad/s | @sec:moi-rolling |
| $K_\text{rot}$, $K$ | the rotational kinetic energy, and the whole kinetic energy of a rolling body, in J | @sec:moi-rolling |
| $h$, $\theta$ | the height that a body loses, in m, and the angle of a slope to the level | @sec:moi-rolling |
| $d$ | the distance that a body rolls along a board, in m | @sec:moi-rolling |
| $t$ | the time that a body takes to roll the distance $d$ from rest, in s | @sec:moi-race-lab |
