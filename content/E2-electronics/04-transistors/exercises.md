---
title: Exercises
---

The exercises follow the sections of the chapter. Where a problem needs the 2N3904 or the 2N7000, use the numbers of the text, which come from their data sheets. Take $V_\mathrm{T} = \qty{25.69}{mV}$ at $\qty{25}{°C}$.

## The bipolar transistor

::: exercise exr:trn-law {level=1 kind=computation}
A 2N3904 obeys @eq:trn-ic with $I_\mathrm{S} = \qty{10}{fA}$. (a) Find $V_\mathrm{BE}$ at $I_\mathrm{C} = \qty{2.0}{mA}$. (b) By how much must $V_\mathrm{BE}$ grow to double the collector current? (c) By what percentage does the collector current grow when $V_\mathrm{BE}$ rises by $\qty{5}{mV}$?
:::

::: exercise exr:trn-early-data {level=2 kind=data}
The typical curve of the data sheet of the 2N3904 gives an output admittance of about $\qty{8}{\mu S}$ at $I_\mathrm{C} = \qty{1.0}{mA}$ and $V_\mathrm{CE} = \qty{10}{V}$ [@onsemi2021bjt]. This is the slope $\mathrm{d}I_\mathrm{C}/\mathrm{d}V_\mathrm{CE}$ at a fixed base current. (a) Use @eq:trn-early to write the slope in terms of $I_\mathrm{C}$, $V_\mathrm{CE}$ and $V_\mathrm{A}$. Find $V_\mathrm{A}$. (b) The base current is held fixed while $V_\mathrm{CE}$ goes from $\qty{2}{V}$ to $\qty{12}{V}$. By what percentage does the collector current grow? (c) What resistance in parallel with an ideal current source would give the same slope?
:::

::: exercise exr:trn-gain-spread {level=2 kind=context}
A beginner biases a 2N3904 from a supply of $\qty{9.0}{V}$. A resistor of $\qty{200}{kΩ}$ joins the supply to the base, and one of $\qty{1.0}{kΩ}$ joins it to the collector. The emitter is grounded. (a) Find the base current, with $V_\mathrm{BE} = \qty{0.65}{V}$. (b) Find $I_\mathrm{C}$ and $V_\mathrm{CE}$ for $\beta = 100$. (c) Do the same for $\beta = 300$. Which region is the transistor in? (d) Which value of $\beta$ puts $V_\mathrm{CE}$ in the middle of the supply? What does this say about the design?
:::

::: exercise exr:trn-crossing {level=2 kind=estimation}
A 2N3904 switches the lamp of @ex:trn-lamp, $\qty{12}{V}$ and $\qty{60}{mA}$, which you may take as a resistor of $\qty{200}{Ω}$. Each time it turns on or off, its operating point crosses the load line in about $\qty{1}{\mu s}$. (a) Assume that $V_\mathrm{CE}$ sweeps evenly from $\qty{12}{V}$ to zero. Find the mean power of the transistor during a crossing. (b) Estimate the energy of one crossing. (c) The lamp is dimmed by switching it on and off $f$ times a second, on for half the time. On, the transistor takes at most $\qty{18}{mW}$. Above about what $f$ does the heat of the crossings exceed the heat of the on state?
:::

## The transistor as a switch

::: exercise exr:trn-led-string {level=1 kind=computation}
A 2N3904 switches a string of LEDs that takes $\qty{40}{mA}$ from $\qty{9}{V}$, from a pin of an Arduino Uno. The pin gives at least $\qty{4.1}{V}$ and at most $\qty{5.0}{V}$. (a) Choose the base resistor for a forced gain of 10, with $V_\mathrm{BE} = \qty{0.95}{V}$ at most. Take the standard value below, from the steps 470, 560, 680 and $\qty{820}{Ω}$. (b) Find the smallest and the largest base current, with $V_\mathrm{BE}$ between $\qty{0.65}{V}$ and $\qty{0.95}{V}$. (c) Find the largest power of the transistor, with $V_\mathrm{CE}$ at most $\qty{0.3}{V}$.
:::

::: exercise exr:trn-gain-table {level=2 kind=data}
The data sheet of the 2N3904 gives the smallest current gain at $V_\mathrm{CE} = \qty{1}{V}$ [@onsemi2021bjt]. It is 40 at $\qty{0.1}{mA}$, 70 at $\qty{1}{mA}$, 100 at $\qty{10}{mA}$, 60 at $\qty{50}{mA}$ and 30 at $\qty{100}{mA}$. (a) For each current, find the largest base current that a part may need in its active region. (b) A switch of $\qty{100}{mA}$ uses a forced gain of 10. By what factor is its base current above the largest need? (c) At small currents a part of the base current comes from carriers that vanish in the junction of the emitter. Like the current of the 1N4148 in Chapter 3, it grows as $\mathrm{e}^{V_\mathrm{BE}/(2V_\mathrm{T})}$. Show that its ratio to $I_\mathrm{C}$ grows as $1/\sqrt{I_\mathrm{C}}$ when the current falls. How does that explain the gain at $\qty{0.1}{mA}$?
:::

