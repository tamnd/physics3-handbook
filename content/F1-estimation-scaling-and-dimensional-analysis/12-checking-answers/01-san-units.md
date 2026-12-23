---
title: The unit check
---

Chapter 3 checked an equation by its dimensions: each term must have the same dimension, or the equation is wrong (@sec:dim-homogeneity). The **unit check** goes one step further. It asks for the unit of each number in each line of a calculation, not only for its dimension. A pound-force second and a newton second are both impulses, with the dimension $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$. A number in one of them read as the other passes the check of dimensions and is still wrong by a factor of 4.45. This section shows two such errors and the habit that catches them.

## A number without its unit

The thrusters of the Mars Climate Orbiter fired from time to time, to unload the wheels that kept the orbiter pointed. Each firing gave the orbiter a small push, and the navigators needed its impulse to predict the path. A program on the ground, called Small Forces, computed the impulse of each firing and wrote it into a file. The interface between the programs said that the file held newton seconds. The program wrote pound-force seconds. The navigation software read the numbers as newton seconds, and so it took each push as 4.45 times smaller than it was [@mcomib1999].

The file held numbers and no units, and both programs worked as written. @fig:san-chain shows the chain and the step where the factor was lost. Each push was small, and the error of each push was small. But the navigators added the pushes of many months, and the error of the path grew with each one. On the last day the predicted lowest point was 110 km, and the true one 57 km (@fig:san-opening).

::: figure fig:san-chain {fig=f1-12-chain width=1}
The chain of the impulse of a firing of the thrusters of the Mars Climate Orbiter, from the report of the board [@mcomib1999]. The program Small Forces wrote each impulse in pound-force seconds into a file without units. The interface asked for newton seconds, and the navigation software read the file that way. The step where the factor 4.45 was lost is in the accent colour.
:::

A pound-force is the weight of a mass of one pound at standard gravity, $\qty{0.45359237}{kg} \times \const{g_n} = \qty{4.448}{N}$. So $1\ \mathrm{lbf\,s} = \qty{4.448}{N.s}$, and a number in pound-force seconds read as newton seconds is too small by this factor.

::: example ex:san-impulse (A small push read in the wrong unit)
A thruster gives a craft of 600 kg an impulse of $1.00\ \mathrm{lbf\,s}$. The navigation software reads the number as newton seconds. Find the change of speed that the software expects and the true one. How far apart are the predicted and the true positions after 30 days, if nothing else changes?

*The true change.* $J = 1.00\ \mathrm{lbf\,s} \times \qty{4.448}{N.s}/(1\ \mathrm{lbf\,s}) = \qty{4.448}{N.s}$, so $\Delta v = J/m = \qty{4.448}{N.s}/\qty{600}{kg} = \qty{7.41}{mm/s}$.

*The change the software expects.* $\qty{1.00}{N.s}/\qty{600}{kg} = \qty{1.67}{mm/s}$. The difference is $\qty{5.75}{mm/s}$.

*After 30 days.* 30 days is $\qty{2.59e6}{s}$, so the two positions drift apart by $\qty{5.75e-3}{m/s} \times \qty{2.59e6}{s} = \qty{14.9}{km}$.

*Check.* The unit: metres per second times seconds is metres. A push of a few millimetres per second, wrong for a month, moves the craft by kilometres. The orbiter flew for nine months, from December 1998 to September 1999 [@mcomib1999], and many such pushes added up.
:::

The real path is set by gravity, and the drift does not grow exactly in proportion to the time. But @ex:san-impulse gives the order of magnitude: a small error that is never corrected becomes a large one.

## Kilograms and pounds of fuel

On 23 July 1983 an Air Canada Boeing 767 left Montreal for Edmonton, with a stop in Ottawa. Its fuel gauges did not work, so the crew and the mechanics measured the fuel in the tanks with drip sticks, which give litres. The 767 was new in the fleet, and it counted fuel in kilograms. Most of the other aircraft of the airline counted it in pounds. The crew had to turn litres into kilograms, find how much fuel to add, and turn that back into litres for the fuel truck [@lockwood1985]. @fig:san-gimli shows what they found and what was in the tanks.

::: example ex:san-gimli (The fuel of the Gimli Glider)
The drip sticks gave 7682 L in the tanks. The flight plan asked for at least 22 300 kg of fuel. The crew was told that the fuel had a "specific gravity" of 1.77. Redo their calculation with units.

*What was done.* $7682 \times 1.77 = 13\,597$. This was taken as kilograms on board. $22\,300 - 13\,597 = 8703$ kilograms were to be added, and $8703/1.77 = 4916$ litres were added [@lockwood1985].

*With units.* The factor 1.77 was the mass of a litre of fuel in pounds, $1.77\ \mathrm{lb/L}$. So
$$ 7682\ \mathrm{L} \times 1.77\ \frac{\mathrm{lb}}{\mathrm{L}} = 13\,597\ \mathrm{lb} . $$
The next line, $22\,300\ \mathrm{kg} - 13\,597\ \mathrm{lb}$, subtracts pounds from kilograms. The unit check stops here. Convert first, with $2.2\ \mathrm{lb} = 1\ \mathrm{kg}$ as in the report: $13\,597\ \mathrm{lb} = 6180$ kg on board. The fuel had $1.77/2.2 = 0.805$ kg in each litre. The aircraft needed $16\,120$ kg more, or $16\,120/0.805 = 20\,036$ L.

*What was in the tanks.* $7682 + 4916 = 12\,598$ L, or $12\,598 \times 0.805 = \qty{10140}{kg}$. That is 0.45 of the 22 300 kg of the plan, and $0.45 = 1/2.2$.

*Check.* The crew made each sum right. Their 22 300 "kg" on board were 22 300 lb, so the error is the ratio of the units, 2.2.
:::

::: figure fig:san-gimli {fig=f1-12-gimli width=0.8}
The fuel of the Air Canada Boeing 767 as it left Montreal on 23 July 1983, from the report of the board of inquiry [@lockwood1985]. The first bar is the minimum of the flight plan, 22 300 kg. The second is the fuel on board as the crew computed it, which was in pounds. The third is the same fuel in kilograms, 10 140 kg.
:::

At Ottawa the crew measured and computed again, with the same factor, and the error stayed. Over Red Lake, Ontario, about halfway to Edmonton, both engines stopped. The captain glided the aircraft to a disused airbase at Gimli, Manitoba, and landed it there. No one was killed [@lockwood1985].

## Convert at the start

Both errors have the same form. A number crossed from one person or one program to another, and its unit stayed behind. The habit that catches them has three parts.

- Write every number with its unit, in every line, and let the units cancel as the numbers multiply.
- Convert all inputs to one system, the SI, before the calculation starts. A sum of pounds and kilograms then never appears.
- Check the unit of the result before you look at its number.

The third part is quick. If a speed comes out in $\mathrm{m^{2}/s}$, or a mass in kg·m, a step is wrong, and you know it before you check the arithmetic. A unit that is right does not prove that the result is right. The lbf s of the orbiter had a right dimension and a wrong unit. The next two sections give checks of other kinds.

::: check chk:san-units
1. Write 50 lbf s in newton seconds.
2. A car uses 7.0 L of petrol for each 100 km, and a driver writes its consumption as $7.0/100 = 0.070$. Give this number its unit, and say what a reader who wants km/L would get wrong.
3. Why did the error of the Mars Climate Orbiter pass the check of dimensions of Chapter 3?
:::
