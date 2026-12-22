---
title: Solutions
---

## Check yourself

::: answer chk:fer-ready
1. $3.6 \times 2.5 = 9.0$ and $10^{4} \times 10^{-2} = 10^{2}$, so the product is $9.0 \times 10^{2}$.
2. The shower uses $8 \times 5 = 40$ litres, which is $\qty{0.040}{m^3}$.
3. $\ln 6 = \ln 2 + \ln 3 = 1.792$ and $\ln 1.5 = \ln 3 - \ln 2 = 0.406$.
4. $\sqrt{10^{4}} = 100$ and $\sqrt{16} = 4$.
5. A year has $365.25 \times 86400 = 3.16 \times 10^{7}$ seconds, about $3.2 \times 10^{7}$.
:::

::: answer chk:fer-first-estimate
1. The city eats $2 \times 10^{6}$ kg in a day, which is 2000 tonnes.
2. The new fraction is $\sqrt{\tfrac15 \times \tfrac13} = 0.258$, which is $\sqrt{20} = 4.472$ times the old one, $\sqrt{1/300} = 0.0577$. The estimate becomes $156.8 \times 4.472 = 701$, about 700 tuners.
3. The check. The estimate has not yet been compared with data or with a second tree. @sec:fer-checking does it.
:::

::: answer chk:fer-factors
1. Words = pages × lines per page × words per line. With 30 to 40 lines on a page and 8 to 12 words on a line, the book has $300 \times 34.6 \times 9.80 = 1.0 \times 10^{5}$ words. The units: pages times lines per page times words per line gives words.
2. $L W H/\rho$ has the unit $\mathrm{m^3}/(\mathrm{kg/m^3}) = \mathrm{m^6/kg}$, not kg. The density must multiply the volume.
3. The area goes as $d^2$, so the factor is $2^2 = 4$.
:::

::: answer chk:fer-bounds
1. $\sqrt{3 \times 300} = \sqrt{900} = 30$. $\sqrt{(2 \times 10^{2}) \times (5 \times 10^{4})} = \sqrt{10^{7}} = \sqrt{10} \times 10^{3} = 3.2 \times 10^{3}$.
2. If the true value is 0.1, the value 5 is 50 times too large. Take the geometric mean, 1, which is at worst a factor of 10 from the true value.
3. A bound of $\qty{-10}{°C}$ is negative, and the root of a negative product is not a temperature. The zero of the Celsius scale is set by a choice, so the ratio of two temperatures in °C has no meaning. Use the arithmetic mean, $\qty{10}{°C}$; on the kelvin scale the two means differ by less than 0.3 %.
:::

::: answer chk:fer-errors-cancel
1. The value is $\sqrt{20 \times 80} = 40$, the spread is $s = \tfrac12 \ln 4 = 0.693$, and the factor of uncertainty is $\mathrm{e}^{s} = 2$.
2. The spreads are $\ln 2$, $\ln 2$ and $\ln 4 = 2 \ln 2$, so $s = \ln 2 \times \sqrt{1 + 1 + 4} = 1.70$ and the factor is $\mathrm{e}^{1.70} = 5.5$. The worst case is $2 \times 2 \times 4 = 16$.
3. The volume is uncertain by $1.5^{3} = 3.4$. The three factors $L$ are one guess, with $\rho = 1$ between each pair, so their spreads add as $3 s_L$, not as $\sqrt 3\, s_L$.
:::

::: answer chk:fer-checking
1. $2.5 \times 10^{6}/60000 = 42$ tuners, with the range $42/2.64 = 16$ to $42 \times 2.64 = 110$.
2. The ratio is $79/40 = 1.98$, less than the factor of uncertainty 2.64, so it is not a miss.
3. Too small: the count leaves out the tuners who work for themselves. Too large: it counts the repairers of all musical instruments, not only the tuners of pianos.
:::

## Exercises

::: answer exr:fer-predict-check
It depends on your guesses. A best guess between 50 and 450 is within a factor of 3 of the count.
:::

::: solution exr:fer-predict-check
(a) Read your bounds and compare them with 157 and 150. (b) Divide the larger of your guess and 150 by the smaller. (c) Most people put the best guess near the middle of the bounds as numbers, which on the log line is near the upper bound. @sec:fer-bounds explains why the middle on the log line is the better choice.
:::

::: answer exr:fer-hair-growth
About \qty{34}{m} of hair in a day, uncertain by a factor of 2.1.
:::

