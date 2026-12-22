---
title: An answer from what you know
---

How many piano tuners work in the Chicago area? No book on your shelf gives the number, and you cannot count them. But you know some things that are near the question. You know roughly how many people live in a home, and you can guess how many homes have a piano. A piano needs a tuning now and then, and a tuner can do a few tunings in a day. These facts are not exact, but each one is good to within a factor of two or three. Put them together in the right way, and they give the number of tuners.

A **Fermi problem** is a question about a quantity that you cannot measure or look up at once, answered by an estimate from a chain of smaller quantities that you can guess. The answer is a number with a unit and a factor of uncertainty, not an exact value. The name comes from Enrico Fermi, who was famous for such estimates, at Trinity and in his classes [@weinstein2008]. Engineers call them back-of-the-envelope estimates, because the work fits on the back of an envelope [@swartz2003].

## The five steps

An estimate of this kind follows five steps (@fig:fer-steps).

1. *Define.* Say what you count or measure, and in what unit. "Piano tuners" means people who tune pianos as their main work, in the metro area of Chicago, counted as people. A vague question gives a vague answer.
2. *Break.* Write the quantity as a product or a ratio of factors that you can guess. Write the unit of each factor, and check that the units give the unit of the answer.
3. *Guess.* For each factor, give a lower and an upper bound, so that you would bet two to one that the true value lies between them. Take the geometric mean of the two bounds as the value. @sec:fer-bounds says why.
4. *Multiply.* Compute the answer and its factor of uncertainty. @sec:fer-errors-cancel gives the rule. Keep one or two digits.
5. *Check.* Compare with a value that you can find, or with a second estimate by another chain of factors. If the two do not agree within their uncertainty, one chain has a wrong factor or a missing one.

::: figure fig:fer-steps {fig=f1-01-steps width=1}
The five steps of a Fermi estimate, from left to right. Define what you count and its unit; break it into factors; guess each factor from two bounds; multiply, with the factor of uncertainty; check against data or a second estimate. The arrow back from the last step to the second is the return when the check fails.
:::

The steps look plain, and they are. Their strength is that each step is small. You cannot guess the number of tuners, but you can guess the number of people in a home. A wrong guess of one factor gives a wrong answer by the same factor, and no more.

## The piano tuners of Chicago

::: example ex:fer-tuners (The piano tuners of Chicago)
Estimate the number $N$ of piano tuners in the metro area of Chicago, with $P = 9.41 \times 10^{6}$ people [@census2025].

*Define.* $N$ is the number of people who tune pianos as their work.

*Break.* Each tuner does some tunings in a year, and the pianos of the area need some tunings in a year. If the tuners have about as much work as they want, the two numbers are equal:
$$ N = \frac{\text{tunings that the pianos need in a year}}{\text{tunings that one tuner does in a year}} . $$
The pianos need $P \times (\text{homes per person}) \times (\text{pianos per home}) \times (\text{tunings per piano per year})$ tunings in a year. The units cancel to tunings per year: people times homes per person times pianos per home times tunings per piano per year.

*Guess.* A home holds 2 to 3 people, so a person has $1/3$ to $1/2$ of a home. The geometric mean is
$$ h = \sqrt{\tfrac13 \times \tfrac12} = 0.408 $$
homes per person. One home in 30 to one home in 10 has a piano: the geometric mean is $q = 0.0577$ pianos per home. A piano gets a tuning every year to every four years: $0.25$ to $1$ tunings in a year, with the geometric mean $t = 0.5$. A tuner does 2 to 4 tunings in a day, on 250 days of work, so 500 to 1000 tunings in a year, with the geometric mean $k = 707$.

*Multiply.* The area has $P h = 3.84 \times 10^{6}$ homes and $P h q = 2.22 \times 10^{5}$ pianos. The pianos need $1.11 \times 10^{5}$ tunings in a year, and
$$ N = \frac{P h q t}{k} = 157 . $$
*Check the units.* People times homes per person times pianos per home times tunings per piano per year gives tunings per year. Divide by tunings per tuner per year, and the result is in tuners.
:::

The answer is "about 160 tuners", not "157 tuners". Each factor is uncertain by a factor between 1.2 and 2, and @sec:fer-errors-cancel shows that the answer is uncertain by a factor of about 2.6. So the estimate says that the number of tuners is most likely between 60 and 400. That is a wide range, but it is far narrower than a guess with no method. If you guessed 10 or 10 000 in @fig:fer-predict, the estimate has improved your guess by a large factor.

@fig:fer-tuner-tree draws the estimate as a tree. The root is the answer. Each branch is a factor, with its bounds and its value. The tree makes the estimate easy to read and to change. If you think that one home in five has a piano, change that one branch, and the root follows. On the site you can move the bounds of each branch and see the root and its factor of uncertainty change.

::: figure fig:fer-tuner-tree {fig=f1-01-tuner-tree width=1 interactive=fer-tree}
The tree of @ex:fer-tuners. The root, in the accent, is the number of tuners with its factor of uncertainty. Each box below gives a factor, its bounds and the geometric mean of the bounds; the name of the factor gives its unit. The left box of the middle row is the product of the four factors below it. The population is known, so it has no bounds.
:::

## Estimates in physics

Fermi problems are not only puzzles. In physics an estimate comes before a calculation, and it says what the calculation must give. A designer of a bridge estimates the load before computing it, and a computed load ten times the estimate points to an error in the computer model or in the estimate. A physicist who plans a measurement estimates the size of the signal and of the noise first. If the signal is a thousand times smaller than the noise, the measurement needs a new method, not a better instrument.

Fermi's estimate at Trinity was of this kind. The yield of the bomb came later from the photographs of the fireball, from the radioactive products and from the instruments of the test. His estimate came in a minute, and it was within a factor of 2.5 of the value of 2021 [@selby2021]. Chapter 5 finds the yield again from the photographs, by the method of G. I. Taylor, and Chapter 10 explains why that method works.

::: check chk:fer-first-estimate
1. Each person of a city of 2 million people eats about 1 kg of food in a day. About how many tonnes of food does the city eat in a day?
2. In @ex:fer-tuners, change the fraction of homes with a piano to 1 in 5 to 1 in 3, and keep the other factors. Find the new estimate.
3. Which step of the five has the estimate of the tuners skipped so far?
:::
