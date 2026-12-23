---
title: Misconceptions
---

Five [wrong ideas about induction]{.idx key="misconceptions!about induction"} are common. Each one below comes with the evidence against it.

::: misconception mis:far-strong-field (A strong magnetic field makes a current in a loop)
A steady field makes no current in a loop at rest, however strong it is. Faraday looked for such a current for about ten years and found none (@sec:far-induction). The emf is the rate of change of the flux, @eq:far-faraday, not the flux. A coil in the steady field of $\qty{3}{T}$ of an [MRI magnet]{.idx} has no emf while it lies still. A coil in the field of the Earth, $\qty{50}{\mu T}$, has an emf when you turn it (@exr:far-earth-coil). In @fig:far-coil-pulse the emf is zero at the instant when the flux is largest.
:::

::: misconception mis:far-oppose-field (The induced current always makes a field opposite to the applied field)
Lenz's rule says that the induced current opposes the change of the flux, not the flux (@sec:far-lenz). When the flux through a loop grows, the field of the induced current is opposite to the applied field. When the flux falls, the field of the induced current is in the same direction as the applied field, and it makes the flux fall more slowly. In @fig:far-coil-pulse the emf has one sign while the magnet comes near and the other sign while it leaves, although the field of the magnet points the same way through the coil all the time.
:::

::: misconception mis:far-field-work (The magnetic field does the work that drives the current)
The magnetic force on a moving charge is at right angles to its velocity, so it does no work. In the rod on rails, the energy that becomes heat in the resistor comes from the agent that pushes the rod (@sec:far-motional). The power of the push, $Fv$, is equal to the power $\mathcal{E}I$ in the circuit, @eq:far-rod-power. The magnetic force turns the push along the rails into a push on the charges along the rod, as @fig:far-rod-charges shows. Without the push the rod slows down, and its kinetic energy becomes the heat (@der:far-coast).
:::

::: misconception mis:far-voltmeter (A voltmeter across two points in a changing field measures one definite voltage)
In a changing magnetic field the electric field has a curl, @eq:far-curl, and its line integral between two points depends on the path (@sec:far-induced-field). There is no potential, so there is no single voltage between the two points. A [voltmeter]{.idx sub="in a changing magnetic field"} measures the line integral along its own leads and the circuit. Two voltmeters joined to the same two points, with their leads on the two sides of a solenoid with a changing current, read different values, @fig:far-two-voltmeters. The difference is the emf of the loop that the two sets of leads make, $-\mathrm{d}\Phi_B/\mathrm{d}t$ of the flux in the loop.
:::

::: figure fig:far-two-voltmeters {fig=e1-10-two-voltmeters width=0.8}
Two voltmeters on the same two points $P$ and $Q$ (not to scale). Each meter has its positive lead on $P$. The flux of a solenoid grows at the rate \qty{1.0}{V}, and a ring with two resistors goes round it. The current in the ring is $\qty{1.0}{V}/\qty{1000}{\ohm} = \qty{1.0}{mA}$. The left meter and $R_1$ make a loop with no changing flux in it, so the left meter reads the voltage along $R_1$, \qty{-0.10}{V}. The right meter reads the voltage along $R_2$, \qty{0.90}{V}. The difference, \qty{1.0}{V}, is the emf round the loop that the leads of the two meters make.
:::

::: misconception mis:far-pipe-magnetic (A magnet falls slowly in a copper pipe because copper attracts magnets)
Copper and aluminium are not magnetic: a magnet does not stick to them, and a magnet at rest in a copper pipe feels no force from the pipe. The force comes from the eddy currents that the moving magnet induces in the pipe (@sec:far-eddy). It is proportional to the speed, so it is zero when the magnet is at rest. It is proportional to the conductivity of the pipe, so the magnet falls faster in aluminium than in copper, and freely in a plastic tube of the same size (@lab:far-magnet-pipe). A cut along the length of the pipe stops the rings of current, and the magnet falls almost freely.
:::
