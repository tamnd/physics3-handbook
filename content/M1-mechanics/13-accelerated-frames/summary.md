---
title: Summary
---

@fig:summary-frames draws the three kinds of accelerated frames of the chapter.

::: figure fig:summary-frames {fig=m1-13-summary-frames width=1}
The three kinds of accelerated frames. (a) A frame that accelerates in a line with $\mathbf{A}$: each body feels the inertial force $-m\mathbf{A}$, and a pendulum hangs along $\mathbf{g} - \mathbf{A}$. (b) A frame that falls freely: the inertial force cancels gravity at the centre, and only the tidal acceleration is left, outward along the line to the attracting body and inward across it. (c) A frame that turns with $\boldsymbol{\Omega}$: the centrifugal force points away from the axis, and the Coriolis force is at right angles to the velocity $\mathbf{v}'$, to its right for a turn anticlockwise.
:::

- Inertial forces. In a frame that moves with the acceleration $\mathbf{A}$ and does not turn, Newton's second law holds if you add the inertial force $-m\mathbf{A}$ to the real forces: $m\mathbf{a}' = \mathbf{F} - m\mathbf{A}$ (@eq:linear-inertial-force). No body exerts the inertial force, and it has no reaction. A strap in a bus that brakes at $A$ hangs at $\tan\theta = A/g$ (@eq:bus-tilt), 17.0 degrees at 3.0 m/s².
- The accelerometer. An accelerometer measures $\mathbf{a} - \mathbf{g}$, the proper acceleration (@eq:accelerometer). At rest on a table it reads $g$ up. In free fall it reads zero, and so does a phone on the ISS, where gravity is 88 percent of its value on the ground.
- The equivalence principle. The inertial force and gravity are both proportional to the mass. So near one point no experiment can tell a uniform gravity from an acceleration of the frame, and a freely falling frame is inertial there (@def:equivalence-principle). The weak equivalence principle says that all bodies fall with the same acceleration. MICROSCOPE found $\eta = (-1.5 \pm 2.7) \times 10^{-15}$ for titanium and platinum (@law:weak-equivalence, @xp:microscope).
- Tides. A falling frame removes gravity only at one point. What is left is the tidal acceleration $\mathbf{a}_\text{tid} = (GM/d^3)\left[3(\mathbf{r}\cdot\hat{\mathbf{d}})\hat{\mathbf{d}} - \mathbf{r}\right]$ (@eq:tidal-acceleration). It stretches along the line to the body and squeezes across it. At the Earth the Moon gives $1.10 \times 10^{-6}\ \mathrm{m/s^2}$, 2.18 times the value of the Sun.
- Bulges and phases. The equilibrium tide has two bulges, with the range 0.538 m for the Moon (@eq:equilibrium-tide). The high waters come every 12.42 h. Spring tides at new and full moon and neap tides at the quarters follow from the sum and the difference of the bulges of the Moon and the Sun. A real tide gauge shows these periods, but the heights and the share of the Sun come from the dynamics of the ocean.
- The derivative in a rotating frame. For every vector, $(\mathrm{d}\mathbf{Q}/\mathrm{d}t)_S = (\mathrm{d}\mathbf{Q}/\mathrm{d}t)_{S'} + \boldsymbol{\Omega} \times \mathbf{Q}$ (@eq:rotating-derivative). Used twice, it gives $\mathbf{a} = \mathbf{a}' + 2\boldsymbol{\Omega} \times \mathbf{v}' + \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) + \dot{\boldsymbol{\Omega}} \times \mathbf{r}$ (@eq:rotating-acceleration).
- Three inertial forces. In a rotating frame, $m\mathbf{a}' = \mathbf{F} - 2m\boldsymbol{\Omega} \times \mathbf{v}' - m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) - m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$ (@eq:rotating-newton). The Coriolis force acts only on a body that moves in the frame. It is at right angles to the velocity and does no work. The centrifugal force points away from the axis, with the size $m\Omega^2\rho$. The Euler force acts only while the rate of the turn changes. A path that is straight in the ground frame curves in the rotating frame.
- Gravity on the turning Earth. The free fall on the ground is $\mathbf{g} = \mathbf{g}_0 - \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r})$ (@eq:effective-gravity). At the equator the centrifugal part is $\Omega^2 R = \qty{0.0339}{m/s^2}$, 1/289 of $g$. The plumb line tilts from the line to the centre by $(\Omega^2R/2g_0)\sin 2\lambda$, up to $0.099^\circ$ at $45^\circ$ (@eq:plumb-deviation). The same force made the Earth flat: its equatorial radius is 21.4 km longer than its polar radius. Water in a turning bucket takes the shape $z = \Omega^2\rho^2/2g$ (@eq:paraboloid).
- The Coriolis force on the ground. With $x$ east, $y$ north and $z$ up, $-2\boldsymbol{\Omega} \times \mathbf{v}'$ has the parts of @eq:coriolis-local. It pushes a body that moves over the ground to the right in the northern half of the Earth and to the left in the southern half, with $2\Omega v'\sin\lambda$. A stone dropped 100 m lands 2.2 cm to the east at the equator (@eq:eastward-deflection). Winds go around a low, because for them the ratio of @eq:rossby-number is about 0.1. In a sink it is about 3000, so the Coriolis force does not set the turn of the water.
- The Foucault pendulum. Its plane of swing turns at $\Omega\sin\lambda$ (@eq:foucault-rate), clockwise in the north: $15.04^\circ$ an hour at the poles, $11.33^\circ$ in Paris, $5.40^\circ$ in Hanoi and none at the equator.
- The limits of Newtonian mechanics. Near $c$ the momentum is $\gamma m\mathbf{v}$ (@eq:lorentz-factor), and electrons at 0.5 MeV move at $0.86c$, not at the $1.40c$ of Newton. GPS clocks gain 38.5 µs a day by relativity. The perihelion of Mercury turns 43 arcseconds a century more than Newtonian gravity gives. In hydrogen the wavelength $h/(mv)$ of the electron is three times the size of the atom. Inside its domain the errors of Newtonian mechanics are as small as the numbers of @sec:newton-domain: 5 parts in $10^{15}$ for the momentum of a car.
- The labs. A marble that rolls straight past the axis of a turntable moves, in the frame of the turntable, on a curve with $\kappa = 2\Omega/v$ (@eq:marble-curvature). The sample record gives the ratio $1.02 \pm 0.03$, and $0.99 \pm 0.03$ with the bias of the fit removed. The bounds on $\eta$ have fallen by $0.51 \pm 0.07$ orders of magnitude each decade since 1922, and no test has found a difference.

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $\mathbf{A}$ | the acceleration of a frame that does not turn | m/s² | @sec:inertial-force |
| $\mathbf{r}'$, $\mathbf{v}'$, $\mathbf{a}'$ | the position, the velocity and the acceleration in the moving frame | m, m/s, m/s² | @sec:inertial-force |
| $-m\mathbf{A}$ | the inertial force of a frame that accelerates in a line | N | @sec:inertial-force |
| $\mathbf{a} - \mathbf{g}$ | the proper acceleration, the reading of an accelerometer | m/s² | @sec:accelerometer |
| $\eta$ | the Eötvös parameter, the relative difference of two accelerations of free fall | | @sec:eotvos-tests |
| $\mathbf{a}_\text{tid}$ | the tidal acceleration | m/s² | @sec:tidal-acceleration |
| $H$ | the height of the equilibrium tide under the Moon or the Sun | m | @sec:two-bulges |
| $\boldsymbol{\Omega}$ | the angular velocity of a rotating frame | rad/s | @sec:rotating-derivative |
| $\rho$ | the distance from the axis of rotation | m | @sec:three-forces |
| $-2m\boldsymbol{\Omega} \times \mathbf{v}'$ | the Coriolis force | N | @sec:three-forces |
| $-m\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r})$ | the centrifugal force, of size $m\Omega^2\rho$ | N | @sec:three-forces |
| $-m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$ | the Euler force | N | @sec:three-forces |
| $\mathbf{g}_0$ | the pull of the gravity of the Earth, toward its centre | m/s² | @sec:effective-gravity |
| $\mathbf{g}$ | the free fall in the frame of the ground, with the centrifugal part | m/s² | @sec:effective-gravity |
| $\lambda$ | the latitude | rad, ° | @sec:effective-gravity |
| $\delta$ | the angle between the plumb line and the line to the centre of the Earth | rad | @sec:effective-gravity |
| $U_\text{cf}$ | the potential energy of the centrifugal force, $-\tfrac12 m\Omega^2\rho^2$ | J | @sec:flattening |
| $\Omega\sin\lambda$ | the rate of the turn of the plane of a Foucault pendulum | rad/s | @sec:foucault |
| $\omega_0$ | the angular frequency $\sqrt{g/L}$ of a pendulum | rad/s | @sec:foucault |
| $\gamma$ | the Lorentz factor $1/\sqrt{1 - v^2/c^2}$ | | @sec:fast-electrons |
| $\kappa$ | the curvature of a path | 1/m | @lab:rotating-marble |
