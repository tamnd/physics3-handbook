---
title: Memory
---

The gates of the last section have no past. Their output depends on their inputs now, and on nothing that came before. A counter must remember: after the sixth visitor it holds the number six until the seventh arrives. This section builds a memory of one bit from two gates and feedback. Then it makes the memory change only at a chosen moment, the edge of a clock.

## Two inverters in a ring

Join the output of one inverter to the input of a second, and the output of the second back to the input of the first (@fig:dig-bistable a). Nothing drives the ring from outside. What does it do?

::: figure fig:dig-bistable {fig=e2-08-bistable width=1}
(a) Two inverters in a ring: the output $v_2$ of the first is the input of the second, and the output $v_1$ of the second is the input of the first. (b) The transfer curve of each inverter, from the model of @fig:dig-transfer: the first gives $v_2$ from $v_1$, and the second gives $v_1$ from $v_2$, drawn with its axes swapped. The ring must sit on both curves at once. They cross at three points: two stable states, $v_1$ high with $v_2$ low and the reverse, and one unstable point at half the supply.
:::

The ring must satisfy both inverters at once, so its state lies where their transfer curves cross (@fig:dig-bistable b). There are three crossings. Suppose $v_1$ is high. Then $v_2$ is low, which holds $v_1$ high: the state keeps itself. The mirror state, $v_1$ low and $v_2$ high, keeps itself too. The middle crossing, with both at half the supply, is a balance on a knife edge. A small push up on $v_1$ pushes $v_2$ down by many times as much, and that pushes $v_1$ further up. This is the positive feedback of @sec:fbk-stability. The ring runs to one of the outer states and stays there.

A circuit with two stable states is bistable. It holds one bit for as long as it has power, with no help from outside. But the ring has no input, so we cannot choose its bit. The next step adds one.

## The SR latch

Replace each inverter by a NAND gate, and use the second input of each gate as a control (@fig:dig-latch a). With its free input at 1, a NAND gate is an inverter, so the ring holds its bit as before. Pull the free input of the upper gate to 0, and that gate gives 1 whatever its other input is. Its output $Q$ goes high, the lower gate turns $\overline{Q}$ low, and the ring now holds $Q = 1$ even after the input returns to 1. The input sets the latch. A 0 on the lower input resets it, to $Q = 0$.

::: definition def:dig-latch (Latch)
A **latch** is a bistable circuit with inputs that choose its state. It holds the state, its stored bit, until an input changes it.
:::

The inputs act when they are low, so they are named $\overline{S}$ for set and $\overline{R}$ for reset. The table sums up the latch:

| $\overline{S}$ | $\overline{R}$ | $Q$ | $\overline{Q}$ | |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 0 | set |
| 1 | 0 | 0 | 1 | reset |
| 1 | 1 | as before | as before | hold |
| 0 | 0 | 1 | 1 | not allowed |

The last row breaks the rule that the two outputs are opposites. Worse, if both inputs return to 1 at the same moment, the two gates race, and the final state depends on which gate is faster. A design must never let both inputs be low at once.

::: figure fig:dig-latch {fig=e2-08-latch width=1}
(a) The SR latch: two NAND gates, each feeding one input of the other. The free inputs $\overline{S}$ and $\overline{R}$ act when low. (b) A latch that removes the bounce of a switch. The common contact of a changeover switch is at the ground, and a resistor of $\qty{10}{kΩ}$ pulls each throw up to $\qty{5}{V}$. (c) The switch is thrown from $\overline{R}$ to $\overline{S}$ at $t = 0$. The contact at $\overline{S}$ bounces for about a millisecond, but the first touch sets the latch, and $Q$ rises once. The bounces are drawn, not measured.
:::

## A use: a switch without bounce

A switch looks like a clean way to make a pulse, but it is not. When metal contacts close, they bounce apart and together several times before they settle. The bouncing often lasts a millisecond or more. To a person that is one press. To a 74HC74, which can follow pulses of a few tens of nanoseconds, it is a burst of presses, and a counter would count each one.

The latch cures it (@fig:dig-latch b). The common contact of a changeover switch sits at the ground. Each throw goes to one input of the latch, with a resistor that pulls it high when the contact is away. Throw the switch from $\overline{R}$ to $\overline{S}$. The input $\overline{R}$ goes high, and the latch holds. The first touch at $\overline{S}$ sets the latch. Each bounce lifts $\overline{S}$ back to 1, but a 1 only holds, so $Q$ stays high (@fig:dig-latch c). The contact never bounces back as far as $\overline{R}$, so nothing resets the latch until the switch is thrown back.

