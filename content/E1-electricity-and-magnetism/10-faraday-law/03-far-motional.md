---
title: Motional emf
---

In Faraday's ring the field changes and the wires are at rest. Now we keep the field steady and move the wire. The flux through a circuit changes when a part of the circuit moves, as in @fig:far-flux-ways(b) and (c). This section computes the emf of a moving rod in two ways, follows the energy, and ends with the machine that makes most of our electric power.

## A rod on rails

Two metal rails lie a distance $\ell$ apart in a uniform field $\mathbf{B}$ that points into the page, @fig:far-rod-rails. A resistor $R$ joins them at one end, and a metal rod lies across them. The rod slides to the right at the speed $v$. The rails, the resistor and the rod make a closed circuit. Its area is $\ell x$, where $x$ is the distance from the resistor to the rod.

::: figure fig:far-rod-rails {fig=e1-10-rod-rails width=1 interactive=rod-rails}
A rod slides at the speed $v$ on two rails joined by a resistor $R$, in a uniform field into the page. The circuit encloses the area $\ell x$, which grows at the rate $\ell v$. The emf $B\ell v$ drives the current $I$ round the circuit, and the field pushes on the current in the rod with the force $\mathbf{F}$, against $\mathbf{v}$.
:::

Choose the normal into the page. The flux through the circuit is $\Phi_B = B\ell x$, and it grows because $x$ grows, at $\mathrm{d}x/\mathrm{d}t = v$. By Faraday's law the size of the emf is
$$ \frac{\mathrm{d}\Phi_B}{\mathrm{d}t} = B\ell\frac{\mathrm{d}x}{\mathrm{d}t} = B\ell v . $$ {#eq:far-rod-emf}
The direction follows from Lenz's law. The flux into the page grows, so the induced current makes a field out of the page inside the circuit. Seen from above, it flows against the turn of a clock: up through the rod, along the top rail to the resistor, down through it, and back along the bottom rail. The current is $I = B\ell v/R$, where $R$ is the resistance of the whole circuit. We take the rod and the rails to have much less resistance than the resistor.

## The emf seen from the charges

The rod is a conductor full of free charges, and they move to the right with it. @eq:mag-force gives the force on a charge $q$ that moves at $\mathbf{v}$ in a field $\mathbf{B}$: $q\mathbf{v}\times\mathbf{B}$. With $\mathbf{v}$ to the right and $\mathbf{B}$ into the page, $\mathbf{v}\times\mathbf{B}$ points up along the rod, @fig:far-rod-charges(a). So each positive charge is pushed up the rod, and each electron down. This force does the work $qvB\ell$ on a charge that moves the length $\ell$ of the rod. In the rails and the resistor, which are at rest, the magnetic force does no work. The work per charge once round the circuit is therefore
$$ \mathcal{E} = vB\ell , $$ {#eq:far-motional}
the same as @eq:far-rod-emf. An emf made in this way, by the magnetic force on the charges of a moving conductor, is a **motional emf**.

::: figure fig:far-rod-charges {fig=e1-10-rod-charges width=0.8}
The emf of a moving rod, seen from the charges. (a) A rod moves at $\mathbf{v}$ through a field into the page. Each charge $q$ in it moves with the rod and feels the magnetic force $q\mathbf{v}\times\mathbf{B}$ along the rod. (b) With no circuit, the free electrons pile up at the lower end and leave the upper end positive. The charges make a field $\mathbf{E}$ in the rod that grows until $qE = qvB$. Then the voltage between the ends is $vB\ell$.
:::

Now take away the rails, so that no current can flow, @fig:far-rod-charges(b). At first the electrons move down the rod. They pile up at the lower end and leave positive charge at the upper end. These charges make an electric field $\mathbf{E}$ in the rod, from the top to the bottom, which pushes the electrons back up. The pile grows until the electric force on each charge balances the magnetic force: $qE = qvB$, or $E = vB$. Then the charges stop moving along the rod. The voltage between the ends is $E\ell = vB\ell$, the emf. A rod that moves through a field is a battery, with its positive end at the top.

The two views agree here. They agree for every circuit made of wires that move in a steady field: the flux rule of Faraday's law is a short way to add up the work of $q\mathbf{v}\times\mathbf{B}$ round the moving circuit. For a circuit that moves and changes its shape in any way, the proof uses the derivative of an integral over a moving surface (math3:N2, Chapter 10). In @sec:far-induced-field we meet the other case, a field that changes while the wire is at rest, where no magnetic force acts on the charges.

## The force on the rod and the energy

::: derivation der:far-rod-power (The power of the push)
The current $I$ in the rod flows up, across the field. @eq:mag-wire-force gives the force on a straight wire of length $\ell$ with the current $I$ in a uniform field: $\mathbf{F} = I\boldsymbol{\ell}\times\mathbf{B}$, where $\boldsymbol{\ell}$ points along the current. Here $\boldsymbol{\ell}$ points up and $\mathbf{B}$ into the page, so $\mathbf{F}$ points to the left, against the motion. Its size is
$$ F = I\ell B = \frac{B^2\ell^2 v}{R} . $$ {#eq:far-rod-force}
This is Lenz's law again: the force opposes the motion that makes the current. To keep the rod moving at a steady speed, you must push it to the right with a force of the same size. Your push does work at the rate
$$ Fv = \frac{B^2\ell^2v^2}{R} = \frac{\mathcal{E}^2}{R} = I^2R . $$ {#eq:far-rod-power}
:::

The last form is the power that the current turns into heat in the resistor (Chapter 6). The work of your push becomes heat in the resistor, joule for joule. The magnetic field supplies none of this energy: the magnetic force on a charge is perpendicular to its velocity, so it does no net work. One part of the force drives the charges along the rod, and the other part pushes the rod back against your hand. The work of the two parts adds up to zero. So all that the current gets comes from your push.

::: example ex:far-rails (A rod pushed along rails)
The rails of @fig:far-rod-rails are $\ell = \qty{0.20}{m}$ apart in a field $B = \qty{0.50}{T}$, and the resistor has $R = \qty{0.50}{\ohm}$. You push the rod at the steady speed $v = \qty{2.0}{m/s}$. Find the emf, the current, the force that you need, and the power.

By @eq:far-motional the emf is $\mathcal{E} = B\ell v = \qty{0.50}{T} \times \qty{0.20}{m} \times \qty{2.0}{m/s} = \qty{0.20}{V}$, and the current is $I = \mathcal{E}/R = \qty{0.40}{A}$. The field pushes on the rod with the force $F = I\ell B = \qty{0.40}{A} \times \qty{0.20}{m} \times \qty{0.50}{T} = \qty{0.040}{N}$, against the motion, and you must push with the same force. Your push does work at the rate $Fv = \qty{0.080}{W}$, and the resistor turns electric energy into heat at the rate $I^2R = \qty{0.080}{W}$, the same.

Now the rod has the mass $m = \qty{0.10}{kg}$, and you stop pushing. By @eq:far-coast below, the rod slows down with the time constant
$$ \tau = \frac{mR}{B^2\ell^2} = \frac{\qty{0.10}{kg} \times \qty{0.50}{\ohm}}{(\qty{0.50}{T})^2 \times (\qty{0.20}{m})^2} = \qty{5.0}{s} . $$
Its kinetic energy at the start is $K = mv^2/2 = \qty{0.20}{J}$, and it coasts the distance $v\tau = \qty{10}{m}$ before it stops.
:::

The units of $\tau$ come out as seconds: with $\qty{1}{T} = \qty{1}{N s/(C m)}$ and $\qty{1}{\ohm} = \qty{1}{V/A} = \qty{1}{J s/C^2}$, $\qty{1}{kg \ohm/(T^2 m^2)}$ is $\qty{1}{s}$.

## A rod that coasts

When the push stops, the only force along the rails is the magnetic force of @eq:far-rod-force, which slows the rod down. The slower the rod, the smaller the emf, the current and the force. So the rod slows more and more gently, and in theory it never stops.

::: derivation der:far-coast (The rod that coasts)
Newton's second law for the rod, with the force of @eq:far-rod-force, is
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{B^2\ell^2}{R}\,v . $$
Divide by $m$ and write $\tau = mR/(B^2\ell^2)$:
$$ \frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{v}{\tau} . $$
This is the first-order linear equation of math3:N1, Chapter 17. Its solution with the speed $v_0$ at $t = 0$ is
$$ v = v_0e^{-t/\tau} . $$ {#eq:far-coast}
The speed falls by the factor $1/e$ in each time $\tau$. The distance that the rod coasts is the integral of $v$ from $t = 0$ to infinity, $v_0\tau$. The heat in the resistor is the integral of the power $I^2R = B^2\ell^2v^2/R$ over the same time:
$$ \int_0^\infty \frac{B^2\ell^2v_0^2}{R}\,e^{-2t/\tau}\,\mathrm{d}t = \frac{B^2\ell^2v_0^2}{R}\,\frac{\tau}{2} = \frac{mv_0^2}{2} . $$
In the last step we put in $\tau = mR/(B^2\ell^2)$. The total heat is the whole kinetic energy at the start.
:::

::: lean der:far-coast
Lean checks this derivation for $m > 0$, $R > 0$ and $B\ell \ne 0$, with $\tau = mR/(B^2\ell^2)$ and any $v_0$. It shows that @eq:far-coast solves the equation of motion at each time. It also shows that this is the only solution with the speed $v_0$ at $t = 0$: a speed that has a derivative at each time, obeys the equation and starts at $v_0$ is @eq:far-coast. With the integrals of Mathlib from $0$ to infinity, Lean shows that the distance is $v_0\tau$ and that the heat is $\tfrac12 mv_0^2$. The force @eq:far-rod-force is an assumption in Lean. Lean also checks @der:far-rod-power for $R \ne 0$ and all $B$, $\ell$ and $v$. With $\mathcal{E} = B\ell v$ and $I = \mathcal{E}/R$, it shows that $I\ell B = B^2\ell^2v/R$ and that $Fv = B^2\ell^2v^2/R = \mathcal{E}^2/R = I^2R$. It checks @der:far-generator for $\omega \ne 0$: the flux linkage $NBA\cos\omega t$ has the derivative $-NBA\omega\sin\omega t$, the size of the emf is never more than $|NBA\omega|$ and the emf is $NBA\omega$ at $t = \pi/(2\omega)$. With the integral of Mathlib over one period from any start, it also shows that the RMS value of the emf is $|NBA\omega|/\sqrt{2}$.
:::

@fig:far-rod-energy shows the rod of @ex:far-rails. After $\qty{5.0}{s}$ its speed has fallen to $1/e$ of $\qty{2.0}{m/s}$, and after $\qty{20}{s}$ to less than 2 % of it. At every moment the kinetic energy that the rod has lost is in the resistor as heat. This is how a magnetic brake works, with no part that touches and wears: the stronger the field and the smaller the resistance, the shorter the time $\tau$.

::: figure fig:far-rod-energy {fig=e1-10-rod-energy width=1}
The rod of @ex:far-rails after the push stops: mass \qty{0.10}{kg}, $B = \qty{0.50}{T}$, $\ell = \qty{0.20}{m}$, $R = \qty{0.50}{\ohm}$, so $\tau = mR/(B^2\ell^2) = \qty{5.0}{s}$. (a) The speed falls from \qty{2.0}{m/s} as $v_0e^{-t/\tau}$. (b) The kinetic energy falls from \qty{0.20}{J}, the heat in the resistor grows, and their sum stays at \qty{0.20}{J}.
:::

## The sign again

The rod shows in numbers why the sign of Faraday's law cannot be plus, @fig:far-lenz-energy. With the other sign, the current in the rod would flow the other way, the force of @eq:far-rod-force would point along the motion, and Newton's law would read $\mathrm{d}v/\mathrm{d}t = +v/\tau$. The solution $v_0e^{t/\tau}$ grows without end. After $\qty{10}{s}$ the rod of @ex:far-rails would move at $e^2 \times \qty{2.0}{m/s}$, about $\qty{15}{m/s}$, with its kinetic energy and the heat in the resistor both growing, and no source of energy for them. Lenz's law, @sec:far-lenz, is the rule that forbids this.

::: figure fig:far-lenz-energy {fig=e1-10-lenz-energy width=0.8}
Why the sign is minus. A rod coasts on rails through a resistor, with the speed $v_0$ at $t = 0$. With the real sign (Lenz's rule) the force on the rod opposes its motion, and its speed falls as $v_0e^{-t/\tau}$. With the other sign the force would push the rod on, and its speed would grow as $v_0e^{t/\tau}$ with no source of energy.
:::

::: simulation sim:far-rails (The rod on rails, step by step) {sim=rails}
The program `sims/E1/rails` steps Newton's law for the rod of @ex:far-rails by the fourth-order Runge-Kutta method. It also adds up the heat in the resistor, the work of a push and the energy from a battery, and at each step it checks that the energy balances. For the rod that coasts from $\qty{2.0}{m/s}$, the speed agrees with @eq:far-coast to $\qty{1e-14}{m/s}$, and after $\tau = \qty{5.0}{s}$ it is $0.367879\,v_0$, which is $v_0/e$. After $\qty{30}{s}$ the rod has moved $\qty{9.975}{m}$ of the $\qty{10}{m}$ that it moves in all, and the heat is $\qty{0.199999}{J}$ of the $\qty{0.20}{J}$ of kinetic energy at the start. With the other sign of Faraday's law, the speed after $\qty{10}{s}$ is $\qty{14.778}{m/s}$, the kinetic energy is $\qty{10.92}{J}$ and the heat is $\qty{10.72}{J}$. Together they are $\qty{21.44}{J}$ more than the rod had at the start, and nothing supplies this energy. With a constant push of $\qty{0.040}{N}$ from rest, the rod tends to the steady speed $\qty{2.0}{m/s}$ of @ex:far-rails. With a battery of $\qty{0.20}{V}$ in place of the push, the rod is a small motor (@exr:far-rail-battery): in $\qty{30}{s}$ the battery gives $\qty{0.399}{J}$, half to the rod and half to the resistor. With 10 steps in each $\tau$, the energy error at $2\tau$ is $\qty{4.4e-7}{J}$ for the Runge-Kutta method and $\qty{1.0e-2}{J}$ for Euler's method. @exr:far-rails-program asks you to write the program with Euler's method.
:::

## The generator

::: derivation der:far-generator (The emf of a generator)
A rod on rails soon runs out of rails. A coil that turns in a field changes its flux for ever. @fig:far-generator shows a flat coil of $N$ turns, each of area $A$, that turns at the steady angular speed $\omega$ in a uniform field $\mathbf{B}$. Its normal makes the angle $\theta = \omega t$ with the field. By @eq:far-flux-flat the flux through each turn is $\Phi_B = BA\cos\omega t$, and by @eq:far-faraday-n
$$ \mathcal{E} = -N\frac{\mathrm{d}}{\mathrm{d}t}\left(BA\cos\omega t\right) = NBA\omega\sin\omega t . $$ {#eq:far-generator}
:::

The emf goes up and down as a sine, with the peak $\mathcal{E}_0 = NBA\omega$. Its sign changes twice in each turn, so it drives an alternating current (AC). Two [slip rings]{.idx key="slip ring"} on the shaft, with a brush of carbon that presses on each, join the turning coil to the outside circuit. A machine that turns work into electric energy in this way is a **generator**. The power stations of the world, whether their turbines are driven by steam, water or wind, use generators of this kind.

::: figure fig:far-generator {fig=e1-10-generator width=0.8}
An AC generator (not to scale). A rectangular coil of $N$ turns turns at the angular speed $\omega$ between the poles of a magnet. Its normal $\hat{\mathbf{n}}$ makes the angle $\theta = \omega t$ with $\mathbf{B}$. Slip rings and brushes join the turning coil to the outside circuit.
:::

The peak grows with each of the four factors $N$, $B$, $A$ and $\omega$. It is largest when the plane of the coil lies along the field, where the flux is zero but changes fastest. It is zero when the coil faces the field, where the flux is largest but does not change for an instant.

::: example ex:far-generator (A generator at 50 Hz)
A coil of $N = 200$ turns, each of area $A = \qty{0.010}{m^2}$, turns in a field $B = \qty{0.10}{T}$ at $f = \qty{50}{Hz}$. Find the peak of the flux linkage and the peak emf.

The angular speed is $\omega = 2\pi f = \qty{314}{rad/s}$. The flux linkage $NBA\cos\omega t$ has the peak
$$ NBA = 200 \times \qty{0.10}{T} \times \qty{0.010}{m^2} = \qty{0.20}{Wb} , $$
and by @eq:far-generator the peak emf is
$$ \mathcal{E}_0 = NBA\omega = \qty{0.20}{Wb} \times \qty{314}{rad/s} = \qty{63}{V} . $$
@fig:far-generator-emf shows the flux linkage and the emf against the time. Chapter 11 shows that a sine of peak $\mathcal{E}_0$ heats a resistor as a steady voltage $\mathcal{E}_0/\sqrt2$ does, here $\qty{44}{V}$. This is the "rms" value that the labels of AC devices give.
:::

::: figure fig:far-generator-emf {fig=e1-10-generator-emf width=1}
The generator of @ex:far-generator: 200 turns of area \qty{0.010}{m^2} in \qty{0.10}{T}, at \qty{50}{Hz}. (a) The flux linkage $N\Phi_B = NBA\cos\omega t$, with the peak \qty{0.20}{Wb}. (b) The emf $\mathcal{E} = NBA\omega\sin\omega t$, with the peak \qty{63}{V}. The emf is largest when the flux passes through zero, and zero when the flux is largest.
:::

A generator does not make energy. When it drives a current $I$, the field pushes on the currents in the turning coil, as on the rod on rails, and the forces make a torque against the rotation. The engine that turns the coil must do work at the rate $\mathcal{E}I$ against this torque, which is the electric power that the generator delivers. When you switch on more lamps, the current grows, the torque grows, and the power station must burn more fuel or let more water through its turbines to keep the speed of the generator steady. @sec:far-transformer follows the power from the generator through transformers to the wall socket.

::: check chk:far-motional
1. An aircraft with wings $\qty{40}{m}$ from tip to tip flies level at $\qty{250}{m/s}$ where the vertical part of the field of the Earth is $\qty{45}{\mu T}$. Find the voltage between the wing tips. Can you light a lamp with it by joining a wire from tip to tip?
2. In @ex:far-rails the speed of the rod is doubled. By what factor does the force that you need change? And the power?
3. The coil of @ex:far-generator turns at $\qty{25}{Hz}$ instead of $\qty{50}{Hz}$. Find the new peak emf.
:::