::: solution exr:fer-hair-growth
The growth of one hair is $\sqrt{0.3 \times 0.4} = \qty{0.346}{mm}$ in a day, with the spread $\tfrac12 \ln(4/3) = 0.144$. The number of hairs is $N = 9.8 \times 10^{4}$, with the spread $\sqrt{(\tfrac12 \ln 1.5)^2 + (\tfrac12 \ln 4)^2} = 0.722$. The total is $9.8 \times 10^{4} \times \qty{0.346}{mm} = \qty{3.4e4}{mm}$, which is \qty{34}{m}. The spread is $\sqrt{0.144^2 + 0.722^2} = 0.736$, a factor of $\mathrm{e}^{0.736} = 2.1$.
:::

::: answer exr:fer-crowd
(a) 50 people, 2 on each square metre. (b) 16 000 people. (c) The geometric mean of the bounds is 2 on each square metre, so 16 000 people, uncertain by a factor of 2.
:::

::: solution exr:fer-crowd
(a) The sample has 50 heads on $\qty{25}{m^2}$, so 2 people on each square metre. (b) The square has $\qty{100}{m} \times \qty{80}{m} = \qty{8000}{m^2}$, and $8000 \times 2 = 16000$ people. (c) $\sqrt{1 \times 4} = 2$, with the spread $\tfrac12 \ln 4 = 0.693$ and the factor 2. The crowd has 8000 to 32 000 people, with odds of two to one. The area is known well, so the density sets the uncertainty.
:::

::: answer exr:fer-bad-tree
(a) The class size multiplies the root, so the root has the unit pupil² teacher/class², not teacher. (b) Divide by the class size. (c) About 6700 teachers, uncertain by a factor of 1.4.
:::

::: solution exr:fer-bad-tree
(a) People × pupils per person × pupils per class × teachers per class gives pupil² × teachers/class², not teachers. The box of the pupils in a class must divide. (b) Teachers = people × (pupils per person) / (pupils per class) × (teachers per class). The units: pupils divided by pupils per class gives classes, and classes times teachers per class gives teachers. (c) The values are $\sqrt{0.15 \times 0.2} = 0.173$ pupils for each person, $\sqrt{25 \times 40} = 31.6$ pupils in a class and $\sqrt{1 \times 1.5} = 1.22$ teachers for each class. So $10^{6} \times 0.173/31.6 \times 1.22 = 6700$ teachers. The spreads are $\tfrac12 \ln(4/3) = 0.144$, $\tfrac12 \ln 1.6 = 0.235$ and $\tfrac12 \ln 1.5 = 0.203$, which give $s = 0.342$ and the factor 1.4.
:::

::: answer exr:fer-fuel
(b) About $4.1 \times 10^{10}$ litres in a year, uncertain by a factor of 2.0. (c) The distance of a car in a year.
:::

::: solution exr:fer-fuel
(a) Cars for each person: $\sqrt{0.3 \times 0.7} = 0.458$, in cars per person. Distance: $\sqrt{8000 \times 20000} = 12650$ km for each car in a year. Petrol: $\sqrt{5 \times 10} = 7.07$ litres for each 100 km, so 0.0707 litres for each km. (b) $10^{8} \times 0.458 \times 12650 \times 0.0707 = 4.1 \times 10^{10}$ litres in a year. The units: people times cars per person times km per car per year times litres per km gives litres per year. The spreads are $\tfrac12 \ln(7/3) = 0.424$, $\tfrac12 \ln 2.5 = 0.458$ and $\tfrac12 \ln 2 = 0.347$, so $s = 0.714$ and the factor is $\mathrm{e}^{0.714} = 2.0$. (c) The distance has the largest spread, 0.458, but the cars for each person are close behind. A survey of either would help most.
:::

::: answer exr:fer-sea-drops
About $2.5 \times 10^{25}$ drops, uncertain by a factor of 1.9, with a depth of 3 to 5 km and a drop of 0.03 to 0.1 mL.
:::

::: hint exr:fer-sea-drops
A dropper gives 20 to 30 drops for each millilitre. The sea is deeper than the highest mountains are high, but not much.
:::

::: solution exr:fer-sea-drops
(a) The area is $0.7 \times \qty{5.1e14}{m^2} = \qty{3.6e14}{m^2}$. Take the depth between 3 and 5 km, with the geometric mean \qty{3.87}{km}. The volume is $\qty{1.38e18}{m^3}$. (b) A drop of 0.03 to 0.1 mL has the geometric mean 0.0548 mL, $\qty{5.48e-8}{m^3}$. (c) $1.38 \times 10^{18}/5.48 \times 10^{-8} = 2.5 \times 10^{25}$ drops. The spreads are $\tfrac12 \ln(5/3) = 0.255$ and $\tfrac12 \ln(10/3) = 0.602$, so $s = 0.654$ and the factor is 1.9. The volume of the sea from maps of its depth is about $\qty{1.3e18}{m^3}$.
:::

