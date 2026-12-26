---
title: The multimeter and its limits
---

Every number in the labs of this volume comes from a meter, and a meter is a part of the circuit like any other. It has a model of its own: a resistor between its probes, a scale that is right only to some percent, and a rule for what it does with a voltage that changes in time. This section builds that model for a common handheld multimeter, from its data sheet [@fluke2020]. With it you can say how far to trust a reading, and often correct it.

## A voltmeter is a large resistor

On its DC volts range a digital multimeter is a chain of resistors of $\qty{10}{MΩ}$ in all between its probes. A converter inside reads the voltage across one end of the chain and takes almost no current itself (@fig:ckt-meters). So the model of the meter is a resistor of $\qty{10}{MΩ}$, with an ideal meter that reads the voltage across it. That resistance is the **input resistance** $R_\mathrm{in}$ of the meter, the resistance that a source sees when it drives the input. The data sheet of the Fluke 115, a common meter of this kind, gives more than $\qty{10}{MΩ}$ on DC volts and more than $\qty{5}{MΩ}$ on AC volts [@fluke2020].

::: figure fig:ckt-meters {fig=e2-01-meters width=1}
The models of a multimeter, the dashed frame. (a) On DC volts it is a resistor $R_\mathrm{in} = \qty{10}{MΩ}$ between its probes, with an ideal meter, the circle, that reads the voltage across it. (b) On amps it is a small resistor $R_\mathrm{in}$, the shunt and the fuse, in series with the circuit. The meter reads the voltage across the shunt, and the current is that voltage over the shunt. Each model is a load on the circuit that it measures.
:::

A source with the Thévenin equivalent $V_\mathrm{Th}$ and $R_\mathrm{Th}$ drives the meter as a load, so the meter reads
$$ V_\mathrm{m} = V_\mathrm{Th}\,\frac{R_\mathrm{in}}{R_\mathrm{Th} + R_\mathrm{in}} . $$ {#eq:ckt-meter-reading}
The reading is lower than the open-circuit voltage by the fraction $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in})$. This change of the quantity by the act of measuring it is the **loading error**. It is not a fault of the meter. A perfect meter of $\qty{10}{MΩ}$ has it, because it reads the voltage that is there once it is joined.

## The loading error and its correction

