---
title: When L and ω differ in direction
---

In a car with a badly balanced wheel, the steering wheel shakes in your hands when you drive fast. One cause can be an angular momentum that does not point along the axle. Section 9.2 found $\mathbf{L} = I\boldsymbol{\omega}$ for a body that is symmetric about its axis, and the simplest body that is not is a tilted dumbbell. Take a light rod with a small mass $m$ at each end. Fix it to an axle through its centre, so that the rod makes the angle $\theta$ with the axle. Each mass is at the distance $r$ from the centre. Two bearings hold the axle, and the body turns at the constant angular velocity $\boldsymbol{\omega}$, as @fig:dumbbell-tilted shows.

## L turns with the body

Each mass moves on a circle about the axle with the speed $\omega r\sin\theta$. Its velocity is at right angles to the plane of the rod and the axle, and its position from the centre is along the rod. So by @eq:angular-momentum its angular momentum about the centre lies in the plane of the rod and the axle, at right angles to the rod. The two masses give the same vector, and the total has the size $L = 2mr^2\omega\sin\theta$. Its part along the axle is $2mr^2\omega\sin^2\theta = I\omega$, as @eq:l-i-omega says. But it also has a part at right angles to the axle:
$$ L_\perp = 2mr^2\omega\sin\theta\cos\theta . $$
So $\mathbf{L}$ is not along $\boldsymbol{\omega}$. The part $L_\perp$ is fixed in the body, and it turns with the body at the rate $\omega$. A vector of constant size $L_\perp$ that turns at the rate $\omega$ changes at the rate
$$ \left|\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t}\right| = \omega L_\perp . $$ {#eq:dl-dt-tilted}
By @eq:torque-angular-momentum-system an external torque of this size must act on the body. Only the bearings can give it. They push on the axle with two equal and opposite sideways forces, which turn with the body. The axle pushes back on the bearings, and they shake. This is the precession of Section 9.4 in reverse. There a torque turned $\mathbf{L}$; here the body turns $\mathbf{L}$, and the bearings must give the torque. When the rod is at right angles to the axle, $\cos\theta = 0$, and the bearings feel no torque.

::: figure fig:dumbbell-tilted {fig=m1-09-dumbbell-tilted width=1}
A rod with two masses turns on an axle at the angle $\theta$ to it. Its angular momentum $\mathbf{L}$ is at right angles to the rod, not along $\boldsymbol{\omega}$. The part $\mathbf{L}_\perp$ turns with the body, so the two bearings must push on the axle with the forces $\mathbf{F}$ and $-\mathbf{F}$. At this moment the left bearing pushes up and the right bearing pushes down. Half a turn later the forces are reversed.
:::

::: example ex:tilted-dumbbell (The bearings of a tilted dumbbell)
Two masses of $m = \qty{0.50}{kg}$ are at $r = \qty{0.20}{m}$ from the centre of a light rod, and the rod makes the angle $\theta = \qty{60}{°}$ with the axle. The axle turns at $\omega = \qty{20}{rad/s}$, and its two bearings are $b = \qty{0.30}{m}$ apart. Find the torque that the bearings give and the sideways force on each bearing.

*Estimate.* $L \approx 2\times\qty{0.5}{kg}\times(\qty{0.2}{m})^2\times\qty{20}{rad/s} \approx \qty{0.8}{kg m^2/s}$, and about half of it is across the axle. The torque is about $\qty{20}{rad/s}\times\qty{0.4}{kg m^2/s} = \qty{8}{N m}$, and the force is about $\qty{8}{N m}/\qty{0.3}{m} \approx \qty{27}{N}$.

*Solution.* The part of $\mathbf{L}$ across the axle is
$$ L_\perp = 2mr^2\omega\sin\theta\cos\theta = 2\times\qty{0.50}{kg}\times(\qty{0.20}{m})^2\times\qty{20}{rad/s}\times0.866\times0.500 = \qty{0.346}{kg m^2/s} . $$
By @eq:dl-dt-tilted the torque is $\omega L_\perp = \qty{6.93}{N m}$. The two bearing forces form a [couple]{.idx} of arm $b$, so each force is $F = \omega L_\perp/b = \qty{23.1}{N}$.

*Check.* The force is more than twice the weight of the dumbbell, $2mg = 2\times\qty{0.50}{kg}\times\const[3]{g_n} = \qty{9.81}{N}$. It grows as $\omega^2$: at $\qty{100}{rad/s}$ it is $25$ times larger, about $\qty{580}{N}$.
:::

## Why wheels are balanced

A wheel can be out of balance in two ways, as @fig:wheel-balance shows. In a [static imbalance]{.idx} the centre of mass is not on the axle. Put such a wheel on a free axle at rest, and it turns until its heavy side is down. When it spins, its centre of mass moves on a small circle, and the bearings must pull it inward with a force that turns with the wheel. An extra $\qty{20}{g}$ at $\qty{0.20}{m}$ from the axle of a car wheel of radius $\qty{0.31}{m}$ at $\qty{100}{km/h}$ needs about $\qty{32}{N}$, which turns 14 times each second. The driver feels it as a shake of the steering wheel.

In a [dynamic imbalance]{.idx} the centre of mass is on the axle, but the mass is not symmetric about the plane of the wheel. Two heavy spots on opposite sides of the axle, one near the inner face and one near the outer face, act as the tilted dumbbell. At rest the wheel stays in any position, so a test at rest shows nothing. When it spins, $\mathbf{L}$ is not along $\boldsymbol{\omega}$, and the bearings must give the turning torque of @eq:dl-dt-tilted. A tyre shop spins each wheel on a machine that measures the forces on its bearings. Then it fixes small masses of $\qty{5}{g}$ to $\qty{60}{g}$ to the inner and the outer edge of the rim. Two planes are necessary: one mass can move the centre of mass to the axle, but it cannot also make $\mathbf{L}$ parallel to $\boldsymbol{\omega}$.

::: figure fig:wheel-balance {fig=m1-09-wheel-balance width=1}
The two kinds of imbalance of a wheel. In a static imbalance (a), an extra mass on the rim moves the centre of mass off the axle. The bearings must then pull the wheel with a force $\mathbf{F}$ that turns with it, and a balance mass on the opposite side removes this force. In a dynamic imbalance (b), two extra masses near opposite faces keep the centre of mass on the axle but act as a tilted dumbbell. Two balance masses, one in each plane, remove the torque.
:::

For a body of any shape, the link between $\mathbf{L}$ and $\boldsymbol{\omega}$ is a table of nine numbers, the [inertia tensor]{.idx}. Each body has three axes at right angles to each other, its [principal axes]{.idx key="principal axis"}, about which $\mathbf{L}$ is along $\boldsymbol{\omega}$. A balanced wheel turns about one of them. Volume M3 treats the inertia tensor and the free turning of bodies of any shape.
