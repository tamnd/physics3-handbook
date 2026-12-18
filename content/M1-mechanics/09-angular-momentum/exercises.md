---
title: Problems
---

Give each answer with the number of significant figures of the data. Treat small bodies as particles unless the problem says otherwise.

## Angular momentum of a particle

::: exercise exr:l-two-points (One ball, two points) {level=1 kind=computation}
A ball of $\qty{0.50}{kg}$ moves in the $xy$ plane. At one moment it is at $(3.0, 4.0)\ \mathrm{m}$ with the velocity $(-2.0, 1.0)\ \mathrm{m/s}$, as @fig:exr-l-two-points shows. (a) Find its angular momentum about the origin $O$. (b) Find its angular momentum about the point $A = (1.0, 1.0)\ \mathrm{m}$. (c) About which points of the plane is its angular momentum zero?
:::

::: figure fig:exr-l-two-points {fig=m1-09-exr-l-two-points width=0.5}
A ball at $(3.0, 4.0)\ \mathrm{m}$ with its velocity $\mathbf{v}$, the origin $O$ and the point $A$. The dashed line is the line of motion (@exr:l-two-points).
:::

::: exercise exr:puck-hole (A puck on a string) {level=2 kind=computation}
A puck of $\qty{0.20}{kg}$ slides on a smooth table on a circle of radius $\qty{0.40}{m}$ at $\qty{2.0}{m/s}$. Its string goes down through a small hole at the centre of the circle, as @fig:exr-puck-hole shows. You pull the string slowly from below until the radius is $\qty{0.10}{m}$. (a) Why is the angular momentum of the puck about the hole constant? (b) Find the final speed, and the kinetic energy before and after. (c) The tension is $T = mv^2/r$ at each radius. Show that the work of the tension, $\int T\,\mathrm{d}r$ from $\qty{0.10}{m}$ to $\qty{0.40}{m}$, equals the change of the kinetic energy. (d) What is the tension at the end?
:::

::: figure fig:exr-puck-hole {fig=m1-09-exr-puck-hole width=0.6}
A puck on a smooth table, on a string through a hole at the centre of its circle. A hand pulls the string slowly from below (@exr:puck-hole).
:::

::: exercise exr:hurricane-l (The angular momentum of a hurricane) {level=1 kind=estimation}
Model a hurricane as a disc of air of radius $\qty{250}{km}$ and height $\qty{10}{km}$, with a density of about $\qty{1}{kg/m^3}$, that turns as a rigid body with a speed of $\qty{25}{m/s}$ at its edge. (a) Estimate its mass and its angular momentum about its axis. (b) The air took this angular momentum from the solid Earth. Ignore the tilt of the axis of the storm, and use the angular momentum of the spin of the Earth from @ex:earth-spin-l. By how much does the length of the day change? Can you measure it?
:::

## Conservation of angular momentum

