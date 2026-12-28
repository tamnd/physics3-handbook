---
title: The exponential law
---

The readings of the 1N4148 in @sec:dio-one-way had a pattern. From $\qty{0.1}{mA}$ to $\qty{1}{mA}$ the voltage grew by $\qty{0.13}{V}$, from $\qty{1}{mA}$ to $\qty{10}{mA}$ by $\qty{0.11}{V}$, and from $\qty{10}{mA}$ to $\qty{100}{mA}$ by $\qty{0.14}{V}$. Each factor of ten in the current adds about the same voltage. A rule of that kind has a name: the voltage is a logarithm of the current, and the current is an exponential of the voltage. This section gives the exponential law of the diode and says where it comes from. Then it answers three questions: how the voltage changes with the current, how a diode treats a small signal, and what the temperature does.

## A straight line on a log scale

::: figure fig:dio-log-curve {fig=e2-03-log-curve width=0.9}
The forward current of the 1N4148 at $\qty{25}{°C}$ on a log scale, from $\qty{1}{\mu A}$ to $\qty{100}{mA}$, against its voltage. The points are read from the data sheet [@vishay2024diode]. The solid line is @eq:dio-shockley with $n = 2.0$ and $I_\mathrm{S} = \qty{6.8}{nA}$, with a series resistance of $\qty{0.2}{Ω}$ that bends it at the top. Over most of the range it is straight, with a rise of $\qty{118}{mV}$ for each factor of ten in the current. The dashed line has the slope of an ideal diode, $n = 1$: $\qty{59}{mV}$ for each factor of ten.
:::

Draw the current on a log scale, as @fig:dio-log-curve does. The curve that bent so sharply on a linear scale becomes a straight line. It runs over four factors of ten in the current, from $\qty{1}{\mu A}$ to $\qty{10}{mA}$, and bends only at the top. There the resistance of the silicon and of the leads starts to take a part of the voltage. A straight line on this plot means $\ln I = a + bV$, so $I$ is an exponential of $V$. The same law holds for every silicon diode, and also for the diodes made of other materials, each with its own two numbers.

