---
title: Problems
---

Take $g = \const{g}$. Give each answer with the number of significant figures of the data.

## Angular quantities and the moment of inertia

::: exercise exr:wheel-spin-up {level=1 kind=computation}
A grinding wheel is a uniform disc of $\qty{2.0}{kg}$ and radius $\qty{0.10}{m}$. From rest, its motor gives it a constant torque of $\qty{0.50}{N m}$. Ignore friction. (a) Find its angular acceleration. (b) How long does it take to reach 3000 rpm? (c) How many turns does it make in that time? (d) What is its rotational kinetic energy at 3000 rpm?
:::

::: exercise exr:three-masses-rod {level=1 kind=computation}
A light rod $\qty{1.0}{m}$ long carries three small balls: $\qty{1.0}{kg}$ at the left end, $\qty{2.0}{kg}$ at the middle and $\qty{3.0}{kg}$ at the right end, as @fig:exr-three-masses-rod shows. (a) Find the moment of inertia about the axis A through the left end, at right angles to the rod. (b) Find it about the parallel axis B through the middle. (c) Find the centre of mass, and show that your two results obey the parallel-axis theorem.
:::

::: figure fig:exr-three-masses-rod {fig=m1-08-exr-three-masses-rod width=0.7}
Three small balls on a light rod, with two axes A and B at right angles to the rod (@exr:three-masses-rod).
:::

::: exercise exr:earth-rotation-energy {level=1 kind=estimation}
Estimate the rotational kinetic energy of the Earth. Use $M = \qty{5.97e24}{kg}$, $R = \const[3]{R_E_mean}$, $I = 0.331MR^2$ and one turn in $\qty{23.93}{h}$. Compare it with the kinetic energy of the motion of the Earth around the Sun, at $\qty{29.8}{km/s}$, and with the energy that all people use in one year, about $\qty{6e20}{J}$.
:::

::: exercise exr:hollow-cylinder {level=2 kind=derivation}
A thick pipe of mass $M$ has the inner radius $R_1$ and the outer radius $R_2$. Show that its moment of inertia about its axis is $\tfrac12M(R_1^2 + R_2^2)$. Check your result in the limits $R_1 = 0$ and $R_1 \to R_2$.
:::

::: exercise exr:centrifuge {level=2 kind=context}
A laboratory centrifuge must give a sample at $\qty{0.10}{m}$ from the axis an acceleration of $1000g$. (a) At what rate, in rpm, must it turn? (b) The rotor reaches this rate from rest in $\qty{10}{s}$ at a constant angular acceleration. Find the part of the acceleration of the sample along its circle while the rotor speeds up, and compare it with the part toward the axis at the end. (c) The drum of a washing machine has the radius $\qty{0.25}{m}$ and spins at 1400 rpm. What acceleration, in units of $g$, does it give the clothes against its wall?
:::

::: exercise exr:cone-inertia {level=3 kind=derivation}
A uniform solid cone has the mass $M$, the base radius $R$ and the height $H$, as @fig:exr-cone-inertia shows. Find its moment of inertia about its axis. Does it depend on $H$?
:::

::: figure fig:exr-cone-inertia {fig=m1-08-exr-cone-inertia width=0.45}
A solid cone with its axis vertical, cut into thin discs (@exr:cone-inertia).
:::

## The axis theorems

::: exercise exr:parallel-axis-3d {level=2 kind=derivation}
Put the centre of mass of a body at the origin, and let the first axis be the $z$ axis. A parallel axis passes through the point $(a, b, 0)$. Write the distance of a piece $\mathrm{d}m$ at $(x, y, z)$ from each axis, and prove the parallel-axis theorem with coordinates. Which property of the centre of mass do you use, and where?
:::

## Torque

::: exercise exr:bolt-torque {level=1 kind=computation}
The nuts of a car wheel need a torque of $\qty{40}{N m}$. Your spanner is $\qty{0.20}{m}$ long, as in @fig:exr-bolt-torque. (a) What force must you give at the end of the handle, at right angles to it? (b) What force do you need if you push at $\qty{60}{°}$ to the handle?
:::

::: figure fig:exr-bolt-torque {fig=m1-08-exr-bolt-torque width=0.6}
A spanner on a wheel nut, pushed at right angles to the handle and at $\qty{60}{°}$ to it (@exr:bolt-torque).
:::

::: exercise exr:measure-wheel-inertia {level=2 kind=computation}
To measure the moment of inertia of a wheel, you wind a cord on its hub of radius $\qty{0.020}{m}$ and hang a block of $\qty{0.50}{kg}$ on it, as @fig:exr-measure-wheel-inertia shows. From rest, the block falls $\qty{1.00}{m}$ in $\qty{4.0}{s}$. Ignore the friction of the axle. (a) Find the acceleration of the block and the tension in the cord. (b) Find the moment of inertia of the wheel. (c) Check your result with the energy: compare the loss of potential energy of the block with the gain of kinetic energy of the block and the wheel.
:::

::: figure fig:exr-measure-wheel-inertia {fig=m1-08-exr-measure-wheel-inertia width=0.55}
A wheel on a fixed axle, turned by a block on a cord wound on its hub (@exr:measure-wheel-inertia).
:::

## Work and power in rotation

::: exercise exr:motor-power {level=1 kind=computation}
An electric motor gives $\qty{1.2}{kW}$ at 2900 rpm. (a) Find its torque. (b) A belt joins a pulley of radius $\qty{5.0}{cm}$ on the motor to a pulley of radius $\qty{15}{cm}$ on a fan. Ignore the losses. At what rate does the fan turn, and what torque does the belt give it? (c) How much work does the motor do in one minute?
:::

