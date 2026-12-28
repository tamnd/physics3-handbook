---
title: Exercises
---

The exercises follow the sections of the chapter. Where a problem needs the MCP6002 or the BPW34, use the numbers of the text, which come from their data sheets. The MCP6002 runs on $\qty{5.0}{V}$ from USB, and its output reaches to within $\qty{25}{mV}$ of each supply. The BPW34 gives $\qty{75}{\mu A}$ in $\qty{1}{klx}$ of lamplight, in proportion to the light.

## The open-loop gain and feedback

::: exercise exr:opa-window {level=1 kind=computation}
An op-amp has an open-loop gain of 100 dB and runs on $\qty{3.3}{V}$. Its output reaches to within $\qty{50}{mV}$ of each supply. (a) Write $A_0$ as a number. (b) How wide is the window of input difference over which the output is not at a supply? (c) The data sheet allows an offset of $\qty{2}{mV}$. How many windows wide is that?
:::

::: exercise exr:opa-a0-needed {level=2 kind=derivation}
(a) From @eq:opa-loop, show that the relative error of the gain, $1 - G\beta_\mathrm{f}$, is exactly $1/(1 + A_0\beta_\mathrm{f})$. (b) A non-inverting amplifier must have a gain of 100 within 0.1 % of $1/\beta_\mathrm{f}$. What open-loop gain does it need, in dB? Does the typical MCP6002 meet it? Does the worst one? (c) Differentiate @eq:opa-loop to show that a small relative change of $A_0$ changes $G$ by $(\mathrm{d}A_0/A_0)/(1 + A_0\beta_\mathrm{f})$. By how much does a change of 10 % in $A_0$ change the gain of @ex:opa-sixteen, for the typical chip?
:::

## Amplifiers

::: exercise exr:opa-inverting-design {level=2 kind=computation}
An inverting amplifier on the circuit of @fig:opa-single-supply must have a gain of $-22$ and an input resistance of at least $\qty{4.7}{kΩ}$. (a) Choose $R_\mathrm{in}$ and $R_\mathrm{f}$ from the E12 values, 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 times a power of ten. (b) The source has a Thévenin resistance of $\qty{600}{Ω}$. What is the gain from its open-circuit voltage? (c) With resistors of 1 %, between what limits does the gain lie, for an ideal source? (d) What input amplitude makes the output clip?
:::

::: exercise exr:opa-mixer {level=2 kind=context}
A summing amplifier, as in @fig:opa-summing with three inputs, mixes a keyboard of $\qty{0.50}{V}$ in amplitude, a microphone stage of $\qty{0.10}{V}$ and a phone of $\qty{1.0}{V}$. Each should give about $\qty{1.0}{V}$ at the output. (a) With $R_\mathrm{f} = \qty{47}{kΩ}$, choose the three input resistors from the E12 values of @exr:opa-inverting-design. (b) What resistance does each source see? (c) The mixer runs on $\qty{5.0}{V}$ with $V_\mathrm{ref} = \qty{2.5}{V}$. Can all three peaks arrive at once without clipping? If not, which E12 value of $R_\mathrm{f}$ keeps the sum of the three peaks inside the range? (d) The phone is unplugged. Does the level of the keyboard change? Explain with the virtual ground.
:::

::: exercise exr:opa-ph-meter {level=2 kind=data}
A glass electrode for pH gives $\qty{59.2}{mV}$ for each unit of pH at $\qty{25}{°C}$, from the Nernst equation, and has a Thévenin resistance of about $\qty{200}{MΩ}$. (a) What fraction of its voltage does a multimeter of $\qty{10}{MΩ}$ read? (b) A follower from an MCP6002 reads it instead. Its bias current is $\qty{1}{pA}$ at $\qty{25}{°C}$ and $\qty{19}{pA}$ at $\qty{85}{°C}$, and its offset is at most $\qty{4.5}{mV}$ [@microchip2020mcp6002]. Find the error of each in units of pH at $\qty{25}{°C}$. (c) Which error does a calibration in a buffer solution of known pH remove? (d) The electrode gives a negative voltage above pH 7. How must it be joined to read on one supply of $\qty{5}{V}$?
:::

::: exercise exr:opa-difference-cmrr {level=3 kind=derivation}
In @fig:opa-difference let the four resistors differ. $R_1$ and $R_2$ are on the inverting side, $R_3$ runs from $v_2$ to the non-inverting input, and $R_4$ from there to the ground. (a) With the golden rules, show that
$$ v_\mathrm{out} = \frac{R_4}{R_3 + R_4}\left(1 + \frac{R_2}{R_1}\right)v_2 - \frac{R_2}{R_1}\,v_1 . $$
(b) Put $v_1 = v_2 = v_\mathrm{cm}$ and find the common-mode gain $v_\mathrm{out}/v_\mathrm{cm}$. When is it zero? (c) The nominal values are $R_3 = R_1$ and $R_4 = R_2$, with $G = R_2/R_1$, and each resistor may differ from its value by a small fraction $\pm\varepsilon$. Show that the common-mode gain is at most about $4\varepsilon G/(1 + G)$. (d) A shunt of $\qty{0.10}{Ω}$ in the positive lead of a supply of $\qty{5.0}{V}$ carries $\qty{0.50}{A}$. A difference amplifier with $G = 10$ reads the voltage across it, with resistors of $\qty{10}{kΩ}$ and $\qty{100}{kΩ}$. Find the output and the worst error from the common voltage, with resistors of 1 % and of 0.1 %.
:::