## Latches with a gate

A latch that follows its inputs at every moment is often too eager. A counter wants each stage to change only at a chosen moment, after its inputs have settled. The first step is a latch with an enable input $E$. Two more NAND gates feed the SR latch, with $\overline{S} = \overline{D \cdot E}$ and $\overline{R} = \overline{\overline{D} \cdot E}$ (@fig:dig-flipflop a). While $E = 0$, both are 1, and the latch holds. While $E = 1$, $\overline{S} = \overline{D}$ and $\overline{R} = D$, so the latch sets when $D = 1$ and resets when $D = 0$. The output follows the input $D$, as if the latch were a wire. This is the gated D latch. It is transparent while $E$ is high, and it holds the last value of $D$ when $E$ falls. Note that the two inputs of the SR latch are never both low, so the forbidden row cannot occur.

::: figure fig:dig-flipflop {fig=e2-08-flipflop width=1}
(a) The gated D latch: two NAND gates and an inverter in front of an SR latch. While $E$ is high, $Q$ follows $D$; while $E$ is low, $Q$ holds. (b) The edge-triggered D flip-flop: two gated latches in a row, the master and the slave. The clock enables the slave directly and the master through an inverter. (c) The symbol of the D flip-flop. The small triangle marks the clock input, which acts on the rising edge.
:::

Why is a transparent latch not enough for a counter? Feed the inverted output of a latch back to its own input, to make it toggle. While $E$ is high, the output inverts, which changes the input, which inverts the output again. The latch oscillates for as long as $E$ stays high, as fast as its gates allow. The count is lost.

## The D flip-flop

The cure is two latches in a row, enabled in turn (@fig:dig-flipflop b). While the clock is low, the first latch, the master, follows $D$, and the second, the slave, holds. When the clock rises, the master closes on the value that $D$ has at that instant. At the same moment the slave opens and passes that value to the output. While the clock stays high, the master holds, so nothing that $D$ does can reach $Q$. When the clock falls, the slave closes on the same value. At no moment is there an open path from $D$ to $Q$.

::: definition def:dig-flip-flop (Flip-flop)
A **flip-flop** is a bistable circuit that changes its state only at an edge of a clock signal. A D flip-flop that acts on the rising edge copies its input $D$ to its output $Q$ at each rising edge, and holds $Q$ at all other times.
:::

@fig:dig-dff-timing compares the latch and the flip-flop with the same clock and the same input. The latch passes every change of $D$ while the clock is high, including a short pulse. The flip-flop looks at $D$ only at the rising edges.

::: figure fig:dig-dff-timing {fig=e2-08-dff-timing width=1}
The same clock and the same input $D$ for a gated D latch, with the clock as its enable, and for a D flip-flop. The latch follows $D$ while the clock is high, short pulse and all. The flip-flop changes only at the rising edges, marked by the dotted lines, and takes the value that $D$ has there. The delays of the gates are left out.
:::

The 74HC74 holds two D flip-flops that act on the rising edge [@ti2021sn74hc74]. Each also has two inputs that act at once, without the clock: a low $\overline{\mathrm{PRE}}$ sets $Q$ to 1, and a low $\overline{\mathrm{CLR}}$ clears it to 0. They are the set and reset of the SR latch inside. A real flip-flop needs a little time to look at its input. At $\qty{4.5}{V}$ and $\qty{25}{°C}$ the data sheet asks that $D$ be steady for $\qty{20}{ns}$ before the rising edge, and that the clock stay high and low for at least $\qty{16}{ns}$ each. It promises a clock of at least $\qty{31}{MHz}$. The output follows the edge after about $\qty{20}{ns}$, and after at most $\qty{35}{ns}$. The second half of the chapter measures such delays.

::: check chk:dig-memory
1. An SR latch of NAND gates has $Q = 0$. Its inputs go through the steps $(\overline{S}, \overline{R}) = (1, 1)$, $(0, 1)$, $(1, 1)$, $(1, 0)$, $(1, 1)$. Give $Q$ after each step.
2. A gated D latch and a D flip-flop share a clock that is high from 0 to $\qty{5}{\mu s}$ and low from 5 to $\qty{10}{\mu s}$. The input $D$ is 1 from 1 to $\qty{7}{\mu s}$ and 0 at all other times. Both outputs are 0 at $t = 0$. What do they show at $t = \qty{3}{\mu s}$ and at $t = \qty{9}{\mu s}$?
3. Why can a switch of one throw, with one contact and one resistor, not be cleaned by a latch in the same way?
:::
