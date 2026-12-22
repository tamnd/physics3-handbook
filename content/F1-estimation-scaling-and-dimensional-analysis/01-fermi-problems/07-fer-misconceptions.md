---
title: Misconceptions
---

Six wrong ideas about estimates are common, also among people who can do the sums of this chapter. Each one below comes with the evidence against it.

::: misconception mis:fer-guess-worthless (An estimate without data is a guess, and a guess is worth nothing)
A Fermi estimate is a guess with a stated factor of uncertainty, and data can test that claim. The tree of the piano tuners used no count of tuners. It gave one tuner for each 60 000 people, and the count of the BLS for the nation agrees within 5 % (@sec:fer-checking). All 12 points of @fig:fer-tuners-bls lie inside the factor of uncertainty 2.64. Fermi's pieces of paper gave the energy of Trinity within a factor of 2.5 (@fig:fer-opening). A guess with bounds that you can defend carries what you know, and the tree shows it.
:::

::: misconception mis:fer-more-factors (More factors make an estimate worse)
Each factor adds a spread, but the spreads add in quadrature, not as a sum (@eq:fer-spread-sum, @sec:fer-errors-cancel). Guess the tuners of Chicago in one step, as 50 to 5000. The spread is $\tfrac12 \ln 100 = 2.30$, a factor of uncertainty of 10. The tree of four factors gives 2.64 (@ex:fer-tuner-spread). More factors help when each new factor is easier to guess than the one that it replaces. They do not help when you split a factor into parts that you know no better, or into parts that share an error.
:::

::: misconception mis:fer-arithmetic-middle (The middle of two bounds is their arithmetic mean)
For a factor in a product, what counts is the ratio of the guess to the true value. For the bounds 10 and 1000, the arithmetic mean 505 is 50 times the lower bound and half of the upper bound. The geometric mean 100 is a factor of 10 from each (@sec:fer-bounds, @eq:fer-geomean, @fig:fer-bounds-axes). The two means are close only when the bounds are close: for bounds a factor of 2 apart they differ by 6 %. The rule holds for a quantity that can only be positive. For a temperature in degrees Celsius it has no meaning.
:::

::: misconception mis:fer-worst-case (The uncertainty of a product is the product of the uncertainties)
That is the worst case, with every guess at its worst bound in the same direction. Independent errors partly cancel. Five factors, each uncertain by a factor of 3, have the worst case $3^{5} = 243$, but the factor of uncertainty $3^{\sqrt 5} = 12$ (@sec:fer-errors-cancel, @eq:fer-n-factors, @fig:fer-spread-vs-n). In the simulation of the tuners in @fig:fer-monte-carlo, about two thirds of the runs lie within the factor 2.64, and the worst case, a factor of 6.0, is far too wide. The worst case is right only for errors that share one cause. A guess used twice, as the side of a square room, adds its spread twice (@eq:fer-spread-cov).
:::

::: misconception mis:fer-many-digits (An answer with more digits is more accurate)
The tree of the tuners gives 156.8 on a calculator, but its factor of uncertainty is 2.64: the true value lies between 59 and 414, with odds of two to one. The second digit of 157 carries little information, and the third carries none. Give the answer as "about 160" and its range, as @sec:fer-errors-cancel does. The digits of an answer must say how well you know it. A long number hides the most useful part of the result, its factor of uncertainty.
:::

::: misconception mis:fer-agreement-means (A close agreement shows a good estimate, and a miss shows a bad one)
An estimate makes a claim with odds of two to one: one time in three, an honest estimate misses its range. The agreement of the tuners with the count of the nation within 5 % is luck, helped by two errors of the count that pull in opposite ways (@sec:fer-checking). In @lab:fer-water-day two leaves missed by 25 % each and cancelled. A miss, as the water of New York in 1979 (@fig:fer-nyc-water), is not a failure of the method. It says that a leaf was wrong for that city in that year, and the tree tells you which leaves to test.
:::
