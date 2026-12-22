---
title: Checking an estimate
---

The last step of an estimate is the check. An estimate with a factor of uncertainty makes a claim that data can test: the true value lies within that factor of the estimate, with odds of two to one. This section tests the two estimates of the chapter against published data, and asks what a miss would mean.

## The tuners against the count of the government

The U.S. Bureau of Labor Statistics counts the people in each kind of work, in each metro area, in its survey of Occupational Employment and Wage Statistics (OEWS) [@bls2026]. The kind of work that holds the piano tuners is "musical instrument repairers and tuners". The data set `bls-oews-tuners` of this book has the count of May 2025 for the nation and for the 11 metro areas with the most people, with the population of each area in 2024 [@census2025].

Before you compare, read what the count measures. It differs from the question of @ex:fer-tuners in three ways.

- It counts employees only. A tuner who works for himself or herself is not in it, and many piano tuners do.
- It counts all repairers of musical instruments, of guitars and violins too, not only tuners of pianos.
- It comes from a survey of a sample of employers. The relative standard error of the count of Chicago is 40 %, and each count is rounded to 10.

The first difference makes the count too small for the question, and the second makes it too large. Neither is known well. So the count is not the true value of $N$ either, and a check of an estimate against it can only show agreement to within a factor of about 1.5.

The estimate of @ex:fer-tuners does not depend on the city except through the population. Its factors give one tuner for each
$$ \frac{1}{h q t / k} = 60000 $$
people. Chicago, with 9.41 million people, gets 157 tuners, and the count is 150. @fig:fer-tuners-bls compares the estimate with the count for all 11 areas and for the nation.

::: figure fig:fer-tuners-bls {fig=f1-01-tuners-bls width=0.8}
The estimate of the number of piano tuners, one for each 60 000 people, against the count of musical instrument repairers and tuners of May 2025 [@bls2026], on log axes. Each dot is a metro area, and the square is the nation. The bars are one relative standard error of the count. The solid line is agreement, and the shaded band is the factor of uncertainty 2.64 of the estimate.
:::

All 12 points lie inside the band. For the nation, with $3.40 \times 10^{8}$ people, the estimate is 5670 and the count is 5380, a ratio of 1.05. The ratios of the 11 metro areas run from 0.67 for Washington to 1.98 for Riverside. Their spread on the log scale is 0.29, a factor of 1.34.

That spread is small. It is less than the spread of the estimate, $s_N = 0.97$, and about the size of the relative standard errors of the counts, 19 % to 40 %. So the data cannot tell the cities apart: the scatter of the points is mostly the noise of the survey. What the data test is the level of the estimate, and there the estimate agrees with the count within 5 %.

This agreement is better than the estimate deserves. Its factor of uncertainty is 2.64, and an agreement within 5 % is luck, helped by the two errors of the count that pull in opposite ways. A check that agrees within the factor of uncertainty is a success. A check that agrees much better is not a sign that the method is more accurate than the rule says.

## The water of New York

The second check is of @ex:fer-city-water. The data set `city-water` has the water use of New York City for each year from 1979 to 2024, from the Department of Environmental Protection [@nycdep2025]. In 2024 the city of 8.48 million people used 1002 million US gallons a day, 118 gallons, or 447 litres, for each person.

Tree A of @ex:fer-city-water gave $u r = 367$ litres for each person in a day, with the factor of uncertainty 1.91. The range is 192 to 703 litres. The value of 2024 is inside, at a ratio of 1.22 to the estimate. Tree B, by the pipes, gave $\qty{4.7e5}{m^3}$ for one million people, or 470 litres for each person, at a ratio of 0.95 to the value of 2024.

@fig:fer-nyc-water shows the use for each person in each year since 1979, with the range of the estimate as a band. The use has fallen from 806 litres in 1979 to 447 litres in 2024. From 1992 on, every year is inside the band. Before that, in 10 of the 13 years, the use was above the upper bound of 703 litres.

::: figure fig:fer-nyc-water {fig=f1-01-nyc-water width=1}
The water use of New York City for each person in a day, from 1979 to 2024, from the data set `city-water` [@nycdep2025]. The line is the estimate of tree A, 367 litres, and the shaded band is its range, 192 to 703 litres. Before 1992 most years lie above the band.
:::

## A miss and what it tells you

An estimate of 1980 with the same tree would have missed: the true value, 806 litres, was 2.2 times the estimate, outside the factor of 1.91. A miss is not a failure of the method. It says that a leaf of the tree was wrong for that city in that year, and it asks which one.

The tree points to the candidates. The use at home, the leaf $u$, depends on the toilets and the showers: a toilet of the 1970s took 13 to 20 litres a flush, two or three times a modern one. The ratio $r$ of the city to the homes counts the water that leaks from old pipes, and the water of industry. A tree with a third branch for the leaks would let you test the second idea, with data on the length and the age of the pipes. The data set by itself does not say which leaf was wrong. It says where to look.

Fermi's estimate at Trinity was also a miss of a kind. His 10 thousand tons was 2.5 times less than the value of 2021. He did not write down a factor of uncertainty, but a model of a blast from one length and one time is good to a factor of a few. A miss by 2.5 is within the range that such a model claims. A miss by 10 would have meant a wrong model.

The rule for a check is then:

- If the data lie within the factor of uncertainty of the estimate, the estimate passes. Do not read more into a close agreement.
- If the data lie outside, find the leaf that is wrong, and fix the tree. Each miss teaches you a number that you did not know.
- Before you compare, read what the data measure. A count, a survey or a meter has its own definition and its own error, and these can be as large as the error of the estimate.

::: check chk:fer-checking
1. With one tuner for each 60 000 people, estimate the tuners of a metro area of 2.5 million people. Give the range with the factor 2.64.
2. The count of Riverside is 40 and the estimate is 79. Is this a miss? Give the ratio and compare it with the factor of uncertainty.
3. Name one reason why the count of the BLS is too small for the question of @ex:fer-tuners, and one reason why it is too large.
:::
