---
title: Summary
---

- A Fermi problem asks for a quantity that you cannot measure or look up at once. You answer it in five steps: define what you count and its unit, break it into factors that you can guess, guess each factor from two bounds, multiply, and check. The piano tuners of the Chicago area come out at about 160.
- Draw the break as a tree, with the unit on each box. A good leaf is a thing that you have seen or counted. Two trees with no shared leaf are the best check of each other. For the water of a city of one million people, a tree by the people and a tree by the pipes agree within a factor of 1.3. The air in a classroom has a mass of about 200 kg.
- Guess a positive factor from a lower bound $a$ and an upper bound $b$ that you would bet two to one on. Take the geometric mean $\sqrt{ab}$, which is the same factor from each bound and the middle of the bounds on a log axis. The arithmetic mean is pulled toward the upper bound. A head has about $10^{5}$ hairs.
- The spread of a guess on the log scale is $s = \tfrac12 \ln(b/a)$, and its factor of uncertainty is $\mathrm{e}^{s}$. For independent errors the spreads of the factors of a product add in quadrature, $s_N = \sqrt{\sum s_i^2}$, because the logarithm of a product is the sum of the logarithms. The estimate of the tuners is uncertain by a factor of 2.6, and five factors of 3 give a factor of about 12, not 243.
- A guess that enters a product twice, or with a power, has a shared error: add the covariance term, $s_N^2 = \sum s_i^2 + 2 \sum_{i<j} \rho_{ij} s_i s_j$. One guess used $p$ times has the spread $p\,s$. The grain size of sand, which enters as a cube, sets most of the uncertainty of the grains on a beach.
- Check an estimate against data, and read first what the data measure. One tuner for each 60 000 people agrees with the count of the BLS for the nation within 5 %, and all 11 metro areas lie within the factor of uncertainty. New York used 447 litres of water for each person in a day in 2024, inside the range 192 to 703 litres of the estimate; before 1992 most years lay above it. A miss tells you which leaf to fix.
- Draw the tree of the water of your home before you read the meter, then read the meter for a day and measure each leaf. With simulated readings, a home of four people used 634 litres, against 726 litres from the tree, inside its factor of uncertainty 1.76. Two leaves that share a cause, the litres of a flush and the share of the toilet, missed by 25 % each and cancelled. Scaled to a city, the reading gives 336 litres for each person, and New York used 447 in 2024.
- Six ideas about estimates are wrong. A guess with bounds that you can defend carries what you know, and more factors help when each is easier to guess. The middle of two bounds is the geometric mean, and the worst case is much wider than the factor of uncertainty. More digits do not mean more accuracy, and a close agreement can be luck.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N$ | the quantity that an estimate gives, as a count | @sec:fer-first-estimate |
| $P$ | the number of people of a city or an area | @sec:fer-first-estimate |
| $h$ | the homes for each person | @sec:fer-first-estimate |
| $q$ | the pianos for each home | @sec:fer-first-estimate |
| $t$ | the tunings of a piano in a year | @sec:fer-first-estimate |
| $k$ | the tunings that one tuner does in a year | @sec:fer-first-estimate |
| $L$ | the length of a room or of a beach | @sec:fer-factors |
| $W$ | the width of a room or of a beach | @sec:fer-factors |
| $H$ | the height of a room; the thickness of the sand of a beach | @sec:fer-factors |
| $V$ | a volume; the water of a home in a day | @sec:fer-factors |
| $\rho$ | the density of air | @sec:fer-factors |
| $u$ | the water that one person uses at home in a day | @sec:fer-factors |
| $r$ | the ratio of the water of a city to the water of its homes | @sec:fer-factors |
| $Q$ | the water that a city uses in a day | @sec:fer-factors |
| $n$ | the number of large pipes; the number of factors | @sec:fer-factors |
| $d$ | the diameter of a pipe; the size of a grain of sand | @sec:fer-factors |
| $v$ | the speed of the water in a pipe | @sec:fer-factors |
| $A$ | an area | @sec:fer-factors |
| $m$ | the mass of the air in a room | @sec:fer-factors |
| $R$ | the rate of a heart at rest | @sec:fer-factors |
| $T$ | the length of a human life | @sec:fer-factors |
| $a$ | the lower bound of a guess | @sec:fer-bounds |
| $b$ | the upper bound of a guess | @sec:fer-bounds |
| $x$ | the value of a guess, the geometric mean of its bounds | @sec:fer-bounds |
| $D$ | the number of hairs on each square centimetre | @sec:fer-bounds |
| $s$ | the spread of a guess on the log scale | @sec:fer-errors-cancel |
| $f$ | the factor of uncertainty, $\mathrm{e}^{s}$ | @sec:fer-errors-cancel |
| $s_N$ | the spread of a product on the log scale | @sec:fer-errors-cancel |
| $f_N$ | the factor of uncertainty of a product | @sec:fer-errors-cancel |
| $\rho_{ij}$ | the correlation of the errors of the guesses $i$ and $j$ | @sec:fer-errors-cancel |
