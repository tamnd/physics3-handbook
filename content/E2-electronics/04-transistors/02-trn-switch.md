---
title: The transistor as a switch
---

The simplest job of a transistor is to switch a load on and off. The pin of a board cannot give the current of a lamp or a relay. It can give the small base current that lets a transistor carry it. This section designs such a switch from two data sheets, the one of the 2N3904 and the one of the microcontroller of an Arduino Uno. It finds the base resistor, checks that the transistor is fully on, and finds the power it wastes. Then it switches a coil and finds out what the diode across the coil of @fig:trn-opening is for.

## A lamp from a pin

::: figure fig:trn-switch {fig=e2-04-switch width=0.7}
A pin of $\qty{0}{V}$ or $\qty{5}{V}$ drives the base of a 2N3904 through $\qty{470}{Ω}$. The collector switches a lamp of LEDs, rated $\qty{12}{V}$ and $\qty{60}{mA}$, to the ground. With the pin high, the base takes $\qty{6.7}{mA}$ to $\qty{9.3}{mA}$ and the transistor saturates. With the pin low, no base current flows and the lamp is dark.
:::

@fig:trn-switch shows the usual circuit. The transistor sits between the load and the ground, so its emitter is at $\qty{0}{V}$, the ground of the board. A resistor joins the pin to the base. With the pin low, the base gets no current and the transistor is cut off. With the pin high, a current flows into the base, and the transistor turns on. The load has its own supply, here $\qty{12}{V}$, which need not be the supply of the board. Only the grounds must be joined.

A switch should be fully on, not partly on. In the active region the transistor would take part of the voltage of the supply, and with it a large power. In saturation it takes only $V_\mathrm{CE} \approx \qty{0.2}{V}$. To saturate, the base current must be more than the load current divided by $\beta$, for the smallest $\beta$ of the data sheet. The outside circuit then limits the collector current, not the transistor. Designers give a generous margin. The data sheet of the 2N3904 gives the saturation voltage at $I_\mathrm{C}/I_\mathrm{B} = 10$. That is the usual choice: a base current of a tenth of the load current.

::: example ex:trn-lamp (The base resistor of a lamp switch)
*Problem.* A lamp takes $\qty{60}{mA}$ from $\qty{12}{V}$. A 2N3904 switches it from a pin of an Arduino Uno, as in @fig:trn-switch. Choose the base resistor. Check the current of the pin, and find the voltage of the lamp and the power of the transistor.

*Solution.* Aim for $I_\mathrm{B} = \qty{60}{mA}/10 = \qty{6.0}{mA}$. The pin gives at least $\qty{4.1}{V}$ when it supplies $\qty{20}{mA}$ [@atmel2015atmega328p]. The data sheet of the transistor allows $V_\mathrm{BE}$ up to $\qty{0.95}{V}$ in saturation [@onsemi2021bjt]. So the resistor must be at most
$$ R = \frac{\qty{4.1}{V} - \qty{0.95}{V}}{\qty{6.0}{mA}} = \qty{525}{Ω} . $$
The standard value below is $\qty{470}{Ω}$. It gives at least $(\qty{4.1}{V} - \qty{0.95}{V})/\qty{470}{Ω} = \qty{6.7}{mA}$. At most, with a pin at $\qty{5.0}{V}$ and $V_\mathrm{BE} = \qty{0.65}{V}$, it gives $(\qty{5.0}{V} - \qty{0.65}{V})/\qty{470}{Ω} = \qty{9.3}{mA}$. The data sheet gives $V_\mathrm{CE}$ at most $\qty{0.3}{V}$ at $\qty{50}{mA}$ with $\qty{5}{mA}$ of base current. So the lamp gets at least $\qty{11.7}{V}$, and the transistor takes at most $\qty{0.3}{V} \times \qty{60}{mA} = \qty{18}{mW}$.

*Check.* The smallest gain at $\qty{50}{mA}$ is 60, so $\qty{1.0}{mA}$ of base current would be enough; $\qty{6.7}{mA}$ is more than six times that. The pin gives less than half of its $\qty{20}{mA}$, and far less than its limit of $\qty{40}{mA}$. The transistor takes 3 % of its $\qty{625}{mW}$.
:::

