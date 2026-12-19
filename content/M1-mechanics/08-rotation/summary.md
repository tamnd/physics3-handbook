---
title: Summary
---

- Angular quantities. A rigid body that turns about a fixed axis has one angular position $\theta$, in radians, with $s = r\theta$ (@eq:arc-length). Its angular velocity is $\omega = \mathrm{d}\theta/\mathrm{d}t$, and its angular acceleration is $\alpha = \mathrm{d}\omega/\mathrm{d}t$. For constant $\alpha$, the formulas of motion on a line hold with $\theta$, $\omega$ and $\alpha$ (@eq:constant-alpha). A point at the distance $r$ from the axis has $v = \omega r$, $a_\parallel = \alpha r$ and $a_\perp = \omega^2 r$ (@eq:v-omega-r). The vector $\boldsymbol{\omega}$ points along the axis by the right-hand rule.
- The moment of inertia. A turning body has the kinetic energy $K = \tfrac12 I\omega^2$ (@eq:rotational-kinetic-energy), with $I = \sum m_ir_i^2 = \int r^2\,\mathrm{d}m$. The moment of inertia depends on the mass and on its distance from the axis. A thin ring has $MR^2$, a disc $\tfrac12 MR^2$, a rod about its centre $\tfrac1{12}ML^2$, a thin shell $\tfrac23 MR^2$ and a solid ball $\tfrac25 MR^2$. The radius of gyration $k = \sqrt{I/M}$ tells how far from the axis the mass is. The Earth has $I = 0.331MR^2$, because its core is dense.
- The axis theorems. About a parallel axis at the distance $d$ from the centre of mass, $I = I_\mathrm{cm} + Md^2$ (@thm:parallel-axis). For a flat body in the $x$-$y$ plane, $I_z = I_x + I_y$ (@thm:perpendicular-axis). A moment of inertia belongs to a body and an axis together.
- Torque. A force has the torque $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$ about a point (@def:torque), of size $rF\sin\phi = r_\perp F$, where $r_\perp$ is the lever arm. Its unit is N m, not J. For a rigid body on a fixed axis, $\tau_{\text{ext},z} = I\alpha$ (@eq:tau-i-alpha), when the internal forces act along the lines between the particles. The weight acts as one force $M\mathbf{g}$ at the centre of mass. A heavy pulley needs different tensions on its two sides.
- Work and power. A torque does the work $W = \int\tau\,\mathrm{d}\theta$ (@eq:work-torque), the area under the graph of $\tau$ against $\theta$. The net external work changes the rotational kinetic energy (@eq:work-energy-rotation). The power of a torque is $P = \tau\omega$ (@eq:power-torque). A pair of gears keeps the power but changes the torque and the angular velocity in the ratio of the numbers of teeth (@eq:gear-ratio). A flywheel stores energy as $\tfrac12 I\omega^2$.
- Rolling. A body rolls without slipping when $v_\mathrm{cm} = \omega R$ (@def:rolling-without-slipping). Then the contact point is at rest for an instant, and the top moves at $2v_\mathrm{cm}$. The kinetic energy is $\tfrac12 Mv_\mathrm{cm}^2(1 + I_\mathrm{cm}/MR^2)$ (@eq:rolling-energy). Down a slope, $a_\mathrm{cm} = g\sin\theta/(1 + I_\mathrm{cm}/MR^2)$ (@eq:rolling-acceleration), which does not depend on the mass or on the radius. So a full can beats a ball, a ball beats an empty can, and an empty can beats a ring. Static friction makes the body turn. It does no work on a body that rolls, and the body slips when the slope is steeper than the limit of @eq:rolling-limit.
- Translation and rotation together. The centre of mass moves as $M\mathbf{a}_\mathrm{cm} = \mathbf{F}_\text{ext}$, and the body turns about its centre of mass as $\tau_{\mathrm{cm},z} = I_\mathrm{cm}\alpha$ (@eq:tau-cm), also when the centre of mass accelerates. The kinetic energy is the sum $\tfrac12Mv_\mathrm{cm}^2 + \tfrac12I_\mathrm{cm}\omega^2$ (@eq:kinetic-energy-split). These two laws give the yo-yo, the bowling ball that skids before it rolls, and the falling stick.
- What Lean checks. physics3-lean checks @der:ball-inertia with an integral over the ball in three dimensions, and @der:parallel-axis for a finite set of point masses. It does not yet check the other results of this chapter.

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
| work of a torque | $W$ | $\int\tau\,\mathrm{d}\theta$ | J |
| power of a torque | $P$ | $\tau\omega$ | W |
| rolling without slipping | | $v_\mathrm{cm} = \omega R$ | |
| kinetic energy of a rolling body | $K$ | $\tfrac12Mv_\mathrm{cm}^2 + \tfrac12I_\mathrm{cm}\omega^2$ | J |
| acceleration down a slope | $a_\mathrm{cm}$ | $g\sin\theta/(1 + I_\mathrm{cm}/MR^2)$ | m/s² |
| law of rotation about the centre of mass | | $\tau_{\mathrm{cm},z} = I_\mathrm{cm}\alpha$ | |