::: exercise exr:disc-drop (Clay on a potter's wheel) {level=1 kind=computation}
A potter's wheel is a uniform disc of $\qty{8.0}{kg}$ and radius $\qty{0.25}{m}$. It turns freely at $60\ \mathrm{rev/min}$. A lump of clay of $\qty{2.0}{kg}$ falls straight down onto it and sticks at $\qty{0.10}{m}$ from the axis, as @fig:exr-disc-drop shows. (a) Find the new rate of the wheel in rev/min. (b) What fraction of the kinetic energy is lost?
:::

::: figure fig:exr-disc-drop {fig=m1-09-exr-disc-drop width=0.5}
A lump of clay falls onto a turning potter's wheel, $\qty{0.10}{m}$ from its axis (@exr:disc-drop).
:::

::: exercise exr:merry-go-round-child (A child jumps onto a roundabout) {level=2 kind=computation}
A playground roundabout is a uniform disc of $\qty{150}{kg}$ and radius $R = \qty{2.0}{m}$ on a smooth bearing. It is at rest. A child of $\qty{30}{kg}$ runs at $\qty{4.0}{m/s}$ along a line that touches the edge, and jumps on at the edge, as @fig:exr-merry-go-round shows. (a) Find the angular velocity of the roundabout and the child. (b) How much kinetic energy is lost? (c) The child then walks to $\qty{0.50}{m}$ from the axis. Find the new angular velocity and the work that the child does.
:::

::: figure fig:exr-merry-go-round {fig=m1-09-exr-merry-go-round width=0.5}
A roundabout at rest, seen from above. A child runs at $\qty{4.0}{m/s}$ along a line that touches its edge (@exr:merry-go-round-child).
:::

::: exercise exr:rod-hit-end (A puck hits a rod on the ice) {level=2 kind=computation}
A uniform rod of $\qty{1.0}{kg}$ and $\qty{1.0}{m}$ lies at rest on smooth ice. A puck of $\qty{0.10}{kg}$ slides at $\qty{5.0}{m/s}$ at right angles to the rod, hits one end and sticks to it, as @fig:exr-rod-hit-end shows. (a) Find the velocity of the centre of mass of the rod and the puck after the hit. (b) Find the angular velocity after the hit. Use the angular momentum about the centre of mass of the rod and the puck. (c) What fraction of the kinetic energy is lost?
:::

::: figure fig:exr-rod-hit-end {fig=m1-09-exr-rod-hit-end width=0.6}
A rod at rest on smooth ice, seen from above, and a puck that slides toward one end of it (@exr:rod-hit-end).
:::

::: exercise exr:helicopter-tail (Why a helicopter has a tail rotor) {level=1 kind=context}
The engine of a helicopter gives $\qty{600}{kW}$ to the main rotor, which turns at $\qty{30}{rad/s}$ in steady flight. The tail rotor is $\qty{7.5}{m}$ from the axis of the main rotor, as @fig:exr-helicopter-tail shows. (a) What torque does the engine put on the main rotor? (b) What would the body of the helicopter do with no tail rotor? (c) What sideways force must the tail rotor give?
:::

::: figure fig:exr-helicopter-tail {fig=m1-09-exr-helicopter-tail width=0.5}
A helicopter seen from above. The main rotor turns counterclockwise, and the tail rotor, $\qty{7.5}{m}$ from its axis, pushes sideways with the force $\mathbf{F}$ (@exr:helicopter-tail).
:::

::: exercise exr:cm-torque-derivation (The theorem for the spin) {level=3 kind=derivation}
Prove @eq:torque-l-cm: the rate of change of the spin angular momentum $\mathbf{L}_{\text{cm}}$ equals the net external torque about the centre of mass, even when the centre of mass accelerates. Start from @eq:l-orbital-spin and @eq:torque-angular-momentum-system about a fixed point $O$. Use $M\dot{\mathbf{v}}_\mathrm{cm} = \mathbf{F}^{\text{ext}}$ from @der:cm-motion.
:::

## The lab

::: exercise exr:chair-lab-result (Use your chair) {level=2 kind=data}
Use your values of $I_0$ and $I_\mathrm{a}$ from @lab:swivel-chair, or the sample values $I_0 = \qty{2.30}{kg m^2}$ and $I_\mathrm{a} = \qty{1.64}{kg m^2}$. (a) Predict the ratio $k = \omega_2/\omega_1$ for two bottles of $\qty{1.0}{kg}$ each, held at $r_{\text{out}} = \qty{0.70}{m}$ and $r_{\text{in}} = \qty{0.20}{m}$. (b) In run C1 of the sample record, with the bottles of $\qty{0.50}{kg}$, $\omega_1 = \qty{1.792}{rad/s}$ and $\omega_2 = \qty{3.457}{rad/s}$. Find the kinetic energy before and after the pull. (c) How much work did your arms do? Where did the energy come from?
:::

::: exercise exr:spinup-program (Friction during the pull) {level=2 kind=computation}
A chair and its rider have $I_{\text{out}} = \qty{5.65}{kg m^2}$ with the arms out and $I_{\text{in}} = \qty{2.40}{kg m^2}$ with the arms in. The bearing gives a constant friction torque $\tau_f = \qty{0.25}{N m}$ against the turn. At $t = 0$ the chair turns at $\qty{2.05}{rad/s}$ with the arms out. At $t = \qty{4.0}{s}$ the rider starts to pull in, and $I$ falls in a straight line to $I_{\text{in}}$ in the time $T$. (a) Write a short program that steps $\mathrm{d}L/\mathrm{d}t = -\tau_f$ with $\omega = L/I(t)$, and finds $k = \omega(4.0\ \mathrm{s} + T)/\omega(4.0\ \mathrm{s})$ for $T = 0.2$, $0.4$, $1.0$ and $\qty{2.0}{s}$. (b) Show that $k = (I_{\text{out}}/I_{\text{in}})(1 - \tau_f T/L_4)$, where $L_4$ is the angular momentum at $t = \qty{4.0}{s}$, for any shape of $I(t)$, and compare it with your program. (c) The pulls of the lab take about $\qty{0.4}{s}$. By what percentage does friction lower the ratio?
:::
