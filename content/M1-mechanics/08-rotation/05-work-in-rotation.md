---
title: Work and power in rotation
---

Grind coffee by hand, and after each turn the handle is back where it started. Still your arm gets tired and the ground coffee gets warm: you do work with each turn. Chapter 6 found the work of a force along a path. Here the path is a circle, and it is easier to use the torque and the angle. This section finds the work of a torque through an angle, and the power of a torque at an angular velocity. With them we can follow the energy through gears and into a flywheel.

## The work of a torque

A force $\mathbf{F}$ acts at a point P of a rigid body that turns about a fixed axis. P moves on a circle of radius $r$. When the body turns through the small angle $\mathrm{d}\theta$, P moves the distance $\mathrm{d}s = r\,\mathrm{d}\theta$ along the circle. Only the part $F_\parallel$ of the force along the circle does work, because the other parts are at right angles to the displacement. So the force does the work $\mathrm{d}W = F_\parallel r\,\mathrm{d}\theta$ on the body. The product $F_\parallel r$ is the torque $\tau$ of the force about the axis, from @sec:torque. So
$$ \mathrm{d}W = \tau\,\mathrm{d}\theta , \qquad W = \int_{\theta_1}^{\theta_2} \tau\,\mathrm{d}\theta . $$ {#eq:work-torque}
The work of a torque is the area under the graph of $\tau$ against $\theta$, as @fig:work-torque-area shows. For a constant torque, $W = \tau\,\Delta\theta$. A torque in the sense of the turn does positive work on the body. A torque against the turn, such as the torque of the friction of a bearing, does negative work.

::: figure fig:work-torque-area {fig=m1-08-work-torque-area width=1}
(a) A force acts at the distance $r$ from the axis. In a small turn $\mathrm{d}\theta$, its point moves $r\,\mathrm{d}\theta$, and only the part $F_\parallel$ along the circle does work. (b) The torque against the angle. The work is the area under the graph. The grey strip is the work $\tau\,\mathrm{d}\theta$ of one small turn.
:::

Here $\theta$ is in radians, and the radian is a pure number. So the unit of the work is the unit of the torque, N m, which is the joule. This is the link between torque and energy that @sec:torque promised. A torque of $\qty{1}{N m}$ that turns a body through one radian does $\qty{1}{J}$ of work. The torque itself is not an energy: the same torque does more work in a larger turn.

Now add the work of all the forces on a rigid body on a fixed axis. The internal forces come in pairs along the lines between the particles, so their torques cancel, as in @der:tau-i-alpha. Their work cancels too, because the distances between the particles do not change. With @eq:tau-i-alpha, $\tau_{\text{ext},z} = I\,\mathrm{d}\omega/\mathrm{d}t$, and $\mathrm{d}\theta = \omega\,\mathrm{d}t$:
$$ W_\text{ext} = \int \tau_{\text{ext},z}\,\mathrm{d}\theta = \int I\,\frac{\mathrm{d}\omega}{\mathrm{d}t}\,\omega\,\mathrm{d}t = \tfrac12 I\omega_2^2 - \tfrac12 I\omega_1^2 . $$ {#eq:work-energy-rotation}
The work of the external torques on a rigid body on a fixed axis equals the change of its rotational kinetic energy. This is the [work-energy theorem]{.idx sub="for rotation"}, @thm:work-energy, for the turn. It holds only for a rigid body, because a body that bends or rubs inside can turn a part of the work into heat.

## Power

Divide @eq:work-torque by the time $\mathrm{d}t$ of the small turn. [The rate at which a torque does work]{.idx key="power!of a torque"} on the body is
$$ P = \frac{\mathrm{d}W}{\mathrm{d}t} = \tau\omega . $$ {#eq:power-torque}
This is the rule $P = \mathbf{F}\cdot\mathbf{v}$ of @eq:power-force-velocity for the turn. The torque takes the place of the force, and the angular velocity takes the place of the speed. So the same power can come from a large torque at a slow turn or from a small torque at a fast turn. A car engine with a torque of $\qty{200}{N m}$ at 3000 rpm, which is $\qty{314}{rad/s}$, gives $\qty{200}{N m} \times \qty{314}{rad/s} = \qty{62.8}{kW}$.

## Gears

Two [gears]{.idx key="gear"} in mesh, as in @fig:gears, turn in opposite senses. At the point of contact the teeth of the two gears move together, so the rims have the same speed: $\omega_1r_1 = \omega_2r_2$. The teeth are spaced equally on both gears, so the numbers of teeth $N_1$ and $N_2$ are in the ratio of the radii. Then
$$ \frac{\omega_2}{\omega_1} = \frac{r_1}{r_2} = \frac{N_1}{N_2} . $$ {#eq:gear-ratio}
At the contact the two gears push on each other with equal and opposite forces of size $F$, by the third law. The force on gear 1 has the torque $Fr_1$ about its axis, and the force on gear 2 has the torque $Fr_2$. So the torques are in the ratio of the radii, the inverse of the ratio of the angular velocities. The power that goes in is the power that comes out, $\tau_1\omega_1 = Fr_1\omega_1 = Fr_2\omega_2 = \tau_2\omega_2$, if no energy goes to friction. A small gear that drives a large one turns it slowly with a large torque. A large gear that drives a small one turns it fast with a small torque. A chain on two [sprockets]{.idx key="sprocket"}, as on a bicycle, acts in the same way, but the two sprockets turn in the same sense.

::: figure fig:gears {fig=m1-08-gears width=1}
Two gears in mesh. The small gear 1, with radius $r_1$ and $N_1$ teeth, drives the large gear 2. At the contact the rims have the same speed $v$, and the gears push on each other with equal and opposite forces $\mathbf{F}$.
:::

::: example ex:bicycle-gears (The gears of a bicycle)
A cyclist turns the cranks at 90 rpm and gives them the power $P = \qty{200}{W}$. The chain runs from a front sprocket of 48 teeth to a rear sprocket of 16 teeth. The rear wheel has the radius $R = \qty{0.34}{m}$ and rolls without slipping, as @sec:rolling explains: its speed is $v = \omega R$. Find the speed of the bicycle, the torque on the cranks and the forward force of the road on the rear tyre. Ignore the losses in the chain.

*Solution.* The cranks turn at $\omega_1 = 90 \times 2\pi/\qty{60}{s} = \qty{9.42}{rad/s}$. The rear sprocket and the rear wheel turn together, and with @eq:gear-ratio,
$$ \omega_2 = \frac{48}{16}\,\omega_1 = \qty{28.3}{rad/s}, \qquad v = \omega_2R = \qty{28.3}{rad/s} \times \qty{0.34}{m} = \qty{9.6}{m/s} , $$
about $\qty{35}{km/h}$. With @eq:power-torque, the torque on the cranks is $\tau_1 = P/\omega_1 = (200/9.42)\,\mathrm{N\,m} = \qty{21.2}{N m}$. The torque on the rear wheel is three times smaller, $\tau_2 = P/\omega_2 = \qty{7.07}{N m}$. At a steady speed the wheel does not speed up its turn, so this torque must equal the torque of the forward force of the road about the axle. The force is $\tau_2/R = (7.07/0.34)\,\mathrm{N} = \qty{20.8}{N}$.

*Check.* At a steady speed the force of the road balances the drag of the air, and the drag takes the power $Fv = \qty{20.8}{N} \times \qty{9.6}{m/s} = \qty{200}{W}$, the power of the legs. The force of the road itself does no work on the tyre, because the point of contact does not move. It passes the push of the chain on to the bicycle.
:::

## A flywheel stores energy

A [flywheel]{.idx} is a heavy wheel that stores energy as rotational kinetic energy. A motor speeds it up slowly with a small power, and the wheel gives the energy back fast when a machine needs it. Some buses and racing cars store the energy of braking in a flywheel and use it again to speed up. A potter's wheel and the flywheel of an engine use the same idea to keep their rate of turn steady.

::: example ex:flywheel (The energy of a flywheel)
A flywheel is a uniform steel disc of mass $M = \qty{100}{kg}$ and radius $R = \qty{0.50}{m}$. A motor with the constant torque $\tau = \qty{50}{N m}$ speeds it up from rest to 3000 rpm. Ignore friction. Find the energy that the flywheel stores, the time and the number of turns that the motor needs, and the power of the motor at the end.

*Solution.* The disc has $I = \tfrac12MR^2 = \tfrac12 \times \qty{100}{kg} \times (\qty{0.50}{m})^2 = \qty{12.5}{kg m^2}$. At 3000 rpm, $\omega = \qty{314.16}{rad/s}$, and
$$ K = \tfrac12 I\omega^2 = \tfrac12 \times \qty{12.5}{kg m^2} \times (\qty{314.16}{rad/s})^2 = \qty{6.17e5}{J} , $$
about $\qty{0.17}{kW h}$. With @eq:work-torque, the motor turns the disc through the angle $\Delta\theta = K/\tau = (6.17 \times 10^5/50)\,\mathrm{rad} = \qty{1.23e4}{rad}$, which is about 1960 turns. The angular acceleration is $\alpha = \tau/I = \qty{4.0}{rad/s^2}$, so the time is $t = \omega/\alpha = (314/4.0)\,\mathrm{s} = \qty{79}{s}$. At the end, the motor gives $P = \tau\omega = \qty{50}{N m} \times \qty{314}{rad/s} = \qty{15.7}{kW}$.

*Check.* The mean power is $K/t = \qty{7.9}{kW}$, half of the power at the end, because $P = \tau\omega$ grows linearly with time for a constant torque. The energy equals the kinetic energy of a car of $\qty{1000}{kg}$ at $\qty{35}{m/s}$, which is $\qty{6.1e5}{J}$. The rim moves at $\omega R = \qty{157}{m/s}$, and steel must be strong to hold it together: a real flywheel spins in a strong case.
:::

@fig:flywheel-energy shows how the stored energy grows with the rate of turn. It grows as $\omega^2$, so a light wheel that spins fast can store more energy than a heavy wheel that spins slowly. The limit is the strength of the material: the rim needs the force $m\omega^2R$ toward the axis, and the force grows with $\omega^2$ too. Modern flywheels are rotors of carbon fibre that spin at tens of thousands of rpm in a vacuum.

::: figure fig:flywheel-energy {fig=m1-08-flywheel-energy width=1}
The kinetic energy of three wheels of $\qty{100}{kg}$ and radius $\qty{0.50}{m}$ against the rate of turn: a ring, a uniform disc and a disc with a heavy hub. At 3000 rpm the disc of @ex:flywheel stores $\qty{0.62}{MJ}$, and a ring of the same mass stores twice as much.
:::

::: check chk:work-in-rotation
1. A constant torque of $\qty{4.0}{N m}$ turns a wheel through 10 turns. How much work does it do?
2. An electric motor gives $\qty{1.5}{kW}$ at 1500 rpm. What is its torque?
3. A gear of 12 teeth drives a gear of 36 teeth. The small gear turns at 600 rpm with a torque of $\qty{2.0}{N m}$. Find the rate and the torque of the large gear.
4. A wheel spins freely and the friction of its bearing has a torque of $\qty{0.10}{N m}$. The wheel has $\qty{50}{J}$ of kinetic energy. Through how many radians does it turn before it stops?
5. Why does a racing cyclist on a steep hill change to a smaller front sprocket?
:::
