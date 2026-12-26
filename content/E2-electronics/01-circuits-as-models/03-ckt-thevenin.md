---
title: Thévenin's equivalent
---

The battery of the opening has two numbers, $\mathcal{E}$ and $r$, and two readings found them. A battery is a simple thing inside. But the box of @fig:ckt-predict may hold three batteries and ten resistors, and the output of an amplifier holds far more. This section shows that it does not matter. Seen from two terminals, every linear network acts like one ideal voltage source with one resistor in series, and two numbers say all that it can do to a load.

## One source and one resistor

**Thévenin's theorem** says: a linear network of resistors and ideal sources, seen from two of its terminals, acts on whatever is joined to those terminals as an ideal voltage source $V_\mathrm{Th}$ in series with a resistor $R_\mathrm{Th}$ (@fig:ckt-thevenin-idea). The pair is the *Thévenin equivalent* of the network. "Acts on" is the key: for every load, the current and the voltage at the terminals are the same for the network and for its equivalent. What happens inside the box is another matter.

::: figure fig:ckt-thevenin-idea {fig=e2-01-thevenin-idea width=1}
(a) A linear network of sources and resistors inside a box, seen from its two terminals $a$ and $b$. (b) Its Thévenin equivalent, an ideal voltage source $V_\mathrm{Th}$ in series with $R_\mathrm{Th}$. (c) Both give the same line of terminal voltage against current, $V = V_\mathrm{Th} - R_\mathrm{Th}I$, so no load can tell them apart.
:::

::: derivation der:ckt-thevenin (Why a linear network is one source and one resistor) {lean="none: physics3-lean does not state a network of resistors yet; it is asked for, with the node equations"}
Let the load draw the current $I$ out of terminal $a$ and back into terminal $b$, and let $V$ be the voltage of $a$ above $b$. The network inside feels the load only through this current. So replace the load by an ideal current source of $I$: the network cannot tell the difference, and its voltage $V$ is the same.

