---
title: The torque on a loop
---

Turn a compass needle away from the north with a finger and let it go. It swings back, but it does not move off toward the north. The field of the Earth turns the needle and gives it no net force. A loop with a current in a uniform field does the same. It feels no net force (@prop:mag-closed-loop), but panel (a) of @fig:mag-loop-uniform showed two forces that do not act along one line. They turn the loop, and in this way they turn the coil of every electric motor. This section computes the torque, and finds that a loop behaves in a field like the electric dipole of Chapter 2.

## The torque on a rectangular loop

::: derivation der:mag-loop-torque (The torque on a rectangular loop)
A rectangular loop has the sides $a$ and $b$ and carries the current $I$ in a uniform field $\mathbf{B}$. It can turn about an axis through its centre, parallel to the sides of length $a$, and this axis is at a right angle to $\mathbf{B}$. Let the normal $\hat{\mathbf{n}}$ of the loop make the angle $\theta$ with $\mathbf{B}$ (@fig:mag-torque-loop). The two sides of length $a$ are at a right angle to $\mathbf{B}$, so by @eq:mag-wire-element each feels a force of size $IaB$. The currents in these sides are opposite, so the forces are opposite. Each side is at the distance $b/2$ from the axis, and seen along the axis each force has the lever arm $(b/2)\sin\theta$. The two torques turn the loop the same way, so the torque about the axis has the size
$$ \tau = 2\,IaB\,\frac{b}{2}\sin\theta = IabB\sin\theta = IAB\sin\theta , $$ {#eq:mag-loop-torque}
where $A = ab$ is the area of the loop. The forces on the two sides of length $b$ are opposite and act along one line, parallel to the axis, so they give no torque about the axis.
:::

::: figure fig:mag-torque-loop {fig=e1-07-torque-loop width=0.95}
(a) A rectangular loop with the current $I$ in a uniform field $\mathbf{B}$ toward the right. The loop can turn about the dashed axis. The forces on the two sides of length $a$ are opposite. (b) The same loop seen along the axis. The two sides are two dots, one with the current out of the page and one into the page. Each force $IaB$ has the lever arm $(b/2)\sin\theta$, and the torque turns the normal $\hat{\mathbf{n}}$ toward $\mathbf{B}$.
:::

This torque is largest, $IAB$, when the plane of the loop is along $\mathbf{B}$, so that $\theta = 90^\circ$. It is zero when the loop faces the field, $\theta = 0$, as in panel (b) of @fig:mag-loop-uniform.

## The magnetic dipole moment

@eq:mag-loop-torque has the same form as the torque $pE\sin\theta$ on an electric dipole (@eq:efl-dipole-torque). Current and area enter only as their product, and the direction that matters is the normal of the loop. Put them into one vector.

::: definition def:mag-dipole-moment (Magnetic dipole moment)
A flat loop of area $A$ with the current $I$ has the **magnetic dipole moment**
$$ \mathbf{m} = IA\,\hat{\mathbf{n}} , $$ {#eq:mag-dipole-moment}
where the unit normal $\hat{\mathbf{n}}$ follows the right-hand rule: curl the fingers of the right hand along the current, and the thumb points along $\hat{\mathbf{n}}$. A coil of $N$ turns has $m = NIA$. The SI unit of $\mathbf{m}$ is the ampere square metre, $\mathrm{A\,m^2}$.
:::

In this section and after, $m$ is the size of the moment and not a mass. Where a mass appears beside it, we write it with a subscript, such as $m_\mathrm{e}$ for the electron.

With $\mathbf{m}$, the torque @eq:mag-loop-torque and its direction become one vector equation, as for the electric dipole:
$$ \boldsymbol{\tau} = \mathbf{m}\times\mathbf{B} . $$ {#eq:mag-torque}
We showed this for a rectangle, but in a uniform field it holds for a flat loop of any shape: cut the loop into thin rectangles side by side, as in @exr:mag-any-loop. The inner sides of neighbouring rectangles carry opposite currents and cancel, and the moments of the rectangles add to $IA\,\hat{\mathbf{n}}$.

The work to turn the loop against the torque is stored as energy, in the same way as for the electric dipole (@eq:efl-dipole-energy). With $U = 0$ at $\theta = 90^\circ$,
$$ U = -mB\cos\theta = -\mathbf{m}\cdot\mathbf{B} . $$ {#eq:mag-dipole-energy}
The energy is lowest with $\mathbf{m}$ along $\mathbf{B}$ and highest with $\mathbf{m}$ against $\mathbf{B}$ (@fig:mag-dipole-energy). At both positions the torque is zero, but they are not the same. Turn the moment a little away from $\mathbf{B}$, and the torque turns it back: the position is stable. Turn it a little away from the position against $\mathbf{B}$, and the torque turns it further away: the position is unstable. A loop that is free to turn swings toward the stable position and oscillates about it, until friction stops it.

::: figure fig:mag-dipole-energy {fig=e1-07-dipole-energy width=0.7}
The energy $U$ (solid) and the torque $\tau$ (dashed) of a magnetic dipole against the angle $\theta$ between $\mathbf{m}$ and $\mathbf{B}$, in units of $mB$. A positive torque turns the moment to a larger $\theta$. The torque is minus the slope of the energy, so it is zero at the lowest and at the highest energy. The lowest point is stable and the highest is unstable.
:::

A compass needle is a small magnet, and a magnet has a magnetic dipole moment, like a coil (Chapter 9 shows where it comes from). The field of the Earth turns the needle until its moment points along the horizontal part of $\mathbf{B}$. The end of the needle at the head of $\mathbf{m}$ is its north pole. This is the turn that Oersted saw in @fig:mag-opening: the wire made a field at the needle, and the needle turned toward the sum of this field and the field of the Earth.

::: example ex:mag-coil-torque (The torque on a small coil)
A coil of $N = 100$ turns, $\qty{2.0}{cm}$ by $\qty{3.0}{cm}$, carries $I = \qty{0.50}{A}$ in a field $B = \qty{0.20}{T}$. Find its magnetic dipole moment, the largest torque on it, and the work to turn it from $\mathbf{m}$ along $\mathbf{B}$ to $\mathbf{m}$ against $\mathbf{B}$.

The area is $A = \qty{6.0e-4}{m^2}$, so $m = NIA = 100 \times \qty{0.50}{A} \times \qty{6.0e-4}{m^2} = \qty{0.030}{A m^2}$. The largest torque is $mB = \qty{0.030}{A m^2} \times \qty{0.20}{T} = \qty{6.0e-3}{N m}$, the torque of a force of $\qty{0.60}{N}$ on a lever of $\qty{1}{cm}$. By @eq:mag-dipole-energy, the work is $U(180^\circ) - U(0) = 2mB = \qty{0.012}{J}$.
:::

## The electric motor

A coil in a field turns until $\mathbf{m}$ points along $\mathbf{B}$, and then it stops. To keep it turning, reverse the current each time the coil passes this position. Then $\mathbf{m}$ is reversed and points against $\mathbf{B}$, and the torque goes on turning the coil the same way. A [direct current motor]{.idx key="electric motor!direct current"} does this with a **commutator**, a ring cut into two halves that turns with the coil (@fig:mag-motor). Two fixed contacts, the brushes, press on the halves. Each half turn, each brush moves from one half to the other, and the current in the coil reverses.

::: figure fig:mag-motor {fig=e1-07-motor width=0.95 interactive=dc-motor}
(a) A direct current motor with one coil between the poles of a magnet. The coil ends on the two halves of a split ring, the commutator, and two brushes connect it to a battery. (b) The torque on the coil as it turns, in units of $mB$. Without the commutator (dashed) the torque changes sign each half turn and the coil only rocks. With the commutator (solid) the torque has one sign, and its average over a turn is $(2/\pi)mB$.
:::

The torque of one coil still drops to zero twice in each turn. Real motors have many coils at different angles on one shaft, and a commutator with many segments, so that the torque is nearly steady. The power of a motor that turns at the angular velocity $\omega$ with the torque $\tau$ is $P = \tau\omega$ (M1, Chapter 8).

::: example ex:mag-toy-motor (A toy motor)
The coil of @ex:mag-coil-torque turns in a motor with a commutator at 1500 turns per minute. Find the average torque and the average mechanical power.

The average torque is $\tau = (2/\pi)mB = (2/\pi) \times \qty{6.0e-3}{N m} = \qty{3.8e-3}{N m}$. The angular velocity is $\omega = 2\pi \times 1500/(\qty{60}{s}) = \qty{157}{rad/s}$, so the power is $P = \tau\omega = \qty{0.60}{W}$. A toy motor of this size takes about $\qty{1}{W}$ from its battery. The rest heats the wire and is lost to friction.
:::

## The galvanometer

The torque on a coil also measures a current. In a moving coil **galvanometer**, a light coil hangs between the curved poles of a magnet, with a soft iron cylinder inside the coil (@fig:mag-galvanometer). The field in the gap points along the radius everywhere, so the plane of the coil stays along $\mathbf{B}$ as the coil turns, and the torque is $NIAB$ at every angle. A thin spiral spring turns the coil back with the torque $k_\mathrm{t}\varphi$, where $\varphi$ is the angle of the turn and $k_\mathrm{t}$ is the torsion constant of the spring. The coil stops where the two torques are equal:
$$ \varphi = \frac{NAB}{k_\mathrm{t}}\,I . $$ {#eq:mag-galvanometer}
The angle is proportional to the current, so the scale of the meter is linear. The [ammeters]{.idx key="ammeter"} and [voltmeters]{.idx key="voltmeter"} of the twentieth century were galvanometers with a resistor in parallel or in series (Chapter 6). A digital multimeter measures a voltage with electronics instead, but the moving coil is still in many panel meters.

::: figure fig:mag-galvanometer {fig=e1-07-galvanometer width=0.6}
A moving coil galvanometer seen along the axis of the coil. The poles N and S are curved, and a soft iron cylinder fills the inside of the coil, so the field in the gap points along the radius. The two sides of the coil are always at a right angle to $\mathbf{B}$, and the forces on them make the torque $NIAB$ at every angle. A spring, not drawn, turns the coil back.
:::

::: example ex:mag-galvanometer (The sensitivity of a meter)
A galvanometer has a coil of 200 turns, $\qty{1.0}{cm}$ by $\qty{1.5}{cm}$, in a radial field of $\qty{0.15}{T}$. The full scale is a turn of $90^\circ$ for $\qty{100}{\mu A}$. Find the torsion constant of the spring.

The torque at full scale is $NIAB = 200 \times \qty{1.0e-4}{A} \times \qty{1.5e-4}{m^2} \times \qty{0.15}{T} = \qty{4.5e-7}{N m}$. By @eq:mag-galvanometer, $k_\mathrm{t} = NIAB/\varphi = \qty{4.5e-7}{N m}/(\pi/2) = \qty{2.9e-7}{N m/rad}$. This is a weak spring, a hair spring of thin bronze, and the coil must turn on jewel bearings with almost no friction.
:::

## The atom as a small loop

An electron on a circle about a nucleus is a small current loop. Take the electron on a circle of radius $r$ with the speed $v$. It passes each point once in each period $2\pi r/v$, so the current is $I = ev/(2\pi r)$, and the moment has the size
$$ m = I\pi r^2 = \frac{evr}{2} = \frac{e}{2m_\mathrm{e}}\,L , $$ {#eq:mag-orbit-moment}
where $L = m_\mathrm{e}vr$ is the angular momentum of the electron. The charge is negative, so the current runs against the motion and $\mathbf{m}$ points against $\mathbf{L}$ (@fig:mag-orbit-moment). The ratio $m/L = e/(2m_\mathrm{e})$ does not depend on the radius or the speed.

::: figure fig:mag-orbit-moment {fig=e1-07-orbit-moment width=0.6}
An electron on a circle. Its velocity $\mathbf{v}$ goes round the circle one way, and the current $I$ goes the other way because the charge is negative. The angular momentum $\mathbf{L}$ points up, and the magnetic moment $\mathbf{m}$ points down.
:::

This picture is a model, and quantum mechanics changes it, but it gives the right size. In the lowest state of the Bohr model of hydrogen, the angular momentum is $L = \hbar$, and the moment is $e\hbar/(2m_\mathrm{e}) = \const[4]{mu_B}$, the [Bohr magneton]{.idx}. The moments of atoms are of this size. The electron also has a moment of its own, of nearly one Bohr magneton, that has no picture as a loop. Chapter 9 uses these moments to explain why iron is magnetic.

::: check chk:mag-torque
1. A loop lies flat on a table with the current anticlockwise seen from above. Which way does its moment $\mathbf{m}$ point?
2. The loop of question 1 is in a field that points north. Which way does the torque turn it?
3. Two coils have the same current and the same area. One has 10 turns and the other 20. Compare the largest torques in the same field.
4. Why does a motor with one coil need a commutator? What does the torque do without it?
5. Why are the poles of a galvanometer curved, with an iron cylinder inside the coil?
:::
