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
A puck of $\qty{0.20}{kg}$ slides on a smooth table on a circle of radius $\qty{0.40}{m}$ at $\qty{2.0}{m/s}$. Its string goes down through a small hole at the centre of the circle, as @fig:exr-puck-hole shows. You pull the string slowly from below until the radius is $\qty{0.10}{m}$. (a) Why is the angular momentum of the puck about the hole constant? (b) Find the final speed, and the kinetic energy before and after. (c) The tension is $F_T = mv^2/r$ at each radius. Show that the work of the tension, $\int F_T\,\mathrm{d}r$ from $\qty{0.10}{m}$ to $\qty{0.40}{m}$, equals the change of the kinetic energy. (d) What is the tension at the end?
:::

::: figure fig:exr-puck-hole {fig=m1-09-exr-puck-hole width=0.6}
A puck on a smooth table, on a string through a hole at the centre of its circle. A hand pulls the string slowly from below (@exr:puck-hole).
:::

::: exercise exr:hurricane-l (The angular momentum of a hurricane) {level=1 kind=estimation}
Model a hurricane as a disc of air of radius $\qty{250}{km}$ and height $\qty{10}{km}$, with a density of about $\qty{1}{kg/m^3}$, that turns as a rigid body with a speed of $\qty{25}{m/s}$ at its edge. (a) Estimate its mass and its angular momentum about its axis. (b) Suppose that the air took all of this angular momentum from the solid Earth. (Real storms get most of it from the turning air around them.) Ignore the tilt of the axis of the storm, and use the angular momentum of the spin of the Earth from @ex:earth-spin-l. By how much does the length of the day change? Can you measure it?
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

## Precession and a turning axis

::: exercise exr:top-precession (A toy top) {level=1 kind=computation}
A toy top has the mass $M = \qty{0.20}{kg}$ and the moment of inertia $I = \qty{1.6e-4}{kg m^2}$ about its axis. Its centre of mass is at $d = \qty{3.0}{cm}$ from its tip. It spins at $f = \qty{25}{Hz}$, with its axis at $\qty{20}{°}$ to the vertical, and its tip stays at one point of the floor, as @fig:exr-top-precession shows. (a) Find the precession rate and the time for one turn of the axis. (b) Is the spin fast enough for the result of @sec:precession? (c) What changes if the axis is at $\qty{40}{°}$ to the vertical? (d) Friction at the tip slowly lowers the spin. What happens to the precession?
:::

::: figure fig:exr-top-precession {fig=m1-09-exr-top-precession width=0.5}
A top on the floor, with its axis tilted from the vertical. Its centre of mass is at the distance $d$ from the tip. The axis turns slowly about the vertical on a cone, at the precession rate $\Omega$ (@exr:top-precession).
:::

::: exercise exr:gyro-hands (Turn a spinning wheel by hand) {level=2 kind=computation}
You hold the wheel of @ex:bicycle-wheel-precession by the two ends of its axle, with your hands $\qty{0.30}{m}$ apart and the wheel in the middle. The axle is level, from your right to your left. The wheel spins so that its angular momentum, $L = \qty{11.3}{kg m^2/s}$, points to your left. You turn on your heels to the left, so that the axle turns about the vertical at $\Omega = \qty{0.50}{rad/s}$. (a) What torque must your hands give to the wheel, and in which direction? (b) The torque comes from two equal and opposite vertical forces of your hands. Find them. Which hand pushes up? (c) The wheel has the mass $M = \qty{2.0}{kg}$. Find the total vertical force of each hand. (d) What do you feel if you turn to the right?
:::

::: exercise exr:turntable-wheel (A wheel turned over on a stool) {level=2 kind=computation}
You sit at rest on a stool that turns freely, and you hold a bicycle wheel above your head with its axle vertical, as @fig:exr-turntable-wheel shows. The wheel spins counterclockwise, seen from above, at $\omega = \qty{20}{rad/s}$, and its moment of inertia about its axle is $I_\mathrm{w} = \qty{0.12}{kg m^2}$. You, the stool and the wheel have the moment of inertia $I = \qty{3.0}{kg m^2}$ about the axis of the stool, if you leave out the spin of the wheel. Then you turn the wheel upside down. Its bearing has no friction, so the wheel keeps its spin $\omega$ about its axle. (a) Find your angular velocity at the end, and its direction. (b) Find your kinetic energy at the end. Where does it come from? (c) What is your angular velocity if you stop with the axle level? (d) Which force gives you the torque that starts your turn?
:::

