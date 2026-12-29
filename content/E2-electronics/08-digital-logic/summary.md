---
title: Summary
---

- A digital circuit reads each voltage as 1 or 0. Each gate restores the levels, so noise below the margin does not pass from one stage to the next. Positive logic takes high as 1.
- A logic family states its levels: inputs read 1 above $V_\mathrm{IH}$ and 0 below $V_\mathrm{IL}$; outputs give more than $V_\mathrm{OH}$ for 1 and less than $V_\mathrm{OL}$ for 0. Between $V_\mathrm{IL}$ and $V_\mathrm{IH}$ nothing is promised.
- The noise margins are $\mathit{NM}_\mathrm{H} = V_\mathrm{OH} - V_\mathrm{IH}$ and $\mathit{NM}_\mathrm{L} = V_\mathrm{IL} - V_\mathrm{OL}$. For 74HC at $\qty{5}{V}$ with light loads both are $\qty{1.4}{V}$; at $\qty{4.5}{V}$ with $\qty{4}{mA}$ they are $\qty{0.83}{V}$ and $\qty{1.09}{V}$.
- A MOSFET with a pull-up resistor is an inverter, but it wastes power at a low output and rises slowly. The CMOS inverter, a p-channel and an n-channel MOSFET, has one transistor off in each state and takes current only while it switches.
- The transfer curve of an inverter is flat at both ends and steep in the middle. The steep middle is a large gain that snaps each change to full size; a slow input that lingers there chatters.
- A gate gives a fixed function of its inputs, listed in a truth table of $2^n$ rows. NOT gives $\overline{A}$, AND gives $AB$, OR gives $A + B$; NAND and NOR are AND and OR followed by NOT, and XOR is 1 when its inputs differ.
- De Morgan's laws, $\overline{AB} = \overline{A} + \overline{B}$ and $\overline{A + B} = \overline{A}\,\overline{B}$, let a bubble slide through a gate and turn AND into OR.
- Any truth table is a sum of products, one product for each row that gives 1. NAND by itself makes NOT, AND and OR, so it makes any function. XOR takes four NAND gates. The rules of the algebra shorten a sum of products, as $AB + BC + CA$ for a vote of three.
- A half adder is an XOR for the sum and an AND for the carry. Unused inputs of CMOS must be tied high or low.
- Two inverters in a ring have two stable states and one unstable one: a bistable that holds a bit. Two NAND gates with free inputs $\overline{S}$ and $\overline{R}$ make the SR latch, which can be set, reset or left to hold; both inputs low at once is not allowed. A latch removes the bounce of a changeover switch.
- A gated D latch follows $D$ while its enable is high and holds when it falls. Two of them, master and slave, make the edge-triggered D flip-flop, which copies $D$ to $Q$ only at the rising edge of its clock. The 74HC74 needs $D$ steady for $\qty{20}{ns}$ before the edge and gives $Q$ about $\qty{20}{ns}$ after it.
- A D flip-flop with $\overline{Q}$ joined to $D$ divides by two and gives an output high for exactly half of each period. A chain of $n$ such stages, each clocked by $\overline{Q}$ of the one before, is a ripple counter from 0 to $2^n - 1$; its output $Q_k$ is at $f/2^{k+1}$.
- In a ripple counter the delays add, so the outputs pass through false states, such as 6, 4 and 0 between 7 and 8, and a decoder sees glitches. A synchronous counter clocks all stages at once and toggles stage $k$ when all lower bits are 1. A decade counter steps from 0 to 9.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_\mathrm{CC}$ | the supply voltage of a logic chip | @sec:dig-levels |
| $V_\mathrm{IH}$ | the lowest input voltage that a gate reads as 1 | @sec:dig-levels |
| $V_\mathrm{IL}$ | the highest input voltage that a gate reads as 0 | @sec:dig-levels |
| $V_\mathrm{OH}$ | the lowest output voltage of a gate that gives 1 | @sec:dig-levels |
| $V_\mathrm{OL}$ | the highest output voltage of a gate that gives 0 | @sec:dig-levels |
| $\mathit{NM}_\mathrm{H}$, $\mathit{NM}_\mathrm{L}$ | the noise margins of the high and the low level | @sec:dig-levels |
| $\overline{A}$ | NOT $A$ | @sec:dig-gates |
| $AB$, $A + B$ | $A$ AND $B$; $A$ OR $B$ | @sec:dig-gates |
| $A \oplus B$ | $A$ XOR $B$ | @sec:dig-gates |
| $\overline{S}$, $\overline{R}$ | the set and reset inputs of a latch, active when low | @sec:dig-memory |
| $D$, $Q$ | the input and the output of a D latch or flip-flop | @sec:dig-memory |
