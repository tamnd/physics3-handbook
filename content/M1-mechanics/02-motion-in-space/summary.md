---
title: Summary
---

@fig:summary-vectors shows the vectors of the chapter at one point of a path.

::: figure fig:summary-vectors {fig=m1-02-summary-vectors width=0.75}
The vectors of the chapter at one point $P$ of a path. The position vector $\mathbf{r}$ goes from the origin $O$ to $P$. The velocity $\mathbf{v}$ is tangent to the path. The acceleration $\mathbf{a}$ has the part $a_\parallel$ along the path and the part $a_\perp$ toward the centre of the circle of curvature, of radius $\rho$.
:::

- The position vector $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ goes from the origin to the body (@def:position-vector). A displacement $\Delta\mathbf{r}$ is a difference of position vectors, and displacements add as arrows. The vector does not depend on the axes; its components do (@eq:rotate-components).
- The velocity $\mathbf{v} = \dot{\mathbf{r}}$ and the acceleration $\mathbf{a} = \dot{\mathbf{v}}$, in m/s and m/s², are computed component by component when the unit vectors are fixed (@prop:vector-derivative). The velocity is tangent to the path, and its size is the speed $v = \mathrm{d}s/\mathrm{d}t$.
- The acceleration has a part along the path and a part across it: $a_\parallel = \mathrm{d}v/\mathrm{d}t$ changes the speed, and $a_\perp = v^2/\rho$ turns the velocity toward the inner side of the bend (@prop:tangent-normal-acceleration). The radius of curvature $\rho$, in metres, is the radius of the circle that fits the path best (@def:radius-of-curvature).
- A projectile has $\mathbf{a} = \mathbf{g}$ (@def:projectile-motion). Its horizontal motion has constant velocity and its vertical motion has the constant acceleration $-g$; the two do not affect each other, and the path is a parabola (@eq:projectile-path). The model holds while the speed is small next to the terminal speed and the path is short next to the size of the Earth (@mod:projectile).
- On level ground: $t_\text{f} = 2v_0\sin\theta/g$, $R = v_0^2\sin 2\theta/g$ and $y_\text{max} = v_0^2\sin^2\theta/(2g)$. The range is largest at 45°, and $\theta$ and $90^\circ - \theta$ give the same range (@der:projectile-range). From a height, set $y$ to the height of the landing point in @eq:projectile-position.
- To hit a point, solve the quadratic in $\tan\theta$ (@eq:aim-quadratic): two angles, one, or none. The points that a projectile can reach at the speed $v_0$ lie under the envelope $y = v_0^2/(2g) - gx^2/(2v_0^2)$ (@eq:safety-envelope).
- Galileo's folio 116v fits $d = A\sqrt{h}$ with a scatter of 1.2 percent, and $A$ is 3 percent below the value for a sphere that rolls without losses (@sec:galileo-folio).
- Air adds an acceleration opposite to the velocity: $-(g/v_t)\,\mathbf{v}$ for linear drag and $-(g/v_t^2)\,v\,\mathbf{v}$ for quadratic drag, where $v_t$ is the terminal speed (@mod:air-drag). The ratio $(v/v_t)^2$ says when the air matters (@est:when-air-matters).
- Linear drag keeps the components apart and has an exact solution; the body cannot pass $x = v_{0x}v_t/g$ (@der:linear-drag-path). Quadratic drag couples them and needs a numerical solution. In air the path is not symmetric, the fall takes longer than the rise, and the best angle is below 45° (@sec:best-angle).
- In plane polar coordinates, $\hat{\mathbf{r}}$ and $\hat{\boldsymbol{\theta}}$ turn with the body: $\dot{\hat{\mathbf{r}}} = \dot{\theta}\,\hat{\boldsymbol{\theta}}$ and $\dot{\hat{\boldsymbol{\theta}}} = -\dot{\theta}\,\hat{\mathbf{r}}$ (@prop:polar-unit-derivatives), and $\mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}$.
- In uniform circular motion (@def:uniform-circular-motion) with the angular velocity $\omega$ (@def:angular-velocity), $v = \omega r$, $T = 2\pi/\omega$, and the centripetal acceleration is $\mathbf{a} = -\omega^2\mathbf{r}$, of size $v^2/r$ (@der:centripetal-acceleration). When the speed changes, $\mathbf{a}$ also has the part $\mathrm{d}v/\mathrm{d}t$ along the motion (@eq:circular-acceleration).
- The Galilean transformation $\mathbf{r}' = \mathbf{r} - \mathbf{v}_0 t$, $t' = t$ changes to a frame S' that moves at the constant velocity $\mathbf{v}_0$ (@def:galilean-transformation). Velocities change as $\mathbf{v}' = \mathbf{v} - \mathbf{v}_0$, and the velocity of B relative to A is $\mathbf{v}_\mathrm{BA} = \mathbf{v}_\mathrm{B} - \mathbf{v}_\mathrm{A}$ (@def:relative-velocity). Velocities add as arrows: this gives the heading of a boat across a river and the slant of rain seen from a car.
- Two frames that move at constant velocity relative to each other measure different velocities and paths, but the same acceleration (@prop:same-acceleration). A ball dropped in a train falls straight down in the train and moves on a parabola relative to the ground.
- In @lab:salad-spinner the acceleration of a phone in a turning basket lies on a line through the origin against $\omega^2$. Its slope is the distance $r$ of the sensor from the axis.
- What Lean checks. physics3-lean checks @prop:vector-derivative, @prop:tangent-normal-acceleration and @der:projectile-range, and it states the model of @mod:projectile. It takes the turn of the tangent, $\dot{\hat{\mathbf{t}}} = (v/\rho)\,\hat{\mathbf{n}}$, as given; this chapter derives it from the radius of curvature.

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $\mathbf{r}$; $x, y, z$ | position vector; its components | m | @sec:vectors-for-motion |
| $\hat{\mathbf{x}}, \hat{\mathbf{y}}, \hat{\mathbf{z}}$ | fixed unit vectors along the axes | 1 | @sec:vectors-for-motion |
| $\Delta\mathbf{r}$ | displacement | m | @sec:vectors-for-motion |
| $\varphi$ | angle between two sets of axes (local) | rad | @sec:vectors-for-motion |
| $\mathbf{v}$, $v$ | velocity, speed | m/s | @sec:velocity-and-acceleration-vectors |
| $\mathbf{a}$; $a_\parallel$, $a_\perp$ | acceleration; its parts along and across the path | m/s² | @sec:velocity-and-acceleration-vectors |
| $\hat{\mathbf{t}}$, $\hat{\mathbf{n}}$ | unit tangent, unit normal toward the centre of curvature (local) | 1 | @sec:velocity-and-acceleration-vectors |
| $\rho$ | radius of curvature (local; density from Chapter 4) | m | @sec:velocity-and-acceleration-vectors |
| $\psi$ | angle through which the tangent turns (local) | rad | @sec:velocity-and-acceleration-vectors |
| $\mathbf{g}$, $g$ | acceleration of free fall, its size | m/s² | @sec:projectiles |
| $v_0$, $\theta$ | launch speed, launch angle above the horizontal | m/s, rad | @sec:projectiles |
| $t_\text{f}$, $R$, $y_\text{max}$ | time of flight, range, greatest height | s, m, m | @sec:projectiles |
| $v_t$ | terminal speed | m/s | @sec:projectiles-in-air |
| $m$, $d$ | mass and diameter of a ball (here $d$ is also Galileo's distance, @sec:galileo-folio) | kg, m | @sec:projectiles-in-air |
| $C_\mathrm{D}$, $\rho_\text{air}$, $A$ | drag coefficient, density of air, cross-section ($A$ is also the constant of Galileo's fit, @sec:galileo-folio) | 1, kg/m³, m² | @sec:projectiles-in-air |
| $r$, $\theta$ | plane polar coordinates (here $\theta$ is the polar angle) | m, rad | @sec:circular-motion |
| $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$ | radial and angular unit vectors | 1 | @sec:circular-motion |
| $\boldsymbol{\omega}$, $\omega$ | angular velocity | rad/s | @sec:circular-motion |
| $T$, $f$ | period, frequency | s, Hz | @sec:circular-motion |
| $\mathbf{v}_0$ | velocity of the frame S' relative to the frame S (here not a launch velocity) | m/s | @sec:relative-motion |
| $\mathbf{r}'$, $\mathbf{v}'$, $\mathbf{a}'$ | position, velocity and acceleration measured in S' | m, m/s, m/s² | @sec:relative-motion |
| $\mathbf{v}_\mathrm{BA}$ | velocity of the body B relative to the body A | m/s | @sec:relative-motion |