Now the network with the current source is a linear circuit, so its voltage $V$ is a sum of parts, one for each source (@sec:ckt-node-voltages). Collect them in two groups. The sources inside the network, with the current source set to zero, give the voltage with nothing drawn from the terminals: the open-circuit voltage, $V_\mathrm{oc}$. The current source by itself, with every source inside set to zero, sees a network of resistors only. It pushes the current $I$ out of $a$, so the voltage of $a$ falls by an amount proportional to $I$; call the ratio $R_\mathrm{Th}$. It is the resistance between the terminals with the sources inside set to zero. The sum of the two groups is
$$ V = V_\mathrm{oc} - R_\mathrm{Th} I . $$ {#eq:ckt-thevenin}
This is the line of an ideal source of $V_\mathrm{Th} = V_\mathrm{oc}$ in series with a resistor $R_\mathrm{Th}$, the load line of @eq:ckt-load-line. Nothing in the steps depended on what the load is, so the result holds for any load, even a lamp or a diode outside the box. Only the inside must be linear.
:::

The result is old. Helmholtz proved it in 1853 for currents in the body and in conductors of any shape [@helmholtz1853], and the French telegraph engineer Léon Thévenin found it again in 1883 for the networks of telegraph lines [@thevenin1883]. The notes of the chapter tell the story.

## Two numbers from two measurements

The two numbers of the equivalent come from two experiments at the terminals. Leave the terminals open, so that $I = 0$: the voltage is the **open-circuit voltage** $V_\mathrm{oc}$, and @eq:ckt-thevenin says that it equals $V_\mathrm{Th}$. Join the terminals with a wire, so that $V = 0$: the current is the **short-circuit current** $I_\mathrm{sc}$, and @eq:ckt-thevenin gives $I_\mathrm{sc} = V_\mathrm{Th}/R_\mathrm{Th}$. Hence
$$ V_\mathrm{Th} = V_\mathrm{oc} , \qquad R_\mathrm{Th} = \frac{V_\mathrm{oc}}{I_\mathrm{sc}} . $$ {#eq:ckt-thevenin-numbers}

There are three ways to find $R_\mathrm{Th}$, and each has its use.

1. From $V_\mathrm{oc}$ and $I_\mathrm{sc}$, by @eq:ckt-thevenin-numbers. This is quick on paper. On a real source it can be dangerous: a wire across a 9 V battery draws more than an ampere, heats the battery and the wire, and changes the same $r$ that you want to find.
2. From the circuit diagram: set every source inside to zero, a voltage source to a wire and a current source to an open circuit, and find the resistance between the terminals by the rules of series and parallel.
3. From two loads: read $V_1$ with a load that takes $I_1$ and $V_2$ with a load that takes $I_2$. Both points lie on the line @eq:ckt-thevenin, so $R_\mathrm{Th} = (V_1 - V_2)/(I_2 - I_1)$, as in @ex:ckt-two-readings. This is the safe way on a real source, and the lab of this chapter uses it.

## The divider as a source

E1 found in @ex:cur-divider that a divider of two resistors of $\qty{10}{kΩ}$ on $\qty{9.0}{V}$ gives $\qty{4.5}{V}$ with no load and only $\qty{3.0}{V}$ with a load of $\qty{10}{kΩ}$. The Thévenin equivalent says why in one line (@fig:ckt-thevenin-divider).

::: figure fig:ckt-thevenin-divider {fig=e2-01-thevenin-divider width=1}
(a) The divider of E1, $\qty{10}{kΩ}$ and $\qty{10}{kΩ}$ on $\qty{9.0}{V}$, with a load $R_\mathrm{L}$. (b) Its Thévenin equivalent, $\qty{4.5}{V}$ in series with $\qty{5.0}{kΩ}$, with the same load. With $R_\mathrm{L} = \qty{10}{kΩ}$ both give $\qty{3.0}{V}$.
:::

::: example ex:ckt-divider-thevenin (The divider of E1 as one source and one resistor)
*Problem.* A divider has $R_1 = \qty{10}{kΩ}$ on top and $R_2 = \qty{10}{kΩ}$ below, across $V_\mathrm{in} = \qty{9.0}{V}$. Find its Thévenin equivalent at the output, in two ways, and its voltage on a load of $R_\mathrm{L} = \qty{10}{kΩ}$.

*Solution.* With no load the output is $V_\mathrm{Th} = V_\mathrm{in}R_2/(R_1 + R_2) = \qty{4.5}{V}$. A wire across the output carries all the current of $R_1$, so $I_\mathrm{sc} = V_\mathrm{in}/R_1 = \qty{0.90}{mA}$, and $R_\mathrm{Th} = V_\mathrm{Th}/I_\mathrm{sc} = \qty{5.0}{kΩ}$. The second way: make the source a wire. Seen from the output, $R_1$ and $R_2$ are then in parallel, and $R_1R_2/(R_1 + R_2) = \qty{5.0}{kΩ}$. With the load, the equivalent is a divider of $R_\mathrm{Th}$ and $R_\mathrm{L}$, and the output is $V_\mathrm{Th}R_\mathrm{L}/(R_\mathrm{Th} + R_\mathrm{L}) = \qty{3.0}{V}$.

*Check.* This is the $\qty{3.0}{V}$ that E1 found by putting $R_2$ and the load in parallel. The equivalent also says at once that the output stays within 1 % of $\qty{4.5}{V}$ only for a load above $99R_\mathrm{Th}$, about $\qty{500}{kΩ}$, as @fig:cur-divider showed.
:::

The equivalent gives the same voltage and current at the output, but not the same power inside. With no load the real divider takes $\qty{0.45}{mA}$ from the battery and turns $\qty{4}{mW}$ into heat; its equivalent with no load carries no current at all. Thévenin's theorem is about the terminals, not about the inside.

## A meter on a large divider

Every voltmeter is a load. E1 found in @ex:cur-voltmeter-load that a meter of $\qty{10}{MΩ}$ across one half of a divider of two resistors of $\qty{1.0}{MΩ}$ reads 5 % low. With the equivalent, the error has a simple form.

::: example ex:ckt-meter-divider (A good meter on a divider of large resistances)
*Problem.* Two resistors, $R_1 = \qty{1.0}{MΩ}$ and $R_2 = \qty{1.0}{MΩ}$, are in series across $V_\mathrm{s} = \qty{10.0}{V}$. A voltmeter of $R_\mathrm{in} = \qty{10}{MΩ}$ reads the voltage across $R_2$. What does it read, and by what fraction is it low?

*Solution.* Seen from the meter, the divider has $V_\mathrm{Th} = V_\mathrm{s}R_2/(R_1 + R_2) = \qty{5.00}{V}$ and $R_\mathrm{Th} = R_1R_2/(R_1 + R_2) = \qty{0.50}{MΩ}$. The meter and $R_\mathrm{Th}$ form a divider, and the meter reads $V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in}) = \qty{4.76}{V}$. It is low by the fraction $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in}) = 0.048$, about 5 %.