::: answer exr:fer-log-axis
(a) A = 3, B = 300, C = 200, D = 50 000. (b) 30 and about 3200. (c) The midpoints are the geometric means, 30 and 3162. The arithmetic means are 151.5 and 25 100.
:::

::: solution exr:fer-log-axis
(a) Each power of ten has the same length, so read the power of ten to the left of each point and the fraction of the way to the next one. (b) The midpoint of A and B is one power of ten above A, at 30. The midpoint of C and D is at $10^{3.5}$, about 3200. (c) $\sqrt{3 \times 300} = 30$ and $\sqrt{200 \times 50000} = \sqrt{10^{7}} = 3162$, the same as the midpoints. The arithmetic means, $(3 + 300)/2 = 151.5$ and $(200 + 50000)/2 = 25100$, lie near the upper points on the axis.
:::

::: answer exr:fer-class-guesses
(a) The arithmetic mean is 3100, the median 175 and the geometric mean 219. (b) The median or the geometric mean. (c) 11 of the 30 guesses.
:::

::: solution exr:fer-class-guesses
(a) The sum of the guesses is 93 075, so the arithmetic mean is 3102. The 15th and 16th guesses are 150 and 200, so the median is 175. The mean of the natural logarithms is 5.389, so the geometric mean is $\mathrm{e}^{5.389} = 219$. (b) The arithmetic mean is set by the few largest guesses: the one guess of 50 000 adds 1667 to it. The median and the geometric mean are near the middle of the guesses on the log axis, and both are within a factor of 1.5 of the count, 150. (c) The guesses from 80 to 300 lie in the range, 11 in all. The class guesses one at a time spread over a factor of 10 000, far more than the estimate with a method.
:::

::: answer exr:fer-air-spread
A factor of 1.28. The length of the room adds most.
:::

::: solution exr:fer-air-spread
The spreads are $\tfrac12 \ln(10/7) = 0.178$ for $L$, $\tfrac12 \ln(8/6) = 0.144$ for $W$ and $\tfrac12 \ln(3.3/2.7) = 0.100$ for $H$. So $s = \sqrt{0.178^2 + 0.144^2 + 0.100^2} = 0.250$, and the factor is $\mathrm{e}^{0.250} = 1.28$. The mass is 160 to 270 kg with odds of two to one. The length, with the largest spread, adds half of the variance.
:::

::: answer exr:fer-square-floor
(a) 1.50. (b) 1.33, too small because the two factors are one guess. (c) $s^2 p^2$.
:::

::: solution exr:fer-square-floor
(a) $s_L = \tfrac12 \ln 1.5 = 0.203$. The guess is used twice with $\rho = 1$, so the spread of the area is $2 s_L = 0.405$, and the factor is $\mathrm{e}^{0.405} = 1.50$. This is the same as the bounds of the area, 16 and 36 square metres: $\sqrt{36/16} = 1.5$. (b) $\sqrt 2\, s_L = 0.287$ gives the factor 1.33. When $L$ is too large, both factors are too large, so the errors do not cancel. (c) With $p$ equal spreads $s$ and $\rho = 1$ for each of the $p(p-1)/2$ pairs, @eq:fer-spread-cov gives $p s^2 + 2 \times \tfrac12 p (p-1) s^2 = p^2 s^2$, so the spread is $p\,s$.
:::

::: answer exr:fer-monte-carlo
(a) About 0.68. (b) About $3^{\sqrt 7} = 18$. (c) The pair cancels, and the factor drops to $3^{\sqrt 3} = 6.7$.
:::

::: hint exr:fer-monte-carlo
Draw each logarithm as `rng.normal(0, s)` with NumPy, or as `s * random.gauss(0, 1)` in plain Python, and take the exponential of the sum. A factor of $3^{\sqrt 5}$ from 1 is $\sqrt 5 \ln 3$ from 0 on the log scale.
:::

::: solution exr:fer-monte-carlo
(a) The logarithm of the product is the sum of five normal numbers, each with the spread $\ln 3$. The sum is normal with the spread $\sqrt 5 \ln 3$, so the fraction within one spread of zero is 0.683, and a run of 10 000 gives 0.68 within about 0.005. (b) With the first two factors equal, @eq:fer-spread-cov gives $s^2 (5 + 2) = 7 s^2$, so the factor is $3^{\sqrt 7} = 18.3$. (c) The factor in the numerator and the same factor in the denominator cancel in each draw, and three independent factors are left: $3^{\sqrt 3} = 6.70$. In the language of @eq:fer-spread-cov, the term $2 \rho s_i s_j$ is negative, because the two enter with opposite signs.
:::