The loading error depends on one ratio, $R_\mathrm{Th}/R_\mathrm{in}$. For a battery, with $R_\mathrm{Th}$ of a few ohms, the error is a few parts in ten million, far below anything the meter can show. For the divider of megohms of @ex:ckt-meter-divider it is 5 % (@fig:ckt-meter-loading). The fix is to know $R_\mathrm{Th}$. Then @eq:ckt-meter-reading turns around:
$$ V_\mathrm{Th} = V_\mathrm{m}\left(1 + \frac{R_\mathrm{Th}}{R_\mathrm{in}}\right) . $$ {#eq:ckt-meter-correction}

::: figure fig:ckt-meter-loading {fig=e2-01-meter-loading interactive=ckt-meter-loading width=1}
The reading of a meter of $R_\mathrm{in} = \qty{10}{MΩ}$ on a divider of two equal resistors $R$ across $\qty{10.0}{V}$, against $R$ on a logarithmic scale. The true voltage is $\qty{5.00}{V}$ for every $R$ (dashed). Up to about $\qty{100}{kΩ}$ the reading is within 0.5 % of it; at $R = \qty{1}{MΩ}$ it is $\qty{4.76}{V}$, and at $R = \qty{100}{MΩ}$ it is a sixth of the true voltage. The dotted line marks $R = R_\mathrm{in}$, where the reading is a third of the $\qty{10.0}{V}$. On the site you can set the resistance of the two halves and the input resistance, and watch the reading and its error.
:::

::: example ex:ckt-meter-correct (Correcting a reading for the load of the meter)
*Problem.* The meter of @ex:ckt-meter-divider reads $\qty{4.76}{V}$ across the lower resistor of a divider of $\qty{1.0}{MΩ}$ and $\qty{1.0}{MΩ}$ on $\qty{10.0}{V}$. Its input resistance is $\qty{10}{MΩ}$. What is the voltage across the resistor with the meter taken away?

*Solution.* Seen from the meter, the divider has $R_\mathrm{Th} = \qty{0.50}{MΩ}$ (@ex:ckt-meter-divider). By @eq:ckt-meter-correction, $V_\mathrm{Th} = \qty{4.76}{V} \times (1 + 0.50/10) = \qty{4.76}{V} \times 1.05 = \qty{5.00}{V}$.

*Check.* The divider of two equal resistors gives half of $\qty{10.0}{V}$ with no load, $\qty{5.00}{V}$. The correction is only as good as the two resistances in it, and "more than $\qty{10}{MΩ}$" on a data sheet leaves room for error. If the input resistance is in fact $\qty{11}{MΩ}$, the right correction of the reading of $\qty{4.76}{V}$ is $\qty{4.76}{V} \times (1 + 0.50/11) = \qty{4.98}{V}$, not $\qty{5.00}{V}$. When the loading error is large, measure $R_\mathrm{in}$ of your own meter, or use a meter with a larger one.
:::

When $R_\mathrm{Th}$ is not known, a second reading finds it. Put a known resistor in series with the meter and read again. The two readings are two points of the same kind as the two loads of @ex:ckt-two-readings, and they fix both $V_\mathrm{Th}$ and $R_\mathrm{Th}$; @exr:ckt-meter-series works one through.

## An ammeter is a small resistor

To read a current, the meter goes into the circuit, in series, and the current flows through it. Inside, the current passes a small resistor, the shunt, and a fuse, and the meter reads the voltage across the shunt (@fig:ckt-meters). The model is a small resistor $R_\mathrm{in}$ in series with the circuit. The voltage across it, $IR_\mathrm{in}$, is the **burden voltage** of the meter: the voltage that the meter takes away from the circuit to measure it. The data sheet of the Fluke 115 gives a typical burden of $\qty{37}{mV}$ for each ampere on its $\qty{10}{A}$ input [@fluke2020]. Simpler meters often have a range of $\qty{20}{mA}$ with a shunt of $\qty{10}{Ω}$, so that the full current gives $\qty{200}{mV}$; that is a burden of $\qty{10}{mV}$ for each milliampere.

::: example ex:ckt-ammeter-burden (The burden of an ammeter in a small circuit)
*Problem.* A source of $\qty{1.5}{V}$ with no internal resistance drives a resistor of $\qty{100}{Ω}$. An ammeter on a range of $\qty{20}{mA}$, with $R_\mathrm{in} = \qty{10}{Ω}$, is put in series to read the current. What does it read, and what is its burden voltage?

*Solution.* Without the meter the current is $\qty{1.5}{V}/\qty{100}{Ω} = \qty{15.0}{mA}$. With the meter the loop has $\qty{110}{Ω}$, and the meter reads $\qty{1.5}{V}/\qty{110}{Ω} = \qty{13.6}{mA}$, 9 % low. Its burden voltage is $\qty{13.6}{mA} \times \qty{10}{Ω} = \qty{0.14}{V}$.

*Check.* Seen from the break where the meter goes in, the rest of the circuit is a Thévenin source with $R_\mathrm{Th} = \qty{100}{Ω}$. The meter is a load of $\qty{10}{Ω}$ on it, and the current falls by the factor $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in}) = 100/110$. The correction $I = I_\mathrm{m}(1 + R_\mathrm{in}/R_\mathrm{Th}) = \qty{13.6}{mA} \times 1.1 = \qty{15.0}{mA}$ gives back the current without the meter.
:::

So the two meters ask for opposite things. A voltmeter reads well when $R_\mathrm{in}$ is large next to the $R_\mathrm{Th}$ that it sees, and an ammeter reads well when $R_\mathrm{in}$ is small next to it. A burden of $\qty{0.14}{V}$ hardly matters in a circuit of $\qty{9}{V}$, but it is a tenth of a circuit of $\qty{1.5}{V}$. In the circuits of a diode or a transistor, where a tenth of a volt changes the current by a factor of about fifty, it can change everything. Often the better way to find a current is to read the voltage across a resistor that is already in the circuit, and divide by its measured resistance. The voltmeter then hardly loads the circuit at all.

