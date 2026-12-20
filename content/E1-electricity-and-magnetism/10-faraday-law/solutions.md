---
title: Solutions
---

## Check yourself

::: answer chk:far-ready
1. $F = evB = \const{e} \times \qty{2.0e5}{m/s} \times \qty{0.50}{T} = \qty{1.6e-14}{N}$.
2. $I = \qty{1.5}{V}/\qty{3.0}{\ohm} = \qty{0.50}{A}$, and the power is $I^2R = (\qty{0.50}{A})^2 \times \qty{3.0}{\ohm} = \qty{0.75}{W}$.
3. The flux is $EA\cos 60^\circ = \qty{200}{N/C} \times (\qty{0.10}{m})^2 \times 0.5 = \qty{1.0}{N m^2/C}$.
4. $\mathrm{d}(\cos\omega t)/\mathrm{d}t = -\omega\sin\omega t$. By the chain rule, $\mathrm{d}(v_0e^{-t/\tau})/\mathrm{d}t = -(1/\tau)\,v_0e^{-t/\tau}$, which is $-v/\tau$.
:::

::: answer chk:far-induction
1. $\Phi_B = BA\cos\theta = \qty{0.30}{T} \times \qty{0.020}{m^2} \times 0.5 = \qty{3.0e-3}{Wb}$.
2. The flux through each turn changes by $\qty{0.50}{T} \times \qty{4.0e-4}{m^2} = \qty{2.0e-4}{Wb}$ in $\qty{0.25}{s}$. By @eq:far-faraday-n the emf has the size $50 \times \qty{2.0e-4}{Wb}/\qty{0.25}{s} = \qty{0.040}{V}$.
3. No. The flux through the coil is large, but it does not change, so $\mathrm{d}\Phi_B/\mathrm{d}t = 0$ and the emf is zero. The emf comes from the change of the flux, not from the flux.
4. Zero. By @eq:far-pulse the area is $-N$ times the change of the flux from $t_1$ to $t_2$, and that change is zero. The emf is positive for part of the time and negative for the rest.
:::

::: answer chk:far-lenz
1. Against the turn of a clock. The field lines enter the south pole, so the field through the ring points up, toward the magnet. The magnet goes away, so this flux falls. The induced field points up too, to keep it, and from above, the side of the magnet, a current that makes a field toward you flows against the turn of a clock.
2. Against the turn of a clock. The flux up falls, so the induced field points up, and a current that makes a field up flows against the turn of a clock as seen from above.
3. The magnet in the plastic ring. The plastic has no free charges, so no current flows in it, and the magnet falls freely. In the copper ring the induced current pushes on the magnet against its motion, as it comes near and again as it goes away, so that magnet falls a little more slowly.
:::

::: answer chk:far-motional
1. The voltage is $vB\ell = \qty{250}{m/s} \times \qty{45e-6}{T} \times \qty{40}{m} = \qty{0.45}{V}$. You cannot light a lamp with it. The wire from tip to tip moves with the wing through the same field, so the same emf acts in the wire, and the two emfs cancel round the circuit. In the words of Faraday's law: the flux through the circuit of the wing and the wire does not change.
2. The force $B^2\ell^2v/R$ of @eq:far-rod-force doubles. The power $Fv$ grows by the factor 4.
3. The peak emf $NBA\omega$ is in proportion to $\omega$, so it falls to one half: $\qty{63}{V}/2 = \qty{31}{V}$.
:::

::: answer chk:far-induced-field
1. Zero. With a steady current the field $B$ does not change, so the right side of @eq:far-integral is zero for every path.
2. The rate is $\mathrm{d}B/\mathrm{d}t = \qty{0.0126}{T/s}$, as in @ex:far-solenoid. The flux through the ring is the flux inside the solenoid, so the emf has the size $\pi \times (\qty{0.050}{m})^2 \times \qty{0.0126}{T/s} = \qty{9.9e-5}{V}$. It does not depend on the radius of the ring, as long as the ring goes round the solenoid.
3. No. Once round the circle, along the field, the work is $qE \times 2\pi r = q\pi r^2\,\mathrm{d}B/\mathrm{d}t$, which is not zero. The work of a conservative field round every closed path is zero (@eq:pot-loop).
:::

## Problems

::: answer exr:far-flux-tilt
(a) $\qty{8.7e-3}{Wb}$. (b) $\qty{0.17}{V}$.
:::