::: exercise exr:opa-psrr {level=2 kind=data}
The supply of $\qty{5.0}{V}$ from USB carries a ripple of $\qty{50}{mV}$ in amplitude at $\qty{1}{kHz}$. The data sheet gives the MCP6002 a power supply rejection of 86 dB at low frequencies [@microchip2020mcp6002]. Read off its plot against the frequency, the rejection falls to about 66 dB at $\qty{1}{kHz}$. At $\qty{1}{kHz}$ a change of the supply then acts like a change at the input $10^{66/20}$ times smaller. (a) Find the ripple at the input, and at the output of the amplifier of @ex:opa-sixteen, of gain 11. (b) In @fig:opa-single-supply leave out the capacitor across the lower resistor of the reference. What ripple reaches $V_\mathrm{ref}$, and what reaches the output, at the gain $1 + R_\mathrm{f}/R_\mathrm{in}$ that the reference sees? (c) Find the ripple at the output with the capacitor of $\qty{10}{\mu F}$. Compare each answer with a step of the converter of an Arduino board, $\qty{4.9}{mV}$.
:::

## Current to voltage

::: exercise exr:opa-tia-daylight {level=1 kind=computation}
A transimpedance amplifier with a BPW34 must read up to $\qty{10}{klx}$, taking the figure for lamplight. (a) Find the current at $\qty{10}{klx}$, and choose $R_\mathrm{f}$ from the E12 values. What is the output at $\qty{10}{klx}$? (b) What step in lux does the converter of an Arduino board resolve, and how large can the error from the offset be? (c) Choose $C_\mathrm{f}$ for a bandwidth of about $\qty{1}{kHz}$. (d) Is the reading of daylight then too high or too low? Why?
:::

::: exercise exr:opa-tia-flicker {level=2 kind=estimation}
A bare lamp of $\qty{800}{lm}$ hangs $\qty{2.0}{m}$ above a desk and shines about equally in all directions. (a) Estimate the light on the desk in lux, from the flux spread over a sphere. (b) Estimate the output of the light meter of @ex:opa-tia, taking the figure for lamplight. (c) On mains of $\qty{50}{Hz}$ the light dips by about 10 % a hundred times a second. Estimate the ripple at the output with $C_\mathrm{f} = \qty{10}{pF}$ and with $C_\mathrm{f} = \qty{1}{\mu F}$. (d) Which would you choose to log the mean light, and which to study the flicker?
:::

::: exercise exr:opa-inverting-finite {level=3 kind=derivation}
An inverting amplifier has a finite open-loop gain $A_0$. (a) Write Kirchhoff's current law at the inverting input, with $v_\mathrm{out} = -A_0v_-$, and show that
$$ G = -\frac{R_\mathrm{f}/R_\mathrm{in}}{1 + (1 + R_\mathrm{f}/R_\mathrm{in})/A_0} . $$
(b) Show that this is @eq:opa-loop times $-R_\mathrm{f}/(R_\mathrm{f} + R_\mathrm{in})$, with the $\beta_\mathrm{f}$ of the divider from the output to the input. (c) Show that the node at the inverting input acts, for the current from $R_\mathrm{in}$, as a resistance $R_\mathrm{f}/(1 + A_0)$ to the ground. (d) For $R_\mathrm{in} = \qty{10}{kΩ}$, $R_\mathrm{f} = \qty{100}{kΩ}$ and the worst MCP6002, find $G$ and that resistance. How far from the reference is the inverting input when the output is $\qty{2.0}{V}$ from it?
:::

## Integrators and filters

::: exercise exr:opa-charge {level=1 kind=computation}
An integrator with $R = \qty{100}{kΩ}$ and $C = \qty{1.0}{\mu F}$ has a switch across its capacitor, which empties it at $t = 0$. It has no $R_\mathrm{p}$. (a) A steady $\qty{50}{mV}$ above $V_\mathrm{ref}$ arrives at the input for $\qty{2.0}{s}$. Find the output at the end, measured from $V_\mathrm{ref}$. (b) How long could the input last before the output stops at the supply? (c) Find the error at the end of (a) from the worst offset of the MCP6002, $\qty{4.5}{mV}$. (d) Why would $R_\mathrm{p} = \qty{1}{MΩ}$ spoil this measurement?
:::