::: figure fig:exr-turntable-wheel {fig=m1-09-exr-turntable-wheel width=0.8}
(a) A person at rest on a stool holds a spinning wheel with its axle vertical, and its angular momentum points up. (b) After the person turns the wheel upside down, its angular momentum points down, and the person and the stool turn (@exr:turntable-wheel).
:::

::: exercise exr:dumbbell-bearings (A tilted dumbbell on a shaft) {level=3 kind=computation}
Two small balls of mass $m = \qty{0.50}{kg}$ each are at the ends of a light rod of length $2a = \qty{0.40}{m}$. The middle of the rod is fixed to a shaft at the angle $\alpha = \qty{30}{°}$, as @fig:exr-dumbbell-bearings shows. The shaft turns at the constant $\omega = \qty{20}{rad/s}$ in two bearings, each at $b = \qty{0.25}{m}$ from the middle of the rod. Ignore gravity. (a) Find the angular momentum $\mathbf{L}$ of the balls about the middle of the rod. Give its part along the shaft and its part at right angles to the shaft. (b) Show that $\mathbf{L}$ turns with the rod, and find the torque that the bearings must give. (c) Find the force of each bearing on the shaft. Compare it with the weight of the balls. (d) For which angles $\alpha$ is the torque zero, and for which angle is it largest? The dumbbell of @ex:tilted-dumbbell has the same $m$, $a$ and $\omega$, but its rod makes the angle $\qty{60}{°}$ with the axle. Why do its bearings need the same torque? Use @sec:l-not-parallel-to-omega to say why a car wheel must be balanced while it turns, not only at rest.
:::

::: figure fig:exr-dumbbell-bearings {fig=m1-09-exr-dumbbell-bearings width=0.7}
A light rod with a ball at each end is fixed to a turning shaft at the angle $\alpha$. The shaft turns in two bearings, each at the distance $b$ from the middle of the rod (@exr:dumbbell-bearings).
:::

::: exercise exr:bicycle-upright (Why a bicycle stays up) {level=2 kind=context}
Many people say that the wheels of a bicycle act as gyroscopes and hold it up. Test this idea. You ride at $v = \qty{5.0}{m/s}$. Each wheel has the mass $m = \qty{1.2}{kg}$, nearly all in the rim, and the radius $r = \qty{0.34}{m}$. You and the bicycle have the mass $M = \qty{80}{kg}$, and the centre of mass is $h = \qty{1.0}{m}$ above the road. (a) Find the angular momentum of one wheel. (b) The bicycle leans by $\qty{5}{°}$. Find the torque of gravity about the line where the wheels touch the road. If the two wheels took this torque as gyroscopes, at what rate would they precess? Is that a plausible motion? (c) You turn the handlebar at $\qty{1.0}{rad/s}$. What torque does the front wheel need for this turn? Compare it with (b). (d) A rider stays up by steering into the lean, so that the wheels run back under the centre of mass. Find the radius of the turn that balances the lean of $\qty{5}{°}$, and the steering angle for a distance of $\qty{1.0}{m}$ between the axles. (e) What part do the gyroscopes play?
:::

## The length of the day

::: exercise exr:greenland-day (If the ice of Greenland melts) {level=3 kind=estimation}
The ice sheet of Greenland has the mass $M = \qty{2.6e18}{kg}$, centred near the latitude $\qty{72}{°}$ N. Suppose that all of it melts and that the water spreads evenly over the oceans. (a) Treat the ice as a point mass at $\qty{72}{°}$ N, and the water as a thin even layer over the whole Earth. Show that the mean of $r_\perp^2$ over a sphere is $\tfrac23 R_\mathrm{E}^2$, where $r_\perp$ is the distance from the axis. (b) Estimate the change of the moment of inertia of the Earth. Use $R_\mathrm{E} = \const{R_E_mean}$. (c) With the reasoning of @sec:length-of-the-day and $I_\mathrm{E}$ from @ex:earth-spin-l, find the change of the length of the day. Does the day grow longer or shorter? (d) Which assumption of this estimate is the weakest?
:::

