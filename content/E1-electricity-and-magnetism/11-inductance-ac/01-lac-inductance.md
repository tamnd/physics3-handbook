---
title: Inductance
---

Chapter 10 showed that a changing magnetic flux through a loop drives an emf round the loop. The flux can come from a magnet, from another circuit, or from the current of the loop itself. A current in a coil makes a magnetic field, and the lines of that field pass through the turns of the same coil, as in @fig:lac-self-flux. When the current changes, this flux changes, and Faraday's law puts an emf in the coil. In this section we measure the effect with one number, the inductance.

::: figure fig:lac-self-flux {fig=e1-11-self-flux width=0.7}
A short coil of 8 turns, cut along its axis. The current $I$ comes out of the page in the top row of wires and goes into the page in the bottom row. The lines of its magnetic field $\mathbf{B}$ pass through the turns of the same coil. When $I$ changes, the flux through the turns changes with it.
:::

## Self inductance

By the law of Biot and Savart (Chapter 8), the field of a coil at each point is an integral over the wire, and the current $I$ is a factor of the integral. Double the current, and the field doubles at every point. So the flux through each turn is proportional to $I$, and so is the sum of the fluxes through all the turns. In this chapter $\Phi_B$ is that sum: for a coil of $N$ turns that each see the flux $\Phi_1$, $\Phi_B = N\Phi_1$.

