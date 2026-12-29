---
title: Misconceptions
---

Four wrong ideas about op-amps are common. Each one below comes with the evidence against it.

::: misconception mis:opa-joined (The two inputs of an op-amp are joined)
The first golden rule says that the inputs sit at the same voltage, and that is easy to read as a wire between them. But a wire would carry current, and the second rule says that no current flows into the inputs. The inputs of an MCP6002 take about $\qty{1}{pA}$ each (@sec:opa-ideal). The equal voltages are made by the output, which moves until the feedback brings the inverting input to the other one. Take the feedback away and the two inputs can differ by volts, as in a comparator (@fig:opa-open-loop). The virtual ground of the inverting amplifier is virtual for the same reason. It carries the current of $R_\mathrm{in}$ on to $R_\mathrm{f}$, not into the ground (@sec:opa-amplifiers).
:::

::: misconception mis:opa-any-voltage (The output of an op-amp can reach any voltage)
The output comes from the supply, so it can never go beyond it. The MCP6002 on $\qty{5}{V}$ stops $\qty{25}{mV}$ from each supply, and the OPA2134 stops $\qty{0.5}{V}$ and $\qty{1.2}{V}$ short (@fig:opa-ranges, @sec:opa-real). An amplifier of gain 11 with $\qty{0.5}{V}$ at its input asks for $\qty{5.5}{V}$ and stops at $\qty{4.975}{V}$. An integrator with no $R_\mathrm{p}$ runs to a supply in less than a second, driven by its offset (@sec:opa-integrator). The output also cannot move faster than the slew rate, $\qty{0.6}{V/µs}$ (@fig:opa-slew).
:::

::: misconception mis:opa-rules-always (The golden rules hold for any op-amp circuit)
The rules come from the loop of @eq:opa-loop, and they need two things: negative feedback, and an output inside its range. With no feedback, or with positive feedback, the output sits at a supply. The inputs then differ by as much as the circuit puts on them (@sec:opa-ideal). When the output is stuck at a supply, the loop is open, and the inputs part too. In @lab:opa-integrator without $R_\mathrm{p}$, the output reaches a supply within seconds. From then on the inverting input no longer follows $V_\mathrm{ref}$. Before using the rules, check that the feedback goes to the inverting input and that the output it asks for fits.
:::

::: misconception mis:opa-more-gain (A higher gain is always better)
A larger closed-loop gain costs bandwidth, one for one. With the MCP6002 a gain of 100 reaches only $\qty{10}{kHz}$, and it falls to 44.7 at $\qty{20}{kHz}$ (@ex:opa-gbw). It also multiplies the offset: $\qty{4.5}{mV}$ becomes $\qty{0.45}{V}$ at the output (@sec:opa-real). Two stages of 10 do better than one of 100. A larger open-loop gain is better only up to a point. The closed-loop gain of @ex:opa-sixteen changed by $0.04$ % between the least and the typical chip. A gain set by two resistors of 1 % is no better than 1 % whatever the chip.
:::
