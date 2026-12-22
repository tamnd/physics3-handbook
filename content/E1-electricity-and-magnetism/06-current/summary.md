---
title: Summary
---

- The current through a surface is the charge that crosses it per unit time, $I = \mathrm{d}q/\mathrm{d}t$. Its unit is the ampere, $\qty{1}{A} = \qty{1}{C/s}$. The current density $\mathbf{J}$ is the current per unit area, and the current through a surface is the flux of $\mathbf{J}$.
- If carriers of charge $q$, with $n$ of them in each cubic metre, drift at the speed $v_\mathrm{d}$, then $J = nqv_\mathrm{d}$ and $I = nqAv_\mathrm{d}$. In a copper wire of $\qty{1}{mm^2}$ with $\qty{1}{A}$, the electrons drift at about $\qty{0.07}{mm/s}$. A lamp lights at once because the field, set up by charges on the surfaces of the wires, reaches every part of the circuit at almost the speed of light.
- Charge is conserved, so the current out of a closed surface equals the rate at which the charge inside falls. In a steady current, the current that enters any closed surface leaves it again.
- The resistance of a body is $R = V/I$, in ohms. Ohm's law says that $R$ is a constant for a metal at a constant temperature. It is a property of some materials, not a law of nature: a lamp and a diode do not obey it.
- In the local form, $\mathbf{J} = \sigma\mathbf{E}$, with the conductivity $\sigma$ and the resistivity $\rho = 1/\sigma$. A uniform wire has $R = \rho L/A$. Copper has $\rho = \qty{1.68e-8}{Ω m}$ at $\qty{20}{°C}$.
- In the Drude model the electrons speed up in the field and lose their drift in collisions, on average every $\tau$. This gives $\sigma = ne^2\tau/m$, with $\tau \approx \qty{2.5e-14}{s}$ for copper. The model explains Ohm's law, but it gives the wrong change with the temperature and too short a free path. Quantum physics corrects both.
- The resistivity of a metal grows by about 0.4 percent for each kelvin near room temperature. At low temperature it falls to a residual value set by impurities. Mercury and many other metals lose all resistance below a critical temperature: they become superconductors.
- A source of emf $\mathcal{E}$ does the work $\mathcal{E}$ on each unit of charge that it moves through itself, with a non-electric force. A real source is an emf in series with an internal resistance $r$. With a load $R$, $I = \mathcal{E}/(R + r)$, and the terminal voltage is $V = \mathcal{E} - Ir$.
- A current $I$ through a potential drop $V$ delivers the power $P = IV$. In a resistor this is $I^2R = V^2/R$, and it all becomes heat. A source gives the most power to a load with $R = r$, but then it wastes half; real power systems work with $R \gg r$.
- Kirchhoff's junction rule says that the currents into a junction add to the currents out of it; it is the conservation of charge. His loop rule says that round any loop the emfs add to the drops $IR$; it is the conservation of energy. Together they give every current of a network, and the answer is unique.
- Resistors in series add, $R_\text{eq} = R_1 + R_2$; in parallel their reciprocals add, $1/R_\text{eq} = 1/R_1 + 1/R_2$. A voltage divider gives $V_\text{out} = V_\text{in}R_2/(R_1 + R_2)$ when no load takes current from it. An ammeter goes in series and needs a small resistance; a voltmeter goes in parallel and needs a large one.
- A capacitor $C$ charges through a resistor $R$ as $V_C = \mathcal{E}(1 - e^{-t/RC})$, and discharges as $V_C = V_0e^{-t/RC}$. The time constant $RC$ is the time to reach 63 % of the change; after $5RC$ the change is complete to within 1 %.
- In the charge the source gives $C\mathcal{E}^2$: half goes into the capacitor and half becomes heat in the resistor, whatever the value of $R$. With a square wave much faster than $RC$, the capacitor stays near the mean voltage: the circuit is a low-pass filter.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I$ | the electric current | @sec:cur-current |
| $\mathbf{J}$ | the current density | @sec:cur-current |
| $n$ | the number of carriers in each unit of volume | @sec:cur-current |
| $q$ | the charge of one carrier | @sec:cur-current |
| $\mathbf{v}_\mathrm{d}$ | the drift velocity of the carriers | @sec:cur-current |
| $A$ | the area of a cross section | @sec:cur-current |
| $R$ | the resistance of a body or a load | @sec:cur-ohm |
| $\sigma$ | the conductivity | @sec:cur-ohm |
| $\rho$ | the resistivity | @sec:cur-ohm |
| $L$ | the length of a wire | @sec:cur-ohm |
| $\tau$ | the mean time between collisions | @sec:cur-ohm |
| $\ell$ | the mean free path | @sec:cur-ohm |
| $\alpha$ | the temperature coefficient of the resistivity | @sec:cur-ohm |
| $T$ | the temperature | @sec:cur-ohm |
| $\mathcal{E}$ | the electromotive force of a source | @sec:cur-emf |
| $r$ | the internal resistance of a source | @sec:cur-emf |
| $V$ | the potential difference, or the terminal voltage of a source | @sec:cur-emf |
| $P$ | the power | @sec:cur-emf |
| $\eta$ | the efficiency | @sec:cur-emf |
| $R_\text{eq}$ | the equivalent resistance of a network | @sec:cur-circuits |
| $V_\text{in}$, $V_\text{out}$ | the input and the output voltage of a divider | @sec:cur-circuits |
| $C$ | the capacitance | @sec:cur-rc |
| $Q$ | the charge of a capacitor | @sec:cur-rc |
| $V_C$ | the voltage of a capacitor | @sec:cur-rc |
| $RC$ | the time constant of a circuit | @sec:cur-rc |
| $T_\mathrm{p}$ | the period of a square wave | @sec:cur-rc |
