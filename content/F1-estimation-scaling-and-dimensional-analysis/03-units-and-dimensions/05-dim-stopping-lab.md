---
title: "Lab: the stopping distances of the Highway Code"
---

The Highway Code of Great Britain prints the typical stopping distances of a car at six speeds, in metres and in feet [@dft-highway-code]. The volume Motion and Newton's laws (S14), Chapter 3, derives the two parts from the motion of the car. The thinking distance is $v t_\text{r}$, with the reaction time $t_\text{r}$, and the braking distance is $v^{2}/(2 a_\text{b})$, with the braking deceleration $a_\text{b}$. This lab does not use that derivation. It asks only what the units and the scaling of the table say.

| Speed (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Speed $v$ (m/s) | 8.94 | 13.41 | 17.88 | 22.35 | 26.82 | 31.29 |
| Thinking distance (m) | 6 | 9 | 12 | 15 | 18 | 21 |
| Braking distance (m) | 6 | 14 | 24 | 38 | 55 | 75 |
| Stopping distance $d$ (m) | 12 | 23 | 36 | 53 | 73 | 96 |
| Stopping distance (ft) | 40 | 75 | 118 | 175 | 240 | 315 |

::: lab lab:dim-stopping (The units inside a rule of thumb) {kind=data data=highway-code-stopping}
*Goal.* Find how each part of the stopping distance scales with the speed. Test the rule $d = v + v^{2}/20$, in feet and miles per hour, against the table, and find the units and the meaning of its two constants.

*Data.* The table above, from `highway-code-stopping`, which copies the diagram of rule 126 of the Highway Code [@dft-highway-code]. The distances are typical values for a car, rounded to whole metres and feet. Crown copyright, under the Open Government Licence v3.0.

*Steps.*

1. Convert each speed to m/s with the chain of @ex:dim-70-mph.
2. Divide each thinking distance by its speed. Say what the ratios tell you.
3. Plot the braking distance against the speed on log-log axes, and find the slope of the best line.
4. Compute $v + v^{2}/20$ for each speed in mph, and compare it with the stopping distance in feet.
5. Find the units of the 1 and of the 20 of the rule, and write each constant in SI units.
6. Write the rule in metres and metres per second.
:::

## The two parts

The thinking distance divided by the speed is 0.671 s in each of the six rows. The thinking distance is proportional to the speed, and the constant of proportion is a time, the reaction time of the driver.

The braking distance grows faster. On log-log axes the six points lie on a line (@fig:dim-lab-loglog). A fit by least squares to the logarithms gives the slope $2.008 \pm 0.014$, with the uncertainty from the scatter of the points about the line. The braking distance goes as the square of the speed. A car at 60 mph needs about 4 times the braking distance of a car at 30 mph, 55 m against 14 m.

::: figure fig:dim-lab-loglog {fig=f1-03-lab-loglog width=0.8}
The thinking and the braking distances of the Highway Code against the speed, on log-log axes. The thinking distances lie on a line of slope 1 and the braking distances on a line of slope 2.
:::

The two slopes do not depend on the units. A change from metres to feet moves each line up or down on the plot and leaves its slope as it is. An exponent of a scaling law is a dimensionless number, and Chapter 9 fits such exponents to data.

## The rule in feet

The rule $d = v + v^{2}/20$ gives 40, 75, 120, 175, 240 and 315 feet for the six speeds. Five of them are the numbers of the table. At 40 mph the table has 118 feet, which is its 36 m written in feet. The rule and the table agree to within 2 feet (@fig:dim-lab-rule).

::: figure fig:dim-lab-rule {fig=f1-03-lab-rule width=0.8 interactive=dim-rule-units}
The stopping distances of the Highway Code in feet against the speed in miles per hour, with the curve of the rule $d = v + v^{2}/20$ and its first term $v$, dashed. The gap between the dashed line and the curve is the braking part.
:::

::: example ex:dim-rule-constants (The constants of the rule)
Find the units of the two constants of $d = v + v^{2}/20$, with $d$ in feet and $v$ in mph, and write each in SI units.

*The first constant.* The term $1 \times v$ is a distance in feet, so the 1 has the unit ft/mph. In SI units,
$$ 1\ \frac{\mathrm{ft}}{\mathrm{mph}} = \frac{0.3048\ \mathrm{m}}{0.44704\ \mathrm{m/s}} = 0.682\ \mathrm{s} . $$
It is a time: the reaction time $t_\text{r}$ that the rule takes.

*The second constant.* The term $v^{2}/20$ is in feet, so $1/20$ has the unit ft/mph². In SI units,
$$ 0.05\ \frac{\mathrm{ft}}{\mathrm{mph}^{2}} = \frac{0.05 \times 0.3048\ \mathrm{m}}{(0.44704\ \mathrm{m/s})^{2}} = 0.07626\ \mathrm{s^{2}/m} . $$
Its dimension is $\mathsf{T}^{2}\mathsf{L}^{-1}$, one over an acceleration. Set it equal to $1/(2 a_\text{b})$: $a_\text{b} = 1/(2 \times 0.07626\ \mathrm{s^{2}/m}) = 6.56\ \mathrm{m/s^{2}}$.

*Check.* The rule in SI units is $d = (0.682\ \mathrm{s})\, v + v^{2}/(13.1\ \mathrm{m/s^{2}})$, and each term is a length. At 31.29 m/s it gives $21.3 + 74.7 = 96.0$ m, and the table has 96 m.
:::

The reaction time of the rule, 0.682 s, is 1.6 % above the 0.671 s of the metre column. The metre column rounds 20 feet, 6.10 m, to 6 m, and the ratio carries that rounding.

## The answer to the prediction

With $v = 100$ km/h put into the rule as if it were in mph, the rule gives $100 + 100^{2}/20 = 600$ feet, or 183 m. The right rule for 100 km/h is the same physics in other units. 100 km/h is 27.8 m/s, and the SI form gives 77.8 m. The wrong units make the answer 2.4 times too large. A rule with hidden units works only in its own units.

*What the lab shows.* Two numbers of a rule of thumb are a time and an acceleration in disguise. The units turn them back into physics, and the exponents 1 and 2 hold in every unit.
