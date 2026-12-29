---
title: Counting
---

A flip-flop holds one bit and changes it only at a clock edge. That is all a counter needs. This section makes a flip-flop divide a frequency by two, chains four of them into a counter, and asks what goes wrong when the stages do not change together.

## Divide by two

Join the inverted output $\overline{Q}$ of a D flip-flop to its own input $D$ (@fig:dig-toggle a). At each rising edge, the flip-flop copies $D = \overline{Q}$ to $Q$, so $Q$ takes the opposite of its old value. It toggles. Two rising edges of the clock make one full cycle of $Q$, so $Q$ is a square wave at half the clock frequency.

::: figure fig:dig-toggle {fig=e2-08-toggle width=1}
(a) A D flip-flop with its inverted output $\overline{Q}$ joined to its input $D$. (b) A clock of $\qty{1}{MHz}$ that is high for a quarter of each period, and the output $Q$. $Q$ changes at each rising edge of the clock, so it is a square wave of $\qty{500}{kHz}$, high for exactly half of each period.
:::

The transparent latch failed at this, as the last section showed. The flip-flop succeeds because its input changes only after the edge. The new $\overline{Q}$ reaches $D$ some $\qty{20}{ns}$ after the edge, when the master latch has already closed. The 74HC74 needs no hold time, so the change cannot spoil the edge that caused it.

The output has a bonus. It is high for exactly half of each period, whatever the shape of the clock, since each half lasts from one rising edge to the next. A clock that is high for a quarter of the time, as in @fig:dig-toggle (b), still gives a $Q$ that is high for half.

## The ripple counter

What does a second flip-flop, clocked by the first, do? It divides by two again, and a chain of $n$ such stages divides by $2^n$. Read the outputs together, and the chain counts. @fig:dig-ripple (a) joins four toggling flip-flops. The first takes the input pulses as its clock. Each of the others takes its clock from $\overline{Q}$ of the stage before.

::: figure fig:dig-ripple {fig=e2-08-ripple width=1 interactive=dig-counter}
(a) A ripple counter of four D flip-flops, each joined to divide by two. The pulses to count clock the first stage, and $\overline{Q}$ of each stage clocks the next. (b) Sixteen pulses and the four outputs. $Q_0$ changes at each rising edge of the pulses, and each later output changes when the one before it falls. Read as the binary number $Q_3Q_2Q_1Q_0$, the outputs count from 0 to 15 and start again at 0. The delays are left out.
:::

Why from $\overline{Q}$ and not from $Q$? A flip-flop of the 74HC74 acts on a rising edge. $\overline{Q}_0$ rises when $Q_0$ falls from 1 to 0. In a binary count that is the moment of a carry: the digit $Q_0$ goes from 1 back to 0 and adds one to the next digit. So $Q_1$ toggles at each carry from $Q_0$, $Q_2$ at each carry from $Q_1$, and so on. @fig:dig-ripple (b) shows the count from 0000 to 1111, after which it wraps to 0000.

::: definition def:dig-counter (Counter)
A **counter** is a chain of flip-flops whose outputs step through a fixed sequence of states, one step for each clock pulse. A binary counter of $n$ flip-flops steps from 0 to $2^n - 1$ and then starts again at 0.
:::

Each output is also a divided clock. With pulses at $f$, the output $Q_k$ is a square wave at $f/2^{k+1}$. A quartz watch uses this. Its crystal swings at $\qty{32768}{Hz}$, which is $2^{15}$ hertz. A chain of 15 flip-flops turns it into one pulse each second, which moves the hand. The choice of that odd frequency is a choice of a power of two.

A counter can also measure a frequency. Let a signal clock the counter for exactly one second, then stop it and read the count. The count is the frequency in hertz. The lab of this chapter does this with the counter inside a microcontroller board.

## The ripple takes time

Each flip-flop changes its output a short time after its clock edge, about $\qty{20}{ns}$ for the 74HC74 at $\qty{4.5}{V}$. In a ripple counter each stage waits for the stage before it. A change that runs through all four stages takes four delays, and on the way the outputs show numbers that the count never meant.

::: example ex:dig-ripple (The ripple from 7 to 8)
*Problem.* A ripple counter of four 74HC74 stages on $\qty{4.5}{V}$ stands at 0111, seven. Each stage changes its output $\qty{20}{ns}$ after its clock edge. Find the states that the outputs pass through after the next pulse, and when the count reads 8. How long can it take in the worst case?