*Check.* This is the reading of E1. For a meter much larger than $R_\mathrm{Th}$ the fraction is close to $R_\mathrm{Th}/R_\mathrm{in}$, here $0.05$: the error depends only on the ratio of the two.
:::

So a reading is good when the input resistance of the meter is large next to the Thévenin resistance of what it reads. A multimeter of $\qty{10}{MΩ}$ is a perfect meter for a battery, and a poor one for a divider of megohms. A later section of this chapter returns to the meter and its limits.

## The box of the prediction

Now the box of @fig:ckt-predict. It is linear inside, batteries and resistors, so it has a Thévenin equivalent, and its two readings fix it (@fig:ckt-two-loads).

::: figure fig:ckt-two-loads {fig=e2-01-two-loads width=1 interactive=ckt-thevenin-box}
The box of @fig:ckt-predict on the plot of $V$ against $I$. The two readings, $\qty{6.0}{V}$ open and $\qty{4.0}{V}$ with $\qty{1.0}{kΩ}$, fix the line $V = V_\mathrm{Th} - R_\mathrm{Th}I$ of the box. The thin lines through the origin are the loads of $\qty{1.0}{kΩ}$ and $\qty{2.0}{kΩ}$. The second load crosses the line of the box at $\qty{4.8}{V}$. On the site you can set the load and read its current, voltage and power.
:::

::: example ex:ckt-box (The box of the prediction)
*Problem.* A box reads $V_\mathrm{oc} = \qty{6.0}{V}$ open, and $V_1 = \qty{4.0}{V}$ with the load $R_1 = \qty{1.0}{kΩ}$. (a) Find its Thévenin equivalent. (b) Find its voltage with $R_2 = \qty{2.0}{kΩ}$. (c) Find the largest power that it can give to any resistor.

*Solution.* (a) $V_\mathrm{Th}$ is the open-circuit voltage, $\qty{6.0}{V}$. With the first load the current is $I_1 = V_1/R_1 = \qty{4.0}{mA}$, and @eq:ckt-thevenin gives $R_\mathrm{Th} = (V_\mathrm{oc} - V_1)/I_1 = \qty{0.50}{kΩ}$.

(b) The equivalent and the load form a divider: $V_2 = V_\mathrm{oc}R_2/(R_\mathrm{Th} + R_2) = \qty{4.8}{V}$ (@fig:ckt-two-loads).

(c) By the next subsection, the largest power goes to a load equal to $R_\mathrm{Th}$, and it is $P_\mathrm{max} = V_\mathrm{oc}^2/(4R_\mathrm{Th}) = \qty{18}{mW}$.

*Check.* Doubling the load does not double the voltage, and it does not take it halfway to $\qty{6.0}{V}$ either. The drop across $R_\mathrm{Th}$ goes from $\qty{2.0}{V}$ to $\qty{1.2}{V}$, because the current falls from $\qty{4.0}{mA}$ to $\qty{2.4}{mA}$.
:::

If you guessed $\qty{5.0}{V}$, halfway, or $\qty{8.0}{V}$, twice the resistance and so twice the voltage, the line of @fig:ckt-two-loads shows what each guess assumed. The first takes the voltage as linear in the load resistance, and the second takes the box as a current source. Neither is a model of a box of batteries and resistors.

## The power to a load