::: exercise exr:trn-relay {level=2 kind=context}
The relay of @fig:trn-opening has a coil of $\qty{70}{Ω}$ for $\qty{5}{V}$. Its data sheet says it closes for certain above $\qty{3.75}{V}$ and opens for certain below $\qty{0.5}{V}$. (a) By mistake, the base gets only $\qty{0.30}{mA}$. With $\beta = 150$, find $I_\mathrm{C}$, $V_\mathrm{CE}$ and the voltage of the coil. Is the relay sure to close? What power does the transistor take? (b) With the right base resistor the coil carries $\qty{69}{mA}$, and a flyback diode of $\qty{0.8}{V}$ is across it. How long after the turn-off is the relay sure to open? Take $L = \qty{0.10}{H}$.
:::

::: exercise exr:trn-zener-release {level=3 kind=derivation}
To open the relay faster, a Zener diode with $V_\mathrm{Z} = \qty{24}{V}$ goes in series with the flyback diode, against it. When the transistor turns off, the current of the coil flows through both, and the loop has the drop $V_\mathrm{D} + V_\mathrm{Z}$. (a) Show that the current reaches zero at $t_0 = \tau\ln\bigl(1 + RI_0/(V_\mathrm{D} + V_\mathrm{Z})\bigr)$, with $\tau = L/R$. (b) Find $t_0$ for the coil of @ex:trn-flyback, with $V_\mathrm{D} = \qty{0.8}{V}$. Compare with $\qty{2.8}{ms}$ without the Zener. (c) Show that for a large drop the current falls almost in a straight line, and find the time from $LI_0/(V_\mathrm{D} + V_\mathrm{Z})$. (d) Find the voltage of the collector while the current falls, from a supply of $\qty{5}{V}$. What is the largest Zener voltage that the 2N3904 allows?
:::

## The MOSFET

::: exercise exr:trn-gate-charge {level=2 kind=computation}
A pin of an ESP32 drives the gate of a 2N7000 through $\qty{220}{Ω}$, as in @fig:trn-esp32. Take the largest input capacitance, $\qty{50}{pF}$, and neglect the resistor of $\qty{100}{kΩ}$. (a) The pin steps from 0 to $\qty{3.3}{V}$. How long does the gate take to reach $\qty{3.0}{V}$, the largest threshold? (b) How much energy does the pin give for one charge of the gate? (c) The pin switches the MOSFET on and off $20000$ times a second. Find the mean current that it gives to charge the gate, and compare with the current of the resistor of $\qty{100}{kΩ}$.
:::

::: exercise exr:trn-square-law {level=3 kind=derivation}
A simple model of an n-channel MOSFET gives $I_\mathrm{D} = K(V_\mathrm{GS} - V_\mathrm{th})^2$ when $V_\mathrm{DS} > V_\mathrm{GS} - V_\mathrm{th}$, and $I_\mathrm{D} = K\bigl(2(V_\mathrm{GS} - V_\mathrm{th})V_\mathrm{DS} - V_\mathrm{DS}^2\bigr)$ below, with $K$ a constant. (a) Show that the two parts meet at $V_\mathrm{DS} = V_\mathrm{GS} - V_\mathrm{th}$, and that near $V_\mathrm{DS} = 0$ the channel has the resistance $R_\mathrm{on} = 1/\bigl(2K(V_\mathrm{GS} - V_\mathrm{th})\bigr)$. (b) A typical 2N7000 has $V_\mathrm{th} = \qty{2.1}{V}$ and $R_\mathrm{on} = \qty{1.8}{Ω}$ at $V_\mathrm{GS} = \qty{4.5}{V}$. Find $K$, and the current of the flat part at $\qty{4.5}{V}$. Compare with @fig:trn-mosfet-curves (b). (c) With the same $K$, find $R_\mathrm{on}$ at $V_\mathrm{GS} = \qty{3.3}{V}$ for a part with $V_\mathrm{th} = \qty{3.0}{V}$. Does the LED of @fig:trn-esp32 still get its current?
:::

## The amplifier

