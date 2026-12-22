---
title: Induction
---

In 1820 [Oersted]{.idx key="Oersted, Hans Christian"} found that a current turns a compass needle: a current makes a magnetic field (Chapter 7). Many people then asked the reverse question. If a current makes a magnetic field, can a magnetic field make a current? [Faraday]{.idx key="Faraday, Michael"} tried for about ten years. He put strong magnets next to coils of wire and wires next to other wires with large currents, and he found nothing. A steady magnetic field, however strong, makes no current in a wire at rest. The answer, when he found it in 1831, was that the field must change.

## Faraday's experiments

On 29 August 1831 Faraday wound two coils of insulated wire on a ring of soft iron, @fig:far-faraday-ring. Coil A could be joined to a battery. The ends of coil B were joined by a long wire that passed over a magnetic needle, which served as his meter: a current in the wire turns the needle. When he closed the key and a current started in A, the needle swung, then came back to rest. While the current in A was steady, the needle stayed at rest. When he opened the key, the needle swung the other way and came back again. A steady current in A did nothing to B. Only the start and the end of the current did something.

::: figure fig:far-faraday-ring {fig=e1-10-faraday-ring width=0.8}
Faraday's ring of 1831 (after his drawing, not to scale). Two coils, A and B, are wound on opposite sides of a ring of soft iron. Coil A joins a battery through a key. The ends of coil B join a long wire that passes over a magnetic needle. When the key closes or opens, the needle swings and comes back; while a steady current flows in A, it stays at rest.
:::

The iron ring carries the magnetic field of coil A round to coil B. So the experiment says that a change of the magnetic field in coil B drives a current in B, and a steady field does not. Six weeks later, on 17 October, Faraday tested this idea without a battery: he pushed a bar magnet into a coil joined to a meter, @fig:far-magnet-coil.

::: figure fig:far-magnet-coil {fig=e1-10-magnet-coil width=1 interactive=flux-coil}
A magnet and a coil joined to a meter. (a) The magnet moves toward the coil: the needle swings one way. (b) The magnet is at rest in the coil: no current. (c) The magnet moves away: the needle swings the other way. Only the change of the field through the coil matters, not the field itself.
:::

