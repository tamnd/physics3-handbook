---
title: Summary
---

- An operational amplifier multiplies the difference of the voltages of its two inputs by its open-loop gain $A_0$, and takes almost no current at its inputs. For the MCP6002, $A_0$ is $398\,000$ (112 dB) typical and at least $25\,100$ (88 dB), a spread of 16 from part to part.
- Without feedback the output runs to a supply at the slightest difference. On $\qty{5}{V}$ the output can move from $\qty{0.025}{V}$ to $\qty{4.975}{V}$, so the output is between the supplies only while the inputs differ by less than $\qty{12}{\mu V}$ for the typical chip, or $\qty{0.20}{mV}$ for the worst. An offset of up to $\qty{4.5}{mV}$ hides where that window lies.
- Negative feedback returns the fraction $\beta_\mathrm{f}$ of the output to the inverting input. The closed-loop gain is then $A_0/(1 + A_0\beta_\mathrm{f})$, which tends to $1/\beta_\mathrm{f}$ as $A_0$ grows. With $\beta_\mathrm{f} = 1/11$ the gain is 10.9997 for the typical part and 10.995 for the worst. The gain is set by two resistors, not by the chip. The offset, up to $\qty{4.5}{mV}$, adds up to $\qty{50}{mV}$ to the output of this amplifier, the same for every input, and does not change the gain.
- With negative feedback, and with the output inside its range, two golden rules hold. The two inputs sit at the same voltage, to within the offset. No current flows into the inputs. Both fail when the output is stuck at a supply.
- When the non-inverting input is grounded, feedback holds the inverting input at zero volts: a virtual ground. Currents can flow into it, but none goes into the op-amp.
- The inverting amplifier has the gain $-R_\mathrm{f}/R_\mathrm{in}$ and the input resistance $R_\mathrm{in}$. The non-inverting amplifier has the gain $1 + R_\mathrm{f}/R_\mathrm{g}$ and an input resistance of about $\qty{1e13}{Ω}$.
- The follower has the gain 1. It takes almost no current from its source and drives a load from the supply. It keeps a divider of $\qty{100}{kΩ}$ at $\qty{2.50}{V}$ where a load of $\qty{10}{kΩ}$ with no follower would pull it down to $\qty{0.42}{V}$.
- The summing amplifier adds the currents of its inputs at the virtual ground: $v_\mathrm{out} = -R_\mathrm{f}(v_1/R_1 + v_2/R_2)$. The inputs do not load each other.
- The difference amplifier gives $(R_2/R_1)(v_2 - v_1)$ and rejects a voltage common to both inputs. With four equal resistors of 1 % it lets through up to 0.02 of the common voltage, which is $\qty{50}{mV}$ for a bridge at $\qty{2.5}{V}$.
- On one supply of $\qty{5}{V}$ a reference at half the supply, $\qty{2.5}{V}$, takes the place of the ground, and coupling capacitors keep it from the source and the load. The output may then swing $\qty{2.475}{V}$ each way. An inverting amplifier of gain $-10$ clips above $\qty{0.25}{V}$ of input.
- A bare resistor turns the current of a photodiode into a poor voltage. Its voltage pushes the junction forward, which takes most of the current. With $\qty{1}{MΩ}$ only $\qty{0.24}{V}$ appears for $\qty{1.0}{\mu A}$.
- The transimpedance amplifier holds the photodiode at zero volts and sends all its current through $R_\mathrm{f}$, so $v_\mathrm{out} = IR_\mathrm{f}$. With $\qty{1}{MΩ}$ it gives one volt for each microampere, up to $\qty{66}{lx}$ of lamplight, with a step of $\qty{0.065}{lx}$ on the converter of an Arduino board. With $\qty{62}{kΩ}$, an E24 value, it reaches $\qty{1}{klx}$ with a step of about $\qty{1}{lx}$.
- The error of the transimpedance amplifier is the offset $V_\mathrm{OS}$, up to $\qty{4.5}{mV}$. On one supply the output cannot go below about $\qty{25}{mV}$, which hides the offset in the dark. A reference of $\qty{0.10}{V}$ on the non-inverting input and the anode keeps the dark output inside the range, where it can be read and taken off. A capacitor across $R_\mathrm{f}$ keeps the loop steady and sets its bandwidth: $\qty{10}{pF}$ with $\qty{1}{MΩ}$ gives $\qty{15.9}{kHz}$.
- An integrator puts a capacitor in the place of the feedback resistor. Its output changes at the rate $-v_\mathrm{in}/(RC)$, so a square wave becomes a triangle: $\pm\qty{0.20}{V}$ at $\qty{100}{Hz}$ with $RC = \qty{1.0}{ms}$ gives $\qty{1.0}{V}$ from peak to peak. For a sine its gain is $1/(\omega RC)$, 1 at $\qty{159}{Hz}$.
- A real integrator adds up its own offset and runs to a supply: $\qty{4.5}{mV}$ over $RC = \qty{1.0}{ms}$ gets there in $\qty{0.55}{s}$. A resistor $R_\mathrm{p}$ across the capacitor stops the drift at $(1 + R_\mathrm{p}/R)V_\mathrm{OS}$, $\qty{0.45}{V}$ for $\qty{1}{MΩ}$. The circuit then integrates only above $1/(2\pi R_\mathrm{p}C)$.
- A differentiator swaps the resistor and the capacitor, and gives $-RC\,\mathrm{d}v_\mathrm{in}/\mathrm{d}t$. Its gain grows with frequency, so it amplifies noise. A resistor in series with its capacitor stops the gain at $R/R_\mathrm{s}$.
- With impedances in place of its resistors, the inverting amplifier has the gain $-Z_\mathrm{f}/Z_\mathrm{in}$. A capacitor across $R_\mathrm{f}$ and one in series with $R_\mathrm{in}$ make a band-pass with gain in one stage: $\qty{159}{Hz}$ to $\qty{3.39}{kHz}$ with a gain of 10 in @ex:opa-band.
- The Sallen-Key low-pass makes a second-order filter from two resistors, two capacitors and a follower, with no coil. With equal resistors, $\omega_0 = 1/(R\sqrt{C_1C_2})$ and $Q = \tfrac{1}{2}\sqrt{C_1/C_2}$. Its output comes from the op-amp, so active stages chain without loading each other.
- The open-loop gain falls as $1/f$ above a few hertz, and the gain-bandwidth product $f_\mathrm{GBW}$ stays constant: $\qty{1}{MHz}$ for the MCP6002. A closed loop of gain $1/\beta_\mathrm{f}$ reaches $\beta_\mathrm{f}f_\mathrm{GBW}$. A gain of 100 reaches $\qty{10}{kHz}$, and two stages of 10 do better than one of 100.
- The slew rate $S$ limits how fast the output can change: $\qty{0.6}{V/µs}$ for the MCP6002. A full sine on $\qty{5}{V}$ passes only up to $\qty{38.6}{kHz}$. The bandwidth limits small signals, and the slew rate limits large ones.
- The offset is amplified by $1/\beta_\mathrm{f}$, like a signal at the non-inverting input. A rail-to-rail chip like the MCP6002 uses nearly all of its supply; the OPA2134 is faster but cannot work on $\qty{5}{V}$ at all. On $\qty{9}{V}$ its inputs work from $\qty{2.5}{V}$ to $\qty{5.5}{V}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_0$ | the open-loop gain of an op-amp | @sec:opa-ideal |
| $\beta_\mathrm{f}$ | the feedback fraction, the part of the output fed back to the input | @sec:opa-ideal |
| $G$ | the closed-loop gain of an amplifier | @sec:opa-ideal |
| $R_\mathrm{f}$ | the feedback resistor of an op-amp circuit | @sec:opa-amplifiers |
| $V_\mathrm{OS}$ | the input offset voltage of an op-amp | @sec:opa-transimpedance |
| $R_\mathrm{p}$ | the resistor across the capacitor of an integrator | @sec:opa-integrator |
| $\omega_0$, $Q$ | the corner and the quality factor of a second-order filter | @sec:opa-filters |
| $f_\mathrm{GBW}$ | the gain-bandwidth product of an op-amp | @sec:opa-real |
| $f_\mathrm{c}$ | the corner of a closed loop | @sec:opa-real |
| $S$ | the slew rate of an op-amp | @sec:opa-real |
