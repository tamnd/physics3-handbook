---
title: Node voltages
---

E1 solved networks with the [[junction-rule|junction rule]] and the [[loop-rule|loop rule]] of Kirchhoff (@eq:cur-junction, @eq:cur-loop-rule). For a network of two loops that is quick. For the networks of electronics, with ten or a hundred parts, it is slow, and it is easy to miss a loop or to write one twice. This section gives the method that circuit simulators use, and that a person can use by hand for a few nodes. It needs one equation for each node, and nothing else.

## The reference node

A *node* is a place where the terminals of two or more parts are joined, with all the wires that join them. A wire has no voltage along it, so the whole of it is at one potential, and a node has one potential. Choose one node and call its potential zero. This is the **reference node**. Every other node then has a *node voltage*, its potential above the reference node. A diagram marks the reference node with the ground symbol of @fig:ckt-nodes, three short lines. The name comes from the earth wire of a house, but in this volume the ground symbol means only "the node we call zero". A battery-powered circuit has no link to the earth at all.

With the reference node chosen, the voltage across any part is the difference of the node voltages at its two ends. A network with $n$ nodes has $n - 1$ node voltages to find. When an ideal voltage source joins a node to the reference node, that node voltage is known at once, and one fewer is left. Most often the reference node is the negative terminal of the main source.

## Conductance

