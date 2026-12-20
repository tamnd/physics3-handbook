---
title: Problems
---

Take the constants of the back of the book. Treat each coil as an ideal inductor in series with the resistance of its wire, unless the problem says otherwise. Give each answer with the number of significant figures of the data.

## Inductance

::: exercise exr:lac-coil-design {level=1 kind=context}
You need a coil of $\qty{1.0}{mH}$ for a filter, and you have a plastic tube of diameter $\qty{3.0}{cm}$. You want the winding to be $\qty{12}{cm}$ long. (a) How many turns does @eq:lac-solenoid ask for? (b) The coil is not long: $d/\ell = 0.25$, and @fig:lac-solenoid (b) gives the Nagaoka factor 0.90 there. How many turns do you need?
:::

::: exercise exr:lac-coax {level=2 kind=derivation}
A coaxial cable has an inner wire of radius $a$ and a thin outer tube of radius $b$, as @fig:lac-exr-coax shows. The current $I$ goes along the inner wire and comes back along the tube. Take the current of the inner wire as a sheet on its surface, as it is at high frequency. (a) Use Ampère's law to find the field for $a < r < b$ and for $r > b$. (b) Find the flux through a strip of length $\ell$ that runs along the cable from $r = a$ to $r = b$. (c) Show that the inductance per length is $(\mu_0/2\pi)\ln(b/a)$, and find it for a cable with $b/a = 3.5$.
:::

::: figure fig:lac-exr-coax {fig=e1-11-exr-coax width=0.45}
The end of a coaxial cable (@exr:lac-coax and @exr:lac-energy-coax). The inner wire, of radius $a$, carries $I$ toward you. The outer tube, of radius $b$, carries it back. A field line of $\mathbf{B}$ is a circle between them.
:::

::: exercise exr:lac-series-coils {level=2 kind=derivation}
Two coils $L_1$ and $L_2$ with the mutual inductance $M$ are in series, as @fig:lac-exr-series-coils shows. (a) The same current $I$ passes through both. Use @eq:lac-self-emf and @eq:lac-mutual-emf to show that the pair acts as one coil of $L_1 + L_2 + 2M$ when the fluxes add, and of $L_1 + L_2 - 2M$ when they oppose. (b) A meter reads $\qty{18.0}{mH}$ for the pair one way round and $\qty{6.0}{mH}$ with one coil turned round. Find $M$ and $L_1 + L_2$.
:::

::: figure fig:lac-exr-series-coils {fig=e1-11-exr-series-coils width=0.8}
Two coils in series with the mutual inductance $M$ (@exr:lac-series-coils). The dot marks the end of each coil where the current must go in for the fluxes to add. (a) The current goes in at both dots. (b) Coil 2 is turned round.
:::

::: exercise exr:lac-toroid-ratio {level=1 kind=computation}
A toroid of $N = 400$ turns has $a = \qty{5.0}{cm}$, $b = \qty{5.5}{cm}$ and $h = \qty{0.50}{cm}$. (a) Find its inductance with @eq:lac-toroid. (b) Find it again with @eq:lac-solenoid, as a solenoid of length $2\pi r$ with $r$ at the middle of the ring, $r = \qty{5.25}{cm}$. (c) By how many percent do the two answers differ? When is the simple formula good enough?
:::

## The LR circuit

::: exercise exr:lac-lr-basic {level=1 kind=computation}
A coil of $\qty{0.12}{H}$ with a resistance of $\qty{40}{\Omega}$ is joined to a battery of $\qty{12}{V}$ at $t = 0$. Find (a) the time constant, (b) the final current, (c) the current at $t = \qty{6.0}{ms}$, and (d) the voltage across the inductance at that time.
:::

::: exercise exr:lac-lr-record {level=2 kind=data}
The current of a coil dies away through the resistance of the coil and a resistor, $\qty{50}{\Omega}$ in all. A data logger reads it every $\qty{2.0}{ms}$, @fig:lac-exr-lr-record:

| $t$ (ms) | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $I$ (mA) | 101.4 | 72.0 | 50.5 | 37.0 | 26.5 | 18.9 | 13.7 | 9.8 | 6.9 | 5.0 | 3.6 |

(a) Plot $\ln(I/\mathrm{mA})$ against $t$. Is the line straight? (b) Find the time constant from the slope. (c) Find the inductance of the coil.
:::

::: figure fig:lac-exr-lr-record {fig=e1-11-exr-lr-record width=0.7}
The current of a coil that dies away through $\qty{50}{\Omega}$, read every $\qty{2.0}{ms}$ (@exr:lac-lr-record).
:::