::: definition def:lac-self-inductance (Self inductance)
The **self-inductance** $L$ of a coil, or its **inductance**, is the ratio of the magnetic flux $\Phi_B$ through all its turns to the current $I$ in it:
$$ L = \frac{\Phi_B}{I} . $$ {#eq:lac-inductance}
It depends on the shape and the size of the coil, and not on the current. Its unit is the **henry**, $\qty{1}{H} = \qty{1}{Wb/A} = \qty{1}{V s/A}$.
:::

The unit honours Joseph Henry, who saw the effect in 1832 [@henry1832]. Coils in electronics range from about $\qty{1}{\mu H}$ to about $\qty{1}{H}$. A core of iron makes the inductance of a coil much larger. It also makes the flux grow less than in proportion to the current at large currents (Chapter 9), so then $L$ depends on $I$. In this chapter $L$ is a constant.

## The voltage of a coil

::: derivation der:lac-self-emf (The emf of a changing current)
Faraday's law (Chapter 10) gives the emf round the coil, $\mathcal{E} = -\mathrm{d}\Phi_B/\mathrm{d}t$. With $\Phi_B = LI$ from @eq:lac-inductance and a constant $L$,
$$ \mathcal{E} = -L\frac{\mathrm{d}I}{\mathrm{d}t} . $$ {#eq:lac-self-emf}
The emf acts along the wire, in the direction of $I$. The minus sign is Lenz's law: when the current grows, the emf pushes against it, and when the current falls, the emf pushes the charges on.
:::

In a circuit we want the potential difference between the two ends of the coil. Take a coil with no resistance, with the ends $a$ and $b$, and the current $I$ from $a$ to $b$, as in @fig:lac-inductor-sign. In a wire with no resistance the total force on a charge must be zero. So the electric field of the charges on the wire cancels the field that makes the emf. The potential difference is then the emf with the opposite sign:
$$ V_a - V_b = L\frac{\mathrm{d}I}{\mathrm{d}t} . $$ {#eq:lac-inductor-voltage}

::: figure fig:lac-inductor-sign {fig=e1-11-inductor-sign width=0.8}
The sign of the voltage across a coil with the current $I$ from $a$ to $b$. (a) The current grows: the end $a$, where the current goes in, is at the higher potential, as at a resistor. (b) The current falls: the end $a$ is at the lower potential, and the coil pushes the current on, as a battery does.
:::

When the current grows, the end where it goes in is at the higher potential, as at a resistor. When the current falls, that end is at the lower potential, and the coil acts as a source. A steady current, of any size, gives no voltage at all.

::: model mod:lac-ideal-inductor (The ideal inductor) {lean="none: a model of a circuit part, defined by its equation"}
An ideal inductor is a part of a circuit with the inductance $L$, no resistance, no capacitance, and no field outside it. The voltage across it is @eq:lac-inductor-voltage. A real coil is an ideal inductor in series with the resistance $R$ of its wire. The model fails at high frequency, where the capacitance between the turns matters, and for an iron core near its largest flux.
:::

@eq:lac-inductor-voltage has a strong consequence. The current in an inductor cannot jump. A jump is an infinite $\mathrm{d}I/\mathrm{d}t$, and it needs an infinite voltage. Every real source gives a finite voltage, so the current of a coil changes smoothly. This answers the first part of the question of the chapter: a coil does not resist a current, it resists a change of the current.

## The inductance of a solenoid

::: derivation der:lac-solenoid (The inductance of a long solenoid)
A solenoid has $N$ turns on the length $\ell$, and each turn has the area $A$. When the solenoid is long, the field inside it, far from the ends, is uniform (Chapter 8):
$$ B = \frac{\mu_0 N I}{\ell} . $$
The field outside is close to zero. The flux through one turn is $BA$, and the flux through all $N$ turns is
$$ \Phi_B = NBA = \frac{\mu_0 N^2 A}{\ell}\,I . $$
By @eq:lac-inductance,
$$ L = \frac{\mu_0 N^2 A}{\ell} . $$ {#eq:lac-solenoid}
:::

The inductance grows as $N^2$. Double the turns on the same length, and the field doubles, and it passes through twice as many turns. The unit is right: $\mathrm{N/A^2}$ times $\mathrm{m^2/m}$ is $\mathrm{N\,m/A^2} = \mathrm{J/A^2}$, and $\mathrm{J/A^2} = \mathrm{V\,s/A} = \mathrm{H}$.

A short coil has less inductance than @eq:lac-solenoid gives. Near its ends the field is weaker, and some lines leave through the sides of the coil and miss the last turns. In 1909 Nagaoka computed the factor for a coil wound as a thin sheet of current [@nagaoka1909]. @fig:lac-solenoid (b) shows it against the ratio of the diameter $d$ to the length $\ell$.

::: figure fig:lac-solenoid {fig=e1-11-solenoid width=1}
(a) A solenoid of $N$ turns, of length $\ell$ and diameter $d$. (b) The Nagaoka factor: the inductance of a coil of finite length divided by @eq:lac-solenoid, against $d/\ell$ on a log scale. It is close to 1 for a long coil, 0.920 at $d/\ell = 0.2$, and 0.69 at $d/\ell = 1$.
:::

::: example ex:lac-solenoid (A coil of 500 turns)
A coil has $N = 500$ turns on a tube of length $\ell = \qty{10}{cm}$ and diameter $d = \qty{2.0}{cm}$. Find its inductance.

Estimate first. $\mu_0$ is about $10^{-6}$ in SI units, $N^2$ is $\qty{2.5e5}{}$, the area is a few square centimetres, or a few times $\qty{1e-4}{m^2}$, and $1/\ell = \qty{10}{m^-1}$. The product is near $\qty{1e-3}{H}$, a millihenry.

The area of a turn is
$$ A = \frac{\pi d^2}{4} = \qty{3.14e-4}{m^2} , $$
and @eq:lac-solenoid gives
$$ L = \frac{\mu_0 N^2 A}{\ell} = \qty{0.987}{mH} . $$
The coil is not long: $d/\ell = 0.2$. @fig:lac-solenoid (b) gives the factor 0.920, so the coil has
$$ L_\mathrm{c} = 0.920\,L = \qty{0.908}{mH} . $$
The estimate was right. Check the unit: $\mathrm{N/A^2} \times \mathrm{m^2}/\mathrm{m} = \mathrm{J/A^2} = \mathrm{H}$.
:::

## The inductance of a toroid

A toroid is a solenoid bent into a ring, as in @fig:lac-toroid. Its field lines are circles inside the ring, and it has no field outside, so the ideal inductor fits it well.

::: figure fig:lac-toroid {fig=e1-11-toroid width=1}
A toroid with a rectangular cross-section. (a) Seen from above: $N$ turns wound evenly round a ring of inner radius $a$ and outer radius $b$. A field line is a circle inside the ring (dashed). (b) The cut through the ring: a rectangle from $r = a$ to $r = b$, of height $h$, with a thin strip of width $\mathrm{d}r$ at the radius $r$.
:::

::: derivation der:lac-toroid (The inductance of a toroid)
Take a circle of radius $r$ about the axis, inside the ring. It passes through all $N$ turns once, so the current through it is $NI$. Ampère's law (Chapter 8) gives $2\pi r B = \mu_0 N I$, so
$$ B = \frac{\mu_0 N I}{2\pi r} . $$
A circle outside the ring, or in the hole, encloses as much current going up as going down, so $B = 0$ there. The field is not uniform over the cut, so we add the flux of thin strips of height $h$ and width $\mathrm{d}r$, @fig:lac-toroid (b). The flux through one turn is
$$ \Phi_1 = \int_a^b \frac{\mu_0 N I}{2\pi r}\,h\,\mathrm{d}r = \frac{\mu_0 N I h}{2\pi}\ln\frac{b}{a} . $$
All $N$ turns give $\Phi_B = N\Phi_1$, and
$$ L = \frac{\mu_0 N^2 h}{2\pi}\ln\frac{b}{a} . $$ {#eq:lac-toroid}
:::

::: example ex:lac-toroid (A small toroid)
A toroid has $N = 1000$ turns on a ring with $a = \qty{2.0}{cm}$, $b = \qty{3.0}{cm}$ and $h = \qty{1.0}{cm}$. Estimate first with @eq:lac-solenoid: the cut is $\qty{1.0}{cm^2}$ and the mean circle is about $\qty{16}{cm}$ long, so the estimate is near $\qty{0.8}{mH}$. @eq:lac-toroid gives
$$ L = \frac{\mu_0 N^2 h}{2\pi}\ln\frac{b}{a} = \qty{0.811}{mH} . $$
The unit is the unit of @eq:lac-solenoid, since $\ln(b/a)$ is a pure number.
:::

## Mutual inductance

Now put two coils near each other, as in @fig:lac-mutual. A current $I_1$ in coil 1 makes a field, and some of its lines pass through the turns of coil 2. Call the flux through all the turns of coil 2 $\Phi_{21}$. By the same argument as before, it is proportional to $I_1$.

::: figure fig:lac-mutual {fig=e1-11-mutual width=0.8}
Two coils on one axis, cut along it. Coil 1 carries the current $I_1$, and coil 2 carries none. The two field lines of coil 1 that are nearest the axis also pass through coil 2. The outer ones loop back outside it. The flux of coil 1 through coil 2 is $\Phi_{21}$.
:::

::: definition def:lac-mutual (Mutual inductance)
The **mutual inductance** $M_{21}$ of coil 2 with coil 1 is the ratio of the flux $\Phi_{21}$ through all the turns of coil 2 to the current $I_1$ in coil 1:
$$ M_{21} = \frac{\Phi_{21}}{I_1} . $$ {#eq:lac-mutual}
In the same way $M_{12} = \Phi_{12}/I_2$. Its unit is the henry.
:::

A changing current in coil 1 then drives an emf in coil 2, with no wire between them:
$$ \mathcal{E}_2 = -M_{21}\frac{\mathrm{d}I_1}{\mathrm{d}t} . $$ {#eq:lac-mutual-emf}
In @sec:lac-energy we show that $M_{12} = M_{21}$ for every pair of coils, so we often write $M$ for both. It is a surprising result. The flux of a small coil through a large one is often much harder to compute than the flux of the large coil through the small one, but the ratios are equal.

::: example ex:lac-coaxial (A small coil in a long solenoid)
A long solenoid has $N_1 = 800$ turns on $\ell = \qty{40}{cm}$. At its middle sits a small coil of $N_2 = 50$ turns and radius $r_2 = \qty{1.0}{cm}$, on the same axis, as in @fig:lac-coaxial. Find $M_{21}$, and the emf in the small coil when the current in the solenoid grows at $\qty{100}{A/s}$.

Estimate first: $\mu_0 N_1/\ell$ is about $\qty{2.5e-3}{T/A}$, and $N_2 \pi r_2^2$ is about $\qty{0.016}{m^2}$, so $M_{21}$ is a few times $\qty{1e-5}{H}$.

The field of the solenoid is $B_1 = \mu_0 N_1 I_1/\ell$, uniform over the small coil. The flux through its $N_2$ turns is $\Phi_{21} = N_2 B_1 \pi r_2^2$, so by @eq:lac-mutual
$$ M_{21} = \frac{\mu_0 N_1 N_2 \pi r_2^2}{\ell} = \qty{39.5}{\mu H} . $$
When $I_1$ grows at $\qty{100}{A/s}$, @eq:lac-mutual-emf gives an emf of size $M_{21} \times \qty{100}{A/s} = \qty{3.95}{mV}$. The unit: $\mathrm{H} \times \mathrm{A/s} = \mathrm{V\,s/A} \times \mathrm{A/s} = \mathrm{V}$.
:::

::: figure fig:lac-coaxial {fig=e1-11-coaxial width=0.8}
A long solenoid 1 of $N_1$ turns on the length $\ell$, cut along its axis, and a short coil 2 of $N_2$ turns and radius $r_2$ at its middle. Inside the long coil the field $\mathbf{B}_1$ is uniform, so the flux through each turn of coil 2 is $B_1\pi r_2^2$.
:::

## The ideal transformer

Wind two coils on one closed ring of iron, as in @fig:lac-transformer. The iron guides almost all the flux of each coil through the other, so each turn of both coils sees the same flux $\Phi_1$. Coil 1 has $N_1$ turns and coil 2 has $N_2$. By Faraday's law, the emfs are $\mathcal{E}_1 = -N_1\,\mathrm{d}\Phi_1/\mathrm{d}t$ and $\mathcal{E}_2 = -N_2\,\mathrm{d}\Phi_1/\mathrm{d}t$. With no resistance in the wires, the voltages at the ends are the emfs up to the sign, so
$$ \frac{V_2}{V_1} = \frac{N_2}{N_1} . $$ {#eq:lac-transformer}

::: figure fig:lac-transformer {fig=e1-11-transformer width=0.8}
An ideal transformer. A primary coil of $N_1$ turns on the left side of a closed iron core is joined to a source of alternating voltage $V_1$. A secondary coil of $N_2$ turns on the right side is joined to a load. The dashed loop is the flux $\Phi_1$ in the core, the same through each turn of both coils.
:::

Chapter 10 found this ratio from Faraday's law. Here it is the case of two coils that share all their flux: in @sec:lac-energy we see that this is the largest mutual inductance that two coils can have. A transformer works only with a changing current, so it needs an alternating voltage. A later section of this chapter adds the losses in the wire and in the iron.

::: check chk:lac-inductance
1. The current in a coil of $\qty{25}{mH}$ grows at $\qty{40}{A/s}$. Find the voltage across the coil. Is the end where the current goes in at the higher or at the lower potential?
2. You wind a long solenoid again with twice as many turns on the same tube. By what factor does its inductance change?
3. A small coil sits inside a long solenoid, as in @fig:lac-coaxial. Why is $M_{21}$ easier to compute than $M_{12}$?
:::