Why not make the base current larger still, to be safe? The pin has limits of its own, and the board has a limit for all its pins together. The resistor of the base also must not be left out. The base and the emitter form a diode. A pin at $\qty{5}{V}$ joined straight to it would drive a current that only the pin limits. A saturated transistor is also slow to turn off. The charge that the extra base current stores in the base must flow out first. For the 2N3904 that takes up to $\qty{200}{ns}$ [@onsemi2021bjt], nothing for a lamp but too long for a fast signal.

## The load line of a relay

::: figure fig:trn-saturation {fig=e2-04-saturation width=0.9}
The output curves of the 2N3904 model for base currents of $\qty{0.1}{mA}$ to $\qty{0.4}{mA}$ and $\qty{6.7}{mA}$. The straight line is the load line of the relay coil of @fig:trn-opening, $\qty{70}{Ω}$ from $\qty{5}{V}$. Off, the transistor has $\qty{5}{V}$ and no current. Half on, with $\qty{0.2}{mA}$ of base current, it has $\qty{2.85}{V}$ and $\qty{31}{mA}$, and turns $\qty{87}{mW}$ into heat. On, with $\qty{6.7}{mA}$, it has $\qty{0.17}{V}$ and $\qty{69}{mA}$, and turns only $\qty{12}{mW}$ into heat.
:::

The coil of the relay of @fig:trn-opening has a resistance of $\qty{70}{Ω}$ and needs $\qty{5}{V}$. With the transistor below the coil, its voltage and current obey the load line of Chapter 1, @eq:ckt-load-line:
$$ I_\mathrm{C} = \frac{\qty{5.0}{V} - V_\mathrm{CE}}{\qty{70}{Ω}} . $$
@fig:trn-saturation draws the line on the output curves. The operating point is where it crosses the curve of the base current. Every point of the line between the two ends is a possible state of the switch.

With no base current, the point sits at the right end, $\qty{5}{V}$ and no current. With a base current of $\qty{0.2}{mA}$, it sits in the middle of the line, at $\qty{2.85}{V}$ and $\qty{31}{mA}$. The coil gets less than half its voltage, so the relay may not pull in. The transistor turns $\qty{2.85}{V} \times \qty{30.7}{mA} = \qty{87}{mW}$ into heat. With the $\qty{6.7}{mA}$ of the base resistor of @ex:trn-lamp, the curve of the base current rises almost straight up at the left edge. The point slides down to $\qty{0.17}{V}$ and $\qty{69}{mA}$, the coil gets $\qty{4.83}{V}$, and the transistor takes $\qty{12}{mW}$. A switch should spend its time at the two ends of the line. It should cross the middle, where the power is largest, quickly.

## The diode across the coil

The coil of the relay is also an inductor. Its inductance depends on the relay. A value of about $\qty{0.10}{H}$ is common for a small relay of $\qty{5}{V}$; a meter of inductance gives the value of yours. When the transistor turns off, the current of the coil cannot stop at once. In E1 you saw the spark that this makes at an open switch (@fig:lac-flyback). Here the open switch is the transistor, and the spark would happen inside it.

::: figure fig:trn-flyback {fig=e2-04-flyback width=1}
(a) The coil of a relay, $\qty{70}{Ω}$ and $\qty{0.10}{H}$, switched by a 2N3904, with a 1N4148 across the coil. (b) The current of the coil after the transistor turns off at $t = 0$. With the diode (solid), the current goes round through the diode and dies away in $\qty{2.9}{ms}$, while the collector stays below $\qty{5.9}{V}$. With no diode (dashed), the voltage of the collector rises until the transistor breaks down, and the current stops within $\qty{0.12}{ms}$. Breakdown at $\qty{60}{V}$ is assumed.
:::

