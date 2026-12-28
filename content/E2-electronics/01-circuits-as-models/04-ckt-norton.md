---
title: Norton and source transformations
---

The Thévenin equivalent puts an ideal voltage source behind a resistor. There is a second way to draw the same two numbers, with an ideal current source beside a resistor, and moving between the two ways cuts a network down without a single node equation. This section finds the second form, uses it on the two-loop network of E1, and asks which of the two forms is the better picture of a real source.

## The same line, read the other way

Write the line of a Thévenin equivalent, @eq:ckt-thevenin, for the current instead of the voltage:
$$ I = \frac{V_\mathrm{Th}}{R_\mathrm{Th}} - \frac{V}{R_\mathrm{Th}} = I_\mathrm{sc} - \frac{V}{R_\mathrm{Th}} . $$
Read it as a circuit. An ideal current source pushes $I_\mathrm{sc}$ into terminal $a$. A resistor $R_\mathrm{Th}$ from $a$ to $b$ takes $V/R_\mathrm{Th}$ of it, and the rest, $I$, goes out to the load. That is a current source in parallel with a resistor, and it gives the same line as the Thévenin equivalent (@fig:ckt-norton).

**Norton's theorem** says: a linear network of resistors and ideal sources, seen from two of its terminals, acts on any load as an ideal current source $I_\mathrm{N}$ in parallel with a resistor $R_\mathrm{N}$, with
$$ I_\mathrm{N} = I_\mathrm{sc} , \qquad R_\mathrm{N} = R_\mathrm{Th} = \frac{V_\mathrm{oc}}{I_\mathrm{sc}} . $$ {#eq:ckt-norton}
The pair is the *Norton equivalent* of the network. It needs no new proof: it is the Thévenin line of @der:ckt-thevenin, read with $V$ as the cause and $I$ as the effect. The two equivalents share the resistor, and the source of each is one end of the line, the open-circuit voltage for Thévenin and the short-circuit current for Norton.

::: figure fig:ckt-norton {fig=e2-01-norton width=1}
(a) The Thévenin equivalent of a network: $V_\mathrm{Th}$ in series with $R_\mathrm{Th}$. (b) Its Norton equivalent: a current source $I_\mathrm{N} = V_\mathrm{Th}/R_\mathrm{Th}$ in parallel with $R_\mathrm{N} = R_\mathrm{Th}$. (c) Both give the line $V = V_\mathrm{Th} - R_\mathrm{Th}I$. The Thévenin source is where the line meets the voltage axis, and the Norton source is where it meets the current axis.
:::

The box of @fig:ckt-predict read $\qty{6.0}{V}$ open and had $R_\mathrm{Th} = \qty{0.50}{kΩ}$. Its Norton equivalent is a current source of $\qty{6.0}{V}/\qty{0.50}{kΩ} = \qty{12}{mA}$ in parallel with $\qty{0.50}{kΩ}$. With a load of $\qty{2.0}{kΩ}$ the current of the source splits between two resistors in parallel. Both have the same voltage, so each takes a current in inverse proportion to its resistance, and the load takes the share $R_\mathrm{N}/(R_\mathrm{N} + R_\mathrm{L})$, here $\qty{12}{mA} \times 0.50/2.50 = \qty{2.4}{mA}$, and its voltage is $\qty{2.4}{mA} \times \qty{2.0}{kΩ} = \qty{4.8}{V}$. That is the answer of @ex:ckt-box, as it must be.

## Source transformations

The two equivalents work for one source and one resistor as well as for a large network. A voltage source $V_\mathrm{s}$ in series with a resistor $R$ acts at its two ends like a current source $V_\mathrm{s}/R$ in parallel with the same $R$, and back again. Replacing one by the other is a **source transformation**. It changes nothing that the rest of the circuit can see.

Its use is that each form combines in its own way. Voltage sources in series add, and so do resistors in series. Current sources in parallel add, and resistors in parallel combine by their conductances. So a network can be cut down step by step: turn each branch into the form that combines with its neighbour, combine, and turn the result back when that helps the next step.

::: example ex:ckt-transform (The two-loop network of E1 by source transformations)
*Problem.* The network of @fig:ckt-nodes has a source of $\qty{12}{V}$ behind $\qty{2.0}{Ω}$ and a source of $\qty{6.0}{V}$ behind $\qty{3.0}{Ω}$, both joined from node $a$ to the reference node. A resistor of $\qty{6.0}{Ω}$ joins the same two nodes. Find the voltage of node $a$ by source transformations. Then find the Thévenin equivalent that the resistor of $\qty{6.0}{Ω}$ sees.

*Solution.* Turn each source and its resistor into the Norton form: $\qty{12}{V}/\qty{2.0}{Ω} = \qty{6.0}{A}$ beside $\qty{2.0}{Ω}$, and $\qty{6.0}{V}/\qty{3.0}{Ω} = \qty{2.0}{A}$ beside $\qty{3.0}{Ω}$ (@fig:ckt-transform-chain). Now everything is in parallel between node $a$ and the reference node. The two current sources add to $\qty{8.0}{A}$. The three resistors have the conductances $0.50$, $0.333$ and $\qty{0.167}{S}$, which add to $\qty{1.00}{S}$, so together they are $\qty{1.0}{Ω}$. The current of $\qty{8.0}{A}$ through $\qty{1.0}{Ω}$ gives $V_a = \qty{8.0}{V}$.

For the equivalent seen by the $\qty{6.0}{Ω}$ resistor, leave it out. The rest is $\qty{8.0}{A}$ beside $\qty{2.0}{Ω}$ and $\qty{3.0}{Ω}$ in parallel, which is $\qty{1.2}{Ω}$: a Norton equivalent with $I_\mathrm{N} = \qty{8.0}{A}$ and $R_\mathrm{N} = \qty{1.2}{Ω}$. One more transformation gives the Thévenin form, $V_\mathrm{Th} = \qty{8.0}{A} \times \qty{1.2}{Ω} = \qty{9.6}{V}$ behind $R_\mathrm{Th} = \qty{1.2}{Ω}$.

*Check.* The node equation of @sec:ckt-node-voltages gave $\qty{8.0}{V}$. With the equivalent, the $\qty{6.0}{Ω}$ resistor is the lower half of a divider: $\qty{9.6}{V} \times 6.0/7.2 = \qty{8.0}{V}$ again.
:::

::: figure fig:ckt-transform-chain {fig=e2-01-transform-chain width=1}
The network of @fig:ckt-nodes cut down by source transformations: two sources, each behind a resistor, and $\qty{6.0}{Ω}$ between node $a$ and the reference node. (a) Each source and its resistor in the Norton form, $\qty{6.0}{A}$ beside $\qty{2.0}{Ω}$ and $\qty{2.0}{A}$ beside $\qty{3.0}{Ω}$. (b) The sources in parallel add to $\qty{8.0}{A}$, and the three resistors in parallel make $\qty{1.0}{Ω}$, so node $a$ is at $\qty{8.0}{V}$.
:::

Source transformations are the quick way for a ladder of sources and resistors. A network with bridges and crossings may have no two parts in series or in parallel. For such a network the node method of @sec:ckt-node-voltages is the safe way, and a computer does it the same way for a hundred nodes.

## Same outside, not the same inside

An equivalent is a statement about the terminals. Inside, the two forms can differ greatly, and the Norton form of a battery shows it. The battery of the opening has $\mathcal{E} = \qty{9.40}{V}$ and $r = \qty{4.0}{Ω}$, so its Norton equivalent is a current source of $\qty{2.35}{A}$ beside $\qty{4.0}{Ω}$. On the shelf, with nothing joined, the whole $\qty{2.35}{A}$ of the model flows through its resistor and turns $(\qty{2.35}{A})^2 \times \qty{4.0}{Ω} = \qty{22}{W}$ into heat. A real battery on the shelf stays cold for years. The Thévenin form of the same battery carries no current on the shelf, and that happens to match what is inside a battery. Neither form says anything true about the heat, the chemistry or the charge left inside. They agree with the battery only at its terminals, and only over the range where the line is straight.

## When the current source is the better picture

Any linear source has both forms, so the choice between them is a choice of picture. A source whose voltage hardly changes with the load, as a battery or a charger, has a small $R_\mathrm{Th}$. The Thévenin form says that at once: an ideal voltage source with a little resistance in series. A source whose current hardly changes with the load has a large $R_\mathrm{N}$, and for it the Norton form is the natural one.

A photodiode with a voltage across it in the reverse direction is such a source. Light frees charge carriers inside it, and each one crosses the junction, so the current is set by the light and changes little with the voltage. A small photodiode in a bright room gives a few tens of microamperes. Its Norton equivalent is a current source of that size beside a resistance of many megohms. The current is the same through a load of $\qty{1}{kΩ}$ or of $\qty{10}{kΩ}$, as long as the voltage across the load stays below the voltage that biases the diode. The collector of a transistor in Chapter 4 is another source of this kind: its current is set by the base, and a change of its voltage barely moves it.

The two ideal sources are the ends of this range. An ideal voltage source has $R_\mathrm{Th} = 0$, so it has no Norton form: its short-circuit current would be infinite. An ideal current source has $R_\mathrm{N} \to \infty$, so it has no Thévenin form. Every real source has a finite resistance and so has both forms.

Electronics gives the resistance of an equivalent a name of its own when the source is the output of a stage. The resistance seen looking back into the output, $R_\mathrm{Th}$ or $R_\mathrm{N}$, is the *output resistance* $R_\mathrm{out}$ of the stage. A stage with a small $R_\mathrm{out}$ drives its load like a voltage source, and a stage with a large $R_\mathrm{out}$ drives it like a current source. From Chapter 5 on, every amplifier is described in part by this one number.

::: check chk:ckt-norton
1. A source reads $\qty{3.0}{V}$ open and gives $\qty{15}{mA}$ to a wire across its terminals. Draw its Norton equivalent with its two numbers.
2. Turn a current source of $\qty{4.0}{mA}$ beside $\qty{2.5}{kΩ}$ into the Thévenin form.
3. Two Norton sources, $\qty{1.0}{mA}$ beside $\qty{3.0}{kΩ}$ and $\qty{2.0}{mA}$ beside $\qty{6.0}{kΩ}$, are joined in parallel with the arrows the same way. Find the single Norton source that replaces them, and its voltage with no load.
4. With nothing joined, the Norton equivalent of the battery of the opening turns $\qty{22}{W}$ into heat. Why is the model still right about everything a load can measure?
:::