::: solution exr:far-flux-tilt
(a) The area is $A = \qty{0.10}{m} \times \qty{0.20}{m} = \qty{0.020}{m^2}$, and by @eq:far-flux-flat
$$ \Phi_B = BA\cos\theta = \qty{0.50}{T} \times \qty{0.020}{m^2} \times \cos 30^\circ = \qty{8.66e-3}{Wb} . $$
(b) At the end $\cos 90^\circ = 0$, so the flux is zero. It falls by $\qty{8.66e-3}{Wb}$ in $\qty{0.050}{s}$, and the mean emf has the size
$$ \frac{\qty{8.66e-3}{Wb}}{\qty{0.050}{s}} = \qty{0.17}{V} . $$
:::

::: answer exr:far-flux-graph
(a) $\qty{-0.10}{V}$, zero and $\qty{+0.10}{V}$, with the emf positive in the direction that the right hand gives from the normal of $\Phi_B$. (c) At $t = 0$ and at $t = \qty{7}{s}$. At $t = \qty{7}{s}$ the emf is $\qty{0.10}{V}$, not zero.
:::

::: solution exr:far-flux-graph
(a) From 0 to $\qty{2}{s}$ the flux grows at the steady rate $\qty{4.0e-3}{Wb}/\qty{2.0}{s} = \qty{2.0e-3}{Wb/s}$. By @eq:far-faraday-n
$$ \mathcal{E} = -N\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} = -50 \times \qty{2.0e-3}{Wb/s} = \qty{-0.10}{V} . $$
From $\qty{2}{s}$ to $\qty{5}{s}$ the flux does not change, and the emf is zero. From $\qty{5}{s}$ to $\qty{8}{s}$ the flux falls from $\qty{4}{mWb}$ to $\qty{-2}{mWb}$, at the rate $\qty{-6.0e-3}{Wb}/\qty{3.0}{s} = \qty{-2.0e-3}{Wb/s}$, so $\mathcal{E} = \qty{+0.10}{V}$.

(b) The emf is a step function: $\qty{-0.10}{V}$, then zero, then $\qty{+0.10}{V}$. Each step is at a corner of the graph of the flux.

(c) The flux is zero at $t = 0$, and again when $\qty{4}{mWb} - (\qty{2}{mWb/s})(t - \qty{5}{s}) = 0$, at $t = \qty{7}{s}$. There the emf is $\qty{+0.10}{V}$. The emf follows the slope of the graph, not its height.
:::

::: answer exr:far-earth-coil
(a) $\qty{3.1e-4}{Wb}$. (b) $\qty{3.1e-3}{V}$.
:::

::: solution exr:far-earth-coil
(a) At first the flux linkage is
$$ NBA = 100 \times \qty{50e-6}{T} \times \pi \times (\qty{0.10}{m})^2 = \qty{1.57e-4}{Wb} . $$
After half a turn the field crosses the coil from the other side, and the flux linkage is $\qty{-1.57e-4}{Wb}$. The change is twice the first value, $\qty{3.1e-4}{Wb}$.

(b) The mean emf has the size $\qty{3.14e-4}{Wb}/\qty{0.10}{s} = \qty{3.1e-3}{V}$. A meter that adds up the emf over the time, as in @eq:far-pulse, gives $2NBA$ however fast the flip is, and so gives $B$.
:::

::: answer exr:far-mri-ring
The emf is about $\qty{6}{mV}$, the current about $\qty{13}{A}$ and the power about $\qty{0.08}{W}$. The heating is small.
:::

::: solution exr:far-mri-ring
The flux through the ring changes at the rate
$$ \pi r^2\,\frac{\mathrm{d}B}{\mathrm{d}t} = \pi \times (\qty{0.010}{m})^2 \times \qty{20}{T/s} = \qty{6.3e-3}{V} , $$
and this is the size of the emf. The current is
$$ I = \frac{\qty{6.3e-3}{V}}{\qty{0.50e-3}{\ohm}} = \qty{13}{A} , $$
a large current, because the ring is a thick loop of good metal. The power is
$$ P = I^2R = (\qty{12.6}{A})^2 \times \qty{0.50e-3}{\ohm} = \qty{0.079}{W} . $$
A gold ring of a few grams takes about $\qty{1}{J}$ to warm by $\qty{1}{K}$, so this power warms it by less than a tenth of a kelvin per second. Also, the field changes only in short pulses. The heating from this cause is small. Scanners still ask you to take off metal, for other reasons: the radio waves of the scanner can heat metal much more, and the strong steady field pulls hard on iron.
:::

::: answer exr:far-wire-loop
(a) Down. (b) Against the turn of a clock. (c) It is pushed away.
:::

::: solution exr:far-wire-loop
(a) Point the right thumb along the current, away from you. The fingers curl round the wire, and to the right of it they point down into the table (Chapter 8).