::: exercise exr:bicycle-rim-mass {level=2 kind=context}
A rider wants to make her bicycle $\qty{0.40}{kg}$ lighter. She can take the mass off the frame, or off the two rims of the wheels. Treat each rim as a thin ring, and say that the wheels roll without slipping. (a) Show that a mass $m$ on a rim that rolls at the speed $v$ has the kinetic energy $mv^2$, twice that of the same mass on the frame. (b) She speeds up from rest to $\qty{10}{m/s}$ in a sprint. How much less energy must she give in each case? (c) She climbs $\qty{500}{m}$ at a steady speed. How much less work against gravity must she do in each case? (d) Which saving is worth more, and when?
:::

## Rolling

::: exercise exr:ball-rolls-down {level=1 kind=computation}
A solid ball starts from rest and rolls without slipping $\qty{0.50}{m}$ down a slope of $\qty{30}{°}$. (a) Find its speed at the end. (b) What fraction of its kinetic energy is in the turn? (c) Find the speed of a block that slides the same distance without friction, and say why the ball is slower.
:::

::: exercise exr:rolling-limit-slope {level=2 kind=computation}
The coefficient of static friction between the four racers of the opening and a board is $\mu_s = \qty{0.30}{}$. Use @eq:rolling-limit. (a) For each racer, find the steepest slope on which it rolls without slipping. Take $I_\mathrm{cm}/MR^2 = 0.10$ for the full can, 0.4 for the ball, 0.87 for the empty can and 1 for the ring. (b) Which racer slips first as you tilt the board? Explain why in words. (c) A block does not slide on the board below $\tan\theta = \mu_s$. Compare.
:::

::: exercise exr:spool-pull {level=2 kind=computation}
A spool of mass $M = \qty{2.0}{kg}$ and radius $R = \qty{0.10}{m}$ rests on a level floor. Take it as a uniform cylinder, $I_\mathrm{cm} = \tfrac12MR^2$. A string is wound on its axle of radius $r = \qty{0.050}{m}$, and you pull the string to the right with the horizontal force $F = \qty{3.0}{N}$. The spool rolls without slipping. (a) The string leaves the axle from the bottom, as in @fig:exr-spool-pull. Find the acceleration of the spool and the friction of the floor on it, with its direction. Which way does the spool roll? (b) Do the same when the string leaves the axle from the top. (c) What is the least coefficient of static friction in (a)?
:::

::: figure fig:exr-spool-pull {fig=m1-08-exr-spool-pull width=0.6}
A spool on a level floor, pulled by a string that leaves its axle from the bottom (@exr:spool-pull).
:::

::: exercise exr:ball-loop {level=3 kind=derivation}
A small solid ball of radius $r$ rolls without slipping down a track and then round a loop of radius $R \gg r$, as @fig:exr-ball-loop shows. From what least height $h$ above the bottom of the loop must it start, so that it stays on the track at the top of the loop? Compare with the height $\tfrac52R$ of a block that slides without friction (@ex:loop-least-height), and explain the difference.
:::

::: figure fig:exr-ball-loop {fig=m1-08-exr-ball-loop width=0.6}
A ball rolls from the height $h$ down a track and round a loop of radius $R$ (@exr:ball-loop).
:::

## Translation and rotation together

::: exercise exr:stick-on-ice {level=2 kind=derivation}
A uniform stick of mass $M$ and length $L$ lies on smooth ice. You hit one end with a short blow, at right angles to the stick, with the impulse $J$. Ignore the friction of the ice. (a) Find the speed of the centre of mass immediately after the blow. (b) Use the torque about the centre of mass during the blow to find the angular velocity immediately after it. (c) Which point of the stick is at rest immediately after the blow?
:::

::: exercise exr:yo-yo-pull-up {level=2 kind=computation}
You hold the string of the yo-yo of @ex:yo-yo and move your hand up, so that the yo-yo turns but its centre stays at the same height. (a) What is the tension in the string? (b) Find the angular acceleration of the yo-yo. (c) Find the acceleration of your hand. Use $M = \qty{0.050}{kg}$, $R = \qty{3.0}{cm}$, $r = \qty{0.50}{cm}$ and treat the yo-yo as a uniform disc.
:::

## Labs and data

::: exercise exr:race-lab-full-can {level=2 kind=data}
Use the sample record of @lab:rolling-race, with $L = \qty{1.000}{m}$ and $h = \qty{0.174}{m}$. (a) From the mean time of the full can, $\qty{1.164(7)}{s}$, find its ratio $I_\mathrm{cm}/MR^2$ with its uncertainty. (b) Do the same for the solid ball, $\qty{1.296(5)}{s}$, and compare with 0.4. (c) Say that the rolling resistance makes every time longer by the same fraction as for the ball. Correct the time of the full can, and find its ratio again. What does the result say about the soup?
:::

::: exercise exr:crab-age {level=2 kind=data}
Use the data set of @lab:crab-pulsar. (a) A pulsar whose frequency falls as $\dot f = -kf^3$, with a constant $k$, and that was born turning much faster, has the age $\tau_c = f/(2|\dot f|)$. Show this. (b) Compute $\tau_c$ for the first entry, 15 February 1982, and for the last entry, 15 October 2026. Compare with the true age: the supernova was seen in 1054. (c) In general, $\dot f = -kf^n$, where $n$ is the braking index. Show that $\mathrm{d}\tau_c/\mathrm{d}t = (n - 1)/2$, and use your two values of $\tau_c$ to find $n$.
:::
