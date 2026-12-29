---
title: Digital logic
---

::: figure fig:dig-opening {fig=e2-08-opening width=1}
A counter of people at a door. (a) A red LED sends a beam across the door to a photodiode. Each person who walks through breaks the beam once, and a Schmitt trigger turns each break into one clean pulse. Four flip-flops count the pulses, and four LEDs show the count as a binary number: here 0110, six people. (b) The pulses of ten people and the four outputs $Q_0$ to $Q_3$. Each output changes at half the rate of the one before it, and together they read 1, 2, 3 and on to 10.
:::

A shop wants to know how many people come in each day. A person at the door with a hand tally could click a button for each visitor. A beam of light across the door does the same work without tiring. Each visitor breaks the beam once, and the circuit adds one to a number.

@fig:dig-opening shows such a counter. The beam falls on a photodiode, and a Schmitt trigger of Chapter 6 turns each break into one clean pulse. Four small circuits called flip-flops count the pulses. Four LEDs show the count, each LED a digit of a binary number. After six visitors they read 0110.

A clock counts the swings of a crystal, and a computer counts the ticks of its own clock. Even the frequency counter in the lab of this chapter counts the cycles of a signal for one second. So the question of this chapter is: how does a circuit count?

The answer has three parts. A circuit must first tell a one from a zero, even when noise rides on the voltage. It must then combine ones and zeros by fixed rules, in gates. Last, it must remember, so that the count stays put between pulses.

The chapter takes them in that order. It starts with the levels that a logic chip reads as one and as zero, and the margins of noise between them. It then builds the gates and shows that one kind of gate can make all the others. Feedback turns two gates into a memory of one bit, the latch, and two latches make a flip-flop. A chain of flip-flops counts. The second half asks how fast it all goes. A ring of five inverters measures the delay of one gate, and a flip-flop divides the result.

The chapter uses the MOSFET as a switch from Chapter 4 and the Schmitt trigger and positive feedback of Chapter 6. The chips are the 74HC family of logic, the family of the 74HC14 of Chapter 6.

## Goals

After this chapter you can:

- read the logic levels of a family from its data sheet, such as 74HC at $\qty{5}{V}$, and find its margins of noise;
- write the truth table of a gate, build any logic function from NAND gates, and simplify it;
- store a bit in a latch and a flip-flop, and say when a D flip-flop takes its input;
- build a counter from flip-flops, in ripple form and in synchronous form;
- explain the propagation delay of a gate, and the set-up and hold times of a flip-flop;
- measure the propagation delay of a gate with a ring oscillator.

## Are you ready?

This chapter uses the MOSFET as a switch, the charging of a capacitor and the Schmitt trigger. Try the questions. If an answer is wrong, read again @sec:trn-mosfet, @sec:sig-time-and-frequency and @sec:fbk-schmitt.

::: check chk:dig-ready
1. A 2N7000 switches a resistor of $\qty{10}{kΩ}$ from $\qty{5.0}{V}$. When it is on, it drops almost nothing. Find the current and the power in the resistor.
2. A resistor of $\qty{10}{kΩ}$ charges a capacitor of $\qty{15}{pF}$ from $\qty{5.0}{V}$. Find the time constant, and the voltage after one time constant.
3. Write 13 as a binary number. What number does 1011 stand for?
4. A Schmitt trigger has thresholds of $\qty{1.6}{V}$ and $\qty{2.5}{V}$. A slow input rises from 0 to $\qty{5}{V}$ and falls back. At what voltages does the output change?
:::

## Predict

::: figure fig:dig-predict {fig=e2-08-predict width=0.8}
A box of NAND gates, each with two inputs. The output of a NAND gate is 0 only when both its inputs are 1. The gate to build is the exclusive OR, whose output is 1 when its two inputs differ. How few NAND gates can make it: 3, 4, 5 or 6?
:::

Before you read on, look at @fig:dig-predict. You have a box full of one kind of gate, the NAND gate. Its output is 0 when both inputs are 1, and 1 otherwise. You want a circuit whose output is 1 when its two inputs differ, the exclusive OR. Can you build it from NAND gates at all? If so, how many do you need? Choose a number, and sketch a circuit if you can. @ex:dig-xor-nand gives the answer.
