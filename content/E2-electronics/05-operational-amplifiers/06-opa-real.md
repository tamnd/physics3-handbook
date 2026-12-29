---
title: A real op-amp
---

The golden rules came from one number, the open-loop gain $A_0$, and from the hope that it is large. A real op-amp has a data sheet of many pages, and most of it says where that hope fails. This section reads four of its limits. The gain falls with frequency, the output has a top speed, the inputs are not balanced, and the voltages have a range. It reads them for two chips, the MCP6002 of this chapter [@microchip2020mcp6002] and the OPA2134, an op-amp for audio [@ti2024opa2134].

## The gain falls with frequency

The open-loop gain $A_0 = 398\,000$ of the MCP6002 holds only for slow signals. Inside the chip a small capacitor makes the gain fall above a few hertz, on purpose, so that the loop stays stable. Chapter 6 shows why. Above that corner the gain falls as $1/f$, like the RC low-pass of @sec:sig-frequency-response. The product of the gain and the frequency is then a constant.

::: definition def:opa-gbw (Gain-bandwidth product)
The **gain-bandwidth product** $f_\mathrm{GBW}$ of an op-amp is the product of its open-loop gain and the frequency, in the range where the gain falls as $1/f$. It is also the frequency at which the open-loop gain has fallen to 1.
:::

For the MCP6002, $f_\mathrm{GBW} = \qty{1.0}{MHz}$, so the open-loop gain is $1000$ at $\qty{1}{kHz}$ and $10$ at $\qty{100}{kHz}$. The corner of the open loop is $f_\mathrm{a} = f_\mathrm{GBW}/A_0 = \qty{2.5}{Hz}$. The loop of @eq:opa-loop has less and less gain to spare as the frequency rises.

