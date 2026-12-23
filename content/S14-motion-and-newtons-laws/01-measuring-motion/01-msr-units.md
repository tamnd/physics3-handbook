---
title: Units
---

A measurement compares a quantity with a unit. "The track is 100 m long" means that the length of the track is 100 times the length of one metre. So every measurement has two parts, a number and a unit, and the number has no meaning without the unit. A bare 100 is not a length; it can be 100 m, 100 cm or 100 km, and these are three different tracks.

## The base units

Scientists all over the world use one set of units, the International System of Units, or SI. The SI has seven **base units**, and every other unit is made from them. Mechanics, the physics of motion and forces, needs only three of them, @fig:msr-base-units:

- the *second* (s), the unit of time;
- the *metre* (m), the unit of length;
- the *kilogram* (kg), the unit of mass.

Later volumes use the other four: the ampere for current, the kelvin for temperature, the mole for amount of substance and the candela for brightness.

::: figure fig:msr-base-units {fig=s14-01-base-units width=1}
The three base units of mechanics. (a) The second, the unit of time, is set by a clock that counts the waves of light from caesium atoms. (b) The metre, the unit of length, is set by the distance that light travels in a fixed part of a second. (c) The kilogram, the unit of mass, is set by a fixed number of nature, the Planck constant, through a special balance.
:::

A unit is useful only if everybody can make the same unit. So the SI defines each base unit by a constant of nature that never changes [@bipm2019]:

- The second. An atom of caesium can give out light of one exact frequency, \const[full]{Delta_nu_Cs}. A hertz (Hz) is one wave in each second, so the second is the time of that number of waves of this light. An atomic clock counts the waves, and it gains or loses less than one second in millions of years.
- The metre. Light in a vacuum travels at a speed that the SI fixes at exactly \const[full]{c}. The metre is the distance that light travels in $1/c$ of a second, with $c$ that number of metres per second. So the metre comes from the second.
- The kilogram. Until 2019 the kilogram was the mass of one metal cylinder in a safe near Paris. Now a fixed value of a constant of nature, the Planck constant, sets it. A precise balance, the Kibble balance, compares a mass with an electric force through this constant.

You do not need these definitions to use a ruler or a stopwatch. They explain why a metre in Hanoi and a metre in Berlin have the same length: both come from the same light and atoms.

## Derived units

A speed tells how far a body moves in each unit of time. A runner who covers 10 metres in each second has a speed of 10 metres per second, written \qty{10}{m/s}. The unit m/s is made from two base units, the metre and the second. A unit made from base units is a **derived unit**. This volume uses many of them:

- the metre per second (m/s) for a speed;
- the metre per second squared ($\mathrm{m/s^2}$) for an acceleration, the change of the speed in each second, from Chapter 3;
- the newton (N) for a force, from Chapter 7. One newton is one $\mathrm{kg\,m/s^2}$.

The kilometre per hour (km/h) on the speedometer of a car is a unit of speed too, but it is not the SI unit. A km is 1000 m and an hour is 3600 s, so you can change km/h to m/s.

## Changing units

How do you turn the km/h of a speedometer into m/s? The tool is a fraction whose top and bottom are the same quantity, because such a fraction is equal to one. One kilometre is 1000 metres, so
$$ \frac{\qty{1000}{m}}{\qty{1}{km}} = 1 \quad \text{and} \quad \frac{\qty{1}{h}}{\qty{3600}{s}} = 1. $$
Multiplying by one does not change a quantity, so you can multiply a speed in km/h by these two fractions. Units that appear on both the top and the bottom cancel, like numbers, and only the units that you want stay. @fig:msr-unit-chain shows this chain of factors.

::: figure fig:msr-unit-chain {fig=s14-01-unit-chain width=0.95}
The change of 50 km/h to m/s as a chain of factors equal to one. The kilometres cancel with the first factor and the hours with the second, so only metres per second stay.
:::

::: example ex:msr-km-h (From km/h to m/s and back)
(a) A car drives at \qty{50}{km/h}, the speed limit in many towns. Find its speed in m/s. (b) Bolt ran 100 m in \qty{9.58}{s}. Find his average speed in m/s and in km/h.

(a) Multiply by the two factors of one:
$$ \qty{50}{km/h} = 50 \times \frac{\qty{1000}{m}}{\qty{3600}{s}} = \qty{13.9}{m/s}. $$
The two factors together are $1000/3600 = 1/3.6$. So to change km/h to m/s you divide by 3.6, and to change m/s to km/h you multiply by 3.6. This rule holds only for these two units.

(b) The average speed is the distance divided by the time, $\qty{100}{m} / \qty{9.58}{s} = \qty{10.44}{m/s}$. For km/h, write the distance in km and multiply by the factor of one for the hour, before you round:
$$ \frac{\qty{0.100}{km}}{\qty{9.58}{s}} \times \frac{\qty{3600}{s}}{\qty{1}{h}} = \qty{37.6}{km/h}. $$

Check: a speed in km/h is always a larger number than in m/s, because a km/h is the smaller unit. Both answers agree with this. The time \qty{9.58}{s} counts from the gun, so it includes the \qty{0.146}{s} before Bolt started to move.
:::

Keep the unit with each number in every step of a calculation. Then the units of the result come out of the calculation, and a wrong unit shows that the calculation has a mistake. If you divide a distance by a time and get $\mathrm{s/m}$, you divided the wrong way.

::: check chk:msr-units
1. Which of these are base units of the SI: the second, the hour, the metre, the kilometre, the kilogram, the newton?
2. Change \qty{90}{km/h} to m/s, and \qty{25}{m/s} to km/h.
3. A snail crawls \qty{6}{cm} in one minute. Find its speed in m/s.
:::
