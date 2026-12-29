---
title: Exercises
---

## A charge beside a current

::: exercise exr:emr-electron-wire {level=1 kind=computation}
A long wire carries \qty{2.0}{A}. An electron is \qty{5.0}{mm} from the wire and moves at \qty{2.0e6}{m/s}, parallel to the current and in its direction. (a) Find the size and the direction of the force on the electron in the frame of the wire. (b) Find the charge of the wire on each length and its electric field at the electron in the frame of the electron, and the force there. (c) By how much do the two forces differ?
:::

::: exercise exr:emr-rest-charge {level=2 kind=derivation}
A positive charge $q$ is at rest beside a neutral wire with the current $I$, in the frame $S$ of the wire, so it feels no force. Take the frame $S'$ that moves at $u$ along the current. (a) Find the charge of the wire on each length in $S'$ with @eq:emr-wire-charge, and the electric force on $q$. (b) The charge moves in $S'$, and the currents of the wire in $S'$ make a magnetic field. Find it with @eq:emr-transform-b, and the magnetic force on $q$. (c) Show that the two forces cancel.
:::

## The field of a moving charge

::: exercise exr:emr-electron-field {level=1 kind=computation}
An electron moves at $0.99c$. Find its field \qty{1.0}{mm} from it, straight ahead and to the side, at the moment it passes, and compare both with the field at rest.
:::

::: exercise exr:emr-pancake-angle {level=2 kind=derivation}
Take the field of a moving charge at the fixed distance $r$, and let $\psi$ be the angle from the plane at right angles to the motion. (a) Show from @eq:emr-moving-charge that the field falls to half of its value at $\psi = 0$ where $\sin\psi = \sqrt{2^{2/3} - 1}/(\gamma\beta) = 0.766/(\gamma\beta)$. (b) Find $\psi$ at $0.9c$, and compare it with $0.766/\gamma$. (c) Find $\psi$ for the proton of @ex:emr-lhc-field.
:::

::: exercise exr:emr-gauss {level=3 kind=derivation}
Show that the flux of the field of @eq:emr-moving-charge through a sphere of radius $r$ round the charge, at the moment the charge is at its centre, is $q/\varepsilon_0$ for every speed. (a) Write the flux as an integral over the angle $\theta$, with the area $2\pi r^2\sin\theta\,\mathrm{d}\theta$ of a ring of the sphere. (b) Compute the integral. (c) Explain why the result had to come out this way.
:::

::: exercise exr:emr-beam-pair {level=2 kind=computation}
Two electrons move side by side at $0.6c$, \qty{1.0}{mm} apart, along parallel lines. (a) Find the force between them in their own frame. (b) In the laboratory, find the electric force with @eq:emr-moving-charge and the magnetic force with @eq:emr-moving-b. (c) Show that the net force in the laboratory agrees with @eq:emr-force-transverse. Why does a beam of electrons spread more slowly at high speed?
:::

## The fields in another frame

::: exercise exr:emr-plane-wing {level=1 kind=computation}
An aeroplane flies level at \qty{250}{m/s}. The part of the magnetic field of the Earth at right angles to its velocity and to its wings is \qty{4.0e-5}{T}. (a) Find the electric field in the frame of the plane along its wings. (b) Find the voltage between the tips of the wings, \qty{40}{m} apart. (c) A voltmeter in the plane, with its leads along the wings to the tips, reads nothing. Explain why.
:::

::: exercise exr:emr-inverse {level=2 kind=derivation}
Transform the fields $E_y$ and $B_z$ from $S$ to $S'$ with @eq:emr-transform-e and @eq:emr-transform-b, and then from $S'$ back to $S$ with $-v$ in place of $v$. Show that the result is $E_y$ and $B_z$ again.
:::

## What all observers agree on

::: exercise exr:emr-no-b-frame {level=1 kind=computation}
In $S$ there are the fields $E_y = \qty{6.0e8}{V/m}$ and $B_z = \qty{1.0}{T}$. (a) Show that there is a frame with no magnetic field, and find its velocity. (b) Find the electric field in that frame from the rule, and check it with the invariant $E^2 - c^2B^2$.
:::

::: exercise exr:emr-parallel-frame {level=3 kind=derivation}
In $S$ the fields $\mathbf{E}$ and $\mathbf{B}$ are not at right angles, and $\mathbf{E} \times \mathbf{B}$ points along $+x$, so both fields lie in the $yz$ plane. (a) Show that in the frame $S'$ that moves at $v$ along $+x$ the two fields are parallel when

$$
\frac{v}{1 + v^2/c^2} = \frac{|\mathbf{E} \times \mathbf{B}|}{B^2 + E^2/c^2} .
$$

(b) Check the result for $\mathbf{E}$ at right angles to $\mathbf{B}$ with $E < cB$. (c) Let $E_y = \qty{2.998e8}{V/m}$, $B_y = \qty{0.50}{T}$ and $B_z = \qty{0.866}{T}$. Find $v$, and the fields in $S'$.
:::

## The lab

::: exercise exr:emr-lab-run {level=1 kind=computation}
One run of @lab:emr-coil has the rest level $N_0 = 511.5$. The lowest reading is 369 and the highest is 654, \qty{23}{ms} later. In the model of @fig:emr-lab-runs the two peaks come when the magnet is \qty{5.7}{mm} before and after the middle of the coil. (a) Find $V_\mathrm{p}$. (b) Find the speed of the magnet. (c) The readings of the dip add up to 3160 steps below the rest level. Find the area of the dip, and compare it with the model. (d) Find $V_\mathrm{p}\,\Delta t_\mathrm{pp}$, and compare it with the slope of the line in @fig:emr-lab-runs(b).
:::

::: exercise exr:emr-lab-frames {level=2 kind=derivation}
A turn of radius $a$ moves at the speed $u$ along its axis, the $z$ axis, through the field of a magnet at rest. At the wire the field has the part $B_\rho$ along the radius of the turn. (a) Find the emf round the turn from the magnetic force on its charges. (b) The turn sweeps a band of a cylinder. Use the fact that no net flux leaves a closed surface to show that the flux through the turn changes at the rate $-2\pi auB_\rho$, so that (a) agrees with @eq:far-faraday. (c) Find the emf again in the frame of the turn, in which the magnet moves, with @eq:emr-transform-slow.
:::
