---
title: Fermi problems
---

::: figure fig:fer-opening {fig=f1-01-opening width=1}
(a) The first atomic test, Trinity, New Mexico, 16 July 1945, drawn from the account of Enrico Fermi and not to scale. Fermi stood at the base camp, about ten miles (\qty{16}{km}) from the bomb. About \qty{40}{s} after the flash the blast front of the air reached him. (b) As the front passed, he dropped small pieces of paper from about \qty{1.8}{m}. Pieces that fell before and after the front fell straight down. Pieces that fell while the front passed moved about \qty{2.5}{m} away from the bomb.
:::

On 16 July 1945 the first atomic bomb went off in the desert of New Mexico. Enrico Fermi stood at the base camp, about ten miles from it. About 40 seconds after the flash, the push of the air reached him. He had a handful of small pieces of paper ready, and he dropped them from the height of his head as the blast passed. They moved about 2.5 metres. From this one number, Fermi estimated the energy of the bomb as that of ten thousand tons of TNT [@fermi1945]. The measurements of the next weeks gave about twice his number. A study of 2021 gives 24.8 thousand tons [@selby2021].

Fermi had no instrument that measured the blast, and no time to compute it. He had a picture of how a blast spreads, a feeling for the size of each number in it, and a way to put them together. Questions like his are now called Fermi problems. He liked to ask them of his students: how many piano tuners work in Chicago? How far does a crow fly in its life? How many drops of water are in the sea? Each question looks like it needs data that you do not have. Each one has an answer, to within a factor of a few, from what you already know.

This chapter teaches the method. You break the question into factors that you can guess, give each factor a lower and an upper bound, and take the geometric mean of the bounds. Then you multiply. The answer is less uncertain than you might expect, because the errors of the factors partly cancel, and the chapter shows how much. You then check the answers against data: the count of piano tuners that the U.S. Bureau of Labor Statistics publishes, and the water use of New York City since 1979. In the lab you estimate the water that your home uses in a day, and then you read the water meter.

Math 3.0 gives the tools. The logarithm and its rules are in math3:N1, Chapter 16, and the variance of a sum of random variables is in math3:P1. This chapter uses them on numbers from the world. It does not need any physics beyond school, and every later chapter of the book uses its methods.

## Goals

After this chapter you can:

- break a question that you cannot look up into factors that you can guess, and draw the tree of the estimate with the unit of each factor;
- guess a factor from a lower and an upper bound, and take the geometric mean of the bounds;
- say why the errors of a product of many factors partly cancel;
- compute the factor of uncertainty of a product from the spreads of its factors, with the covariance when two factors share an error;
- check an estimate against published data, and say how close is close;
- estimate the water use of your home and your city, measure the home value, and compare the city value with open data.

## Are you ready?

This chapter uses powers of ten, the units of the SI, and the rules of the logarithm. Try the questions. If an answer is wrong, read the questions of @sec:f1-are-you-ready again, and the part of math3:N1 on the logarithm.

::: check chk:fer-ready
1. Write $3.6 \times 10^{4} \times 2.5 \times 10^{-2}$ as a number times a power of ten, without a calculator.
2. A shower uses 8 litres of water each minute. How many cubic metres does a shower of 5 minutes use?
3. Use $\ln 2 = 0.693$ and $\ln 3 = 1.099$ to find $\ln 6$ and $\ln 1.5$.
4. Find the square root of $10 \times 1000$, and the square root of $2 \times 8$.
5. A year has how many seconds, to two digits?
:::

## Predict

::: figure fig:fer-predict {fig=f1-01-predict width=0.8}
A number line on a log scale, from 1 to 100 000, for the number of piano tuners who work in the Chicago area, about 9.4 million people. Each power of ten has the same length on the line. Mark your guess, a lower bound and an upper bound.
:::

Before you read on, write down three numbers. How many piano tuners work in the area of Chicago, a city and its suburbs with about 9.4 million people? Give your best guess, a lower bound and an upper bound, so that you would bet two to one that the number lies between the bounds. Mark them on @fig:fer-predict. Is your best guess in the middle of the two bounds on the line? Is it in the middle of the two bounds as numbers? @sec:fer-first-estimate makes the estimate, and @sec:fer-checking compares it with the count of the government.