::: law law:dio-shockley (The diode law) {lean="none: an empirical law with a fitted ideality factor; the evidence is the measured curve of each diode, as in the data sheet of the 1N4148"}
The current of a diode at the voltage $V_\mathrm{D}$ is
$$ I_\mathrm{D} = I_\mathrm{S}\left(\mathrm{e}^{V_\mathrm{D}/(nV_\mathrm{T})} - 1\right) , \qquad V_\mathrm{T} = \frac{k_\mathrm{B}T}{e} , $$ {#eq:dio-shockley}
where $T$ is the temperature of the junction and $V_\mathrm{T}$ is the *thermal voltage*. The saturation current of the diode is $I_\mathrm{S}$, and its **ideality factor** $n$ is a pure number between 1 and 2.
:::

Each part of the law has a meaning. The thermal voltage is the energy $k_\mathrm{B}T$ of the heat motion, in volts: at $\qty{25}{°C}$ it is $\const{k_B} \times \qty{298.15}{K}/\const{e} = \qty{25.7}{mV}$. The *saturation current* $I_\mathrm{S}$ is tiny, a few nanoamperes in a small silicon diode, and it sets where the curve lies along the voltage axis. The ideality factor $n$ sets its slope. For a forward voltage of a few tenths of a volt the exponential is huge, and the $-1$ does not matter. For a reverse voltage of more than a few $nV_\mathrm{T}$ the exponential is close to zero, and the current is $-I_\mathrm{S}$, whatever the voltage. That is the small reverse current of the diode, and the reason for the name "saturation".

Why an exponential? Recall the barrier of @sec:dio-one-way. The carriers on each side of the junction have a spread of energies, and the number with an energy above $E$ falls as $\mathrm{e}^{-E/(k_\mathrm{B}T)}$. Only the carriers above the top of the barrier cross. A forward voltage $V_\mathrm{D}$ lowers the barrier by $eV_\mathrm{D}$, so it multiplies the number that cross by $\mathrm{e}^{eV_\mathrm{D}/(k_\mathrm{B}T)} = \mathrm{e}^{V_\mathrm{D}/V_\mathrm{T}}$. The flow the other way does not depend on the voltage, and it gives the $-I_\mathrm{S}$. William Shockley worked this out in 1949 and found $n = 1$ [@shockley1949]. In a real diode some carriers meet and vanish inside the depletion region itself, and that part of the current grows as $\mathrm{e}^{V_\mathrm{D}/(2V_\mathrm{T})}$. So a real diode has an $n$ between 1 and 2, and it is found by a fit to its curve. For the 1N4148, the fit of @fig:dio-log-curve gives $n = 2.0$.

## Sixty millivolts for each factor of ten

The law is easier to use the other way round. For a forward current much larger than $I_\mathrm{S}$, drop the $-1$ and take the logarithm:
$$ V_\mathrm{D} = nV_\mathrm{T}\ln\frac{I_\mathrm{D}}{I_\mathrm{S}} . $$ {#eq:dio-voltage}
Two currents $I_1$ and $I_2$ then give voltages that differ by $nV_\mathrm{T}\ln(I_2/I_1)$, and $I_\mathrm{S}$ cancels. For a factor of ten,
$$ \Delta V_\mathrm{D} = nV_\mathrm{T}\ln 10 = n \times \qty{59.2}{mV} \qquad \text{at } \qty{25}{°C} . $$ {#eq:dio-decade}
An ideal diode adds about $\qty{60}{mV}$ for each factor of ten in its current, and a diode with $n = 2$ about $\qty{120}{mV}$. This is the most useful number about a diode. It says that the voltage of a conducting diode hardly depends on its current, and it says by how much.

::: example ex:dio-decade (From 1 mA to 10 mA)
*Problem.* The data sheet of the 1N4148 gives about $\qty{0.62}{V}$ at $\qty{1}{mA}$ and $\qty{0.73}{V}$ at $\qty{10}{mA}$, at $\qty{25}{°C}$. Find the ideality factor from these two readings, and the saturation current. Then predict the voltage at $\qty{3}{mA}$.

*Solution.* By @eq:dio-decade, $n = (\qty{0.73}{V} - \qty{0.62}{V})/(\qty{25.69}{mV} \times \ln 10) = 1.86$. Then @eq:dio-voltage gives
$$ I_\mathrm{S} = I_\mathrm{D}\,\mathrm{e}^{-V_\mathrm{D}/(nV_\mathrm{T})} = \qty{1.0}{mA} \times \mathrm{e}^{-\qty{0.62}{V}/(1.86 \times \qty{25.69}{mV})} = \qty{2.3}{nA} . $$
At $\qty{3}{mA}$, $V_\mathrm{D} = \qty{0.62}{V} + 1.86 \times \qty{25.69}{mV} \times \ln 3 = \qty{0.67}{V}$.

*Check.* Ten times the current adds $\qty{0.11}{V}$ to the voltage, not ten times the voltage. That is the answer to the question of @fig:dio-predict. The readings are good to about $\qty{0.01}{V}$ each, so their difference is good to about $\qty{0.014}{V}$, and $n$ only to about $\pm 0.2$. The fit through all four readings, with the series resistance, gives $n = 2.0$, inside that range. $I_\mathrm{S}$ changes much more: the fit gives $\qty{6.8}{nA}$, three times as much. $I_\mathrm{S}$ is a number that makes the fit work, not a current that you can measure.
:::

The last line of the check is worth a second look. The reverse current of a real 1N4148 is about $\qty{10}{nA}$ at $\qty{20}{V}$ [@vishay2024diode]. That is the same size as $I_\mathrm{S}$, but not the same number. A part of the reverse current comes from the surface of the crystal and from carriers made in the junction. A fitted $I_\mathrm{S}$ belongs to the forward curve.

## A small signal on a diode

::: figure fig:dio-small-signal {fig=e2-03-small-signal width=0.9}
The curve of the 1N4148 near $\qty{1}{mA}$, on linear scales. The tangent at the operating point, $\qty{1.02}{mA}$ and $\qty{0.613}{V}$, has the slope $1/r_\mathrm{d}$ with $r_\mathrm{d} = nV_\mathrm{T}/I_\mathrm{D} = \qty{50}{Ω}$. For a change of a few millivolts the curve and its tangent cannot be told apart.
:::

Many circuits hold a diode at a steady current and put a small change on top of it. What does the diode do to the change? Chapter 1 promised the answer: near one operating point, replace the curve by its tangent (@fig:dio-small-signal). The slope of @eq:dio-shockley is
$$ \frac{\mathrm{d}I_\mathrm{D}}{\mathrm{d}V_\mathrm{D}} = \frac{I_\mathrm{S}}{nV_\mathrm{T}}\,\mathrm{e}^{V_\mathrm{D}/(nV_\mathrm{T})} \approx \frac{I_\mathrm{D}}{nV_\mathrm{T}} , \qquad\text{so}\qquad r_\mathrm{d} = \frac{nV_\mathrm{T}}{I_\mathrm{D}} . $$ {#eq:dio-rd}
For small changes the diode acts as a resistor of $r_\mathrm{d}$, the *dynamic resistance*. It depends only on the current and on $n$, not on the size or the make of the diode. A 1N4148 at $\qty{1}{mA}$, with $n = 2.0$, has $r_\mathrm{d} = \qty{51}{Ω}$, and at $\qty{10}{mA}$ it has $\qty{5.1}{Ω}$. The line of the third model in @sec:dio-one-way had $r = \qty{12}{Ω}$. That was the slope of a chord between two points far apart; $r_\mathrm{d}$ is the slope at one point.

::: example ex:dio-small-signal (A diode that holds its voltage)
*Problem.* A 1N4148 is fed from a source of $\qty{5.0}{V}$ through $\qty{4.3}{kΩ}$. The source rises by $\qty{0.50}{V}$. By how much does the voltage of the diode change?

*Solution.* At $\qty{5.0}{V}$ the load line and the curve meet at $\qty{0.613}{V}$ and $I_\mathrm{D} = (\qty{5.0}{V} - \qty{0.613}{V})/\qty{4.3}{kΩ} = \qty{1.02}{mA}$. There $r_\mathrm{d} = 2.0 \times \qty{25.69}{mV}/\qty{1.02}{mA} = \qty{50}{Ω}$. For the change, the source sees a divider of $\qty{4.3}{kΩ}$ on top and $r_\mathrm{d}$ below, so
$$ \Delta V_\mathrm{D} = \qty{0.50}{V} \times \frac{\qty{50}{Ω}}{\qty{4300}{Ω} + \qty{50}{Ω}} = \qty{5.8}{mV} . $$

*Check.* The curve itself gives $\qty{0.618}{V}$ at $\qty{5.5}{V}$, a change of $\qty{5.5}{mV}$. The tangent is good to 5 percent here, because the current changed by 11 percent and the curve bends a little over that range. A change of the source of 10 percent moved the diode by 1 percent of its voltage: a diode is a rough reference of voltage.
:::

## The temperature of the junction

::: figure fig:dio-temperature {fig=e2-03-temperature width=0.9}
The forward voltage of the 1N4148 against the temperature of its junction, from $\qty{-40}{°C}$ to $\qty{150}{°C}$, at four steady currents, read from the data sheet [@vishay2024diode]. Each line falls: by $\qty{2.2}{mV}$ for each kelvin at $\qty{0.1}{mA}$, by $\qty{1.8}{mV/K}$ at $\qty{1}{mA}$, by $\qty{1.5}{mV/K}$ at $\qty{10}{mA}$ and by $\qty{1.1}{mV/K}$ at $\qty{100}{mA}$.
:::

The law has $T$ in it twice. Does a hot diode then need more voltage at the same current, or less? The thermal voltage grows with the temperature, so a hot diode should need more voltage. But $I_\mathrm{S}$ grows much faster, because the heat frees more carriers. In silicon $I_\mathrm{S}$ grows by roughly a tenth for each kelvin, and it doubles every 5 to 10 kelvin. So at a fixed current the voltage of a diode falls as it warms. The data sheet of the 1N4148 shows it (@fig:dio-temperature). At $\qty{1}{mA}$ the voltage falls by about $\qty{1.8}{mV}$ for each kelvin, and at smaller currents by a little more. The rule of thumb for any silicon diode is $\qty{-2}{mV/K}$.

That makes a diode a cheap thermometer. Feed a 1N4148 with a steady $\qty{1}{mA}$, and a meter that reads to $\qty{1}{mV}$ resolves about half a kelvin. Many chips measure their own temperature in this way. Two currents in a fixed ratio do even better. By @eq:dio-voltage their difference of voltage is $nV_\mathrm{T}\ln(I_2/I_1)$: it is proportional to $T$ itself, and $I_\mathrm{S}$ drops out.

The temperature that counts is that of the junction, not of the room. A diode warms itself with the power $I_\mathrm{D}V_\mathrm{D}$. The data sheet gives the thermal resistance from the junction to the air, $\qty{350}{K/W}$ for a 1N4148 with short leads. Each watt in the diode lifts the junction $\qty{350}{K}$ above the air.

::: example ex:dio-self-heating (A diode that warms itself)
*Problem.* A 1N4148 carries a steady $\qty{100}{mA}$ in air at $\qty{25}{°C}$. Its voltage at first is $\qty{0.87}{V}$. Find the power in it, the rise of the temperature of its junction, and the voltage once it is warm.

*Solution.* The power is $\qty{100}{mA} \times \qty{0.87}{V} = \qty{87}{mW}$. The junction rises by $\qty{87}{mW} \times \qty{350}{K/W} = \qty{30}{K}$, to $\qty{55}{°C}$. At $\qty{100}{mA}$ the voltage falls by $\qty{1.1}{mV/K}$, so it falls by $\qty{30}{K} \times \qty{1.1}{mV/K} = \qty{0.033}{V}$, to $\qty{0.84}{V}$.

*Check.* The power is about a sixth of the limit of $\qty{500}{mW}$, and the junction stays far below its limit of $\qty{175}{°C}$. The change of the voltage is small, but it is about as large as the effect of doubling the current, $2.0 \times \qty{25.69}{mV} \times \ln 2 = \qty{0.036}{V}$. A reading of a diode at a large current drifts for some seconds while the junction warms. For that reason the lab of this chapter keeps the currents small.
:::

The fall of the voltage with the temperature has one danger. Two diodes in parallel, meant to share a current, never share it fairly. The one that carries more warms more, its voltage falls, and it takes still more of the current. So diodes are not put in parallel to carry a larger current without a small resistor in series with each.

::: check chk:dio-shockley
1. Find the thermal voltage at $\qty{0}{°C}$ and at $\qty{100}{°C}$.
2. A diode with $n = 1.0$ carries $\qty{2.0}{mA}$ at $\qty{0.600}{V}$. Find its voltage at $\qty{20}{mA}$ and at $\qty{0.20}{mA}$, at $\qty{25}{°C}$.
3. Find the dynamic resistance of a diode with $n = 1.5$ at $\qty{0.10}{mA}$ and at $\qty{5.0}{mA}$, at $\qty{25}{°C}$.
4. A 1N4148 reads $\qty{0.615}{V}$ at $\qty{1}{mA}$ in a cold room at $\qty{15}{°C}$. What does it read at $\qty{35}{°C}$, at the same current?
:::