## Small resistances: four wires

On its ohms range the meter drives a small known current through the part, below $\qty{350}{\mu A}$ for the Fluke 115, and reads the voltage across its own probes [@fluke2020]. The probes and their leads are in that path, and they have a few tenths of an ohm of their own. The finest step of the meter is $\qty{0.1}{Ω}$ on its lowest range. So a short copper wire, as the one of $\qty{1.0}{m}$ and $\qty{0.25}{mm^2}$ in @exr:ckt-wire-model with $\qty{0.067}{Ω}$, is lost in the leads.

The cure is to use separate wires for the current and for the voltage (@fig:ckt-four-wire). Two wires carry a larger current through the part. Two more wires join the voltmeter to the ends of the part itself, inside the points where the current enters and leaves. The voltmeter takes almost no current, so its own wires have almost no voltage across them, and it reads the voltage across the part between those points and nothing else. This is the four-wire method, also called the Kelvin method.

::: figure fig:ckt-four-wire {fig=e2-01-four-wire width=1}
The four-wire method for a small resistance $R_x$. A battery drives a current through a resistor of $\qty{47}{Ω}$ and the part. A voltmeter across the $\qty{47}{Ω}$ resistor gives the current. A second voltmeter, joined by its own wires at the inner points of the part, reads the voltage across the part only. The resistance of the current wires and of the contacts is outside the points that it reads.
:::

::: example ex:ckt-four-wire (The resistance of a metre of wire by four wires)
*Problem.* The wire of @exr:ckt-wire-model is joined in series with a resistor of $\qty{47}{Ω}$ to the 9 V battery of the opening. The voltage across the resistor reads $\qty{8.66}{V}$, and the voltage between two points on the wire $\qty{1.000}{m}$ apart reads $\qty{12.4}{mV}$ on the range of $\qty{600.0}{mV}$. Find the resistance of the wire, and the uncertainty that the accuracy of the meter, $\pm(0.5\,\% + 2 \text{ counts})$, gives to the second reading.

*Solution.* The current is $\qty{8.66}{V}/\qty{47}{Ω} = \qty{0.184}{A}$, so $R_x = \qty{12.4}{mV}/\qty{0.184}{A} = \qty{0.067}{Ω}$. On the range of $\qty{600.0}{mV}$ one count is $\qty{0.1}{mV}$, so the reading is good to $\pm(0.005 \times \qty{12.4}{mV} + \qty{0.2}{mV}) = \pm\qty{0.26}{mV}$, which is 2 %.

*Check.* The resistivity of copper gives $\qty{1.68e-8}{Ω m} \times \qty{1.0}{m}/\qty{0.25e-6}{m^2} = \qty{0.067}{Ω}$. The resistor of $\qty{47}{Ω}$ takes $\qty{1.6}{W}$ here, so it must be a resistor of $\qty{2}{W}$ joined for at most ten seconds, as in the lab of @sec:ckt-battery-lab.
:::

## Percent plus digits

A data sheet gives the accuracy of each range in two parts: a percent of the reading, and some counts, the steps of the last digit. The Fluke 115 has 6000 counts, so its ranges are $\qty{600.0}{mV}$, $\qty{6.000}{V}$, $\qty{60.00}{V}$ and $\qty{600.0}{V}$. On DC volts it gives $\pm(0.5\,\% + 2)$ on every range [@fluke2020]. A reading of $\qty{4.762}{V}$ on the range of $\qty{6.000}{V}$ is then good to $\pm(0.024 + 0.002)\ \mathrm{V} = \pm\qty{0.026}{V}$. A reading of $\qty{100.0}{mV}$ on the range of $\qty{600.0}{mV}$ is good to $\pm(0.5 + 0.2)\ \mathrm{mV} = \pm\qty{0.7}{mV}$.

