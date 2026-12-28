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
- A load $R_\mathrm{L}$ takes the most power, $V_\mathrm{Th}^2/(4R_\mathrm{Th})$, when $R_\mathrm{L} = R_\mathrm{Th}$, and then half the power is lost inside. A source of energy is built for loads much larger than its resistance.
- Norton's theorem: the same network is an ideal current source $I_\mathrm{N} = I_\mathrm{sc}$ in parallel with $R_\mathrm{N} = R_\mathrm{Th}$. A source transformation swaps $V_\mathrm{s}$ in series with $R$ for $V_\mathrm{s}/R$ in parallel with $R$, and cuts a ladder down without node equations. An equivalent agrees with the network only at its terminals; the resistance of the equivalent of a stage is its output resistance $R_\mathrm{out}$.
- A voltmeter is a resistor $R_\mathrm{in}$, about $\qty{10}{MΩ}$ for a digital multimeter, and reads $V_\mathrm{m} = V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in})$. The loading error $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in})$ can be corrected when $R_\mathrm{Th}$ is known. An ammeter is a small $R_\mathrm{in}$ in series, and its burden voltage $IR_\mathrm{in}$ is taken from the circuit. Small resistances need four wires.
- The accuracy of a meter, $\pm$(percent of the reading + counts), is about the voltage at its probes, not about the loading error. On DC volts a meter reads the mean; a true-rms meter on AC volts reads the rms of the changing part only.
- In the lab, five loads put the readings of a 9 V battery on a straight line within a step of the meter, and the fit gives $\mathcal{E}$ and $r$. Both change after ten minutes on a load, so the model holds for the seconds of one set. Two loads find the equivalent of a closed box, and a third load tests it.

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
| $I_\mathrm{N}$ | the current of a Norton equivalent | @sec:ckt-norton |
| $R_\mathrm{N}$ | the resistance of a Norton equivalent | @sec:ckt-norton |
| $R_\mathrm{out}$ | the output resistance of a stage | @sec:ckt-norton |
| $R_\mathrm{in}$ | the input resistance of a meter or a stage | @sec:ckt-multimeter |
| $V_\mathrm{m}$ | the reading of a voltmeter | @sec:ckt-multimeter |
