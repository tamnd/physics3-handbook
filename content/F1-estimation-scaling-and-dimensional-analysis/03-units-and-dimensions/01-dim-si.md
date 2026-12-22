---
title: The SI
---

A unit is a quantity of a kind that people agree to call 1. Until 2019 the kilogram was the mass of one metal cylinder in a safe near Paris, and every balance in the world was traced back to it. A unit tied to an object can change when the object changes, and it can be lost. Since 20 May 2019 the SI ties all its units to constants of nature instead [@bipm2019].

## Seven constants

The SI fixes the exact values of seven constants. Each value is a definition, not a measurement, so it has no uncertainty. The table gives them, with the unit that each one fixes first.

| Constant | Exact value | Fixes |
| --- | --- | --- |
| hyperfine frequency of caesium 133 | $\Delta\nu_\mathrm{Cs} = \const{Delta_nu_Cs}$ | the second |
| speed of light in vacuum | $c = \const{c}$ | the metre |
| Planck constant | $h = \const{h}$ | the kilogram |
| elementary charge | $e = \const{e}$ | the ampere |
| Boltzmann constant | $k_\mathrm{B} = \const{k_B}$ | the kelvin |
| Avogadro constant | $N_\mathrm{A} = \const{N_A}$ | the mole |
| luminous efficacy of green light | $K_\mathrm{cd} = \const{K_cd}$ | the candela |

The second is the time in which the radiation of one transition of the caesium 133 atom goes through 9 192 631 770 periods. The metre is then the distance that light goes in $1/299\,792\,458$ of a second. The kilogram follows from $h$, whose unit J s is kg m² s⁻¹, once the metre and the second are fixed. The other four units follow in the same way (@fig:dim-si-constants).

::: figure fig:dim-si-constants {fig=f1-03-si-constants width=1}
The seven defining constants of the SI, in rows, and the seven base units, in columns. A dot marks each constant that the definition of a unit uses. The dot in the accent is the constant that fixes the unit first.
:::

The seven units belong to seven **base quantities**: time, length, mass, electric current, temperature, amount of substance and luminous intensity, with the units s, m, kg, A, K, mol and cd. Each other quantity of physics is built from these seven.

## Derived units

A derived unit is a product of powers of the base units. A speed is in m/s, and an acceleration in m s⁻². Some derived units have names: the newton is $1\ \mathrm{N} = 1\ \mathrm{kg\,m\,s^{-2}}$, the joule is $1\ \mathrm{J} = 1\ \mathrm{N\,m}$, the watt is $1\ \mathrm{W} = 1\ \mathrm{J/s}$, and the pascal is $1\ \mathrm{Pa} = 1\ \mathrm{N/m^{2}}$. The SI has 22 derived units with names [@bipm2019]. A name is a short form: a joule is a kilogram metre squared per second squared.

## Units outside the SI

Many units outside the SI stay in use. The minute, the hour, the litre, the tonne and the electronvolt are accepted for use with the SI [@bipm2019]. The mile, the foot and the pound are not, but roads, aircraft and recipes still use them. Each is now defined by the SI: the foot is exactly 0.3048 m, and the mile is exactly 1609.344 m.

To convert a unit, multiply by a fraction that equals 1. The fraction $(1609.344\ \mathrm{m})/(1\ \mathrm{mile})$ is 1, because its top and its bottom are the same length. Multiplying by it changes the number and the unit and leaves the quantity as it was. A chain of such fractions converts any unit, and the units that cancel show that the chain is right (@fig:dim-unit-chain).

::: example ex:dim-70-mph (70 mph in metres per second)
The speed limit on a motorway in Great Britain is 70 mph. Write it in m/s.

*The chain.* Multiply by two fractions that equal 1:
$$ 70\ \frac{\mathrm{mile}}{\mathrm{h}} \times \frac{1609.344\ \mathrm{m}}{1\ \mathrm{mile}} \times \frac{1\ \mathrm{h}}{3600\ \mathrm{s}} = 31.29\ \mathrm{m/s} . $$
The mile cancels the mile, and the hour cancels the hour, so the result is in m/s.

*Check.* One mile per hour is $1609.344/3600 = 0.44704$ m/s exactly, a little less than half a metre per second, and $70 \times 0.44704 = 31.29$.
:::

::: figure fig:dim-unit-chain {fig=f1-03-unit-chain width=1 interactive=dim-unit-chain}
The chain of @ex:dim-70-mph. Each fraction equals 1, and each unit that appears above and below the line cancels. Only m/s is left at the end.
:::

::: check chk:dim-si
1. Which defining constant fixes the kilogram, and which two units must be fixed before it?
2. Write the joule and the pascal in the base units.
3. Convert 1 kWh to joules.
:::
