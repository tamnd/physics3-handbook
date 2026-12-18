---
title: Summary
---

- Angular quantities. A rigid body that turns about a fixed axis has one angular position $\theta$, in radians, with $s = r\theta$ (@eq:arc-length). Its angular velocity is $\omega = \mathrm{d}\theta/\mathrm{d}t$, and its angular acceleration is $\alpha = \mathrm{d}\omega/\mathrm{d}t$. For constant $\alpha$, the formulas of motion on a line hold with $\theta$, $\omega$ and $\alpha$ (@eq:constant-alpha). A point at the distance $r$ from the axis has $v = \omega r$, $a_\parallel = \alpha r$ and $a_\perp = \omega^2 r$ (@eq:v-omega-r). The vector $\boldsymbol{\omega}$ points along the axis by the right-hand rule.
- The moment of inertia. A turning body has the kinetic energy $K = \tfrac12 I\omega^2$ (@eq:rotational-kinetic-energy), with $I = \sum m_ir_i^2 = \int r^2\,\mathrm{d}m$. The moment of inertia depends on the mass and on its distance from the axis. A thin ring has $MR^2$, a disc $\tfrac12 MR^2$, a rod about its centre $\tfrac1{12}ML^2$, a thin shell $\tfrac23 MR^2$ and a solid ball $\tfrac25 MR^2$. The radius of gyration $k = \sqrt{I/M}$ tells how far from the axis the mass is. The Earth has $I = 0.331MR^2$, because its core is dense.
- The axis theorems. About a parallel axis at the distance $d$ from the centre of mass, $I = I_\mathrm{cm} + Md^2$ (@thm:parallel-axis). For a flat body in the $x$-$y$ plane, $I_z = I_x + I_y$ (@thm:perpendicular-axis). A moment of inertia belongs to a body and an axis together.
- Torque. A force has the torque $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ about a point (@def:torque), of size $rF\sin\phi = r_\perp F$, where $r_\perp$ is the lever arm. Its unit is N m, not J. For a rigid body on a fixed axis, $\tau_{\text{ext},z} = I\alpha$ (@eq:tau-i-alpha), when the internal forces act along the lines between the particles. The weight acts as one force $M\mathbf{g}$ at the centre of mass. A heavy pulley needs different tensions on its two sides.

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| angular position | $\theta$ | $s/r$ | rad |
| angular velocity | $\omega$ | $\mathrm{d}\theta/\mathrm{d}t$ | rad/s |
| angular acceleration | $\alpha$ | $\mathrm{d}\omega/\mathrm{d}t$ | rad/s² |
| speed of a point | $v$ | $\omega r$ | m/s |
| moment of inertia | $I$ | $\sum m_ir_i^2 = \int r^2\,\mathrm{d}m$ | kg m² |
| rotational kinetic energy | $K$ | $\tfrac12 I\omega^2$ | J |
| radius of gyration | $k$ | $\sqrt{I/M}$ | m |
| torque | $\boldsymbol{\tau}$ | $\mathbf{r}\times\mathbf{F}$ | N m |
| law of rotation about a fixed axis | | $\tau_{\text{ext},z} = I\alpha$ | |
