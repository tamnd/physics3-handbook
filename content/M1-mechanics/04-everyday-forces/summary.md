---
title: Summary
---

This summary covers Sections 4.1 to 4.6. The section on circular motion adds its results here.

- The weight of a body is the pull of the Earth on it, $\mathbf{F}_g = m\mathbf{g}$ (@eq:weight). It is a force in newtons, not a mass in kilograms. Near the ground $g$ changes by less than 1 percent from place to place.
- The normal force $\mathbf{F}_N$ of a surface is a constraint force. It points out of the surface, it is never negative, and it takes the size that the motion of the body needs. It equals the weight only for a body at rest on a level surface with no other vertical forces.
- A scale measures the normal force, not the weight. In a lift with vertical acceleration $a_y$, the apparent weight is $F_N = m(g + a_y)$ (@eq:apparent-weight), and it is zero in free fall.
- The model of dry friction (@mod:dry-friction): static friction takes any size up to $\mu_s F_N$ (@eq:static-friction), and kinetic friction has the size $\mu_k F_N$ against the slip (@eq:kinetic-friction), with $\mu_k < \mu_s$ for most pairs. The coefficients are measured, not computed, and they do not depend on the apparent area of contact, because the real area of contact grows with $F_N$.
- The model fails for rubber, for stick-slip, for lubricated surfaces and for clean metals in vacuum. Its coefficients change by a few hundredths with the speed and with the time of contact.
- A body on a slope stays at rest while $\tan\theta \le \mu_s$ (@eq:repose). The steepest such angle is the angle of repose.
- On a slope, take the axes along and across the slope. The weight has the parts $mg\sin\theta$ along the slope and $mg\cos\theta$ into it (@eq:slope-components). Without friction $a = g\sin\theta$; with kinetic friction $a = g(\sin\theta - \mu_k\cos\theta)$ (@eq:slope-friction). In both, the mass cancels.
- A rope that pulls at the angle $\phi$ above the ground lifts part of the weight. The pull at constant speed is least at $\tan\phi = \mu_k$ (@eq:sledge-best).
- Hooke's law (@mod:hooke): a spring moved by $x$ from its relaxed position pulls back with $F_x = -kx$ (@eq:hooke), up to its elastic limit. Close to an equilibrium, every smooth force is a Hooke force.
- Springs in series share the force, and $1/k = 1/k_1 + 1/k_2$ (@eq:springs-series). Springs in parallel share the stretch, and $k = k_1 + k_2$ (@eq:springs-parallel).
- A mass on a spring obeys $m\ddot{x} = -kx$, and it moves as $x = A\cos(\omega t - \varphi)$ with $\omega = \sqrt{k/m}$ (@der:oscillator-solution). The period $2\pi\sqrt{m/k}$ does not depend on the amplitude.
- The tension of a rope is the pull of one part of it on the next. An ideal rope (@mod:ideal-rope) has the same tension at each point, and an ideal pulley changes only its direction. With $n$ parts of a rope on a moving block, the pull is $W/n$.
- A rope around a post holds a load up to $F_{T,2}e^{\mu_s\theta}$, the capstan equation (@eq:capstan). Each turn multiplies the load by the same factor, and the radius of the post does not matter.
- Drag points against the velocity relative to the fluid. It is linear, $F_D = bv$, for small slow bodies, and quadratic, $F_D = \tfrac12 C_\mathrm{D}\rho A v^2$, for large fast ones (@mod:drag). The Reynolds number $\rho v d/\eta$ tells which law applies.
- A falling body approaches the terminal speed at which the drag equals the weight; with quadratic drag $v_t = \sqrt{2mg/(C_\mathrm{D}\rho A)}$ (@eq:terminal-speed). From rest, $v = v_t\tanh(gt/v_t)$ (@eq:fall-tanh), so after a few times $v_t/g$ the body falls at $v_t$.

## Symbols

| Symbol | Meaning | Where |
| --- | --- | --- |
| $m$ | mass | @sec:weight-and-normal-force |
| $\mathbf{g}$ | acceleration of free fall; $g > 0$ is its size | @sec:weight-and-normal-force |
| $\mathbf{F}_g$ | weight, $m\mathbf{g}$; a force, never a mass | @sec:weight-and-normal-force |
| $\mathbf{F}_N$ | normal force; not N, which reads as the newton | @sec:weight-and-normal-force |
| $\mathbf{f}$ | friction force | @sec:friction |
| $f_s$ | friction force, static | @sec:friction |
| $f_k$ | friction force, kinetic | @sec:friction |
| $\mu_s$ | coefficient of static friction | @sec:friction |
| $\mu_k$ | coefficient of kinetic friction | @sec:friction |
| $\theta$ | an angle; here the angle of a slope above the level | @sec:slopes |
| $k$ | spring constant | @sec:springs |
| $F_T$ | tension; $T$ stays the period | @sec:tension |
| $\mathbf{F}_D$ | drag force; linear $bv$, quadratic $\tfrac12 C_\mathrm{D}\rho A v^2$ | @sec:drag |
| $C_\mathrm{D}$ | drag coefficient | @sec:drag |
| $\rho$ | density | @sec:drag |
| $v_t$ | terminal speed | @sec:drag |
