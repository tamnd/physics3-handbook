---
title: Exercises
---

The exercises follow the sections of the chapter. Where a problem needs the MCP6002 or the BPW34, use the numbers of the text. The op-amp has a gain-bandwidth product of $\qty{1}{MHz}$ and a slew rate of $\qty{0.6}{V/\mu s}$, and the photodiode a capacitance of $\qty{70}{pF}$. For the howl, use @eq:fbk-howl with $f_\mathrm{s} = \qty{2.5}{kHz}$, $Q = 1.5$, $K = 1.05$ and $c = \qty{343}{m/s}$.

## The loop

::: exercise exr:fbk-spread {level=1 kind=computation}
A forward block has $A = 2000$, but the gain may lie 20 % above or below that from part to part. The feedback block has $\beta_\mathrm{f} = 0.05$. (a) Find $L$ and $G$ for the nominal part. (b) Find $G$ for the two ends of the spread. (c) By what fraction does $G$ move each way? Compare with @eq:fbk-desens, and say why the fall is larger than the rise.
:::

::: exercise exr:fbk-distortion {level=2 kind=computation}
A stage gives 5 % of distortion at its full output. (a) A loop with $L = 99$ is closed round it, and the input is raised so that the output is the same as before. Find the distortion. (b) What loop gain brings it to 0.01 %? (c) The loop is an amplifier of gain 10 built from an MCP6002, whose gain falls as $f_\mathrm{GBW}/f$. Up to what frequency does the loop keep the gain of (b)? What does that say about the distortion of the treble of a piece of music?
:::

::: exercise exr:fbk-crossover-treble {level=2 kind=computation}
The push-pull pair of @fig:fbk-crossover gets a sine of $\qty{1.0}{V}$ in amplitude at $\qty{10}{kHz}$ in place of $\qty{1}{kHz}$. Each transistor needs $\qty{0.6}{V}$ between base and emitter. (a) Without the loop, how long is the output dead at each crossing of the middle? (b) What is the loop gain at $\qty{10}{kHz}$? (c) With the loop, the op-amp needs at least $\qty{2}{\mu s}$ to jump its output across the gap. How far does the input move in that time, at $\qty{1}{kHz}$ and at $\qty{10}{kHz}$? The model of @fig:fbk-crossover (b) finds that the jump takes $\qty{7.6}{\mu s}$ at $\qty{1}{kHz}$ and $\qty{2.6}{\mu s}$ at $\qty{10}{kHz}$. How large is the error at each, and why is it not ten times larger at $\qty{10}{kHz}$? (d) Two diodes between the bases keep each transistor at the edge of conduction. Why does that help the loop?
:::

## Stability

::: exercise exr:fbk-margin-table {level=3 kind=derivation}
The loop gain $L = (f_\mathrm{u}/\mathrm{i}f)/(1 + \mathrm{i}f/f_2)$ has two poles. (a) Show that $\lvert L\rvert = 1$ where $f^2 = \tfrac{1}{2}f_2^2\left(\sqrt{1 + 4f_\mathrm{u}^2/f_2^2} - 1\right)$. (b) Show that the phase margin is $\varphi_\mathrm{m} = 90^\circ - \arctan(f_\mathrm{x}/f_2)$. (c) Find $f_\mathrm{x}$ and $\varphi_\mathrm{m}$ for $f_2 = 4f_\mathrm{u}$ and $f_2 = f_\mathrm{u}$, and compare with the table of @sec:fbk-stability. (d) Show that $f_\mathrm{x} \approx \sqrt{f_\mathrm{u}f_2}$ when $f_2 \ll f_\mathrm{u}$, and $f_\mathrm{x} \approx f_\mathrm{u}$ when $f_2 \gg f_\mathrm{u}$.
:::

::: exercise exr:fbk-peak {level=2 kind=derivation}
(a) At $f_\mathrm{x}$ the loop gain is $L = \mathrm{e}^{\mathrm{i}(\varphi_\mathrm{m} - 180^\circ)}$. Show that $\lvert 1 + L\rvert = 2\sin(\varphi_\mathrm{m}/2)$, and derive @eq:fbk-peak from $G = (1/\beta_\mathrm{f})\,L/(1 + L)$. (b) Find the size of the closed-loop gain at $f_\mathrm{x}$, as a multiple of $1/\beta_\mathrm{f}$, for a margin of $30^\circ$. (c) What margin lets the gain at $f_\mathrm{x}$ rise at most 10 % above $1/\beta_\mathrm{f}$?
:::

