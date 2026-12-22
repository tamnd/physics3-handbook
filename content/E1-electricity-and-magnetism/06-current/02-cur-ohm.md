---
title: Ohm's law and resistivity
---

A battery keeps a potential difference $V$ between the two ends of a wire, and a current $I$ flows. If you double $V$, what happens to $I$? The answer depends on the material, but for a metal at a constant temperature it is simple: the current doubles too. In this section we find this law, give it a number for each material, explain it with a model of the electrons in a metal, and see where it fails.

## Ohm's measurements

In 1826 Georg Simon Ohm, a teacher of mathematics and physics in Cologne, did the first careful measurements of current against the length of a wire [@ohm1826]. The batteries of his time, piles of zinc and copper discs in acid, did not give a steady current. So he used a thermocouple, a bar of bismuth joined to copper, with one joint in boiling water and the other in ice. A thermocouple gives a small voltage that stays steady as long as the two temperatures stay the same.

::: experiment xp:cur-ohm (Ohm's wires)
Ohm put copper wires of eight different lengths $x$, one at a time, between the ends of his thermocouple [@ohm1826]. Above each wire he hung a magnetic needle from a thin torsion wire. The current in the wire turned the needle, and Ohm turned the head of the torsion wire back until the needle was again in its first place. The angle $X$ of the head measured the force of the current on the needle, which is proportional to the current (Chapters 7 and 8 show why). All eight readings fit one formula,
$$ X = \frac{a}{b + x} , $$
with two constants $a$ and $b$. When he changed the temperatures of the joints, $a$ changed but $b$ stayed the same. In the next year he gave the theory in a book [@ohm1827].
:::

In today's words, $a$ is proportional to the voltage of the thermocouple, $x$ to the resistance of the test wire, and $b$ to the resistance of the thermocouple and the rest of the circuit. The current is the voltage divided by the total resistance. A longer wire gives less current, and a larger voltage gives more current in proportion.

## Resistance and Ohm's law

::: definition def:cur-resistance (Resistance)
A potential difference $V$ between the two ends of a body drives the current $I$ through it. The **resistance** of the body is
$$ R = \frac{V}{I} . $$ {#eq:cur-resistance}
Its unit is the ohm, $\qty{1}{Ω} = \qty{1}{V/A}$.
:::

This definition holds for any body, but it is useful only when $R$ does not change with $V$. For many materials that is true.

::: law law:cur-ohm (Ohm's law) {evidence=xp:cur-ohm lean="none: an empirical law of materials; the evidence is the measurements of this section, and it fails for many parts"}
For a metal at a constant temperature, the current is proportional to the potential difference. The resistance $R$ does not depend on $V$ or $I$, and
$$ V = IR . $$ {#eq:cur-ohm}
:::

**Ohm's law** is not a law of nature in the sense of the conservation of charge. It is a property of some materials, under some conditions. A part that obeys it is called ohmic, and its graph of $I$ against $V$ is a straight line through the origin. @fig:cur-iv-curves shows such a line, and two parts that do not obey the law. The filament of a lamp gets hot when the current grows, and hot tungsten has a larger resistance than cold tungsten. A light-emitting diode (LED) is made of two layers of a semiconductor, and it lets almost no current pass below a threshold voltage, and none at all in the other direction. For both parts, $V/I$ still gives a resistance at each point, but it is not a constant.

::: figure fig:cur-iv-curves {fig=e1-06-iv-curves width=1}
Current against voltage for three parts. (a) A resistor of $\qty{20}{Ω}$: a straight line through the origin. (b) A lamp rated $\qty{6}{V}$, $\qty{0.3}{A}$, from a model of its tungsten filament: the cold filament has a resistance near $\qty{1.3}{Ω}$, and the hot one $\qty{20}{Ω}$, so the curve starts steep and bends over. The dashed line is the resistor of (a). (c) A red LED, from a simple model of a diode: almost no current below $\qty{1.6}{V}$, then a fast rise.
:::

## Resistivity

Two copper wires of the same length can have resistances that differ by a large factor, if one is thick and the other thin. To find a number for copper itself, we look at the field and the current density at one point.

::: definition def:cur-resistivity (Conductivity and resistivity)
In an ohmic material the current density at each point is proportional to the field at that point:
$$ \mathbf{J} = \sigma\mathbf{E} . $$ {#eq:cur-ohm-local}
The constant $\sigma$ is the **conductivity** of the material, in siemens per metre, $\qty{1}{S/m} = \qty{1}{A/(V m)}$. Its inverse $\rho = 1/\sigma$ is the **resistivity**, in ohm metres, $\mathrm{Ω\,m}$.
:::

This is Ohm's law at one point. It holds in a material whose conductivity is the same in all directions, as in a metal or salt water. The resistivity depends on the material and on its temperature, but not on its shape. In this chapter $\rho$ is the resistivity, not the charge density.

::: derivation der:cur-wire-resistance (The resistance of a uniform wire)
A wire of length $L$ and cross section $A$ has the potential difference $V$ between its ends, as in @fig:cur-wire-resistance(a). In a steady current the field is uniform along the wire and has the size $E = V/L$. The current density is the same over the whole section, $J = I/A$. By @eq:cur-ohm-local,
$$ \frac{I}{A} = \frac{1}{\rho}\,\frac{V}{L} , \qquad\text{so}\qquad R = \frac{V}{I} = \frac{\rho L}{A} . $$ {#eq:cur-wire-resistance}
:::

::: figure fig:cur-wire-resistance {fig=e1-06-wire-resistance width=1}
(a) A wire of length $L$ and cross section $A$, with the potential $V$ at one end and $0$ at the other. Inside it the field $\mathbf{E}$ is uniform. (b) Two such wires end to end need $2V$ for the same current: the resistance doubles. (c) Two wires side by side carry $2I$ with the same $V$: the resistance halves.
:::

@fig:cur-wire-resistance(b) and (c) show the result without algebra. A wire twice as long is two wires end to end, and each one needs the voltage $V$ for the current $I$. A wire with twice the area is two wires side by side, and each one carries $I$. So $R$ grows in proportion to $L$ and falls in proportion to $A$.

The table gives the resistivity of three metals near room temperature, from the reference tables of the data set `resistivity-nist` [@matula1979; @desai1984a; @desai1984b].

| Metal | $\rho$ at $\qty{293}{K}$ ($10^{-8}\ \mathrm{Ω\,m}$) | Uncertainty |
| --- | --- | --- |
| copper | 1.678 | 0.5 % |
| aluminium | 2.65 | 1 % |
| tungsten | 5.28 | 3 % |

Copper conducts best of the three, and it is the metal of most wires. Aluminium has a 60 % larger resistivity, but it is much lighter, so the long lines of the power grid use it.

::: example ex:cur-copper-heat (A copper wire, cold and warm)
A copper wire is $\qty{10}{m}$ long and has the cross section $A = \qty{1.0}{mm^2}$. (a) Find its resistance at $\qty{20}{°C}$. (b) Find the field in it when it carries $\qty{1.0}{A}$. (c) In a hot motor the wire reaches $\qty{80}{°C}$. Use the temperature coefficient $\alpha = \qty{4.0e-3}{1/K}$ of @eq:cur-alpha to find its resistance there.

(a) By @eq:cur-wire-resistance,
$$ R = \frac{\rho L}{A} = \frac{\qty{1.68e-8}{Ω m} \times \qty{10}{m}}{\qty{1.0e-6}{m^2}} = \qty{0.168}{Ω} . $$
(b) The field is $E = V/L = IR/L = \qty{1.0}{A} \times \qty{0.168}{Ω}/\qty{10}{m} = \qty{0.017}{V/m}$, a small field. Compare the field of $\qty{3e6}{V/m}$ that makes a spark in air.

(c) The temperature rises by $\qty{60}{K}$, so the resistivity grows by the factor $1 + \alpha\,\Delta T = 1 + \qty{4.0e-3}{1/K} \times \qty{60}{K} = 1.24$, and $R = 1.24 \times \qty{0.168}{Ω} = \qty{0.208}{Ω}$. The table of Matula gives $\qty{2.08e-8}{Ω m}$ at $\qty{80}{°C}$, which leads to the same resistance [@matula1979]. A warm motor draws less current than a cold one, and a resistance thermometer uses this change to measure the temperature.
:::

## Electrons that collide: the Drude model

Why should the current be proportional to the field? A free electron in a field has a constant force on it, so it should speed up without limit, and the current should grow with time. In 1900 Paul Drude proposed a simple model that removes this problem [@drude1900].

::: model mod:cur-drude (The Drude model of a metal)
The free electrons of a metal move like the particles of a gas, among the fixed ions. An electron moves freely between collisions, under only the force of the applied field, $-e\mathbf{E}$. From time to time it collides, and after each collision it moves off in a random direction, with no memory of its velocity before. The mean time between collisions is $\tau$, and it does not depend on the field.
:::

@fig:cur-drude shows the idea. Without a field, the path of an electron wanders, and on the average it goes nowhere. With a field, each free flight bends a little against the field, and the path drifts. @fig:cur-drude-velocity follows the velocity of one electron along the field. Between collisions it changes at the rate $-eE/m$. At each collision it jumps to a new random value.

::: figure fig:cur-drude {fig=e1-06-drude width=1 interactive=drift}
The Drude model. (a) With no field, an electron flies straight between collisions with the ions and leaves each collision in a random direction. Its path wanders and on the average goes nowhere. (b) With a field $\mathbf{E}$ to the right, the same random flights each shift a little to the left, and the path drifts to the left, against the field. The drift is drawn far too large: in a real wire it is about $10^{-10}$ of the random speed (@fig:cur-speeds).
:::

::: figure fig:cur-drude-velocity {fig=e1-06-drude-velocity width=1}
The velocity $v_x$ of one electron along the field in the Drude model, against time. Between collisions it falls along straight lines with the slope $-eE/m$. At each collision it jumps to a new random value, with a mean of zero. The times between collisions are random, with the mean $\tau$. The mean of $v_x$ over a long time is the drift velocity $-eE\tau/m$ (dashed).
:::

::: derivation der:cur-drude (The conductivity in the Drude model)
Take one electron at a given instant, and let $t_0$ be the time since its last collision. Its velocity is its velocity immediately after that collision plus the change that the field has made since then:
$$ \mathbf{v} = \mathbf{v}_0 - \frac{e\mathbf{E}}{m}t_0 . $$
Now take the mean over all the electrons. The directions of $\mathbf{v}_0$ are random, so the mean of $\mathbf{v}_0$ is zero. The mean of $t_0$ is $\tau$: for collisions that happen at random, the mean time back to the last one equals the mean time between two of them. So the mean velocity, the drift velocity, is
$$ \mathbf{v}_\mathrm{d} = -\frac{e\tau}{m}\mathbf{E} . $$ {#eq:cur-drude-drift}
By @eq:cur-drift with $q = -e$, the current density is $\mathbf{J} = -ne\mathbf{v}_\mathrm{d} = (ne^2\tau/m)\,\mathbf{E}$. This is @eq:cur-ohm-local with
$$ \sigma = \frac{ne^2\tau}{m} . $$ {#eq:cur-drude-sigma}
:::

The drift velocity is proportional to the field, so the model gives Ohm's law. It does so because the collisions stop the growth of the velocity: after each collision the electron starts again with no memory. A falling raindrop has a terminal speed for a similar reason, as M1, Chapter 4, showed. The law holds as long as $\tau$ does not change with the field. In a metal the drift is more than a billion times slower than the random motion (@fig:cur-speeds), so the field does not change the random motion or the times between collisions, and $\tau$ stays the same.

::: estimate est:cur-drude-time (The time between collisions in copper)
@eq:cur-drude-sigma gives $\tau = m/(ne^2\rho)$. For copper at room temperature, with $n = \qty{8.47e28}{m^-3}$ from @ex:cur-drift-copper,
$$ \tau = \frac{\const[4]{m_e}}{\qty{8.47e28}{m^-3} \times (\const[4]{e})^2 \times \qty{1.68e-8}{Ω m}} = \qty{2.5e-14}{s} . $$
An electron collides about $4 \times 10^{13}$ times each second. In the time $\tau$ the classical random speed of $\qty{1.2e5}{m/s}$ carries it the distance $\ell = v\tau = \qty{3.0}{nm}$, the mean free path. The atoms of copper are about $\qty{0.23}{nm}$ apart, so the electron passes about 13 atoms between two collisions.
:::

The model gives the right size of $\tau$, and a mean free path of a few atoms looked reasonable to Drude. But the model fails at two points.

First, the temperature. In a classical gas the random speed grows as $\sqrt{T}$. If the electrons hit the ions, the mean free path does not depend on $T$, so $\tau = \ell/v$ falls as $1/\sqrt{T}$, and the resistivity should grow as $\sqrt{T}$. The data of @fig:cur-resistivity-copper show that above about $\qty{150}{K}$ the resistivity of copper grows almost in proportion to $T$, not to $\sqrt{T}$.

Second, the mean free path. Quantum physics gives the electrons the Fermi speed, about $\qty{1.6e6}{m/s}$, which does not depend on the temperature. With this speed, $\ell = \qty{1.6e6}{m/s} \times \qty{2.5e-14}{s} = \qty{40}{nm}$, about 170 atoms. The electrons do not hit every ion. Quantum physics shows that an electron wave passes through a perfect, still grid of ions without any collision. It is scattered only by the vibrations of the ions, whose number grows with $T$, and by defects and foreign atoms. This explains the line of @fig:cur-resistivity-copper. The quantum physics volumes treat it. The Drude model is still useful: it gives the right form of Ohm's law, and @eq:cur-drude-sigma with a measured $\tau$ is the starting point of the theory of metals [@ashcroft1976].

## Resistivity and temperature

@fig:cur-resistivity-copper shows the resistivity of copper from $\qty{1}{K}$ to its melting point, from the reference table of Matula [@matula1979]. Near room temperature the curve is close to a straight line. Over a range of some tens of kelvin we write
$$ \rho(T) = \rho_0\,[1 + \alpha\,(T - T_0)] , $$ {#eq:cur-alpha}
where $\rho_0$ is the resistivity at a reference temperature $T_0$, often $\qty{293}{K}$ ($\qty{20}{°C}$), and $\alpha$ is the temperature coefficient of the resistivity. A weighted straight-line fit to the five values of the table from $\qty{250}{K}$ to $\qty{350}{K}$ gives $\alpha = \qty{4.0e-3}{1/K}$ for copper. The resistivity of copper grows by 0.4 % for each kelvin.

::: figure fig:cur-resistivity-copper {fig=e1-06-resistivity-copper width=1}
The resistivity of copper against the temperature, from the reference values of Matula [@matula1979], with their uncertainties. (a) Linear scales, from $\qty{0}{K}$ to the melting point. Above about $\qty{150}{K}$ the curve is close to a straight line. The dashed line is the fit near room temperature that gives $\alpha$. (b) Log scales, from $\qty{1}{K}$. Below about $\qty{10}{K}$ the resistivity stops falling, at the residual value $\qty{2.0e-11}{Ω m}$ of this sample. In between it falls steeply.
:::

The log scales of @fig:cur-resistivity-copper(b) show what happens when copper gets cold. The vibrations of the ions die out, and the resistivity falls fast, near $T^5$ between $\qty{20}{K}$ and $\qty{40}{K}$. Below $\qty{10}{K}$ only the defects and the foreign atoms are left, and the resistivity stays at a residual value. The ratio of the resistivity at room temperature to the residual value measures the purity of a sample. For the copper of the table it is about 840.

## Zero resistance

Does the resistivity of a pure metal fall to zero at the absolute zero? In 1911 Heike Kamerlingh Onnes in Leiden asked this question. He had made liquid helium for the first time three years before, so he could cool metals to $\qty{4}{K}$ and below. He chose mercury, because it could be made to a high purity. He found something new: at about $\qty{4.2}{K}$ the resistance of the mercury did not level off but fell suddenly, by a factor of more than ten thousand, to a value that his instruments could not measure [@kamerlinghonnes1911; @kamerlinghonnes1912]. @fig:cur-onnes shows his data.

::: figure fig:cur-onnes {fig=e1-06-onnes width=1}
The resistance of mercury near $\qty{4.2}{K}$. (a) The six points of the figure of Communication 124c [@kamerlinghonnes1912]: about $\qty{0.12}{Ω}$ above $\qty{4.22}{K}$, and less than $\qty{1e-5}{Ω}$ (drawn at zero) below $\qty{4.21}{K}$. The dashed line only joins the two groups. (b) The values in the text of Communication 122b [@kamerlinghonnes1911] for another thread, as a fraction of its resistance at $\qty{0}{°C}$, on a log scale. At $\qty{3}{K}$ and $\qty{1.5}{K}$ the text gives only an upper limit.
:::

This is **superconductivity**. A superconductor carries a current with no resistance at all: a current in a closed ring of superconducting wire flows for years with no battery. Many metals and compounds become superconducting at low temperature. The magnets of hospital MRI scanners and of particle accelerators use wires of superconducting alloys cooled by liquid helium. The Drude model cannot explain this. The explanation came only in 1957, from quantum physics.

::: lab lab:cur-resistivity-data (The resistivity of three metals) {kind=data data=resistivity-nist}
*Goal.* Find the temperature coefficient $\alpha$ of copper, aluminium and tungsten from reference data, and test how well @eq:cur-alpha works far from room temperature.

*Background.* In the 1970s and 1980s the Center for Information and Numerical Data Analysis and Synthesis (CINDAS) at Purdue University collected all the published measurements of the resistivity of the metals, and gave recommended values with uncertainties. The tables were printed in the *Journal of Physical and Chemical Reference Data* of the National Institute of Standards and Technology (NIST) and the American Institute of Physics.

*Data.* The data set `resistivity-nist` (in `data/E1/resistivity-nist/`) holds three tables: copper from $\qty{1}{K}$ to $\qty{1357.6}{K}$ (39 rows) [@matula1979], tungsten from $\qty{100}{K}$ to $\qty{3600}{K}$ (26 rows) [@desai1984a], and aluminium from $\qty{100}{K}$ to $\qty{900}{K}$ (13 rows) [@desai1984b]. Each row gives the temperature, the resistivity in $10^{-8}\ \mathrm{Ω\,m}$ and its uncertainty in percent. The copper table is for copper of high purity. Three rows are:

| Metal | $T$ (K) | $\rho$ ($10^{-8}\ \mathrm{Ω\,m}$) | Uncertainty |
| --- | --- | --- | --- |
| copper | 293 | 1.678 | 0.5 % |
| aluminium | 293 | 2.65 | 1 % |
| tungsten | 2600 | 79.0 | 3 % |

*Analysis.*

1. Plot $\rho$ against $T$ for each metal on linear scales, with error bars.
2. For each metal, fit a straight line to the rows from $\qty{250}{K}$ to $\qty{350}{K}$, weighted by the uncertainties. Divide the slope by the value of the line at $\qty{293}{K}$ to get $\alpha$.
3. Extend each line to $\rho = 0$. At what temperature does it reach zero? Why is it not $\qty{0}{K}$?
4. Use @eq:cur-alpha with your $\alpha$ to predict the resistivity of copper at $\qty{1000}{K}$ and of tungsten at $\qty{2600}{K}$. Compare with the tables.
5. For copper, plot $\log\rho$ against $\log T$. Find the slope between $\qty{20}{K}$ and $\qty{40}{K}$ after you subtract the residual value $\qty{2.0e-11}{Ω m}$.

*Results.* The fits give $\alpha = \qty{4.0e-3}{1/K}$ for copper, $\qty{4.4e-3}{1/K}$ for aluminium and $\qty{4.3e-3}{1/K}$ for tungsten. The three values are close, and all are a little larger than $1/\qty{293}{K} = \qty{3.4e-3}{1/K}$, the value for a resistivity in exact proportion to $T$. The line of copper reaches zero near $\qty{45}{K}$, not at $\qty{0}{K}$: below about $\qty{150}{K}$ the true curve bends away from the line. For copper at $\qty{1000}{K}$ the line gives $\qty{6.4e-8}{Ω m}$, and the table $\qty{6.86e-8}{Ω m}$, 7 % more. For tungsten at $\qty{2600}{K}$ the line gives $\qty{58e-8}{Ω m}$, and the table $\qty{79e-8}{Ω m}$: the line is 27 % too low. So @eq:cur-alpha is good near room temperature only. The ratio of the tungsten values at $\qty{2600}{K}$ and $\qty{293}{K}$ is 15. A lamp of $\qty{20}{Ω}$ when hot has a filament of about $\qty{1.3}{Ω}$ when cold, and at the instant you switch it on it takes 15 times its normal current. This is why lamps often fail at the instant they are switched on. The log-log slope of copper between $\qty{20}{K}$ and $\qty{40}{K}$ is 4.8, close to the $T^5$ law that the quantum theory of the vibrations of the ions gives.

*Doubts.* These are recommended values, not single measurements. Each comes from a smooth curve through the data of many laboratories, and its uncertainty is the judgement of the authors. Below about $\qty{100}{K}$ the resistivity depends on the purity of the sample, so the low values of the copper table hold for copper of high purity only. A wire from a shop has a residual value ten or a hundred times larger.
:::

::: check chk:cur-ohm
1. A wire has the resistance $\qty{4.0}{Ω}$. You stretch it to twice its length, and its volume stays the same. What is its new resistance?
2. A resistor carries $\qty{0.25}{A}$ when $\qty{5.0}{V}$ is across it. What current does it carry with $\qty{12}{V}$ across it, if it is ohmic?
3. In the Drude model, what happens to the conductivity if the mean time between collisions doubles?
:::