(b) The flux down through the loop grows, so the induced field inside the loop points up. A current that makes a field up flows against the turn of a clock, as seen from above.

(c) On the side of the loop that is nearest the wire, the current flows toward you, against the current in the wire. Antiparallel currents repel (@sec:bsv-parallel-wires), and this side is in the strongest field, so the net force pushes the loop away from the wire. Lenz's law gives this at once: by moving away, the loop makes the growth of its flux smaller.
:::

::: answer exr:far-falling-loop
(a) $\mathcal{E} = B\ell v$, $I = B\ell v/R$, and the force $B^2\ell^2v/R$ points up. (c) $v_\text{t} = \qty{2.0}{m/s}$. (d) $\tau = \qty{0.20}{s}$.
:::

::: hint exr:far-falling-loop
Let $y$ be the length of the sides of the loop that is in the field, so that the flux is $B\ell y$, and $y$ falls at the rate $v$. Only the upper side of the loop is in the field and carries a force across it; the forces on the two short sides cancel. Write Newton's law, $m\,\mathrm{d}v/\mathrm{d}t = mg - B^2\ell^2v/R$, and compare it with the equation of the coasting rod in @der:far-coast. The terminal speed is the speed at which the right side is zero.
:::

::: answer exr:far-square-loop
(a) The flux is zero until $x = 0$, grows in a straight line to $Ba^2$ at $x = a$, stays at $Ba^2$ until $x = 2a$, falls in a straight line to zero at $x = 3a$, and stays zero. (b) The emf has the size $Bav$ while the loop goes in, with the current against the turn of a clock. It is zero while the loop is fully inside. It has the size $Bav$ while the loop comes out, with the current with the turn of a clock. (c) While the loop goes in and while it comes out, with the force $B^2a^2v/R$ along $\mathbf{v}$.
:::

::: solution exr:far-square-loop
(a) For $0 < x < a$ the part of the loop inside the field is a rectangle of width $x$ and height $a$, so $\Phi_B = Bax$, with the normal into the page. For $a < x < 2a$ the loop is fully inside, $\Phi_B = Ba^2$. For $2a < x < 3a$ the part of width $3a - x$ is still inside, $\Phi_B = Ba(3a - x)$. Outside these intervals the flux is zero.

(b) The size of the emf is the size of the slope of the flux against the time, $|\mathrm{d}\Phi_B/\mathrm{d}t| = |\mathrm{d}\Phi_B/\mathrm{d}x|\,v$. This is $Bav$ while the loop goes in, zero inside, and $Bav$ while it comes out. While it goes in, the flux into the page grows, the induced field points out of the page, and the current flows against the turn of a clock. While it comes out, the flux into the page falls, and the current flows with the turn of a clock. The emf is the motional emf of the one side that is in the field: the right side while the loop goes in, the left side while it comes out.

(c) The current is $Bav/R$, and the field pushes on the side of the loop that is in it with the force $(Bav/R)\,aB = B^2a^2v/R$, against $\mathbf{v}$ in both cases, by Lenz's law. To keep the speed steady you must push with the same force along $\mathbf{v}$ while the loop goes in and while it comes out. While it is fully inside, the forces on the left and right sides would cancel even if a current flowed, and no current flows; no push is needed.
:::

::: answer exr:far-rotating-rod
(c) $\qty{0.50}{V}$.
:::

::: solution exr:far-rotating-rod
(a) A point of the rod at the distance $s$ from O moves at the speed $\omega s$, at a right angle to the rod and to $\mathbf{B}$. The magnetic force on a charge $q$ there is $q\omega sB$, along the rod. Its work on the charge from O to the rail, per charge, is
$$ \int_0^L \omega Bs\,\mathrm{d}s = \tfrac12 B\omega L^2 . $$
(b) In the time $\mathrm{d}t$ the rod turns by the angle $\omega\,\mathrm{d}t$ and sweeps a thin sector of area $\tfrac12 L^2\omega\,\mathrm{d}t$. A circuit made of the rod, an arc of the rail and a wire back to O gains this area, and with it the flux $B \times \tfrac12 L^2\omega\,\mathrm{d}t$. By Faraday's law the emf has the size $\tfrac12 B\omega L^2$, as in (a).

(c)
$$ \tfrac12 B\omega L^2 = 0.5 \times \qty{0.40}{T} \times \qty{10}{rad/s} \times (\qty{0.50}{m})^2 = \qty{0.50}{V} . $$
A disc is many such rods side by side, all joined at the axis and at the rim, so the emf between the axis and the rim of a turning disc has the same value. Faraday's disc gives a steady emf, with no change of sign, but it is small.
:::