::: answer exr:fer-tuner-ratios
(b) The geometric mean of the ratios is 1.10, and the spread of their logarithms is 0.29, a factor of 1.34. (c) No.
:::

::: solution exr:fer-tuner-ratios
(a) The ratios run from 0.67 for Washington to 1.98 for Riverside, with Chicago at 1.05 and New York at 1.07. (b) The mean of the logarithms is 0.094, so the geometric mean is 1.10. The standard deviation of the logarithms is 0.29. (c) A relative standard error of 19 % to 40 % is a spread of about 0.18 to 0.34 on the log scale. The scatter of the ratios is no larger than the noise of the counts, so the data cannot show a real difference between the cities.
:::

::: answer exr:fer-nyc-water
(a) 2020, with 111.42 gallons or 422 litres for each person. (b) The use for each person fell by a factor of 1.80, and the total use by a factor of 1.51. (c) A fall of the use for each person, from a smaller leaf $u$ or a smaller ratio $r$.
:::

::: solution exr:fer-nyc-water
(a) The lowest value in the data set is 111.42 US gallons in 2020, which is $111.42 \times 3.785 = 422$ litres. (b) The use for each person went from 212.95 to 118.19 gallons, a factor of 1.80. The total went from 1512.4 to 1002.0 million gallons a day, a factor of 1.51. The population grew by a factor of 1.19. (c) In tree A the total is $P u r$. With $P$ up by 1.19 and the total down by 1.51, the product $u r$ fell by a factor of 1.80. Less water at home, such as toilets that take less water for each flush, makes $u$ smaller. Fewer leaks in the pipes make $r$ smaller. The data set does not say which one changed.
:::

::: answer exr:fer-meter-feet
408 litres for the home, 136 litres for each person. Yes, it is inside the bounds.
:::

::: solution exr:fer-meter-feet
The meter moved $2318.9 - 2304.5 = 14.4$ cubic feet. That is $14.4 \times \qty{28.3}{L} = \qty{408}{L}$ in the day, and $408/3 = \qty{136}{L}$ for each person. The value is inside the bounds 100 to 300 litres, at a ratio of 0.78 to the geometric mean of \qty{173}{L}.
:::

::: answer exr:fer-shower-jug
(a) \qty{0.12}{L/s}. (b) \qty{130}{L}. (c) The showers: \qty{130}{L} against \qty{90}{L} for the toilet.
:::

::: solution exr:fer-shower-jug
(a) The water in the jug has the mass $\qty{1.45}{kg} - \qty{0.25}{kg} = \qty{1.20}{kg}$, which is \qty{1.20}{L}. In \qty{10}{s} that is a flow of \qty{0.12}{L/s}. (b) A shower of 6 minutes is \qty{360}{s} and takes $\qty{0.12}{L/s} \times \qty{360}{s} = \qty{43.2}{L}$. Three showers take \qty{130}{L}. (c) The toilet takes $3 \times 5 \times \qty{6}{L} = \qty{90}{L}$ a day, so the showers use more. In this home the jug path finds the two largest uses, but it misses the kitchen, the washing machine and the dishwasher.
:::

::: answer exr:fer-water-week
(a) 626, 679, 569, 724, 588, 841 and 602 litres. (b) 656 litres, 164 litres for each person, and 0.138. (c) Yes: every day is within a factor of 1.3 of the mean, and the spread is a factor of 1.15. A week of one home cannot test how much the homes of a city differ.
:::

::: solution exr:fer-water-week
(a) The water of each day is the difference of two readings: $1308.902 - 1308.276 = \qty{0.626}{m^3}$, or 626 litres, then 679, 569, 724, 588, 841 and 602 litres. The week used 4629 litres. (b) The mean of the logarithms gives the geometric mean of 656 litres, or $656/4 = 164$ litres for each person. The arithmetic mean is 661 litres, close to it, because the days differ by small factors. The standard deviation of the logarithms is 0.138, a factor of 1.15. (c) The day of the lab, 634 litres, is at a ratio of 0.97 to the mean, and the largest day, 841 litres, is at 1.28. Every day lies within a factor of 1.3 of the mean, so the factor of 1.5 is large enough for the days of this home. The leaf also has to hold the differences between the homes of a city: the number of people, the age of the toilets, a garden. One home cannot test that part.
:::