*Solution.* The pulse rises at $t = 0$. $Q_0$ falls from 1 to 0 at $\qty{20}{ns}$, and the outputs read 0110, six. That fall clocks the second stage, so $Q_1$ falls at $\qty{40}{ns}$: 0100, four. Then $Q_2$ falls at $\qty{60}{ns}$: 0000, zero. Last, $Q_3$ rises at $\qty{80}{ns}$, and the count reads 1000, eight. The worst case of the data sheet is $\qty{35}{ns}$ a stage, so the count may take $4 \times \qty{35}{ns} = \qty{140}{ns}$ to settle.

*Check.* Each step changes one bit, from the lowest up, as the carry runs from digit to digit. The count passes through 6, 4 and 0 for $\qty{20}{ns}$ each, as @fig:dig-ripple-delay shows.
:::

::: figure fig:dig-ripple-delay {fig=e2-08-ripple-delay width=1}
The step of a ripple counter from 0111 to 1000, with a delay of $\qty{20}{ns}$ a stage as in @ex:dig-ripple. The pulse rises at $t = 0$. $Q_0$, $Q_1$ and $Q_2$ fall one after another, and $Q_3$ rises at $\qty{80}{ns}$. Below, the number that the outputs show: 7, then 6, 4 and 0 for $\qty{20}{ns}$ each, then 8.
:::

Does a false number for $\qty{20}{ns}$ matter? For four LEDs, no: an eye cannot see it. For a circuit that acts on the count, yes. A gate that watches for 0000, say to sound an alarm when a store of parts runs out, sees a 0 for $\qty{20}{ns}$ at every step from 7 to 8. Such a short false pulse is a glitch, and a fast flip-flop that it reaches will act on it. A ripple counter is also slow to read: the count is right only once the longest ripple has died out.

## The synchronous counter

The cure is to clock every stage at once. In a synchronous counter all flip-flops share the pulses as their clock (@fig:dig-sync). Gates in front of each stage decide whether it toggles. In a binary count, a digit changes when all the digits below it are 1: from 0111 to 1000, every digit changes, since the lower three are all 1. So stage $k$ must toggle when $Q_0Q_1 \cdots Q_{k-1} = 1$. An AND gate forms that product, and an XOR gate feeds the flip-flop with $D_k = Q_k \oplus (Q_0 \cdots Q_{k-1})$. Where the product is 1, the XOR inverts $Q_k$, and the stage toggles. Where it is 0, the stage copies its own output and holds.

::: figure fig:dig-sync {fig=e2-08-sync width=1}
A synchronous counter of four D flip-flops. All four share the clock. The first toggles at each pulse, with $D_0 = \overline{Q}_0$. Each later stage has an XOR gate at its input, $D_k = Q_k \oplus T_k$, where $T_k = Q_0Q_1 \cdots Q_{k-1}$ comes from a chain of AND gates. All outputs change one delay after the same edge.
:::

Now all outputs change about one delay after the same edge. The count from 7 to 8 is clean, apart from the small spread of delay between one flip-flop and the next. The price is the gates, and a limit on the speed. Before the next edge, the new outputs must pass through the AND chain and the XOR and be steady for the set-up time of $\qty{20}{ns}$. If that path holds three gates of at most $\qty{18}{ns}$ each, the limit of a NAND gate of the 74HC00, the period must be at least $\qty{35}{ns} + 3 \times \qty{18}{ns} + \qty{20}{ns} = \qty{109}{ns}$, so the clock can run up to about $\qty{9}{MHz}$. The faster ripple counter has no such path, which is why it still divides the highest frequencies.

## Counting to ten

People count in tens. A decade counter steps from 0000 to 1001, nine, and then back to 0000. A ripple counter can be cut short. A NAND gate watches for 1010, ten, which is the first state with both $Q_3$ and $Q_1$ at 1. Its output clears all four flip-flops through their $\overline{\mathrm{CLR}}$ inputs. The state 1010 then lasts only a few tens of nanoseconds, a glitch of its own. A synchronous decade counter is cleaner: its gates load 0000 at the edge after 1001, and no false state appears.

A chain of decade counters gives the digits of a number in base ten, one chain for the units, one for the tens, and so on. That is how a frequency counter shows its reading.

::: check chk:dig-counters
1. A ripple counter of four stages starts at 0000. What does it read after 37 pulses?
2. The pulses come at $\qty{1}{MHz}$. Find the frequency of each of the four outputs.
3. In a synchronous counter of eight stages, which stages toggle at the step from 01011111 to 01100000?
:::