How large would the voltage be? The coil stores $\tfrac12 LI^2 = \tfrac12 \times \qty{0.10}{H} \times (\qty{69}{mA})^2 = \qty{0.24}{mJ}$. With nowhere else to go, its current charges the capacitance of the transistor and the wires, about $\qty{50}{pF}$. As in @est:lac-spark, the voltage would reach $I\sqrt{L/C}$, about $\qty{3}{kV}$. Long before that, the junction of the collector breaks down, somewhere above the $\qty{40}{V}$ of the data sheet. The breakdown carries the current of the coil for a tenth of a millisecond. It turns the energy into heat in a tiny spot of the crystal. One such pulse may not kill the transistor, but a relay switches thousands of times.

::: definition def:trn-flyback (Flyback diode)
A **flyback diode** is a diode across an inductive load, with its cathode on the positive end, so that it blocks while the load is on. When the switch turns off, it gives the current of the load a closed path. It holds the voltage at the switch to the supply voltage plus one diode drop.
:::

With the diode in place, the current of the coil turns off the transistor and goes round through the diode, as in @fig:trn-flyback. The collector sits one diode drop above the supply, at $\qty{5}{V} + \qty{0.84}{V} = \qty{5.84}{V}$, where the 1N4148 carries $\qty{69}{mA}$. The energy of the coil goes into its own resistance and into the diode. The diode has to carry the full current of the coil for a moment. A 1N4148 can do that: it is rated for $\qty{300}{mA}$ steady [@vishay2024diode].

::: example ex:trn-flyback (How long the coil holds on)
*Problem.* The coil of @fig:trn-flyback carries $I_0 = \qty{69}{mA}$ when the transistor turns off. Take the drop of the diode as a constant $V_\mathrm{D} = \qty{0.8}{V}$. How long does the current take to reach zero?

*Solution.* Round the loop, the coil drives its current through its resistance and the diode: $L\,\mathrm{d}I/\mathrm{d}t = -(RI + V_\mathrm{D})$. The solution that starts at $I_0$ is
$$ I(t) = \left(I_0 + \frac{V_\mathrm{D}}{R}\right)\mathrm{e}^{-t/\tau} - \frac{V_\mathrm{D}}{R} , \qquad \tau = \frac{L}{R} = \frac{\qty{0.10}{H}}{\qty{70}{Ω}} = \qty{1.43}{ms} . $$
It reaches zero at
$$ t_0 = \tau\ln\left(1 + \frac{RI_0}{V_\mathrm{D}}\right) = \qty{1.43}{ms} \times \ln\left(1 + \frac{\qty{70}{Ω} \times \qty{69}{mA}}{\qty{0.8}{V}}\right) = \qty{2.8}{ms} . $$

*Check.* With no drop in the diode, the current would fall as @eq:lac-lr-fall and never reach zero. The drop makes it end. The curve of @fig:trn-flyback, which uses the true curve of the 1N4148, gives $\qty{2.9}{ms}$. The drop of a real diode is smaller at small currents, so the end comes a little later.
:::

The diode has a price. While the current of the coil dies away, the relay stays closed. It opens only when the current falls below its release current, often a tenth of the full current. In @fig:trn-flyback that takes about $\qty{2}{ms}$, a delay that does not matter for a pump. For a faster release, a Zener diode in series with the flyback diode lets the collector rise higher, and the current falls faster. The collector must then stay below the $\qty{40}{V}$ of the transistor. The same diode protects the switch of a motor, a solenoid or a valve; every coil needs one.

::: check chk:trn-switch
1. A 2N3904 must switch $\qty{100}{mA}$ from a pin of $\qty{5.0}{V}$. With a forced gain of 10 and $V_\mathrm{BE} = \qty{0.95}{V}$, what base resistor does it need? Is the current of the pin allowed?
2. On the load line of @fig:trn-saturation, at which $V_\mathrm{CE}$ is the power of the transistor largest, and how large is it?
3. Which way round does the flyback diode go: its cathode on the supply or on the collector? What happens to the transistor if it is put in the other way round?
4. A coil of $\qty{0.20}{H}$ and $\qty{100}{Ω}$ carries $\qty{50}{mA}$. Find the energy it stores, and the voltage of the collector with a flyback diode from a supply of $\qty{5}{V}$.
:::
