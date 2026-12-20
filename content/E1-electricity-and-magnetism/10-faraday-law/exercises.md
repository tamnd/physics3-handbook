---
title: Problems
---

Take the constants of the back of the book. Give each answer with the number of significant figures of the data. For each emf, say which direction you chose as positive, or give the direction of the current in words.

## Flux and Faraday's law

::: exercise exr:far-flux-tilt {level=1 kind=computation}
A flat loop of $\qty{10}{cm}$ by $\qty{20}{cm}$ is in a uniform field of $\qty{0.50}{T}$. At first its normal makes the angle $30^\circ$ with the field. (a) Find the flux through the loop. (b) In $\qty{0.050}{s}$ the loop turns until its normal is at a right angle to the field. Find the mean emf during the turn.
:::

::: exercise exr:far-flux-graph {level=1 kind=computation}
@fig:far-exr-flux-graph shows the flux through one turn of a coil of 50 turns against the time. (a) Find the emf in the coil from $t = 0$ to $\qty{2}{s}$, from $\qty{2}{s}$ to $\qty{5}{s}$, and from $\qty{5}{s}$ to $\qty{8}{s}$. (b) Sketch the emf against the time. (c) When is the flux zero, and is the emf zero at that time?
:::

::: figure fig:far-exr-flux-graph {fig=e1-10-exr-flux-graph width=0.8}
The flux through one turn of a coil of 50 turns against the time (@exr:far-flux-graph).
:::

::: exercise exr:far-earth-coil {level=1 kind=computation}
A flat coil of 100 turns and radius $\qty{10}{cm}$ faces the field of the Earth, $\qty{50}{\mu T}$, so that the field crosses it at a right angle. You flip the coil over, half a turn, in $\qty{0.10}{s}$. (a) By how much does the flux linkage change? (b) Find the mean emf. Wilhelm Weber measured the field of the Earth with such a coil in the 1840s.
:::

::: exercise exr:far-mri-ring {level=2 kind=estimation}
In an MRI scanner, coils switch extra fields on and off fast. Suppose that the field through a gold ring on a finger, of radius $\qty{1.0}{cm}$, changes at $\qty{20}{T/s}$, at a right angle to the ring. The ring has the resistance $\qty{0.50}{m\ohm}$. Estimate the emf round the ring, the current and the power that heats the ring. Neglect the field of the current in the ring itself. Is the heating a danger?
:::

## Lenz's law

::: exercise exr:far-wire-loop {level=1 kind=context}
A long straight wire lies on a table, and a square loop of wire lies on the table to the right of it, as you look down. The current in the straight wire flows away from you and grows. (a) Does the field of the wire point up or down through the loop? (b) Seen from above, which way does the induced current flow round the loop? (c) Is the loop pulled toward the wire or pushed away from it?
:::

::: exercise exr:far-falling-loop {level=3 kind=derivation}
A rectangular loop of wire of width $\ell$, mass $m$ and resistance $R$ hangs in a vertical plane, @fig:far-exr-falling-loop. Its upper side is in a uniform horizontal field $\mathbf{B}$, and its lower side is below the field. It is let go. (a) While the upper side is still in the field, find the emf, the current and the magnetic force on the loop when it falls at the speed $v$. (b) Show that the loop reaches a terminal speed $v_\text{t} = mgR/(B^2\ell^2)$ if the loop is tall enough that its upper side stays in the field. (c) Find $v_\text{t}$ for $m = \qty{20}{g}$, $R = \qty{0.10}{\ohm}$, $B = \qty{1.0}{T}$ and $\ell = \qty{10}{cm}$. (d) Show that, from rest, $v = v_\text{t}(1 - e^{-t/\tau})$ with $\tau = v_\text{t}/g$.
:::

::: figure fig:far-exr-falling-loop {fig=e1-10-exr-falling-loop width=0.5}
A rectangular loop of width $\ell$, mass $m$ and resistance $R$ falls out of a region of uniform field into the page; its upper side is still in the field (@exr:far-falling-loop).
:::

## Motional emf

::: exercise exr:far-square-loop {level=2 kind=computation}
A square loop of side $a$ and resistance $R$ moves at the constant speed $v$ through a region of width $2a$ with a uniform field $\mathbf{B}$ into the page, @fig:far-exr-square-loop. Let $x$ be the position of the right side of the loop, with $x = 0$ at the left edge of the region. (a) Sketch the flux through the loop against $x$, from $x = -a$ to $x = 4a$. (b) Sketch the emf against $x$, and give the direction of the current in each part. (c) In which parts must a force push the loop to keep its speed steady, and how large is that force?
:::

::: figure fig:far-exr-square-loop {fig=e1-10-exr-square-loop width=0.8}
A square loop of side $a$ moves at the constant speed $v$ through a region of width $2a$ with a uniform field into the page (@exr:far-square-loop).
:::