Two lessons follow. The counts matter most for a small reading on a large range, so use the lowest range that holds the reading. A reading of $\qty{0.300}{V}$ on the range of $\qty{600.0}{V}$ shows as $\qty{0.3}{V}$, with an error of two counts, $\pm\qty{0.2}{V}$. And the percent part is mostly an error of the scale, the same factor for every reading on the range. It cancels in a ratio of two readings on the same range, as the drop of a battery under load over its open voltage. The lab of @sec:ckt-battery-lab uses that.

The accuracy of a data sheet is about the voltage at the probes. It does not include the loading error. In @ex:ckt-meter-correct the meter was within $\pm\qty{0.026}{V}$ of the $\qty{4.76}{V}$ at its probes, while the voltage without the meter was $\qty{0.24}{V}$ higher. A meter can be exact and the reading still wrong for the question you ask.

## Mean or rms

On DC volts the meter reads the mean of the voltage over a fraction of a second. It shows four readings each second, and it rejects a ripple at $\qty{50}{Hz}$ or $\qty{60}{Hz}$ by more than 60 decibels, a factor of a thousand in voltage [@fluke2020]. On AC volts a true-rms meter reads the rms value of E1, Chapter 11, but of the part of the voltage that changes: the input is coupled through a capacitor that blocks the mean. The Fluke 115 is specified for this from $\qty{45}{Hz}$ to $\qty{500}{Hz}$ [@fluke2020]. A cheaper meter is often not true-rms: it measures the mean of the size of the changing part and multiplies by $1.11$, the ratio of the rms to that mean for a sine wave. Such a meter reads a sine wave correctly and any other wave wrongly, as the square wave of @fig:ckt-mean-rms shows.

::: figure fig:ckt-mean-rms {fig=e2-01-mean-rms width=1}
A square wave from $\qty{0}{V}$ to $\qty{5.0}{V}$, on half the time. On DC volts the meter reads its mean, $\qty{2.5}{V}$ (dashed). Its changing part goes from $-\qty{2.5}{V}$ to $+\qty{2.5}{V}$, so a true-rms meter on AC volts reads $\qty{2.5}{V}$; a meter that is right only for a sine wave reads $\qty{2.78}{V}$. The rms of the whole wave, $\qty{3.54}{V}$ (dotted), is what sets the power in a resistor, and no single range of the meter shows it.
:::

Take a square wave from $\qty{0}{V}$ to $\qty{5.0}{V}$ that is on half of the time, as a pin of a microcontroller gives (@fig:ckt-mean-rms). On DC volts the meter reads $\qty{2.5}{V}$. The changing part is $\pm\qty{2.5}{V}$, so a true-rms meter on AC volts also reads $\qty{2.5}{V}$, and the meter that is right only for a sine wave reads $1.11 \times \qty{2.5}{V} = \qty{2.78}{V}$. The power that the wave gives to a resistor is set by the rms of the whole wave, $\qty{5.0}{V}/\sqrt{2} = \qty{3.54}{V}$. That is $\sqrt{2.5^2 + 2.5^2}$ volts: the squares of the mean and of the rms of the changing part add. So for a wave that is not a sine, read both ranges, and know which kind of meter you have.

::: check chk:ckt-multimeter
1. A meter of $\qty{10}{MΩ}$ reads a source with $R_\mathrm{Th} = \qty{100}{kΩ}$. By what percent is it low?
2. A reading of $\qty{1.234}{V}$ is on the range of $\qty{6.000}{V}$ of a meter with $\pm(0.5\,\% + 2)$. Give the range of true voltages.
3. An ammeter of $R_\mathrm{in} = \qty{1.0}{Ω}$ is put into a loop with $\qty{9.0}{V}$ and $\qty{10}{Ω}$. Find the reading and the burden voltage.
4. A wave is $\qty{3.0}{V}$ for half the time and $\qty{1.0}{V}$ for the other half. What does a meter read on DC volts, and a true-rms meter on AC volts?
:::