::: answer exr:far-rail-power
$v = \qty{3.5}{m/s}$, and the push is $\qty{0.28}{N}$.
:::

::: solution exr:far-rail-power
The power in the resistor is $P = \mathcal{E}^2/R$, so
$$ \mathcal{E}^2 = PR = \qty{1.0}{W} \times \qty{2.0}{\ohm} = \qty{2.0}{V^2} , $$
and $\mathcal{E} = \qty{1.41}{V}$. By @eq:far-motional the speed is
$$ v = \frac{\mathcal{E}}{B\ell} = \frac{\qty{1.41}{V}}{\qty{0.80}{T} \times \qty{0.50}{m}} = \qty{3.5}{m/s} . $$
At a steady speed your push balances the magnetic force, and its power is the power in the resistor, so
$$ F = \frac{P}{v} = \frac{\qty{1.0}{W}}{\qty{3.54}{m/s}} = \qty{0.28}{N} . $$
:::

::: answer exr:far-rail-battery
(a) The force on the current in the rod pushes it to the left. (c) The final speed is $\mathcal{E}_0/(B\ell)$, and $\tau = mR/(B^2\ell^2)$. (d) One half of the energy of the battery becomes kinetic energy of the rod, and the other half becomes heat in the resistor.
:::

::: hint exr:far-rail-battery
Use the directions of @fig:far-rod-rails: $\mathbf{B}$ into the page, and the current up through the rod. The emf round the circuit is $\mathcal{E}_0 - B\ell v$, so the current is $(\mathcal{E}_0 - B\ell v)/R$. Put $u = \mathcal{E}_0/(B\ell) - v$; the equation becomes the equation of @der:far-coast for $u$. For (d), the charge that the battery sends round is $\int I\,\mathrm{d}t$, and $B\ell\int I\,\mathrm{d}t$ is the momentum of the rod at the end.
:::

::: answer exr:far-bike-dynamo
(a) $\omega = \qty{600}{rad/s}$, which is $\qty{95}{Hz}$. (b) $\qty{6.0}{m/s}$, about $\qty{22}{km/h}$. (c) The peak emf is in proportion to $\omega$, and so to the speed of the bicycle.
:::

::: solution exr:far-bike-dynamo
(a) The peak emf is $NBA\omega$, as in @eq:far-generator. First $NBA = 500 \times \qty{0.10}{T} \times \qty{2.0e-4}{m^2} = \qty{0.010}{Wb}$, so
$$ \omega = \frac{\qty{6.0}{V}}{\qty{0.010}{Wb}} = \qty{600}{rad/s} , $$
and $f = \omega/2\pi = \qty{95}{Hz}$.

(b) The roller rolls on the tyre without slipping, so its rim moves at the speed of the tyre, which is the speed of the bicycle: $v = \omega r = \qty{600}{rad/s} \times \qty{0.010}{m} = \qty{6.0}{m/s}$, or $\qty{22}{km/h}$.

(c) At half that speed the emf is half as large, and the power in the lamp, which goes as the square of the emf, is a quarter. A lamp of the same resistance is then dim. Modern dynamos are built so that the lamp is bright from a low speed and does not burn out at a high one.
:::

::: answer exr:far-generator-power
(a) $\qty{3.1}{A}$. (b) $\qty{99}{W}$. (c) $\qty{0.31}{N m}$.
:::

::: solution exr:far-generator-power
(a) From @ex:far-generator the peak emf is $\qty{62.8}{V}$, so the peak current is $I = \qty{62.8}{V}/\qty{20}{\ohm} = \qty{3.14}{A}$.

(b) The power is $\mathcal{E}^2/R$, with $\mathcal{E} = \mathcal{E}_0\sin\omega t$. The mean of $\sin^2\omega t$ over a period is $1/2$, so the mean power is
$$ \frac{\mathcal{E}_0^2}{2R} = \frac{(\qty{62.8}{V})^2}{2 \times \qty{20}{\ohm}} = \qty{99}{W} . $$
(c) No energy is lost in the coil, so the mean power of the engine is the mean power in the resistor. The power of a torque is the torque times $\omega$, so the mean torque is
$$ \frac{\qty{98.6}{W}}{\qty{314}{rad/s}} = \qty{0.31}{N m} . $$
With no resistor joined to the coil, no current flows, and the engine needs no torque, apart from friction.
:::

::: answer exr:far-ac-solenoid
(a) $\qty{1.6}{T/s}$. (b) $\qty{0.016}{V/m}$. (c) $\qty{20}{mV}$ and $\qty{7.9e-3}{V/m}$.
:::