::: exercise exr:far-rotating-rod {level=2 kind=derivation}
A metal rod of length $L$ turns at the angular speed $\omega$ about one end O, in a uniform field $\mathbf{B}$ at a right angle to the plane of the turn, @fig:far-exr-rotating-rod. Its other end slides on a circular rail. (a) Use the force $q\mathbf{v}\times\mathbf{B}$ on the charges in the rod to show that the emf between O and the rail is $\tfrac12 B\omega L^2$. (b) Get the same result from the area that the rod sweeps per second and Faraday's law. (c) Find the emf for $L = \qty{0.50}{m}$, $\omega = \qty{10}{rad/s}$ and $B = \qty{0.40}{T}$. Faraday's disc of 1831 is many such rods side by side.
:::

::: figure fig:far-exr-rotating-rod {fig=e1-10-exr-rotating-rod width=0.5}
A metal rod of length $L$ turns at the angular speed $\omega$ about one end O, in a uniform field into the page. Its other end slides on a circular rail (@exr:far-rotating-rod).
:::

::: exercise exr:far-rail-power {level=1 kind=computation}
A rod slides on rails $\qty{0.50}{m}$ apart in a field of $\qty{0.80}{T}$, as in @fig:far-rod-rails. The resistor has $\qty{2.0}{\ohm}$. At what speed must you push the rod so that the resistor gets $\qty{1.0}{W}$? How large is your push?
:::

::: exercise exr:far-rail-battery {level=3 kind=derivation}
In @fig:far-rod-rails the resistor is replaced by a battery of emf $\mathcal{E}_0$ in series with a resistor $R$, so that a current flows up through the rod. The rod of mass $m$ starts at rest. (a) Explain why the rod starts to move, and in which direction. (b) As it moves, the motional emf of the rod opposes the battery. Show that $m\,\mathrm{d}v/\mathrm{d}t = (B\ell/R)(\mathcal{E}_0 - B\ell v)$. (c) Find the final speed and the time constant. (d) This is a simple electric motor. Where does the energy of the battery go?
:::

## The generator

::: exercise exr:far-bike-dynamo {level=2 kind=context}
In a bicycle dynamo a magnet turns inside a fixed coil of 500 turns. The flux through each turn is $BA\cos\omega t$, with $B = \qty{0.10}{T}$ and $A = \qty{2.0}{cm^2}$. (a) At what angular speed is the peak emf $\qty{6.0}{V}$? (b) The magnet is driven by a small roller of radius $\qty{1.0}{cm}$ that presses on the tyre. How fast does the bicycle go then, in km/h? (c) Why is the lamp dim when you ride slowly?
:::

::: exercise exr:far-generator-power {level=2 kind=computation}
The generator of @ex:far-generator drives a resistor of $\qty{20}{\ohm}$. Neglect the resistance of the coil. (a) Find the peak current. (b) Find the mean power. Use $\sin^2\omega t = (1 - \cos 2\omega t)/2$; the mean of $\cos 2\omega t$ over a period is zero. (c) Find the mean torque that the engine must give to the shaft.
:::

## The induced electric field

::: exercise exr:far-ac-solenoid {level=2 kind=computation}
A long solenoid of radius $\qty{2.0}{cm}$ has 2000 turns per metre. Its current is $I_0\sin\omega t$, with $I_0 = \qty{2.0}{A}$ at $\qty{50}{Hz}$. (a) Find the peak of $\mathrm{d}B/\mathrm{d}t$ inside. (b) Find the peak of the induced field at the winding. (c) A coil of 10 turns of radius $\qty{4.0}{cm}$ goes round the solenoid, outside it. Find the peak emf in the coil, and the peak induced field at its wire.
:::

::: exercise exr:far-curl-solenoid {level=2 kind=derivation}
Inside the solenoid of @fig:far-solenoid-e, with $\mathbf{B}$ along $+z$ (out of the page) and the rate $\dot{B} = \mathrm{d}B/\mathrm{d}t$, the induced field is $\mathbf{E} = \tfrac12 \dot{B}\,(y, -x, 0)$. (a) Check that this field goes round the axis clockwise as seen from $+z$, with the size $\tfrac12 \dot{B}r$. (b) Compute $\nabla\times\mathbf{E}$ and check @eq:far-curl. (c) Outside, $\mathbf{E} = \tfrac12 \dot{B}R^2\,(y, -x, 0)/(x^2 + y^2)$. Show that $\nabla\times\mathbf{E} = \mathbf{0}$ there.
:::

::: exercise exr:far-betatron-ratio {level=3 kind=derivation}
Suppose that the field of a betatron were uniform inside the orbit, equal to the field $B_0$ at the orbit, and that it grew from zero. (a) Use @eq:far-integral to find the momentum of an electron that stays on the circle of radius $r_0$, in terms of $B_0$. (b) Compare it with the momentum $eB_0r_0$ that the field at the orbit needs to hold the electron on that circle. (c) What happens to the radius of the orbit as the field grows?
:::
