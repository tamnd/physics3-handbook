---
title: Misconceptions
---

Six wrong ideas about currents and circuits are common. Each one below comes with the evidence against it.

::: misconception mis:cur-used-up (A lamp uses up the current)
The current that leaves a lamp equals the current that enters it. In a steady current no charge collects anywhere, so by @eq:cur-continuity the current is the same at every cross section of a wire without branches, before the lamp and after it (@sec:cur-current). Two ammeters, one on each side of a lamp, give the same reading. What the lamp takes is energy: each coulomb that goes through it gives up the energy $V$, and the power is $IV$ (@eq:cur-power). The current is the carrier of the energy, as a belt carries the power of a motor to a machine without being used up.
:::

::: misconception mis:cur-fast-electrons (The electrons race round the circuit)
The electrons in a copper wire drift at less than a millimetre per second (@ex:cur-drift-copper). A lamp lights at once because the wire is full of free electrons from end to end, and the field that pushes them is set up in the whole circuit at almost the speed of light (@fig:cur-speeds). The electrons do move fast, at about $\qty{1e6}{m/s}$, but in random directions, and this motion carries no net charge along the wire (@sec:cur-ohm).
:::

::: misconception mis:cur-battery-charge (A battery stores charge and gives it out)
A battery gives energy, not charge. For each electron that leaves its negative terminal, one electron enters its positive terminal, so its net charge stays zero (@sec:cur-emf). Its chemical reactions do the work $\mathcal{E}$ on each unit of charge that goes through it. A flat battery has as many electrons as a new one; what it has lost is the chemicals that give the energy. The "mA h" on a battery is the charge that can go through it before the reactions stop.
:::

::: misconception mis:cur-constant-current (A battery always gives the same current)
A battery gives a nearly fixed emf, not a fixed current. The current depends on the load: $I = \mathcal{E}/(R + r)$ (@eq:cur-loop-current). The same cell gives $\qty{0.16}{A}$ to a resistor of $\qty{10}{Ω}$ and $\qty{0.67}{A}$ to a resistor of $\qty{2.2}{Ω}$ (@lab:cur-cell-resistance). When you add a lamp in parallel, the battery gives more current; when you add it in series, it gives less (@sec:cur-circuits).
:::

::: misconception mis:cur-terminal-emf (The voltage of a battery is always its emf)
The voltage between the terminals equals the emf only when no current flows. With a current it is $\mathcal{E} - Ir$ (@eq:cur-terminal in @sec:cur-emf). An old cell reads almost $\qty{1.5}{V}$ on a voltmeter, which takes almost no current, but its internal resistance is large, so with a lamp its voltage falls to half or less (@ex:cur-battery-load). A car battery that reads $\qty{12.6}{V}$ falls to about $\qty{10}{V}$ while it turns the starter motor.
:::

::: misconception mis:cur-no-current-capacitor (No current flows in a circuit with a capacitor)
No charge crosses the insulator of a capacitor, but a current flows in the rest of the circuit while the charge on the plates changes. At the start of a charge the current is $\mathcal{E}/R$, as large as with a wire in the place of the capacitor (@eq:cur-rc-charge in @sec:cur-rc). The current stops only when the capacitor has the full voltage, after a few time constants. With a square wave or the alternating voltage of the mains, the plates charge and discharge again and again, and a current flows all the time (@fig:cur-rc-square).
:::