::: solution exr:far-ac-solenoid
(a) Inside, $B = \mu_0 n I$, with the peak
$$ B_0 = \const{mu_0} \times \qty{2000}{m^-1} \times \qty{2.0}{A} = \qty{5.03e-3}{T} . $$
The field is $B_0\sin\omega t$, so $\mathrm{d}B/\mathrm{d}t = \omega B_0\cos\omega t$, with the peak
$$ \omega B_0 = 2\pi \times \qty{50}{Hz} \times \qty{5.03e-3}{T} = \qty{1.58}{T/s} . $$
(b) By @eq:far-e-inside, at the winding, $r = \qty{2.0}{cm}$:
$$ E = \frac{r}{2}\,\frac{\mathrm{d}B}{\mathrm{d}t} = \qty{0.010}{m} \times \qty{1.58}{T/s} = \qty{0.0158}{V/m} . $$
(c) The flux through each turn of the coil is the flux inside the solenoid, through the area $\pi \times (\qty{0.020}{m})^2$. The peak emf is
$$ 10 \times \pi \times (\qty{0.020}{m})^2 \times \qty{1.58}{T/s} = \qty{0.020}{V} . $$
One turn gets one tenth of it, $\qty{1.99e-3}{V}$, and that is the work per charge of the induced field once round the turn. The field has the same size all along the turn, so
$$ E = \frac{\qty{1.99e-3}{V}}{2\pi \times \qty{0.040}{m}} = \qty{7.9e-3}{V/m} . $$
This agrees with @eq:far-e-outside.
:::

::: answer exr:far-curl-solenoid
(b) $\nabla\times\mathbf{E} = (0, 0, -\dot{B})$. (c) Each component of the curl is zero.
:::

::: solution exr:far-curl-solenoid
(a) At the point $(r, 0, 0)$ the field is $\tfrac12 \dot{B}\,(0, -r, 0)$: it points toward $-y$, and at $(0, r, 0)$ it is $\tfrac12 \dot{B}\,(r, 0, 0)$, toward $+x$. As seen from $+z$ this is the turn of a clock. Its size at the distance $r = \sqrt{x^2 + y^2}$ is $\tfrac12 \dot{B}\sqrt{y^2 + x^2} = \tfrac12 \dot{B}r$, as @eq:far-e-inside gives. The direction is the one of Lenz's law: the flux out of the page grows, so the induced current in a ring would flow with the turn of a clock.

(b) With $E_x = \tfrac12 \dot{B}y$, $E_y = -\tfrac12 \dot{B}x$ and $E_z = 0$, the $x$ and $y$ components of the curl contain only derivatives with respect to $z$, or of $E_z$, and are zero. The $z$ component is
$$ \frac{\partial E_y}{\partial x} - \frac{\partial E_x}{\partial y} = -\tfrac12 \dot{B} - \tfrac12 \dot{B} = -\dot{B} . $$
So $\nabla\times\mathbf{E} = (0, 0, -\dot{B})$, and $-\partial\mathbf{B}/\partial t = (0, 0, -\dot{B})$ too, as @eq:far-curl says.

(c) Write $\rho^2$ for $x^2 + y^2$ and leave out the constant factor $\tfrac12 \dot{B}R^2$, which does not change the result. Then the components are $y/\rho^2$ and $-x/\rho^2$, and
$$ \frac{\partial}{\partial x}\left(\frac{-x}{\rho^2}\right) = -\frac{\rho^2 - 2x^2}{\rho^4} = \frac{x^2 - y^2}{\rho^4} , \qquad \frac{\partial}{\partial y}\left(\frac{y}{\rho^2}\right) = \frac{\rho^2 - 2y^2}{\rho^4} = \frac{x^2 - y^2}{\rho^4} . $$
The $z$ component of the curl is the first minus the second, which is zero. Outside the solenoid $\mathbf{B}$ is zero and does not change, so this agrees with @eq:far-curl. The work round a loop outside that does not go round the solenoid is zero; round a loop that does go round it, it is not zero.
:::

::: answer exr:far-betatron-ratio
(a) $p = \tfrac12 eB_0r_0$. (b) It is one half of what is needed. (c) The orbit shrinks, to about $r_0/2$.
:::

::: hint exr:far-betatron-ratio
On the circle of radius $r_0$, @eq:far-integral gives $E \times 2\pi r_0 = \pi r_0^2\,\mathrm{d}B/\mathrm{d}t$. The force $eE$ along the orbit is the rate of change of the momentum. Add up from $B = 0$ to $B_0$. For (c), find the radius at which the field $B_0$ holds an electron of this momentum on a circle.
:::
