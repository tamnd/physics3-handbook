---
title: Summary
---

- The position vector $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ goes from the origin to the body (@def:position-vector). A displacement $\Delta\mathbf{r}$ is a difference of position vectors, and displacements add as arrows. The vector does not depend on the axes; its components do (@eq:rotate-components).
- The velocity $\mathbf{v} = \dot{\mathbf{r}}$ and the acceleration $\mathbf{a} = \dot{\mathbf{v}}$, in m/s and m/s², are computed component by component when the unit vectors are fixed (@prop:vector-derivative). The velocity is tangent to the path, and its size is the speed $v = \mathrm{d}s/\mathrm{d}t$.
- The acceleration has a part along the path and a part across it: $a_\parallel = \mathrm{d}v/\mathrm{d}t$ changes the speed, and $a_\perp = v^2/\rho$ turns the velocity toward the inner side of the bend (@prop:tangent-normal-acceleration). The radius of curvature $\rho$, in metres, is the radius of the circle that fits the path best (@def:radius-of-curvature).
- A projectile has $\mathbf{a} = \mathbf{g}$ (@def:projectile-motion). Its horizontal motion has constant velocity and its vertical motion has the constant acceleration $-g$; the two do not affect each other, and the path is a parabola (@eq:projectile-path). The model holds while the speed is small next to the terminal speed and the path is short next to the size of the Earth (@mod:projectile).
- On level ground: $t_\text{f} = 2v_0\sin\theta/g$, $R = v_0^2\sin 2\theta/g$ and $y_\text{max} = v_0^2\sin^2\theta/(2g)$. The range is largest at 45°, and $\theta$ and $90^\circ - \theta$ give the same range (@der:projectile-range). From a height, set $y$ to the height of the landing point in @eq:projectile-position.
- To hit a point, solve the quadratic in $\tan\theta$ (@eq:aim-quadratic): two angles, one, or none. The points that a projectile can reach at the speed $v_0$ lie under the envelope $y = v_0^2/(2g) - gx^2/(2v_0^2)$ (@eq:safety-envelope).
- Galileo's folio 116v fits $d = A\sqrt{h}$ with a scatter of 1.2 percent, and $A$ is 3 percent below the value for a sphere that rolls without losses (@sec:galileo-folio).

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