::: exercise exr:lac-switch {level=2 kind=computation}
In @fig:lac-exr-switch the battery gives $\mathcal{E} = \qty{9.0}{V}$, $R_1 = \qty{10}{\Omega}$, $R_2 = \qty{30}{\Omega}$, and the coil has $L = \qty{0.20}{H}$ and no resistance. The switch $S$ closes at $t = 0$. (a) Find the current from the battery immediately after $S$ closes, and a long time later. (b) Find the time constant of the growth of the current of the coil. (Hint: as seen from the coil, the battery and the two resistors act as a battery with the resistance $R_1R_2/(R_1 + R_2)$.) (c) A long time later $S$ opens again. Find the voltage across $R_2$ immediately after it opens, and the time constant of the decay. Why can this voltage be larger than $\mathcal{E}$?
:::

::: figure fig:lac-exr-switch {fig=e1-11-exr-switch width=0.7}
A battery, a switch $S$ and a resistor $R_1$ feed a coil $L$ and a resistor $R_2$ in parallel (@exr:lac-switch).
:::

::: exercise exr:lac-lamps-open {level=2 kind=context}
Go back to @ex:lac-two-lamps and @fig:lac-predict. The switch has been closed for a long time, and both lamps carry $\qty{0.30}{A}$. Now the switch opens. (a) Which loop can the current of the coil still flow round? (b) Immediately after the switch opens, what is the current in lamp B, and in which direction does it flow? (c) Find the time constant of the decay. Does lamp B go out at once?
:::

::: exercise exr:lac-relay-spark {level=3 kind=estimation}
A transistor switches the coil of a relay, $L = \qty{0.10}{H}$, which carries $\qty{50}{mA}$. The transistor and the wiring have a capacitance of about $\qty{50}{pF}$. (a) Estimate the largest voltage across the transistor when it switches off, if nothing limits it. (b) The transistor can stand $\qty{40}{V}$. A diode across the coil fixes the problem, as in @fig:lac-flyback (b). The coil has the resistance $\qty{240}{\Omega}$. How long does the current of the coil take to die away?
:::

## Magnetic energy

::: exercise exr:lac-energy-compare {level=1 kind=computation}
Which stores more energy: a coil of $\qty{0.20}{H}$ with $\qty{1.0}{A}$, or a capacitor of $\qty{100}{\mu F}$ at $\qty{50}{V}$?
:::

::: exercise exr:lac-energy-coax {level=3 kind=derivation}
Take the coaxial cable of @exr:lac-coax and @fig:lac-exr-coax. (a) Integrate the energy density @eq:lac-energy-density over the space between $r = a$ and $r = b$, for a length $\ell$ of the cable. (b) Set the result equal to $\tfrac12 LI^2$ and find $L/\ell$. Does it agree with @exr:lac-coax? (c) Find the energy per metre for $I = \qty{10}{A}$ and $b/a = 3.5$.
:::

::: exercise exr:lac-m-bound {level=2 kind=computation}
Two coils have $L_1 = \qty{4.0}{mH}$ and $L_2 = \qty{9.0}{mH}$. (a) What is the largest mutual inductance that they can have? (b) With $M = \qty{3.0}{mH}$, the currents are $I_1 = \qty{1.0}{A}$ and $I_2 = \qty{-2.0}{A}$. Find the energy of the pair with @eq:lac-two-coil-energy. (c) Is the energy less than the sum of the energies that the two coils have when each carries its current with no current in the other? Explain with the fields.
:::

## LC and RLC circuits

::: exercise exr:lac-lc-basic {level=1 kind=computation}
A capacitor of $\qty{50}{nF}$ is charged to $\qty{10}{V}$ and then joined to a coil of $\qty{2.0}{mH}$ with no resistance. Find (a) the frequency of the oscillation, (b) the largest current, and (c) the energy of the circuit.
:::

::: exercise exr:lac-ring {level=2 kind=data}
An oscilloscope shows the voltage of the capacitor of a ringing series RLC circuit, @fig:lac-exr-ring. The period is $\qty{0.50}{ms}$, and each peak is 0.80 of the peak before it. The capacitor has $\qty{0.47}{\mu F}$. Find (a) the damping rate $\gamma$, (b) the quality factor, (c) the inductance, and (d) the resistance of the circuit.
:::

::: figure fig:lac-exr-ring {fig=e1-11-exr-ring width=0.7}
The voltage of the capacitor of a ringing RLC circuit, over its first value (@exr:lac-ring). The dots mark the peaks.
:::

::: exercise exr:lac-critical {level=3 kind=derivation}
(a) Show that $q = (A + Bt)e^{-\omega_0t}$ solves @eq:lac-rlc-ode when $\gamma = \omega_0$. (b) Find $A$ and $B$ for the charge $q_0$ and no current at $t = 0$. (c) Take the circuit of @ex:lac-ringing with $R = R_\mathrm{c}$. How long does the charge take to fall to 1 percent of $q_0$? Compare with the time that the envelope of the circuit with $R = \qty{2.0}{\Omega}$ takes to fall to 1 percent.
:::
