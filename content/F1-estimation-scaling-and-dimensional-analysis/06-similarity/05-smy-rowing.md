---
title: Rowing boats with more rowers
---

A boat with eight rowers carries eight times the power of a boat with one rower, but it also has more hull in the water. In 1971 McMahon used similarity to find how the speed grows with the number of rowers $n$ [@mcmahon1971]. The model uses one line of algebra, and the world best times test it.

## The model

McMahon's model has four assumptions.

- *Power.* Each rower gives the same mean power, so the power of the crew is proportional to $n$.
- *Mass.* The boat and its crew have a mass proportional to $n$, so the volume of the hull under the water is proportional to $n$.
- *Shape.* The boats have geometric similarity. All lengths are proportional to $n^{1/3}$, and the wetted area $S$ is proportional to $n^{2/3}$.
- *Drag.* The drag is $F = C_\mathrm{T}\frac{1}{2}\rho v^{2} S$ with one value of $C_\mathrm{T}$ for all the boats.

The power against the drag is $Fv$, proportional to $v^{3} S$, so $n \propto v^{3} n^{2/3}$. Then $v^{3} \propto n^{1/3}$, and
$$ v \propto n^{1/9} . $$ {#eq:smy-rowing}
Eight rowers make the boat $8^{1/9} = 1.26$ times faster than one rower. The exponent is small because most of the extra power goes into the extra hull.

The fourth assumption is the weakest. By @eq:smy-ittc, the friction part of $C_\mathrm{T}$ falls slowly as $\mathrm{Re}$ grows, and a longer, faster boat has a larger $\mathrm{Re}$. Rowing boats are long and thin, so their waves are small, and the friction part is most of their drag.

## The test

The data set `rowing-times` holds the world best times over 2000 m of the twelve boat classes of the Olympic Games [@worldrowing2026]. In the single scull one rower pulls two oars. In the pair, the four and the eight each rower pulls one oar, and the eight also carries a cox who steers. @fig:smy-rowing shows the mean speed, 2000 m over the time, of the single and the three boats with one oar for each rower.

::: figure fig:smy-rowing {fig=f1-06-rowing width=1}
The mean speeds of the world best times over 2000 m against the number of rowers, for men and for women, on log-log axes. The solid lines are the fits by least squares to the logarithms; the dashed line has the slope of @eq:smy-rowing.
:::

The fit by least squares to the logarithms gives the slope $0.102 \pm 0.006$ for men and $0.098 \pm 0.010$ for women. The prediction $1/9 = 0.111$ is 1.6 and 1.3 standard uncertainties above them. So the times agree with the model within about two standard uncertainties.

::: example ex:smy-eight (The eight from the single)
The world best time of the men's single scull is 6:30.74, or 390.74 s. Use @eq:smy-rowing to predict the time of the men's eight, and compare it with its best, 5:17.75.

*Prediction.* The time over a fixed distance is proportional to $1/v$, so $t_8 = t_1/8^{1/9} = 390.74/1.26 = \qty{310.1}{s}$, or 5:10.1.

*Comparison.* The best is 317.75 s, 2.5 % longer than the prediction.

*Reasons.* The eight carries a cox, who adds mass but no power. This breaks the second assumption. The eight has a larger $\mathrm{Re}$ than the single, but by @eq:smy-ittc a smaller $C_\mathrm{F}$, which helps the eight. The two effects act in opposite directions, and the data say that the first one wins here.
:::

The bests also have causes that the model does not see. They were set in different years and places, with different winds, and a tail wind helps a crew. Each time is one race, not a mean of many. A fit to four points with such scatter can test the exponent only to about $\pm 0.01$.

::: check chk:smy-rowing
1. By what factor does the model predict the speed of a four to be larger than the speed of a pair?
2. Suppose each rower in a boat of eight gave 10 % more power. By what factor would the speed change?
3. Which assumption of the model would fail for a boat that planes on the water?
:::
