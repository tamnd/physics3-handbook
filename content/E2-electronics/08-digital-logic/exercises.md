---
title: Exercises
---

The exercises follow the sections of the chapter. Take the levels of 74HC on $\qty{5.0}{V}$ as $V_\mathrm{IH} = \qty{3.5}{V}$, $V_\mathrm{IL} = \qty{1.5}{V}$, $V_\mathrm{OH} = \qty{4.9}{V}$ and $V_\mathrm{OL} = \qty{0.1}{V}$, as in @ex:dig-margin.

## Ones and zeros

::: exercise exr:dig-sensor {level=1 kind=computation}
A sensor gives a digital output with $V_\mathrm{OH} = \qty{2.9}{V}$ and $V_\mathrm{OL} = \qty{0.4}{V}$ at the least. It drives a 74HC gate on $\qty{5.0}{V}$. (a) Find the two noise margins. (b) What can go wrong, and with which level?
:::

::: exercise exr:dig-pullup {level=1 kind=computation}
The inverter of @fig:dig-inverters (a) has a resistor of $\qty{2.2}{kΩ}$ in place of $\qty{10}{kΩ}$, on $\qty{5.0}{V}$, and drives a load of $\qty{20}{pF}$. (a) Find the power in the resistor while the output is low. (b) After the MOSFET turns off, how long does the output take to pass $V_\mathrm{IH}$? (c) A chip holds 10 000 such gates, and half of them are low at any moment. Find its power.
:::

## Gates

::: exercise exr:dig-de-morgan-three {level=1 kind=derivation}
(a) Use @eq:dig-de-morgan twice to show that $\overline{ABC} = \overline{A} + \overline{B} + \overline{C}$. (b) Show in the same way that $\overline{A + B + C} = \overline{A}\,\overline{B}\,\overline{C}$. (c) Draw a NOR gate of two inputs as an AND gate with bubbles.
:::

::: exercise exr:dig-nor {level=2 kind=derivation}
Build a NOT, an OR and an AND gate from NOR gates of two inputs alone. How many NOR gates does each take? Check the AND with a truth table.
:::

::: exercise exr:dig-simplify {level=2 kind=computation}
A circuit of three inputs gives 1 in the rows $ABC = 011$, 100, 101, 110 and 111, and 0 in the other three. (a) Write its sum of products. (b) Simplify it with the rules of @sec:dig-gates to $Y = A + BC$. (c) Build it from NAND gates of two inputs, with as few as you can.
:::

::: exercise exr:dig-full-adder {level=2 kind=computation}
A full adder adds three digits: $A$, $B$ and a carry $C_\mathrm{in}$ from the column before. It gives a sum $S$ and a carry $C_\mathrm{out}$. (a) Write its truth table. (b) Show that two half adders and an OR gate make it: the first half adder adds $A$ and $B$, the second adds its sum to $C_\mathrm{in}$, and the OR joins the two carries. (c) A chain of four full adders adds 0110 and 0111. Give the carry out of each column and the result.
:::

## Memory

::: exercise exr:dig-nor-latch {level=2 kind=derivation}
Two NOR gates, each feeding one input of the other, make a latch with free inputs $S$ and $R$. (a) Show that a 1 on $S$ sets $Q$ to 1 and a 1 on $R$ resets it to 0. (b) Write its table, as for the latch of NAND gates. Which row is not allowed, and why? (c) Are its inputs active when high or when low?
:::

::: exercise exr:dig-button {level=1 kind=context}
A push button joins a pin to the ground, and a resistor pulls the pin high when the button is open. The pin clocks a counter that counts rising edges. At each press the contact closes 5 times before it stays closed. At each release it opens 3 times before it stays open. (a) How much does the counter add for each press? (b) A ripple counter of four stages starts at 0000. What does it read after 10 presses? (c) A capacitor of $\qty{1}{\mu F}$ from the pin to the ground, with the pull-up of $\qty{10}{kΩ}$, smooths the pin, and a 74HC14 reads it. Why does the counter now add one for each press?
:::

## Counting

::: exercise exr:dig-watch {level=1 kind=computation}
(a) How many stages of division by two turn a crystal of $\qty{32768}{Hz}$ into $\qty{1}{Hz}$? (b) Find the frequency at the output of the tenth stage. (c) Another crystal swings at $\qty{4.194304}{MHz}$. How many stages turn it into $\qty{1}{Hz}$?
:::

::: exercise exr:dig-sync-speed {level=2 kind=computation}
A synchronous counter of eight 74HC74 stages has the chain of AND gates of @fig:dig-sync, with $T_k = T_{k-1}Q_{k-1}$ and $T_1 = Q_0$. Take each gate as $\qty{18}{ns}$, the delay of the flip-flop as $\qty{35}{ns}$, and the set-up time as $\qty{20}{ns}$. (a) Which path from a clock edge to the next is the longest, and how many gates does it pass? (b) Find the highest clock. (c) Gates with many inputs form each $T_k$ in one step. Find the highest clock with them.
:::

::: exercise exr:dig-glitch {level=3 kind=derivation}
A gate watches a ripple counter of four stages for the state 0000. Each stage changes $\qty{20}{ns}$ after its clock edge. (a) Find the states that the outputs pass through at the step from 1111 to 0000. (b) Show that the gate sees a false 0000 at the steps from 1 to 2, from 3 to 4 and from 7 to 8, and at no other step. (c) How long does each false 0000 last?
:::