::: experiment xp:far-faraday-1831 (Faraday's experiments of 1831)
Faraday reported his experiments of August to November 1831 in the first series of his *Experimental Researches in Electricity*, read to the Royal Society on 24 November 1831 [@faraday1832]. With the iron ring he saw a swing of the needle when the current in the first coil started or stopped, and none while it was steady. With a bar magnet and a coil of wire on a paper tube he saw a swing when the magnet went in and a swing the other way when it came out. He saw none while the magnet rested in the coil. Each swing was larger when the magnet moved faster. He also turned a [copper disc]{.idx key="Faraday disc"} between the poles of a magnet and drew a steady current from its axle and its rim: the first generator. In Albany, New York, [Joseph Henry]{.idx key="Henry, Joseph"} found the same effects at about the same time, and published them in 1832.
:::

The experiments have three results. A current flows in a closed circuit when the magnetic field through it changes. The direction of the current depends on whether the field grows or falls. And a faster change gives a larger current. It does not matter what makes the field change: a current that starts, a magnet that moves, or a coil that moves past a magnet at rest. A current made in this way is an induced current, and the effect is **electromagnetic induction**.

A current in a closed circuit needs something that pushes the charges round it. Chapter 6 calls the push of a battery its emf: the work that the battery does on each coulomb of charge that passes through it. In the same way, the emf $\mathcal{E}$ of a closed loop is the work done on each coulomb of charge by the forces that push it once round the loop. Its unit is the volt. An induced current is the sign of an [induced emf]{.idx key="emf!induced"}. If the loop has the resistance $R$, the current is $I = \mathcal{E}/R$. If the loop is cut, no current flows, but the emf is still there, and a voltmeter across the cut measures it.

## Magnetic flux

What exactly must change? Faraday described it with his [lines of force]{.idx}: the emf in a loop depends on how fast the number of field lines that pass through the loop changes. Today we write the number of lines as a flux, as for the electric field in Chapter 3.

::: definition def:far-flux (Magnetic flux)
Let $S$ be a surface with the unit normal $\hat{\mathbf{n}}$ at each point. The magnetic flux through $S$ is
$$ \Phi_B = \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:far-flux}
For a flat surface of area $A$ in a uniform field, whose normal makes the angle $\theta$ with $\mathbf{B}$,
$$ \Phi_B = BA\cos\theta . $$ {#eq:far-flux-flat}
The unit of the flux is the [weber]{.idx}, $\qty{1}{Wb} = \qty{1}{T m^2}$.
:::

This is the **magnetic flux**, @fig:far-flux-def. It is built in the same way as the electric flux of @def:gau-flux, with $\mathbf{B}$ in place of $\mathbf{E}$. It is largest when the field crosses the surface at a right angle ($\theta = 0$), and zero when the field lies in the surface ($\theta = 90^\circ$). Its sign depends on the choice of $\hat{\mathbf{n}}$. A field of $\qty{0.20}{T}$, the field near the face of a strong small magnet, that crosses a coin of area $\qty{4.0}{cm^2}$ at a right angle gives the flux $\qty{0.20}{T} \times \qty{4.0e-4}{m^2} = \qty{8.0e-5}{Wb}$.

::: figure fig:far-flux-def {fig=e1-10-flux-def width=0.8}
The magnetic flux through a flat surface of area $A$ in a uniform field. The unit normal $\hat{\mathbf{n}}$ makes the angle $\theta$ with $\mathbf{B}$. Only the part $B\cos\theta$ of the field crosses the surface, so $\Phi_B = BA\cos\theta$.
:::

A loop of wire is the edge of many surfaces: a flat one, and also any curved one, like a soap film that you blow into a bubble. Which surface gives the flux through the loop? The lines of $\mathbf{B}$ never start or end: the magnetic flux out of every closed surface is zero (@eq:bsv-gauss-b). Two surfaces with the same edge together make a closed surface. Every line that enters through one leaves through the other, so the two have the same flux. The flux through a loop is therefore the same for every surface that has the loop as its edge, and we may choose the simplest one.

@eq:far-flux-flat shows three ways to change the flux through a loop: change $B$, change $A$, or change $\theta$. @fig:far-flux-ways shows each. In [Faraday's ring]{.idx} the field changes. In the magnet and coil of @fig:far-magnet-coil the field through the coil changes because the magnet moves. A loop that grows or turns in a steady field changes its flux too, and @sec:far-motional shows that it gets an emf in the same way.

::: figure fig:far-flux-ways {fig=e1-10-flux-ways width=1}
Three ways to change the flux through a loop. (a) The field changes: the current in a nearby magnet or coil grows. (b) The area changes: one side of the loop slides. (c) The angle changes: the loop turns in the field. Each gives an emf by Faraday's law.
:::

## The law

Faraday's measurements, and all later ones, agree with one rule. It is called Faraday's law, although its sign is due to Lenz and its form to [Neumann]{.idx key="Neumann, Franz"} and [Maxwell]{.idx key="Maxwell, James Clerk"}.

::: law law:far-faraday (Faraday's law) {evidence=xp:far-faraday-1831 lean="none: an empirical law; the evidence is the experiments of this section and every generator and transformer"}
The emf round a closed loop equals minus the rate of change of the magnetic flux through the loop:
$$ \mathcal{E} = -\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} . $$ {#eq:far-faraday}
The positive direction round the loop and the normal $\hat{\mathbf{n}}$ of the surface go together by the right-hand rule.
:::

This is **Faraday's law**. It says nothing about the cause of the change. A magnet that moves, a current that changes and a loop that turns all obey the same law.

Check the units. From the magnetic force $F = qvB$, $\qty{1}{T} = \qty{1}{N s/(C m)}$ (@eq:mag-tesla). So $\qty{1}{Wb/s} = \qty{1}{T m^2/s} = \qty{1}{N m/C} = \qty{1}{J/C} = \qty{1}{V}$. A flux that changes by one weber per second gives one volt.

A coil of $N$ turns is $N$ loops in series. The same flux $\Phi_B$ passes through each turn, and the emfs of the turns add:
$$ \mathcal{E} = -N\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} . $$ {#eq:far-faraday-n}
The product $N\Phi_B$ is the [flux linkage]{.idx} of the coil. This is why practical coils have many turns: the emf grows in proportion to $N$.

Push the magnet into the coil twice as fast, and the emf is twice as large but lasts half as long. To see what stays the same, integrate @eq:far-faraday-n over the time from $t_1$ to $t_2$:
$$ \int_{t_1}^{t_2} \mathcal{E}\,\mathrm{d}t = -N\left[\Phi_B(t_2) - \Phi_B(t_1)\right] . $$ {#eq:far-pulse}
The area under the emf against the time depends only on the change of the flux, not on how fast it happens. A fast change gives a large emf for a short time, and a slow change a small emf for a long time. A swing of Faraday's needle measured this area: the kick of the needle is set by the charge that passes, $\int I\,\mathrm{d}t$, and with $I = \mathcal{E}/R$ that charge is $N\Delta\Phi_B/R$. This holds when the change is over before the needle has moved far. In a slower change the needle swings less, as Faraday saw.

::: example ex:far-coil (A magnet pushed into a coil)
A coil has $N = 100$ turns of radius $\qty{1.0}{cm}$. You push a small neodymium magnet from far away into the middle of the coil in $\Delta t = \qty{0.10}{s}$. Chapter 8 computes the field of a small magnet. Here we take the result: when the magnet of the lab of this chapter (a cylinder $\qty{10}{mm}$ across and $\qty{10}{mm}$ long) sits in the middle of the coil, the flux through each turn is $\Phi_B = \qty{5.0e-5}{Wb}$. Far away the flux is zero. What is the mean emf while the magnet moves in?

By @eq:far-pulse the mean emf over the push is the change of the flux linkage divided by the time. Its size is
$$ \frac{N\Phi_B}{\Delta t} = \frac{100 \times \qty{5.0e-5}{Wb}}{\qty{0.10}{s}} = \qty{0.050}{V} . $$
If you pull the magnet out again in the same time, the mean emf has the same size and the other sign. If you drop the magnet through the coil, it passes in a few hundredths of a second, and the emf is much larger, @fig:far-coil-pulse. The change of the flux linkage, $N\Phi_B = \qty{5.0e-3}{Wb}$, is the same in both cases.
:::

::: figure fig:far-coil-pulse {fig=e1-10-coil-pulse width=1}
The magnet of the lab, of moment \qty{0.80}{A m^2}, falls through a coil of 100 turns and radius \qty{1.0}{cm} at \qty{1.0}{m/s} (computed). (a) The flux linkage $N\Phi_B$ rises to \qty{5.0}{mWb} as the magnet reaches the middle of the coil, and falls again. (b) The emf $\mathcal{E} = -N\,\mathrm{d}\Phi_B/\mathrm{d}t$ is a pair of pulses of opposite sign, each with a peak of \qty{0.43}{V}, \qty{5}{ms} before and after the middle.
:::

@fig:far-coil-pulse shows the emf of a falling magnet, computed from the field of the magnet. While the magnet comes near, the flux grows and the emf is negative. At the middle of the coil the flux is largest, so its rate of change, and the emf, is zero for an instant. As the magnet leaves, the flux falls and the emf is positive. The two pulses have the same area, $\qty{5.0}{mWb} = \qty{5.0}{mV s}$, with opposite signs, as @eq:far-pulse requires. Each pulse is about $\qty{10}{ms}$ wide at half its height, and its peak, $\qty{0.43}{V}$, is about nine times the mean emf of the slow push. The second part of the lab of this chapter records such pulses with a phone.

## The sign

The minus sign in Faraday's law tells the direction of the emf, but only after we fix two directions. @fig:far-sign-rule shows how.

::: figure fig:far-sign-rule {fig=e1-10-sign-rule width=0.8}
The signs in Faraday's law. (a) Choose a normal $\hat{\mathbf{n}}$ of the surface. The positive direction round its edge goes with $\hat{\mathbf{n}}$ by the right-hand rule: with the thumb along $\hat{\mathbf{n}}$, the fingers curl in the positive direction. (b) A field along $\hat{\mathbf{n}}$ grows, so $\Phi_B$ grows and $\mathcal{E}$ is negative: the induced current flows against the positive direction, and its own field points against $\hat{\mathbf{n}}$.
:::

1. Choose a normal $\hat{\mathbf{n}}$ of a surface with the loop as its edge. Either side will do.
2. The positive direction round the loop goes with $\hat{\mathbf{n}}$ by the right-hand rule: point the thumb of your right hand along $\hat{\mathbf{n}}$, and your fingers curl in the positive direction.
3. Compute $\Phi_B$ with this $\hat{\mathbf{n}}$, and $\mathcal{E} = -\mathrm{d}\Phi_B/\mathrm{d}t$.
4. A positive $\mathcal{E}$ pushes positive charge round the loop in the positive direction. A negative $\mathcal{E}$ pushes it the other way.

The other choice of $\hat{\mathbf{n}}$ changes the sign of $\Phi_B$ and also turns the positive direction round, so the current flows the same way. In @fig:far-sign-rule(b) the field points along $\hat{\mathbf{n}}$ and grows, so $\mathrm{d}\Phi_B/\mathrm{d}t > 0$ and $\mathcal{E} < 0$. The current flows against the positive direction. By the right-hand rule of Chapter 8, the field of this current points against $\hat{\mathbf{n}}$ inside the loop: against the field that grows. @sec:far-lenz shows that this is always so, and gives a quicker way to find the direction.

::: check chk:far-induction
1. A flat loop of area $\qty{0.020}{m^2}$ is in a uniform field of $\qty{0.30}{T}$. Its normal makes the angle $60^\circ$ with the field. Find the flux through the loop.
2. A coil of 50 turns has the area $\qty{4.0}{cm^2}$. A field along its axis grows at a steady rate from 0 to $\qty{0.50}{T}$ in $\qty{0.25}{s}$. Find the size of the emf.
3. A magnet rests inside a coil. Is there an emf in the coil? Explain with @eq:far-faraday.
4. The flux through a loop is the same at two times $t_1$ and $t_2$, but it changes in between. What is the area under the emf against the time from $t_1$ to $t_2$?
:::
