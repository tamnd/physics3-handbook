---
title: Summary
---

- A rocket passes the Earth at $0.6c$ and fires a probe forward at $0.6c$. The Galilean rule gives $1.2c$ for the Earth. The question of the chapter is the right rule, and how the coordinates of an event change between frames.
- The map from $S$ to $S'$ must be linear, since uniform motion stays uniform and no place or moment is special. The rule back from $S'$ to $S$ must have the same form with $-v$, and light must move at $c$ in both frames. These demands give the Lorentz transformation, $x' = \gamma(x - vt)$, $y' = y$, $z' = z$ and $t' = \gamma(t - vx/c^2)$.
- The inverse is the same rule with $-v$ in place of $v$. At small speeds the transformation becomes the Galilean one, apart from the term $vx/c^2$. For a car at \qty{30}{m/s} and an event \qty{1000}{km} away that term is a third of a nanosecond.
- A lamp \qty{1.20}{km} ahead flashes at \qty{10.0}{\micro s} by the clocks of the Earth. For a rocket at $0.6c$ that passed the Earth at the time zero, it flashes \qty{748}{m} behind at \qty{9.50}{\micro s}.
- Both frames agree on $c^2t^2 - x^2$, \qty{7.55e6}{m^2} for the flash. For an event on a light ray from the origin it is zero in both frames, so light moves at $c$ in both.
- The differences of the coordinates of two events follow the same rule. Time dilation is the case $\Delta x' = 0$, and length contraction and the lag are cases with $\Delta t = 0$. For a train at $0.6c$ they give \qty{8.0}{\micro s} against \qty{10.0}{\micro s}, \qty{1.44}{km} for a train of \qty{1.80}{km}, and a lag of \qty{3.6}{\micro s}.
- With time in metres, a boost is the matrix $\Lambda(\beta)$ with $\gamma$ on its diagonal and $-\beta\gamma$ off it. Its determinant is 1, and its inverse is $\Lambda(-\beta)$.
- A boost keeps each light ray. It shrinks the forward ray by the factor $\gamma(1 - \beta)$ and stretches the backward ray by $\gamma(1 + \beta)$, 0.5 and 2 at $0.6c$.
- Two boosts along one line make one boost, with $\beta = (\beta_1 + \beta_2)/(1 + \beta_1\beta_2)$. Two boosts of $0.5c$ make $0.8c$, and the probe moves at $0.88c$ for the Earth.
- A body that moves at $u'$ in $S'$ moves at $u = (u' + v)/(1 + u'v/c^2)$ in $S$. The factors $\gamma$ cancel, and the denominator comes from the lag. The probe moves at $0.882c$ for the Earth, and a second probe at $0.6c$ from it at $0.969c$.
- Light at $c$ in one frame has $c$ in the other. Two speeds below $c$ add up to a speed below $c$, since $1 - \beta_u = (1 - \beta_1)(1 - \beta_2)/(1 + \beta_1\beta_2)$.
- Across the line of motion the velocity shrinks by $\gamma(1 + u'_x v/c^2)$, because the time between two events is longer in $S$. A probe fired sideways at $0.6c$ from a rocket at $0.6c$ moves at $0.768c$ at $38.7^\circ$.
- The rapidity $\phi = \operatorname{artanh}\beta$ adds when boosts follow each other along one line. Then $\gamma = \cosh\phi$ and $\beta\gamma = \sinh\phi$. Three boosts of $0.5c$ make $0.929c$, and no number of boosts reaches $c$.
- A rocket with the constant proper acceleration $g$ has the rapidity $g\tau/c$ after the time $\tau$ of its own clock. After one year at \qty{9.81}{m/s^2} it moves at $0.775c$, 0.564 light year from the Earth, and the Earth has aged 1.19 years.
- Light in water that flows at $w$ moves at $c/n + (1 - 1/n^2)w$, by the addition of velocities. For water the drag coefficient of Fresnel is 0.437.
- In Fizeau's tubes of \qty{1.487}{m}, water at \qty{7.059}{m/s} gave a double shift of 0.46 fringe. The full drag predicts 0.92, and the drag of Fresnel 0.40. The measured coefficient, 0.46/0.92 = 0.50, falls to 0.43 if the light met the faster water on the axis. Michelson and Morley found 0.434 in 1886.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x'$, $y'$, $z'$, $t'$ | the coordinates of an event in the moving frame $S'$ | @sec:lrt-derivation |
| $\Delta x$, $\Delta t$ | the differences of the coordinates of two events in $S$, and $\Delta x'$, $\Delta t'$ in $S'$ | @sec:lrt-consequences |
| $\Lambda(\beta)$ | the matrix of a boost at the speed $\beta c$, acting on the column $(ct, x)$ | @sec:lrt-matrix |
| $\beta_1$, $\beta_2$ | the speeds of two boosts in a row, in units of $c$ | @sec:lrt-matrix |
| $\gamma_1$, $\gamma_2$ | the Lorentz factors of the two boosts | @sec:lrt-matrix |
| $u$ | the velocity of a body | @sec:lrt-velocities |
| $u'$ | the velocity of a body in the frame $S'$ | @sec:lrt-velocities |
| $u_x$, $u_y$ | the components of the velocity of a body in $S$ | @sec:lrt-velocities |
| $u'_x$, $u'_y$ | the components of the velocity of a body in $S'$ | @sec:lrt-velocities |
| $\phi$ | the rapidity of a boost, $\tanh\phi = \beta$ | @sec:lrt-rapidity |
| $g$ | the size of a constant proper acceleration | @sec:lrt-rapidity |
| $\tau$ | the time of the clock of an accelerated rocket | @sec:lrt-rapidity |
| $n$ | the refractive index of water | @sec:lrt-fizeau-lab |
| $w$ | the speed of the water in the laboratory | @sec:lrt-fizeau-lab |
| $f$ | the drag coefficient of Fresnel, $1 - 1/n^2$ | @sec:lrt-fizeau-lab |
| $\Delta N$ | the double shift of the fringes in Fizeau's apparatus | @sec:lrt-fizeau-lab |
