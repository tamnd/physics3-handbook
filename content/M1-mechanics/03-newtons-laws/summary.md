---
title: Summary
---

A body keeps its velocity unless a force acts on it. This property is inertia, and the first law states it: in an inertial frame, a body with zero net force moves with a constant velocity. The inertial frames are the frames in which this holds. The ground is inertial to about 3 parts in 1000 of $g$, so we use it as one in Chapters 3 to 12.

A force is the push or the pull of a second body. We measure it with a calibrated spring, and forces add as vectors. The mass of a body is the measure of its inertia; we compare it with a standard mass by the ratio of the accelerations under one force. Since 2019 the kilogram rests on a fixed value of the Planck constant, and a Kibble balance turns that value into a mass.

The second law, $\mathbf{F}_\text{net} = m\mathbf{a}$, says how a force changes the velocity. It is a differential equation for the position, and the position and the velocity at one time fix the motion. The law fails at speeds near the speed of light and inside atoms.

The third law says that forces come in interaction pairs. If body A exerts a force on body B, then B exerts on A a force of the same size and the opposite direction, of the same kind and at the same time. The two forces act on different bodies, so they never cancel in the net force on one body. Each force in a free-body diagram has its pair on another body.

A free-body diagram shows only one body, with one arrow for each force that another body exerts on it. For connected bodies, we draw one diagram for each body, write the second law for each component, and add the constraints of the strings and the surfaces. For a system as a whole, the internal forces cancel in pairs, and only the external forces change its motion.

The equation of motion $m\ddot{x} = F(t, x, v)$ has a solution by hand when the force depends only on the time, only on the velocity, or only on the position. A constant push with a linear drag gives $v = v_t(1 - e^{-t/\tau})$, and this model fits the splits of a \qty{100}{m} race to within about \qty{0.02}{s}, the uncertainty of the times. For most other forces, a computer takes small steps in time. The error of the Euler method falls as the step $\Delta t$, and the error of the midpoint method as $(\Delta t)^2$.

@fig:summary-three-laws shows the laws side by side.

::: figure fig:summary-three-laws {fig=m1-03-summary-three-laws width=1 alt="Three panels. First: a puck with no force moves on a straight line with equally spaced dots. Second: a cart with a net force arrow and an acceleration arrow in the same direction. Third: two carts that push on each other with equal and opposite arrows."}
The three laws in one picture. (a) First law: with zero net force the velocity is constant. (b) Second law: the acceleration has the direction of the net force, and its size is $F_\text{net}/m$. (c) Third law: two bodies push on each other with forces of equal size and opposite direction, one force on each body.
:::

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $\mathbf{F}$ | a force | N | @sec:force-and-mass |
| $\mathbf{F}_\text{net}$ | the net force, the vector sum of all forces on a body | N | @sec:force-and-mass |
| $m$ | the mass, the measure of inertia | kg | @sec:force-and-mass |
| $\mathbf{F}_g = m\mathbf{g}$ | the weight, the pull of the Earth | N | @sec:second-law |
| $\mathbf{F}_N$ | the normal force of a surface | N | @sec:second-law |
| $\mathbf{F}_f$ | the friction of a surface | N | @sec:second-law |
| $\mathbf{a}$ | the acceleration | m/s² | @sec:second-law |
| N | the newton, \qty{1}{kg m/s^2} | | @sec:second-law |
| $\mathbf{F}_{\text{A on B}}$ | the force of body A on body B | N | @sec:third-law |
| $F_T$ | the tension of a string or a rope | N | @sec:free-body-diagrams |
| $\tau$ | the time constant of a linear drag, $m/b$ | s | @sec:equations-of-motion |
| $v_t$ | the terminal speed, $F_0\tau/m$ | m/s | @sec:equations-of-motion |
| $\Delta t$ | the time step of a numerical method | s | @sec:equations-of-motion |
