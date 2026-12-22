---
title: Capacitors in circuits
---

Take two capacitors and some wire. You can join them in two ways, and one way gives more capacitance than the other. Joined side by side, with each one across the same two points, they are [in parallel]{.idx key="capacitor!in parallel"}. Joined end to end, with nothing else joined to the wire between them, they are [in series]{.idx key="capacitor!in series"} (@fig:cap-series-parallel). In each case one capacitor, the [equivalent capacitor]{.idx key="equivalent capacitance"}, can replace the pair: it takes the same charge from the battery at the same voltage.

::: figure fig:cap-series-parallel {fig=e1-05-series-parallel width=1}
Left: $C_1$ and $C_2$ in parallel across the voltage $V$. Each has the voltage $V$, and the charges add. Right: $C_1$ and $C_2$ in series. The plates inside the dashed box form an isolated conductor with no net charge, so both capacitors carry the same charge $Q$, and the voltages add. Below each circuit is the rule for its equivalent capacitance.
:::

::: derivation der:cap-parallel (Capacitors in parallel)
In parallel, each capacitor has the voltage $V$ of the battery, so $Q_1 = C_1 V$ and $Q_2 = C_2 V$. The battery gives the total charge $Q = Q_1 + Q_2 = (C_1 + C_2)V$. So
$$ C_\text{eq} = C_1 + C_2 + \cdots . $$ {#eq:cap-parallel}
:::

::: lean der:cap-parallel
Lean checks this derivation for any finite number of capacitors and $V \ne 0$: the sum of the charges $C_iV$, divided by $V$, is the sum of the $C_i$, which is @eq:cap-parallel. Lean also checks @der:cap-series for $Q \ne 0$. With the voltages $Q/C_i$, the inverse of $Q/V$ is the sum of the $1/C_i$, which is @eq:cap-series.
:::

::: derivation der:cap-series (Capacitors in series)
In series, the right plate of $C_1$ and the left plate of $C_2$, with the wire between them, form a conductor that is joined to nothing else. It starts with no charge, and charge is conserved, so its two plates carry $-Q$ and $+Q$. Both capacitors carry the same charge $Q$. The potential differences add along the path: $V = V_1 + V_2 = Q/C_1 + Q/C_2$. So
$$ \frac{1}{C_\text{eq}} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots . $$ {#eq:cap-series}
:::

Capacitors in parallel add like the areas of plates side by side: $C_\text{eq}$ is larger than each $C$. Capacitors in series act like a larger gap: $C_\text{eq}$ is smaller than the smallest $C$. In series, the smaller capacitor takes the larger voltage, $V_i = Q/C_i$. Resistors (Chapter 6) follow the opposite rules: they add in series.

::: example ex:cap-network (A network of three capacitors)
In @fig:cap-network, $C_1 = \qty{2.0}{µF}$ and $C_2 = \qty{4.0}{µF}$ are in parallel, and the pair is in series with $C_3 = \qty{3.0}{µF}$ across a battery of \qty{12}{V}. Find the charge and the voltage of each capacitor.

The parallel pair gives $C_{12} = \qty{6.0}{µF}$. In series with $C_3$, $1/C_\text{eq} = 1/(\qty{6.0}{µF}) + 1/(\qty{3.0}{µF})$, so $C_\text{eq} = \qty{2.0}{µF}$. The battery gives $Q = C_\text{eq}V = \qty{24}{µC}$. This charge is on $C_3$ and on the pair: $V_3 = Q/C_3 = \qty{8.0}{V}$ and $V_{12} = Q/C_{12} = \qty{4.0}{V}$, and $\qty{8.0}{V} + \qty{4.0}{V} = \qty{12}{V}$. In the pair, $Q_1 = C_1 V_{12} = \qty{8.0}{µC}$ and $Q_2 = \qty{16}{µC}$, which add to \qty{24}{µC}.
:::

::: figure fig:cap-network {fig=e1-05-network width=1}
The network of @ex:cap-network, reduced in two steps. First the parallel pair $C_1$, $C_2$ becomes $C_{12} = \qty{6.0}{µF}$. Then $C_{12}$ in series with $C_3$ becomes $C_\text{eq} = \qty{2.0}{µF}$.
:::

::: check chk:cap-combinations
1. Find the equivalent capacitance of \qty{3.0}{µF} and \qty{6.0}{µF} in parallel, and in series.
2. Three equal capacitors $C$ are in series. What is the equivalent capacitance?
3. Capacitors of \qty{1.0}{µF} and \qty{2.0}{µF} are in series across \qty{9.0}{V}. Which one has the larger voltage, and how large is it?
4. Why do two capacitors in series carry the same charge, even if they are not equal?
:::