::: exercise exr:trn-bias-design {level=2 kind=computation}
Design a stage like @fig:trn-bias for a supply of $\qty{12}{V}$ and a collector current of $\qty{1.0}{mA}$. Take $V_\mathrm{BE} = \qty{0.65}{V}$. (a) Choose $R_\mathrm{E}$ to put the emitter at $\qty{1.2}{V}$. (b) Put the collector halfway between the supply and the edge of saturation, $\qty{0.2}{V}$ above the emitter. Choose $R_\mathrm{C}$ from the values 4.7, 5.6 and $\qty{6.8}{kΩ}$. (c) Make $R_\mathrm{Th}$ a tenth of $\beta R_\mathrm{E}$ for $\beta = 100$. Find $V_\mathrm{Th}$ with the base current of a part with $\beta = 150$, then $R_1$ and $R_2$. Round $R_2$ to 12 or $\qty{15}{kΩ}$, then choose $R_1$ from 68 or $\qty{82}{kΩ}$ to keep $V_\mathrm{Th}$. (d) Find $I_\mathrm{C}$ and the collector voltage for $\beta = 100$, 150 and 300.
:::

::: exercise exr:trn-input-resistance {level=3 kind=derivation}
The stage of @fig:trn-amp has an unbypassed resistor $R_\mathrm{E}$ in its emitter. Neglect $r_\mathrm{o}$. (a) Use the model of @fig:trn-model to show that the base has the input resistance $r_\pi + (\beta + 1)R_\mathrm{E}$. (b) Show that the gain is $-\beta R_\mathrm{C}/\bigl(r_\pi + (\beta + 1)R_\mathrm{E}\bigr)$, and that this is @eq:trn-degen with a factor $\beta/(\beta + 1)$ on $R_\mathrm{E}$. (c) Take the stage of the lab without its load: $R_\mathrm{C} = \qty{4.7}{kΩ}$, $R_\mathrm{E} = \qty{100}{Ω}$ for signals and $I_\mathrm{C} = \qty{0.947}{mA}$. Find the input resistance of the stage, with the divider, and its gain for $\beta = 100$, 150 and 300. Which of the two depends on $\beta$?
:::

::: exercise exr:trn-mic-distortion {level=2 kind=estimation}
A microphone gives peaks of $\qty{5}{mV}$. (a) Estimate the second-harmonic distortion and the output of the bypassed stage of @fig:trn-amp, with its gain of 155. (b) The same microphone drives the stage with $\qty{100}{Ω}$ of degeneration and a gain of 37. Find its output. At that output, what distortion would the bypassed stage have? Use the factor 4.7 of @sec:trn-limits to estimate the distortion of the degenerated stage.
:::

::: exercise exr:trn-pickup {level=2 kind=context}
Take $\qty{4}{pF}$ from the collector to the base, and neglect the other capacitances. (a) In the lab, the stage has a gain of 28 and is fed from $\qty{212}{Ω}$, with an input resistance of $\qty{5.8}{kΩ}$. Find the corner that the Miller effect sets. (b) A guitar pickup, taken as a source with $\qty{100}{kΩ}$, drives the stage of the lab without its load: gain 37, input resistance $\qty{5.8}{kΩ}$. What fraction of its voltage reaches the stage? Find the Miller corner. (c) What gain would bring that corner down to $\qty{20}{kHz}$? Which problem of (b) matters more for a guitar?
:::

::: exercise exr:trn-lab-corner {level=2 kind=data}
Use the sample record of @lab:trn-amp. (a) Find the gain in the middle of the band, as the mean from $\qty{1}{kHz}$ to $\qty{20}{kHz}$. (b) Find where the gain falls to $1/\sqrt2$ of that value. Interpolate between the two nearest frequencies, on a log scale of frequency. (c) The corner is near $1/(2\pi RC)$ with $R = \qty{820}{Ω} \parallel (1/g_\mathrm{m} + \qty{100}{Ω})$ and $1/g_\mathrm{m} = \qty{27}{Ω}$. Find the bypass capacitance that the record implies. (d) Towards what gain does the stage fall at the lowest frequencies?
:::

::: exercise exr:trn-battery-power {level=1 kind=computation}
The stage of the lab runs on a $\qty{9.0}{V}$ battery, with $I_\mathrm{C} = \qty{0.95}{mA}$ and the collector at $\qty{4.5}{V}$. (a) Find the current of the battery, the divider included. How long does a battery of $\qty{500}{mA h}$ last? (b) Find the power that the battery gives, and the power of the transistor, with its emitter at $\qty{0.88}{V}$. (c) An output of $\qty{0.29}{V}$ peak goes into the load of $\qty{16.7}{kΩ}$, from $\qty{10.4}{mV}$ peak into $\qty{5.8}{kΩ}$. Find the two signal powers and their ratio. Where does the power of the output come from?
:::