::: derivation der:opa-bandwidth (The bandwidth of a closed loop)
Above a few hertz the open-loop gain is $A(f) = A_0/(1 + \mathrm{i}f/f_\mathrm{a})$, the response of an RC low-pass. Put it into @eq:opa-loop in the place of $A_0$:
$$ G = \frac{A}{1 + A\beta_\mathrm{f}} = \frac{A_0}{1 + A_0\beta_\mathrm{f} + \mathrm{i}f/f_\mathrm{a}} . $$
When $A_0\beta_\mathrm{f} \gg 1$, drop the 1 beside it, and divide above and below by $A_0\beta_\mathrm{f}$. With $A_0f_\mathrm{a} = f_\mathrm{GBW}$,
$$ G = \frac{1/\beta_\mathrm{f}}{1 + \mathrm{i}f/f_\mathrm{c}} , \qquad f_\mathrm{c} = \beta_\mathrm{f}f_\mathrm{GBW} = \frac{f_\mathrm{GBW}}{1/\beta_\mathrm{f}} . $$ {#eq:opa-bandwidth}
The closed loop is an RC low-pass too, with the gain $1/\beta_\mathrm{f}$ and the corner $f_\mathrm{c}$.
:::

The gain times the bandwidth is the same for every loop. A gain of 1 reaches $\qty{1}{MHz}$, a gain of 10 reaches $\qty{100}{kHz}$, and a gain of 100 reaches $\qty{10}{kHz}$. Feedback trades gain for bandwidth, one for one. @fig:opa-gbw shows the trade on a Bode plot. Each closed-loop gain runs flat until it meets the falling line of the open loop, and then follows it down.

::: figure fig:opa-gbw {fig=e2-05-gbw width=0.8 interactive=opa-gbw}
The gains of the MCP6002 against the frequency, both on logarithmic scales. The open-loop gain (thick) is $398\,000$ up to $\qty{2.5}{Hz}$ and then falls by ten for each decade, to 1 at $f_\mathrm{GBW} = \qty{1}{MHz}$. The closed loops with $1/\beta_\mathrm{f} = 1$, $10$ and $100$ are flat up to $\qty{1}{MHz}$, $\qty{100}{kHz}$ and $\qty{10}{kHz}$, where they meet the open loop. The dots mark the corners, where each gain is $1/\sqrt{2}$ of its flat value.
:::

The $\beta_\mathrm{f}$ in @eq:opa-bandwidth is the fraction fed back, not the gain. The inverting amplifier of @fig:opa-inverting with $R_\mathrm{f} = \qty{100}{kΩ}$ and $R_\mathrm{in} = \qty{10}{kΩ}$ has the gain $-10$, but its divider feeds back $\beta_\mathrm{f} = 1/11$. Its corner is $\qty{1}{MHz}/11 = \qty{91}{kHz}$.

Within its bandwidth, the gain is close to $1/\beta_\mathrm{f}$ only well below the corner. At a tenth of $f_\mathrm{c}$ it is $0.5$ % low. For a gain right to $1$ %, keep below a seventh of the corner.

::: example ex:opa-gbw (A gain of 100 for audio)
*Problem.* A microphone needs a gain of 100 over the band of hearing, up to $\qty{20}{kHz}$. Find the gain at $\qty{20}{kHz}$ of one non-inverting MCP6002 stage with $1/\beta_\mathrm{f} = 100$. Then find it for two stages of 10 in a chain.

*Solution.* One stage has its corner at $\qty{1}{MHz}/100 = \qty{10}{kHz}$. At $\qty{20}{kHz}$, @eq:opa-bandwidth gives $100/\sqrt{1 + 2^2} = 44.7$, less than half the gain asked for. Each stage of 10 has its corner at $\qty{100}{kHz}$. At $\qty{20}{kHz}$ each gives $10/\sqrt{1 + 0.2^2} = 9.81$, and the chain gives $9.81^2 = 96.2$.

*Check.* The chain is $3.8$ % low at the top of the band, or $-0.34$ dB, which the ear cannot hear. The OPA2134, with $f_\mathrm{GBW} = \qty{8}{MHz}$, would put one stage of 100 at $\qty{80}{kHz}$, and give $97.0$ at $\qty{20}{kHz}$.
:::

## The top speed of the output

The output of an op-amp cannot change faster than a certain rate, however hard the loop asks. Inside the chip a limited current charges the capacitor that sets $f_\mathrm{GBW}$, so the output voltage changes at a limited rate.

::: definition def:opa-slew-rate (Slew rate)
The **slew rate** $S$ of an op-amp is the largest rate at which its output voltage can change, in volts per microsecond. When the loop asks for a faster change, the output moves at $S$ in a straight line. The golden rules fail until it catches up.
:::

For the MCP6002, $S = \qty{0.6}{V/µs}$. A step of $\qty{1}{V}$ at the output then takes at least $\qty{1.7}{µs}$. A sine $V_\mathrm{p}\sin\omega t$ changes fastest as it crosses its middle, at the rate $\omega V_\mathrm{p}$. It comes out unharmed only while $2\pi fV_\mathrm{p} < S$. For the largest sine that fits on $\qty{5}{V}$, $V_\mathrm{p} = \qty{2.475}{V}$, this sets the limit
$$ f_\mathrm{max} = \frac{S}{2\pi V_\mathrm{p}} = \frac{\qty{0.6}{V/µs}}{2\pi \times \qty{2.475}{V}} = \qty{38.6}{kHz} . $$ {#eq:opa-slew}

Above $f_\mathrm{max}$ the sine turns into a triangle, and its size shrinks. @fig:opa-slew shows a follower asked for $\pm\qty{2.0}{V}$ at $\qty{100}{kHz}$. Its output is a triangle of $\pm\qty{1.46}{V}$, a little late. A small signal of the same frequency, $\pm\qty{0.1}{V}$, would pass, since the follower reaches $\qty{1}{MHz}$. The bandwidth limits small signals, and the slew rate limits large ones. Which limit bites depends on the size of the signal.

::: figure fig:opa-slew {fig=e2-05-slew width=0.8}
A follower of the MCP6002 asked for a sine of $\pm\qty{2.0}{V}$ about $V_\mathrm{ref}$ at $\qty{100}{kHz}$ (dashed). The sine would need $\qty{1.26}{V/µs}$ as it crosses the middle. The output (solid) can change by only $\qty{0.6}{V/µs}$, so it runs in straight lines, a triangle of $\pm\qty{1.46}{V}$ that lags the sine. Simulated with $f_\mathrm{GBW} = \qty{1}{MHz}$ and $S = \qty{0.6}{V/µs}$.
:::

The OPA2134 slews at $\qty{20}{V/µs}$, thirty times faster. On $\pm\qty{15}{V}$, a sine of $\qty{10}{V}$ amplitude passes up to $\qty{318}{kHz}$. The MCP6002 draws $\qty{100}{µA}$ for each amplifier, and the OPA2134 draws $\qty{4}{mA}$. Speed costs current.

## Offset and bias, through the gain

@sec:opa-transimpedance met the input offset $V_\mathrm{OS}$, up to $\pm\qty{4.5}{mV}$ in the MCP6002. The offset acts as a small source in series with the non-inverting input. The circuit amplifies it as it would a signal there, by $1/\beta_\mathrm{f}$. In the stage of 100 of @ex:opa-gbw, the output may sit up to $\qty{0.45}{V}$ away from where it should, before any signal arrives.

Three cures are common. A capacitor in series with the input resistor, like $C_\mathrm{in}$ of @fig:opa-active-filters(a), helps first. At zero frequency it makes the circuit a follower, so the offset passes with a gain of 1. A trimmer can null it, though the offset drifts again with temperature. Or a chip with a smaller offset can do the job, at a higher price.

The bias current flows into each input, and it flows through the resistors around them. The MCP6002 and the OPA2134 have a field-effect transistor at each input, and their bias currents are a few picoamperes. Through $\qty{1}{MΩ}$ that is a few microvolts, far below the offset. The bias current of such inputs grows fast with temperature. The OPA2134 allows up to $\pm\qty{100}{pA}$ at $\qty{25}{°C}$, but up to $\pm\qty{5}{nA}$ over its range up to $\qty{85}{°C}$ [@ti2024opa2134]. A circuit with megaohm resistors in a hot box must allow for this.

## The range of the voltages

The output of the MCP6002 swings to within $\qty{25}{mV}$ of each supply. Its inputs work from $\qty{0.3}{V}$ below the lower supply to $\qty{0.3}{V}$ above the upper one. A chip like this is called *rail-to-rail*, after the "rails", the wires that carry the supply. Many op-amps are not rail-to-rail, and the OPA2134 is one of them. @tbl:opa-two-chips sets the two chips side by side, from their data sheets at $\qty{25}{°C}$.

| | MCP6002 | OPA2134 |
| --- | --- | --- |
| supply | $\qty{1.8}{V}$ to $\qty{6.0}{V}$ | $\qty{5}{V}$ to $\qty{36}{V}$ |
| input offset, at most | $\pm\qty{4.5}{mV}$ | $\pm\qty{3.5}{mV}$ |
| input bias, typical | $\qty{1}{pA}$ | $\qty{5}{pA}$ |
| open-loop gain, typical | $112$ dB | $120$ dB |
| gain-bandwidth product | $\qty{1}{MHz}$ | $\qty{8}{MHz}$ |
| slew rate | $\qty{0.6}{V/µs}$ | $\qty{20}{V/µs}$ |
| inputs work from | $V_- - \qty{0.3}{V}$ to $V_+ + \qty{0.3}{V}$ | $V_- + \qty{2.5}{V}$ to $V_+ - \qty{3.5}{V}$ |
| output, with $\qty{10}{kΩ}$ | $V_- + \qty{25}{mV}$ to $V_+ - \qty{25}{mV}$ | $V_- + \qty{0.5}{V}$ to $V_+ - \qty{1.2}{V}$ |
| current for each amplifier | $\qty{100}{µA}$ | $\qty{4}{mA}$ |

: The MCP6002 and the OPA2134 side by side, from their data sheets at $\qty{25}{°C}$ [@microchip2020mcp6002; @ti2024opa2134]. $V_-$ and $V_+$ are the lower and the upper supply. {#tbl:opa-two-chips}

The OPA2134 wins on speed and gain, and loses on range and current. On the $\qty{5}{V}$ of USB its inputs would have to sit above $\qty{2.5}{V}$ and below $\qty{1.5}{V}$ at once. No voltage does that, so the chip cannot work at all. On a battery of $\qty{9}{V}$ its inputs work from $\qty{2.5}{V}$ to $\qty{5.5}{V}$, and its output from $\qty{0.5}{V}$ to $\qty{7.8}{V}$. A reference at the middle, $\qty{4.5}{V}$, sits inside both ranges, as @fig:opa-ranges shows.

::: figure fig:opa-ranges {fig=e2-05-ranges width=1.0}
The ranges of the voltages of the two chips, from the data sheets, with a load of $\qty{10}{kΩ}$. Each bar is the range in which the inputs work (light) or the output can swing (dark), between the two supplies. (a) On $\qty{5}{V}$, the MCP6002 uses nearly all of it, and the OPA2134 has no input range at all. (b) On $\qty{9}{V}$, the OPA2134 works between $\qty{2.5}{V}$ and $\qty{5.5}{V}$ at its inputs, around a reference at $\qty{4.5}{V}$ (dashed).
:::

Which chip to choose depends on the job. For the light meter and the lab of this chapter, on USB, the MCP6002 is the right one. It runs on $\qty{5}{V}$, uses its whole range, and draws little. For a preamplifier of hi-fi on $\pm\qty{15}{V}$, the OPA2134 is the better choice. Its slew rate passes any sound at full size, and its bandwidth leaves gain to spare at $\qty{20}{kHz}$.

::: check chk:opa-real
1. An inverting amplifier of the MCP6002 has $R_\mathrm{f} = \qty{47}{kΩ}$ and $R_\mathrm{in} = \qty{10}{kΩ}$. Find $\beta_\mathrm{f}$ and the corner of the closed loop.
2. A non-inverting MCP6002 stage has $1/\beta_\mathrm{f} = 50$. Find its gain at $\qty{15}{kHz}$.
3. What is the largest amplitude of a sine that the MCP6002 can give at $\qty{20}{kHz}$, if only its slew rate limits it? And at $\qty{100}{kHz}$?
4. Can the OPA2134 work on $\qty{12}{V}$ with a reference at $\qty{6}{V}$? Over what range may the output swing about the reference?
:::
