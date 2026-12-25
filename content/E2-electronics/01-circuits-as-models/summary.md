---
title: Summary
---

- A model of a part is a rule between its current and its voltage, with the range over which the rule holds. A resistor obeys $V = IR$ while it stays cool; a wire is $V = 0$, an open circuit $I = 0$.
- An ideal voltage source keeps its voltage $V_\mathrm{s}$ for every current, and an ideal current source keeps its current $I_\mathrm{s}$ for every voltage. No real source does either for all loads; each model holds over a range.
- A battery is modelled as an ideal source $\mathcal{E}$ in series with $r$. Two readings with two loads give both numbers. The model holds for seconds: the data sheet of the Energizer 522 shows that the charge it gives falls with the current, and it gives no internal resistance at all.
- The load line $V = V_\mathrm{s} - IR$ of a source holds for any load. The operating point is where the curve of the load crosses it; this works also for a lamp or a diode, which do not obey Ohm's law.
- The node-voltage method takes one node as the reference node, at zero, and writes the junction rule at each other node with conductances $G = 1/R$, in siemens. The equations are $\mathsf{G}\mathbf{V} = \mathbf{I}$, with a symmetric matrix that can be written by eye.
- A linear circuit of resistors and ideal sources obeys superposition: each node voltage is a sum of parts, one for each source, with the other voltage sources made wires and the other current sources made open circuits.
- A Wheatstone bridge reads the difference of two dividers. At balance, $R_1/R_2 = R_3/R_4$, it reads zero whatever the source; near balance it reads a small change of one arm, about $V_\mathrm{s}\delta/4$.
- Thévenin's theorem: seen from two terminals, a linear network is an ideal source $V_\mathrm{Th}$ in series with $R_\mathrm{Th}$. Then $V_\mathrm{Th} = V_\mathrm{oc}$, the open-circuit voltage, and $R_\mathrm{Th} = V_\mathrm{oc}/I_\mathrm{sc}$, or the resistance with the sources set to zero, or the slope found from two loads.
- A voltmeter of input resistance $R_\mathrm{m}$ reads low by the fraction $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{m})$. A load $R_\mathrm{L}$ takes the most power, $V_\mathrm{Th}^2/(4R_\mathrm{Th})$, when $R_\mathrm{L} = R_\mathrm{Th}$, and then half the power is lost inside.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_\mathrm{s}$ | the voltage of an ideal voltage source | @sec:ckt-parts-as-models |
| $I_\mathrm{s}$ | the current of an ideal current source | @sec:ckt-parts-as-models |
| $G$ | the conductance of a resistor, $1/R$ | @sec:ckt-node-voltages |
| $\mathsf{G}$ | the conductance matrix of a network | @sec:ckt-node-voltages |
| $V_\mathrm{oc}$ | the open-circuit voltage of a pair of terminals | @sec:ckt-thevenin |
| $I_\mathrm{sc}$ | the short-circuit current of a pair of terminals | @sec:ckt-thevenin |
| $V_\mathrm{Th}$ | the voltage of a Thévenin equivalent | @sec:ckt-thevenin |
| $R_\mathrm{Th}$ | the resistance of a Thévenin equivalent | @sec:ckt-thevenin |
| $R_\mathrm{L}$ | the resistance of a load | @sec:ckt-thevenin |
