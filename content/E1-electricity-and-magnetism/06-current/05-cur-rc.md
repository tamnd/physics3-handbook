---
title: Charging and discharging a capacitor
---

Pull the plug of a laptop charger, and its small light often glows on for some seconds and then fades. No source feeds it now. A capacitor inside still holds charge, and gives it up through the rest of the circuit. So far each current was steady, but this one dies away. A steady current cannot flow through a capacitor, because its insulator lets no charge through. But while the capacitor charges, a current flows in the wires: charge goes onto one plate and leaves the other. This current too starts large and dies away. How fast does it fall, and where does the energy go? Chapter 5 said that the battery gives twice the energy that the capacitor stores (@sec:cap-energy). This section shows where the other half goes.

## Charging

In @fig:cur-rc-circuit the switch joins a capacitor $C$ and a resistor $R$ in series to a source of emf $\mathcal{E}$. This $R$ can be a separate part, the internal resistance of the source, the wires, or all three together. At $t = 0$ the capacitor has no charge and the switch closes.

::: figure fig:cur-rc-circuit {fig=e1-06-rc-circuit width=1 interactive=rc}
A source $\mathcal{E}$, a resistor $R$ and a capacitor $C$. With the switch at $a$, the source charges the capacitor through $R$. With the switch at $b$, the source is out of the circuit and the capacitor discharges through $R$. The current $I$ is positive in the direction of the arrow, and $Q$ is the charge on the upper plate.
:::