E1 found the load that takes the most power from a battery, in @eq:cur-max-power. With Thévenin's theorem, that result holds for any linear network. The load $R_\mathrm{L}$ takes the current $V_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{L})$, so its power is
$$ P = \frac{V_\mathrm{Th}^2 R_\mathrm{L}}{(R_\mathrm{Th} + R_\mathrm{L})^2} . $$ {#eq:ckt-load-power}
It is zero for $R_\mathrm{L} = 0$ and for $R_\mathrm{L} \to \infty$, and the steps of E1 show that it is largest for $R_\mathrm{L} = R_\mathrm{Th}$, where it is $V_\mathrm{Th}^2/(4R_\mathrm{Th})$ (@fig:ckt-power). At that load the voltage is half of $V_\mathrm{Th}$, and in the equivalent as much power heats $R_\mathrm{Th}$ as reaches the load.

::: figure fig:ckt-power {fig=e2-01-power width=1}
The power that the box of @fig:ckt-predict gives to a load $R_\mathrm{L}$, against $R_\mathrm{L}$ on a logarithmic scale (solid). It is largest, $\qty{18}{mW}$, for $R_\mathrm{L} = R_\mathrm{Th} = \qty{0.5}{kΩ}$. The dashed curve is the fraction of the power of the equivalent that reaches the load, $R_\mathrm{L}/(R_\mathrm{Th} + R_\mathrm{L})$, on the right scale: it is one half at the peak.
:::

So the largest power and the best use of energy are not the same thing. A power station and a phone battery are built so that the load is much larger than the resistance of the source, and little is lost inside. The match $R_\mathrm{L} = R_\mathrm{Th}$ is for signals so weak that every bit of power counts, as the signal of an antenna in Chapter 12.

## The bridge seen from its meter

The bridge of @ex:ckt-bridge needed two node equations to find what a meter of $\qty{10}{kΩ}$ reads. Its equivalent does it with one divider.

::: example ex:ckt-bridge-thevenin (The bridge by its Thévenin equivalent)
*Problem.* For the bridge of @ex:ckt-bridge, with $R_1 = \qty{1.000}{kΩ}$, $R_2 = \qty{1.000}{kΩ}$, $R_3 = \qty{1.000}{kΩ}$, $R_4 = \qty{1.010}{kΩ}$ and an open output of $V_\mathrm{Th} = \qty{22.39}{mV}$, find the Thévenin equivalent between $a$ and $b$, and the readings of meters of $R_\mathrm{in} = \qty{10}{kΩ}$ and of $R_\mathrm{in}' = \qty{10}{MΩ}$.

*Solution.* Make the source a wire. The top and the bottom of the bridge are then one node. Seen from $a$, $R_1$ and $R_2$ are in parallel; seen from $b$, $R_3$ and $R_4$ are in parallel; and the meter sees the two pairs in series:
$$ R_\mathrm{Th} = \frac{R_1R_2}{R_1 + R_2} + \frac{R_3R_4}{R_3 + R_4} = \qty{1002.5}{Ω} . $$
The meter of $\qty{10}{kΩ}$ reads $V_\mathrm{Th}R_\mathrm{in}/(R_\mathrm{Th} + R_\mathrm{in}) = \qty{20.35}{mV}$, and the meter of $\qty{10}{MΩ}$ reads $V_\mathrm{Th}R_\mathrm{in}'/(R_\mathrm{Th} + R_\mathrm{in}') = \qty{22.39}{mV}$.

*Check.* The first reading is that of the two node equations of @ex:ckt-bridge. A multimeter of $\qty{10}{MΩ}$ loads the bridge by only 0.01 %, so for it the open output is the reading.
:::

The node method finds everything in a network; the Thévenin equivalent finds what one load sees, and it says at once how the answer changes when the load changes. Electronics uses both, and the rest of this volume moves between them all the time: the output of every stage is a Thévenin equivalent, and the input of the next stage is its load.

::: check chk:ckt-thevenin
1. A network reads $\qty{12.0}{V}$ open, and $\qty{30}{mA}$ flows in a wire across its terminals. Find $V_\mathrm{Th}$ and $R_\mathrm{Th}$, and its voltage on a load of $\qty{200}{Ω}$.
2. A divider has $\qty{2.0}{kΩ}$ on top and $\qty{1.0}{kΩ}$ below, across $\qty{9.0}{V}$. Find its Thévenin equivalent at the output.
3. Why is it a bad idea to find $R_\mathrm{Th}$ of a 9 V battery by joining a wire across it?
4. Which load takes the most power from the divider of question 2, and how much power is it?
:::