::: exercise exr:fbk-tia-bright {level=2 kind=computation}
For bright light, Chapter 5 proposed $R_\mathrm{f} = \qty{62}{kΩ}$ in the photodiode amplifier, with the same BPW34. (a) Without a capacitor across $R_\mathrm{f}$, find the second pole $f_\mathrm{p}$, the crossing frequency, the phase margin, $Q$ and the overshoot of a step. Is this loop better or worse than the one of @ex:fbk-tia? (b) Find $C_\mathrm{f}$ from @eq:fbk-cf, and the band of the signal it gives. (c) The nearest E12 value above is $\qty{15}{pF}$. A model of the loop gives it a margin of $60^\circ$. What is its band?
:::

## Oscillators

::: exercise exr:fbk-wien-a {level=1 kind=computation}
A Wien bridge oscillator should give the tuning note A, $\qty{440}{Hz}$, with two capacitors of $\qty{10}{nF}$. (a) Find $R$. (b) The E12 values near it are $\qty{33}{kΩ}$ and $\qty{39}{kΩ}$, and the E24 series adds $\qty{36}{kΩ}$. Find the frequency with each. (c) The amplifier has $R_\mathrm{g} = \qty{10}{kΩ}$. Which $R_\mathrm{f}$ gives $K = 3.1$?
:::

::: exercise exr:fbk-wien-start {level=2 kind=computation}
The oscillator of @fig:fbk-wien starts from $\qty{1}{\mu V}$ of noise. (a) With $K = 3.1$, find $\sigma$ and the time to reach $\qty{1}{V}$. (b) The same with $K = 3.01$. (c) $R_\mathrm{f} = \qty{20}{kΩ}$ and $R_\mathrm{g} = \qty{10}{kΩ}$ are resistors of 1 %. Between what limits does $K$ lie? Will every such oscillator start? Why does a lamp or a pair of diodes solve both problems at once?
:::

::: exercise exr:fbk-ladder {level=3 kind=derivation}
Derive the fraction of @ex:fbk-phase-shift. Number the nodes of the ladder 1, 2 and 3 from the op-amp, so that $v_3$ is the voltage on the third resistor. Write $Z = 1/(\mathrm{i}\omega C) = -\mathrm{i}xR$ with $x = 1/(\omega RC)$. (a) Start at the end: the third resistor carries $i_3 = v_3/R$. Show that $v_2 = v_3(1 - \mathrm{i}x)$, and that the second resistor adds the current $v_2/R$. (b) Go on in the same way to the output of the op-amp, and show that $v_\mathrm{out}/v_3 = 1 - 5x^2 - \mathrm{i}(6x - x^3)$. (c) Check the result at $x = 0$, and say why it must hold there. (d) At which frequency is the phase $-180^\circ$, and how much of the output reaches the third resistor there?
:::

::: exercise exr:fbk-howl-closer {level=2 kind=context}
The microphone of the opening stands $\qty{0.80}{m}$ from its speaker. Near the peak of the band the phase of @eq:fbk-howl is a whole number of turns at 2171, 2567 and $\qty{2969}{Hz}$. (a) Find the delay of the loop, and compare the spacing of these pitches with $1/\tau$. (b) Find $\lvert L\rvert$ at each pitch. Which one howls, and how many trips does it need to grow by the factor $\mathrm{e}$? (c) A sound engineer puts a narrow notch on that pitch. Which pitch takes over, and how many times as long does it need to grow by $\mathrm{e}$? (d) To what value must $K$ fall to stop every howl at this distance?
:::

## Two thresholds

::: exercise exr:fbk-schmitt-design {level=1 kind=computation}
A light sensor gives a slow voltage near $\qty{2.5}{V}$ with a noise of $\qty{30}{mV}$ rms. It feeds a Schmitt trigger like that of @fig:fbk-schmitt, an MCP6002 on $\qty{5.0}{V}$ with $V_\mathrm{ref} = \qty{2.5}{V}$. The gap should be $\qty{0.30}{V}$, ten times the noise. (a) Find $\beta_\mathrm{f}$. (b) With $R_1 = \qty{10}{kΩ}$, find $R_2$, and choose the nearest value of the E12 series. (c) Find the thresholds and the gap with that value.
:::