## The lab

::: exercise exr:chair-lab-result (Use your chair) {level=2 kind=data}
Use your values of $I_0$ and $I_\mathrm{a}$ from @lab:swivel-chair, or the sample values $I_0 = \qty{2.30}{kg m^2}$ and $I_\mathrm{a} = \qty{1.64}{kg m^2}$. (a) Predict the ratio $k = \omega_2/\omega_1$ for two bottles of $\qty{1.0}{kg}$ each, held at $r_{\text{out}} = \qty{0.70}{m}$ and $r_{\text{in}} = \qty{0.20}{m}$. (b) In run C1 of the sample record, with the bottles of $\qty{0.50}{kg}$, $\omega_1 = \qty{1.792}{rad/s}$ and $\omega_2 = \qty{3.457}{rad/s}$. Find the kinetic energy before and after the pull. (c) How much work did your arms do? Where did the energy come from?
:::

::: exercise exr:spinup-program (Friction during the pull) {level=2 kind=computation}
A chair and its rider have $I_{\text{out}} = \qty{5.65}{kg m^2}$ with the arms out and $I_{\text{in}} = \qty{2.40}{kg m^2}$ with the arms in. The bearing gives a constant friction torque $\tau_f = \qty{0.25}{N m}$ against the turn. At $t = 0$ the chair turns at $\qty{2.05}{rad/s}$ with the arms out. At $t = \qty{4.0}{s}$ the rider starts to pull in, and $I$ falls in a straight line to $I_{\text{in}}$ in the time $T$. (a) Write a short program that steps $\mathrm{d}L/\mathrm{d}t = -\tau_f$ with $\omega = L/I(t)$, and finds $k = \omega(4.0\ \mathrm{s} + T)/\omega(4.0\ \mathrm{s})$ for $T = 0.2$, $0.4$, $1.0$ and $\qty{2.0}{s}$. (b) Show that $k = (I_{\text{out}}/I_{\text{in}})(1 - \tau_f T/L_4)$, where $L_4$ is the angular momentum at $t = \qty{4.0}{s}$, for any shape of $I(t)$, and compare it with your program. (c) The pulls of the lab take about $\qty{0.4}{s}$. By what percentage does friction lower the ratio?
:::

::: exercise exr:lod-seasons (The seasons in the length of the day) {level=2 kind=data}
In @lab:length-of-day you read the length of the day from the record of the IERS. The table gives the mean of each month over the years 2000 to 2025, as the excess over $\qty{86400}{s}$ in milliseconds. The slow change from year to year is removed: from each monthly mean we subtract the mean of the twelve months around it. The values are rounded. Take all of the change as an exchange with the air, and take the Earth as one rigid body. In fact about a fifth of the range comes from the tides that the Sun raises in the solid Earth, and the liquid core does not follow the change.

| Month | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Excess (ms) | 0.08 | 0.21 | 0.36 | 0.37 | 0.23 | −0.42 | −0.71 | −0.55 | −0.17 | 0.18 | 0.26 | 0.13 |

(a) In which months is the day longest and shortest? Find the range. (b) Over a year, the solid Earth and its air together keep their angular momentum. Find the change of the angular momentum of the solid Earth from the longest to the shortest day. Use $I_\mathrm{E}$ from @ex:earth-spin-l. (c) The air has the mass $M_\mathrm{a} = \qty{5.1e18}{kg}$. Treat it as a thin shell, with $I_\mathrm{a} = \tfrac23 M_\mathrm{a}R_\mathrm{E}^2$, that turns as a rigid body. By how much does its angular velocity change? What change of the wind speed at the equator is this? (d) In which season do the winds that blow from the west carry the most angular momentum?
:::