::: exercise exr:opa-lab-capacitor {level=2 kind=data}
Use your record of @lab:opa-integrator, or the sample record, which gives a mean slope of $\qty{252.5}{V/s}$ at the three frequencies, with $V_\mathrm{CC} = \qty{4.950}{V}$ and $R = \qty{99.6}{kΩ}$. (a) Find $C$. (b) With that $C$, predict the triangle from peak to peak at $\qty{500}{Hz}$. How many steps of the input A0 is that? (c) At low frequencies the leak through $R_\mathrm{p}$ matters. The triangle then has $2K\tanh(T/4\tau)$ from peak to peak, with $K = (R_\mathrm{p}/R)V_\mathrm{CC}/2$, $\tau = R_\mathrm{p}C$ and the period $T$ (@exr:opa-leak). Find the lowest frequency at which the triangle still fits inside the range of the output, with its middle at $V_\mathrm{ref}$. The command `tone()` of an Uno cannot play below about $\qty{31}{Hz}$. Can any frequency it plays clip the triangle? (d) The height of the middle above $V_\mathrm{ref}$, read by the same converter, is known to about half a step, $\pm\qty{2.4}{mV}$, and $\delta$ to $\pm\qty{0.1}{mV}$. How well is $V_\mathrm{OS}$ known?
:::

::: exercise exr:opa-woofer {level=2 kind=context}
A small active speaker sends the sound below about $\qty{100}{Hz}$ to its woofer, through a Sallen-Key low-pass with $C_2 = \qty{100}{nF}$. (a) Choose $C_1$ from the E12 values of @exr:opa-inverting-design for a response near Butterworth, and find $Q$. (b) Choose $R_1 = R_2$ from the E12 values for a corner close to $\qty{100}{Hz}$, and find $f_0$. (c) Find the gain at $\qty{1}{kHz}$ in dB, and compare it with an RC low-pass of the same corner. (d) What coil would a passive filter of @sec:sig-second-order need with $\qty{100}{nF}$, for the same corner?
:::

::: exercise exr:opa-leak {level=3 kind=derivation}
An integrator with $R$, $C$ and $R_\mathrm{p}$ is driven by a square wave of $\pm V$ about $V_\mathrm{ref}$, with the period $T$. It has run long enough to reach a steady state. Write $\tau = R_\mathrm{p}C$ and $K = (R_\mathrm{p}/R)V$. (a) Show that while the input is $+V$, the output relaxes towards $-K$ as $\mathrm{e}^{-t/\tau}$. (b) Show that the output runs from $-A$ to $+A$, with $A = K\tanh(T/4\tau)$. (c) Show that for $T \ll \tau$ this tends to the ideal triangle of $VT/(2RC)$ from peak to peak. Show that it falls short by a fraction of about $(T/4\tau)^2/3$. (d) For @lab:opa-integrator at $\qty{50}{Hz}$, with $R = \qty{100}{kΩ}$, $C = \qty{100}{nF}$, $R_\mathrm{p} = \qty{1}{MΩ}$ and $V = \qty{2.475}{V}$, find that shortfall. Compare it with the current through $R_\mathrm{p}$ at the tips, as a fraction of the input current. (e) The output starts $\qty{2.475}{V}$ away from its steady middle. How long must the program of the lab wait until that is less than one step, $\qty{4.83}{mV}$?
:::

## A real op-amp

::: exercise exr:opa-gain-1000 {level=2 kind=computation}
A preamplifier needs a gain of 1000 up to $\qty{20}{kHz}$, within $\qty{1}{dB}$. (a) Find the gain at $\qty{20}{kHz}$ of one non-inverting MCP6002 stage of 1000, of two equal stages, and of three. How many stages are needed? (b) Do the same for the OPA2134, with $f_\mathrm{GBW} = \qty{8}{MHz}$. (c) The output must reach $\qty{1}{V}$ in amplitude at $\qty{20}{kHz}$. Does the slew rate of the MCP6002 allow it? (d) Three stages of 10 are joined directly, each on $V_\mathrm{ref}$. Where can the worst offset of the first stage put the output? What cures it?
:::

::: exercise exr:opa-slew-step {level=1 kind=estimation}
A follower of the MCP6002 runs on $\qty{5}{V}$. (a) Its input jumps from $\qty{1.0}{V}$ to $\qty{4.0}{V}$. Estimate how long the output takes to follow, and compare it with one reading of the input A0 of the board, about $\qty{112}{\mu s}$. (b) Estimate the highest frequency at which it passes a sine of $\qty{1}{V}$ in amplitude, and one of $\qty{0.1}{V}$. Which limit bites in each case? (c) A square wave of $\pm\qty{1}{V}$ at $\qty{1}{kHz}$ arrives at its input. Does it stay square?
:::