::: exercise exr:fbk-relaxation-duty {level=2 kind=computation}
The relaxation oscillator of @ex:fbk-relaxation is built with its reference at $\qty{2.0}{V}$ in place of $\qty{2.5}{V}$, by mistake. (a) Find the two thresholds. (b) Find the time for which the output is high and the time for which it is low, as multiples of $RC$. (c) Find the frequency, and the fraction of each period for which the output is high. Why does @eq:fbk-relaxation no longer hold?
:::

::: exercise exr:fbk-hc14-spread {level=2 kind=computation}
One gate of a 74HC14 on $\qty{4.5}{V}$ makes an oscillator with $R = \qty{10}{kΩ}$ and $C = \qty{10}{nF}$. (a) Find its frequency with the typical thresholds. (b) Find the highest and the lowest frequency that the limits of @sec:fbk-schmitt allow. (c) A designer wants $\qty{12}{kHz}$ to within 5 % from every chip. Can a trimming resistor do it? What does a 555 offer instead?
:::

## The 555 timer

::: exercise exr:fbk-555-blink {level=1 kind=computation}
A 555 on $\qty{9}{V}$ should blink an LED, on for about $\qty{0.3}{s}$ and off for about $\qty{0.2}{s}$, with an electrolytic capacitor of $\qty{10}{\mu F}$. (a) Find $R_\mathrm{B}$ and $R_\mathrm{A}$, and choose the nearest values of the E12 series. (b) Find the times and the frequency with those values. (c) The capacitor is good to $\pm 20$ %. Between what limits can the frequency lie?
:::

::: exercise exr:fbk-555-diode {level=2 kind=derivation}
A diode, as a 1N4148, is put across $R_\mathrm{B}$ of @fig:fbk-555-blocks, with its anode at pin 7 and its cathode at pins 2 and 6. (a) Explain why the capacitor now charges through $R_\mathrm{A}$ and the diode, and discharges through $R_\mathrm{B}$ alone. Neglect the drop of the diode, and show that $R_\mathrm{A} = R_\mathrm{B}$ makes the output high for half of each period. (b) The diode drops $\qty{0.6}{V}$, and the supply is $\qty{9}{V}$. Find $t_\mathrm{H}$ as a multiple of $R_\mathrm{A}C$. (c) With $R_\mathrm{B} = \qty{6.8}{kΩ}$, which $R_\mathrm{A}$ makes the two times equal? Neglect the discharge switch.
:::

::: exercise exr:fbk-555-control {level=3 kind=derivation}
A voltage $V_\mathrm{c}$ on the control pin of a 555 replaces the upper threshold, and the lower one becomes $V_\mathrm{c}/2$. (a) Show that $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln[(V_\mathrm{CC} - V_\mathrm{c}/2)/(V_\mathrm{CC} - V_\mathrm{c})]$, and that $t_\mathrm{L}$ does not change. (b) Find $f$ for the oscillator of @ex:fbk-555 on $\qty{9}{V}$ with $V_\mathrm{c} = \qty{4}{V}$, $\qty{6}{V}$ and $\qty{7}{V}$. (c) A slow triangle on the control pin makes the pitch rise and fall. Where is this used? Why does the frequency no longer stay put when the supply changes?
:::

## The lab

::: exercise exr:fbk-lab-electrolytic {level=2 kind=context}
In @lab:fbk-555 a reader gets $\qty{81.5}{Hz}$ with the electrolytic capacitor, and the meter read it as $\qty{1.21}{\mu F}$. Take $R_\mathrm{A} + R_\mathrm{B} = \qty{7.786}{kΩ}$ and $t_\mathrm{L}/t_\mathrm{H} = 0.904$ from the sample record. (a) Is $\qty{81.5}{Hz}$ inside the range that the tolerance of the capacitor allows? (b) Find $C$ from the frequency. Does it agree with the meter? (c) The flat parts of the record tilt by 26 % over $t_\mathrm{H}$. Why does that not change the times found at the edges?
:::
