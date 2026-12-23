---
title: Scaling in biology
---

::: figure fig:bio-opening {fig=f1-08-opening width=1 interactive=bio-mouse-elephant}
The resting power of 422 species of mammals against their mass, on log axes, from the AnAge database. The line in the accent is Kleiber's law of 1932. The dotted line is what the power would be if it grew in proportion to the mass, drawn through the person.
:::

A pygmy shrew weighs 4 g, and an Asian elephant weighs almost a million times more. At rest, the shrew uses 0.18 W and the elephant 2.3 kW. So the elephant uses only about 13 000 times more power than the shrew. Each gram of shrew burns 70 times faster than each gram of elephant. Why?

@fig:bio-opening puts 422 mammals on one graph. On log axes they fall along a band, and the band is a straight line: the power grows as a power of the mass. Its slope is close to 3/4. It is less than 1, so a large animal uses less power for each kilogram. But it is also more than 2/3, the slope that the surface of Chapter 7 predicts. This chapter asks where the 3/4 comes from, and how well the data fix it.

Chapter 7 kept the shape of a body and changed its size. Living things do not keep their shape. The bones of an elephant are thicker for their length than those of a mouse. The claw of a crab grows faster than its body. This chapter measures such changes with power laws, fits them to real data with their uncertainty, and asks which models explain them. You fit Kleiber's own table of 1932 and a modern table of 422 mammals. Then you find the heart rate and the length of life, and count the heartbeats in a life.

The chapter uses the scaling exponents and the square-cube law of Chapter 7. It uses the fit of a line by least squares, its uncertainty and its residuals from the lab of Chapter 4. Math 3.0 gives least squares in math3:A1 and the logarithm of a power in math3:N1.

## Goals

After this chapter you can:

- write an allometric law $y = C m^{\alpha}$ and read its exponent from a graph on log axes;
- fit Kleiber's data of 1932 and a modern table of mammals, and give the exponent with its uncertainty;
- say why two animals give a poor exponent, and why a law fitted to data must not be used far outside them;
- state what the surface model, elastic similarity and the network model assume, and which questions are still open;
- find the heart rate, the length of life and the heartbeats in a life from their laws, and test them on data.

## Are you ready?

This chapter uses logarithms, power laws and fits on log axes. Try the questions. If an answer is wrong, read @sec:scl-square-cube again, and the part of math3:N1 on logarithms.

::: check chk:bio-ready
1. Find $\log_{10} 2000$ and $\log_{10} 0.05$.
2. $y = 4 m^{3/4}$. By what factor does $y$ grow when $m$ grows by the factor 16?
3. On log axes, a line passes through $(m, y) = (1, 3)$ and $(100, 30)$. Find its slope.
:::

## Predict

An elephant weighs about 200 000 times as much as a mouse. Guess how many times more food it eats in a day: about 200 000, about 10 000, about 3000 or about 60? @sec:bio-life-times gives the answer.