The node equations add currents, so it helps to write Ohm's law with the current on the left. The **conductance** of a resistor is the inverse of its resistance,
$$ G = \frac{1}{R} , \qquad I = GV . $$ {#eq:ckt-conductance}
Its unit is the siemens, $\qty{1}{S} = \qty{1}{A/V}$, the inverse of the ohm. A resistor of $\qty{1}{kΩ}$ has the conductance $\qty{1}{mS}$: a volt across it drives a milliampere. Resistors in parallel have the same voltage, and their currents add, so their conductances add, as resistances do in series (@eq:cur-parallel). In electronics a good set of units for hand work is volts, kilohms, milliamperes and millisiemens. They fit together with no powers of ten.

## One equation for each node

The **node-voltage method** finds every node voltage of a network of resistors and sources in three steps.

1. Choose the reference node, and name the unknown node voltages $V_1$, $V_2$, and so on.
2. For each node with an unknown voltage, write the junction rule: the currents that leave the node through all its parts add up to zero. The current that leaves node $j$ through a resistor $R$ to node $k$ is $(V_j - V_k)/R$, that is, $G(V_j - V_k)$; the current to the reference node is $V_j/R$. A current source that pushes the current $I_\mathrm{s}$ into the node counts as $-I_\mathrm{s}$ on the side of the currents that leave.
3. Solve the equations, one for each unknown.

Then every current follows from Ohm's law. The rule of step 2 does not care which way the current flows in fact. If it flows into the node, its term is negative, and the sum is still zero. E1 used the method once, as a short way through @ex:cur-two-loop. Here it is again, as a method.

::: figure fig:ckt-nodes {fig=e2-01-nodes width=1}
The network of E1, @fig:cur-two-loop, with the node $b$ as the reference node (ground symbol). The only unknown is the node voltage $V$ of node $a$. The node voltages are written beside the nodes, and the arrows give the three currents that the node equation finds: $\qty{2.0}{A}$ in from the left, $\qty{1.33}{A}$ down through the load and $\qty{0.67}{A}$ out to the right, into the source of $\qty{6.0}{V}$.
:::

::: example ex:ckt-two-loop-node (The network of E1 by one node equation)
*Problem.* In @fig:ckt-nodes a source of $\qty{12}{V}$ with $\qty{2.0}{Ω}$ and a source of $\qty{6.0}{V}$ with $\qty{3.0}{Ω}$ feed a load of $\qty{6.0}{Ω}$. Find the voltage of the load and the three currents.

*Solution.* Take the node $b$ as the reference node. The left branch has the node voltage $\qty{12}{V}$ at the top of its source, and the right branch $\qty{6.0}{V}$. Node $a$, with the voltage $V$, is the only unknown. The currents that leave it through the three branches add up to zero:
$$ \frac{V - \qty{12}{V}}{\qty{2.0}{Ω}} + \frac{V}{\qty{6.0}{Ω}} + \frac{V - \qty{6.0}{V}}{\qty{3.0}{Ω}} = 0 . $$
Multiply by $\qty{6.0}{Ω}$: $3V - \qty{36}{V} + V + 2V - \qty{12}{V} = 0$. So $6V$ is $\qty{48}{V}$, and $V = \qty{8.0}{V}$. The current in from the left is $(\qty{12}{V} - V)/\qty{2.0}{Ω} = \qty{2.0}{A}$, the current down through the load is $V/\qty{6.0}{Ω} = \qty{1.33}{A}$, and the current out to the right is $(V - \qty{6.0}{V})/\qty{3.0}{Ω} = \qty{0.67}{A}$.

*Check.* The answer is that of E1, which needed three unknown currents and three equations. The currents in and out of node $a$ balance: $2.0 = 1.33 + 0.67$.
:::

## The matrix of a network

With more than one unknown node, the equations form a linear system. Each equation has the node voltages on the left and the sources on the right, and the whole set is
$$ \mathsf{G}\,\mathbf{V} = \mathbf{I} , $$
where $\mathbf{V}$ is the list of unknown node voltages, $\mathbf{I}$ the list of currents that the sources push into the nodes, and $\mathsf{G}$ the *conductance matrix*. You can write $\mathsf{G}$ by eye, with no algebra:

- the entry $G_{jj}$ on the diagonal is the sum of the conductances of all the resistors joined to node $j$;
- the entry $G_{jk}$ off the diagonal is minus the conductance of the resistor between nodes $j$ and $k$, or zero if there is none;
- the entry $I_j$ is the current that the sources push into node $j$: $I_\mathrm{s}$ for a current source, and $V_\mathrm{s}/R$ for a voltage source $V_\mathrm{s}$ joined to the node through a resistor $R$.

So $\mathsf{G}$ is symmetric, since the resistor between $j$ and $k$ is also the resistor between $k$ and $j$. If each node is joined to the reference node by some path of resistors, the system has exactly one solution: this is Kirchhoff's result that E1 gave in @rem:cur-unique. A simulator such as SPICE writes this matrix for a network of thousands of nodes and solves it in a moment. By hand, two or three nodes are the limit, like the three of the ladder in @fig:ckt-ladder.

::: figure fig:ckt-ladder {fig=e2-01-ladder width=1}
A ladder of resistors of $\qty{1}{kΩ}$ and $\qty{2}{kΩ}$ fed by $\qty{8.0}{V}$, with three unknown nodes, and its conductance matrix in millisiemens. Each node voltage is half the one before it: $\qty{4.0}{V}$, $\qty{2.0}{V}$ and $\qty{1.0}{V}$.
:::

::: example ex:ckt-ladder (A ladder of three nodes)
*Problem.* In @fig:ckt-ladder a source of $\qty{8.0}{V}$ feeds node 1 through $\qty{1}{kΩ}$. Each node has $\qty{2}{kΩ}$ to the reference node, nodes 1 and 2 and nodes 2 and 3 are joined by $\qty{1}{kΩ}$, and node 3 has a second $\qty{2}{kΩ}$ to the reference node. Write the conductance matrix and find the node voltages.

*Solution.* Work in volts, kilohms, milliamperes and millisiemens. Node 1 has $\qty{1}{mS}$ to the source, $\qty{0.5}{mS}$ to the reference node and $\qty{1}{mS}$ to node 2, so $G_{11}$ is $\qty{2.5}{mS}$. Node 2 has the same three, and node 3 has $\qty{1}{mS}$ to node 2 and two of $\qty{0.5}{mS}$ to the reference node, so $\qty{2}{mS}$. The source pushes $\qty{8.0}{V} \times \qty{1}{mS} = \qty{8.0}{mA}$ into node 1. The system is
$$ \begin{pmatrix} 2.5 & -1 & 0 \\ -1 & 2.5 & -1 \\ 0 & -1 & 2 \end{pmatrix} \begin{pmatrix} V_1 \\ V_2 \\ V_3 \end{pmatrix} = \begin{pmatrix} 8 \\ 0 \\ 0 \end{pmatrix} . $$
Multiply each row by $\qty{1}{kΩ}$, so that it is in volts. The last row is $-V_2 + 2V_3 = 0$, so $V_2 = 2V_3$. The second row is $-V_1 + 2.5V_2 - V_3 = 0$, which becomes $-V_1 + 4V_3 = 0$, so $V_1 = 4V_3$. The first row is $2.5V_1 - V_2 - \qty{8}{V} = 0$, which becomes $8V_3 - \qty{8}{V} = 0$. So $V_3 = \qty{1.0}{V}$, $V_2 = \qty{2.0}{V}$ and $V_1 = \qty{4.0}{V}$.

*Check.* Each row with these numbers: $2.5 \times 4 - 2 = 8$, $-4 + 5 - 1 = 0$, $-2 + 2 = 0$. And a faster way: from node 3 to the right the network is $\qty{1}{kΩ}$, from node 2 also, and from node 1 also, so each step is a divider of two equal halves.
:::

The halving in each step is not a trick of the numbers. A ladder of $R$ and $2R$ divides by two at each node, however long it is. Chapter 9 uses it to turn a binary number into a voltage.

## Linear circuits and superposition

Every node equation is a sum of terms, each a conductance times a node voltage or a source. Nothing is squared, and no node voltage multiplies another. A circuit whose equations are of this kind is a **linear circuit**: all its parts are resistors, ideal sources and, in Chapter 2, capacitors and inductors. Its node voltages are then linear in its sources. Double every source, and every voltage and current doubles. And each node voltage is a sum of parts, one for each source, as if that source were the only one. This is the [[superposition-principle|superposition principle]] of E1, @sec:chg-superposition, now for circuits.

To use it, keep one source and set all the others to zero. A voltage source set to zero keeps zero volts across itself whatever the current: it becomes a wire. A current source set to zero keeps zero current: it becomes an open circuit. Solve each simpler circuit, and add the answers (@fig:ckt-superposition).

::: figure fig:ckt-superposition {fig=e2-01-superposition width=1}
Superposition in the network of @fig:ckt-nodes. (a) The source of $\qty{12}{V}$ acting by itself, with the other source made a wire: node $a$ is at $\qty{6.0}{V}$. (b) The source of $\qty{6.0}{V}$ acting by itself: node $a$ is at $\qty{2.0}{V}$. With both sources, node $a$ is at the sum, $\qty{8.0}{V}$.
:::

In @fig:ckt-superposition a, the source of $\qty{12}{V}$ sees $\qty{2.0}{Ω}$ in series with $\qty{3.0}{Ω}$ and $\qty{6.0}{Ω}$ in parallel, which is $\qty{2.0}{Ω}$, so node $a$ gets half of $\qty{12}{V}$. In @fig:ckt-superposition b, the source of $\qty{6.0}{V}$ sees $\qty{3.0}{Ω}$ in series with $\qty{1.5}{Ω}$, and node $a$ gets a third of $\qty{6.0}{V}$. The sum, $\qty{6.0}{V} + \qty{2.0}{V} = \qty{8.0}{V}$, is the answer of @ex:ckt-two-loop-node. The lamp of @sec:ckt-parts-as-models is not linear, and superposition fails for it: half the voltage across the lamp does not give half the current.

## The Wheatstone bridge

Many sensors are resistors whose resistance changes a little with what they sense. A strain gauge glued to a beam changes its resistance by a fraction of a percent when the beam bends; a platinum thermometer changes by 0.39 % for each kelvin. To measure such a change, you could put the sensor in a divider and read its voltage. But a change of 1 % in one arm of a divider of $\qty{9.0}{V}$ moves its output from $\qty{4.500}{V}$ to $\qty{4.522}{V}$: you must read four digits, and a drift of the battery by 1 % hides the change.

The **Wheatstone bridge** solves this with two dividers across the same source and the meter between their outputs (@fig:ckt-bridge). The meter reads the difference
$$ V_\mathrm{out} = V_\mathrm{b} - V_\mathrm{a} = V_\mathrm{s}\left(\frac{R_4}{R_3 + R_4} - \frac{R_2}{R_1 + R_2}\right) . $$ {#eq:ckt-bridge}
When $R_1/R_2 = R_3/R_4$ the two outputs are equal, and the meter reads zero. The bridge is then *balanced*, and the balance does not depend on the voltage of the source at all. Near the balance the output is small, so the meter can use its most sensitive range, and it reads only the change. For four equal arms and a change of the fraction $\delta$ in $R_4$, the output is close to $V_\mathrm{s}\delta/4$.

::: figure fig:ckt-bridge {fig=e2-01-bridge width=1}
(a) A Wheatstone bridge: the dividers $R_1, R_2$ and $R_3, R_4$ across the source $V_\mathrm{s}$, with the meter between their outputs $a$ and $b$. (b) The output against the change of $R_4$ in percent, for $V_\mathrm{s} = \qty{9.0}{V}$ and three arms of $\qty{1.000}{kΩ}$ (solid), and the straight line $V_\mathrm{s}\delta/4$ (dashed). A change of 1 % gives $\qty{22.4}{mV}$.
:::

::: example ex:ckt-bridge (A bridge and a meter that takes a current)
*Problem.* A bridge has $V_\mathrm{s} = \qty{9.0}{V}$, $R_1 = \qty{1.000}{kΩ}$, $R_2 = \qty{1.000}{kΩ}$, $R_3 = \qty{1.000}{kΩ}$, and a sensor $R_4 = \qty{1.010}{kΩ}$. (a) Find the output read by a meter that takes no current. (b) An analog meter on its lowest range has $R_\mathrm{in} = \qty{10}{kΩ}$. Find what it reads.

*Solution.* (a) With no current in the meter, each side is a divider: $V_\mathrm{a} = V_\mathrm{s}R_2/(R_1 + R_2) = \qty{4.500}{V}$ and $V_\mathrm{b} = V_\mathrm{s}R_4/(R_3 + R_4) = \qty{4.522}{V}$. The output is $V_\mathrm{b} - V_\mathrm{a} = \qty{22.4}{mV}$.

(b) The meter joins $a$ and $b$ through $\qty{10}{kΩ}$, so the two dividers are no longer separate. Call the node voltages now $V_\mathrm{a}'$ and $V_\mathrm{b}'$. The junction rule at each node gives
$$ \frac{V_\mathrm{a}' - V_\mathrm{s}}{R_1} + \frac{V_\mathrm{a}'}{R_2} + \frac{V_\mathrm{a}' - V_\mathrm{b}'}{R_\mathrm{in}} = 0 , \qquad \frac{V_\mathrm{b}' - V_\mathrm{s}}{R_3} + \frac{V_\mathrm{b}'}{R_4} + \frac{V_\mathrm{b}' - V_\mathrm{a}'}{R_\mathrm{in}} = 0 . $$
Multiply each by $\qty{1}{kΩ}$: $2.1\,V_\mathrm{a}' - 0.1\,V_\mathrm{b}' - \qty{9}{V} = 0$ and $-0.1\,V_\mathrm{a}' + 2.0901\,V_\mathrm{b}' - \qty{9}{V} = 0$, the rows of the conductance matrix in millisiemens. They give $V_\mathrm{a}' = \qty{4.50102}{V}$ and $V_\mathrm{b}' = \qty{4.52137}{V}$, and the meter reads $V_\mathrm{b}' - V_\mathrm{a}' = \qty{20.35}{mV}$.

*Check.* The meter reads about 9 % low, because it takes a current from the bridge. @sec:ckt-thevenin finds the same number with less work.
:::

::: check chk:ckt-nodes
1. A resistor of $\qty{470}{Ω}$ is in parallel with one of $\qty{2.2}{kΩ}$. Find the conductance of each and of the pair, and the resistance of the pair.
2. A node joins three resistors: $\qty{1}{kΩ}$ to a node at $\qty{5.0}{V}$, $\qty{2}{kΩ}$ to a node at $\qty{2.0}{V}$, and $\qty{2}{kΩ}$ to the reference node. Write its node equation and find its voltage.
3. Write the conductance matrix of the bridge of @ex:ckt-bridge with the meter, in millisiemens. Is it symmetric?
4. In a bridge with four arms of $\qty{350}{Ω}$ on $\qty{5.0}{V}$, one strain gauge changes by 0.10 %. About what does a meter that takes no current read?
:::