::: derivation der:cur-rc-charge (The charge of a capacitor through a resistor) {lean="none: physics3-lean does not state the solution of the RC equation yet; it is asked for"}
Let $Q$ be the charge on the capacitor at the time $t$ and $I = \mathrm{d}Q/\mathrm{d}t$ the current. The capacitor has the voltage $Q/C$ (@eq:cap-capacitance). Walk round the loop with the switch at $a$. The loop rule @eq:cur-loop-rule gives, at each instant,
$$ \mathcal{E} = IR + \frac{Q}{C} , \qquad\text{so}\qquad \frac{\mathrm{d}Q}{\mathrm{d}t} = \frac{C\mathcal{E} - Q}{RC} . $$ {#eq:cur-rc-equation}
Put $Q' = C\mathcal{E} - Q$. Then $\mathrm{d}Q'/\mathrm{d}t = -Q'/RC$, whose solution is $Q' = Q'_0\,e^{-t/RC}$, as you can check by taking the derivative. At $t = 0$, $Q = 0$, so $Q'_0 = C\mathcal{E}$. So
$$ Q = C\mathcal{E}\left(1 - e^{-t/RC}\right) , \qquad V_C = \mathcal{E}\left(1 - e^{-t/RC}\right) , \qquad I = \frac{\mathcal{E}}{R}\,e^{-t/RC} , $$ {#eq:cur-rc-charge}
where $V_C = Q/C$ is the voltage of the capacitor.
:::

At the start the capacitor has no voltage, so the full emf is across $R$, and the current is $\mathcal{E}/R$, as if the capacitor were a wire. As the charge grows, the voltage of the capacitor opposes the source, and the current falls. At the end the capacitor has the full emf, and no current flows, as if it were a gap in the circuit.

The product $RC$ is the **time constant** of the circuit. Its unit is $\qty{1}{Ω} \times \qty{1}{F} = \qty{1}{(V/A)(C/V)} = \qty{1}{C/A} = \qty{1}{s}$. In one time constant the capacitor reaches $1 - 1/e = 63.2\,\%$ of its final voltage. It reaches 90 % at $t = RC\ln 10 = 2.30\,RC$ and 99 % at $t = RC\ln 100 = 4.61\,RC$. It never reaches 100 %, but after $5RC$ the difference is less than 1 %, and in practice the charge is complete. In the loop rule we used the same current at all points of the loop at each instant. This holds when the time constant is much longer than the time that light takes to cross the circuit, a few nanoseconds for a circuit on a table.

::: figure fig:cur-rc-charge {fig=e1-06-rc-charge width=1}
The charge of a capacitor of $\qty{100}{\mu F}$ through $\qty{10}{kΩ}$ from a source of $\qty{5}{V}$, so $RC = \qty{1}{s}$. (a) The voltage $V_C$ of the capacitor. The line is @eq:cur-rc-charge, and the dots are the steps of @sim:cur-rc. The voltage reaches $\qty{3.16}{V}$, 63.2 % of $\qty{5}{V}$, at $t = RC$, 90 % at $2.30\,RC$ and 99 % at $4.61\,RC$. (b) The current starts at $\mathcal{E}/R = \qty{0.50}{mA}$ and falls by the factor $e$ in each time constant.
:::

## Discharging

Now move the switch to $b$ in @fig:cur-rc-circuit. The source is out of the loop, and the capacitor, with the charge $Q_0$ and the voltage $V_0 = Q_0/C$, drives a current through $R$.

::: derivation der:cur-rc-discharge (The discharge of a capacitor through a resistor) {lean="none: physics3-lean does not state the solution of the RC equation yet; it is asked for"}
With the switch at $b$, the loop rule gives $0 = IR + Q/C$, with $I = \mathrm{d}Q/\mathrm{d}t$. So $\mathrm{d}Q/\mathrm{d}t = -Q/RC$, and
$$ Q = Q_0\,e^{-t/RC} , \qquad V_C = V_0\,e^{-t/RC} , \qquad I = -\frac{V_0}{R}\,e^{-t/RC} . $$ {#eq:cur-rc-discharge}
The current is negative: it flows round the loop against the arrow of @fig:cur-rc-circuit, out of the positive plate and through $R$ to the negative plate.
:::

In each time constant the voltage falls by the factor $e$, to 36.8 % of its value at the start of that time constant. The logarithm of the voltage falls on a straight line, $\ln V_C = \ln V_0 - t/RC$. So a plot of $\ln V_C$ against $t$ gives the time constant from its slope $-1/RC$. The lab of the next section uses this. A capacitor discharges by the same law as a radioactive sample decays, and the time constant takes the place of the mean life.

::: estimate est:cur-flash (The flash of a camera)
A flash for a camera charges a capacitor of about $\qty{120}{\mu F}$ to about $\qty{330}{V}$, and discharges it through a tube of xenon gas. The light lasts about $\qty{1}{ms}$. Estimate the energy, the resistance of the tube and the largest power.

The energy is $\frac12 CV^2 = \frac12 \times \qty{120e-6}{F} \times (\qty{330}{V})^2 \approx \qty{6.5}{J}$ (@eq:cap-energy). If the lit tube acts like a resistor, the discharge lasts a few time constants, so $RC$ is a fraction of a millisecond. Take $RC \approx \qty{0.5}{ms}$; then $R \approx \qty{0.5e-3}{s}/\qty{120e-6}{F} \approx \qty{4}{Ω}$. The largest current is $V_0/R \approx \qty{80}{A}$, and the largest power is $V_0^2/R \approx \qty{25}{kW}$. A small battery cannot give such a power, but it can charge the capacitor over a few seconds. The capacitor stores the energy slowly and gives it back fast. A defibrillator for the heart works in the same way.
:::

## Where the energy goes

::: derivation der:cur-rc-energy (The energy in the charge of a capacitor) {lean="none: physics3-lean does not state the energy of the RC circuit yet; it is asked for"}
While the capacitor charges, the source does the work $\mathcal{E}\,\mathrm{d}Q$ when the charge $\mathrm{d}Q$ goes through it. Over the whole charge, from $Q = 0$ to $Q = C\mathcal{E}$, the work of the source is
$$ W = \mathcal{E} \times C\mathcal{E} = C\mathcal{E}^2 . $$
The heat in the resistor is the integral of $I^2R$ (@eq:cur-joule). With the current of @eq:cur-rc-charge,
$$ W_R = \int_0^\infty \frac{\mathcal{E}^2}{R^2}\,e^{-2t/RC}\,R\,\mathrm{d}t = \frac{\mathcal{E}^2}{R} \times \frac{RC}{2} = \frac12 C\mathcal{E}^2 . $$ {#eq:cur-rc-heat}
The capacitor stores $\frac12 C\mathcal{E}^2$ (@eq:cap-energy). So the source gives $C\mathcal{E}^2$, half goes into the capacitor and half becomes heat in the resistor:
$$ C\mathcal{E}^2 = \frac12 C\mathcal{E}^2 + \frac12 C\mathcal{E}^2 . $$
:::

You may expect a small resistor to waste less, but $R$ cancels. A small $R$ gives a large current for a short time, and a large $R$ a small current for a long time. The heat is the same. Even with $R$ close to zero, half the work of the source is lost. With no resistor at all, the internal resistance of the source and the resistance of the wires take the heat, and with superconducting wires the current oscillates and the circuit loses the energy as electromagnetic waves. To store more than half, charge the capacitor slowly, in many small steps of voltage.

In the discharge the capacitor gives all its energy $\frac12 CV_0^2$ to the resistor, as heat. @fig:cur-rc-energy shows the energies at each time for the circuit of @fig:cur-rc-charge.

::: figure fig:cur-rc-energy {fig=e1-06-rc-energy width=1}
The energies in the charge of @fig:cur-rc-charge, from @sim:cur-rc. The work of the source rises to $C\mathcal{E}^2 = \qty{2.5}{mJ}$. The energy in the capacitor and the heat in the resistor each rise to $\frac12 C\mathcal{E}^2 = \qty{1.25}{mJ}$. The heat rises faster at first, because the current is largest at the start; at $t = RC$ the resistor has $\qty{1.08}{mJ}$ and the capacitor only $\qty{0.50}{mJ}$.
:::

## The simulation

::: simulation sim:cur-rc (The charge and the discharge of a capacitor) {sim=rc}
The program `sims/E1/rc` integrates @eq:cur-rc-equation step by step, with a source that can jump between $0$ and $V_0$. It uses the method of Runge and Kutta of the fourth order, with 1000 steps in each time constant, and it adds up the work of the source and the heat in the resistor at each step. Its default circuit is the circuit of the lab: $R = \qty{10}{kΩ}$, $C = \qty{100}{\mu F}$ and $V_0 = \qty{5}{V}$. The program compares each step with @eq:cur-rc-charge and @eq:cur-rc-discharge. The largest difference is $\qty{1.6e-14}{V}$, at the level of the round-off of the computer. After $8RC$ the heat is $\qty{1.25000}{mJ}$, as @eq:cur-rc-heat says. The tests of the program find the same split of the energy, to one part in $10^9$, for $R = \qty{10}{Ω}$, $\qty{1}{kΩ}$ and $\qty{100}{kΩ}$. @fig:cur-rc-steps shows how the error of a step method depends on the number of steps. Change the circuit with the flags `-r`, `-c` and `-v0`, and the periods of the square wave of the next part with `-periods`.
:::

::: figure fig:cur-rc-steps {fig=e1-06-rc-steps width=0.8}
The error of the computed $V_C$ at $t = 3RC$, against the number of steps in each time constant. With Euler's method, which takes the slope at the start of each step, the error falls as $1/N$: it halves when the steps double. With the method of Runge and Kutta of the fourth order it falls as $1/N^4$, by the factor $2^{4.01}$ from 160 to 320 steps. At 320 steps Euler's method is in error by $\qty{1.2e-3}{V}$, and Runge and Kutta by $\qty{5.9e-13}{V}$.
:::

## A square wave

Now let the switch move between $a$ and $b$ again and again. The capacitor then sees a square wave: the voltage $V_0$ for half of each period $T_\mathrm{p}$, and zero for the other half. A microcontroller pin that switches on and off gives this wave. After a few periods the voltage of the capacitor repeats in each period, between a lowest value $V_\text{min}$ and a highest value $V_\text{max}$.

::: derivation der:cur-rc-square (The capacitor with a square wave) {lean="none: physics3-lean does not state the periodic solution of the RC equation yet; it is asked for"}
Put $\beta = e^{-T_\mathrm{p}/(2RC)}$, the factor by which an exponential falls in half a period. In the half with the source, $V_C$ rises from $V_\text{min}$ towards $V_0$. By @eq:cur-rc-charge with the start at $V_\text{min}$, the gap $V_0 - V_C$ falls by the factor $\beta$, so $V_0 - V_\text{max} = (V_0 - V_\text{min})\,\beta$. In the half without the source, $V_C$ falls by the factor $\beta$ (@eq:cur-rc-discharge), so $V_\text{min} = V_\text{max}\,\beta$. Solve the two equations:
$$ V_\text{max} = \frac{V_0}{1 + \beta} , \qquad V_\text{min} = \frac{V_0\,\beta}{1 + \beta} . $$ {#eq:cur-rc-square}
:::

The three panels of @fig:cur-rc-square show the result for three periods. When $T_\mathrm{p} = 10RC$, $\beta = e^{-5}$ is small, and the capacitor follows the source almost to its full level in each half, from $\qty{0.03}{V}$ to $\qty{4.97}{V}$. When $T_\mathrm{p} = 2RC$, it goes from $\qty{1.34}{V}$ to $\qty{3.66}{V}$. When $T_\mathrm{p} = 0.5RC$, it has no time to follow, and it stays near the mean value $V_0/2$, from $\qty{2.19}{V}$ to $\qty{2.81}{V}$. For $T_\mathrm{p} \ll RC$, $\beta \approx 1 - T_\mathrm{p}/(2RC)$, and the change in each period is $V_\text{max} - V_\text{min} \approx V_0T_\mathrm{p}/(4RC)$. So the circuit passes slow changes of the source and smooths out fast ones. It is a **low-pass filter**, and E2 Electronics uses it to remove noise from a signal and to turn a fast square wave from a microcontroller into a steady voltage.

::: figure fig:cur-rc-square {fig=e1-06-rc-square width=1}
The voltage of the capacitor (solid line) for a square wave of $\qty{5}{V}$ (thin grey line), from @sim:cur-rc with $RC = \qty{1}{s}$. (a) $T_\mathrm{p} = 10RC$: the capacitor follows the source, from $\qty{0.03}{V}$ to $\qty{4.97}{V}$. (b) $T_\mathrm{p} = 2RC$: from $\qty{1.34}{V}$ to $\qty{3.66}{V}$. (c) $T_\mathrm{p} = 0.5RC$: it stays near $\qty{2.5}{V}$, from $\qty{2.19}{V}$ to $\qty{2.81}{V}$. The dashed lines are the limits of @eq:cur-rc-square.
:::

::: check chk:cur-rc
1. A capacitor of $\qty{47}{\mu F}$ charges through $\qty{22}{kΩ}$. Find the time constant, and the time to reach 90 % of the final voltage.
2. A capacitor of $\qty{10}{\mu F}$ is charged to $\qty{100}{V}$ and then discharged through a resistor. How much heat does the resistor take? Does the answer depend on the resistance?
3. In the circuit of @fig:cur-rc-circuit, the switch has been at $a$ for a long time. What is the current, and what are the voltages across $R$ and across $C$?
:::
