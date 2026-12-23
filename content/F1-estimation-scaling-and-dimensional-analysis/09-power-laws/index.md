---
title: Power laws in data
---

::: figure fig:pwl-opening {fig=f1-09-opening width=1}
The number of earthquakes of magnitude 4.0 or more in the five years 2019 to 2023, in each tenth of magnitude, from the ComCat catalogue of the USGS. The axis of the count is logarithmic. The line in the accent is the Gutenberg-Richter law of @sec:pwl-gutenberg-richter, fitted from magnitude 5.5 to 7.5 and dashed outside that range.
:::

In the five years from 2019 to 2023, the world had about 8800 earthquakes of magnitude 5 or more, about 1800 a year. Large earthquakes are much rarer. How many of magnitude 8 or more happen in one year? The catalogue can tell you, if you read it correctly.

@fig:pwl-opening counts the earthquakes of each tenth of magnitude. The axis of the count is logarithmic, and above magnitude 4.4 the dots fall along a nearly straight line. Each step of one unit of magnitude divides the count by about ten. The magnitude itself is a logarithm, so this straight line is a power law. Below 4.4 the counts get smaller again, because the catalogue misses many small earthquakes.

Chapter 8 fitted power laws to animals, and found that the exponent depends on the range of the data. This chapter treats the fit of a power law to data as a method of its own. You read the exponent from a log-log plot, and you learn when a straight line there is evidence of a power law. You fit a line by least squares with the uncertainty of its slope, and you check the conditions of the fit. Then you find the $b$-value of the earthquakes of the whole world from five years of the catalogue. You fit the tail of a list of sizes by the maximum likelihood. You also find the fractal dimension of a coast and of your own crumpled paper.

The chapter uses the logarithms and the scaling exponents of Chapter 2 and Chapter 7, and the fit of a line by least squares of Chapter 4 and Chapter 8. Math 3.0 gives least squares in math3:A1 and the logarithm of a power in math3:N1.

## Goals

After this chapter you can:

- read the exponent of a power law from a log-log plot, and say when a straight line there is evidence of a power law and when it is not;
- fit a power law by least squares on log scales, give the uncertainty of the exponent, and say when the fit is valid;
- use the Gutenberg-Richter law, find its $b$-value from a catalogue, and find the yearly number of large earthquakes;
- fit the exponent of a power-law tail by the maximum likelihood, and say why a fit to a histogram is biased;
- find a fractal dimension with dividers or by box counting, and from your own crumpled paper balls.

## Are you ready?

This chapter uses logarithms and the slope of a line. Try the questions. If an answer is wrong, read @sec:oom-log-scales again, and the part of math3:N1 on logarithms.

::: check chk:pwl-ready
1. Find $\log_{10} 500$ and $\log_{10} 0.002$.
2. $y = 3 x^{2}$. Find $\log_{10} y$ in terms of $\log_{10} x$.
3. A line passes through the points $(1, 2)$ and $(3, 7)$. Find its slope.
:::

## Predict

About 1800 earthquakes of magnitude 5 or more happen each year. Guess how many of magnitude 8 or more happen in one year: about 900, about 200, about 20 or about 1? @sec:pwl-gutenberg-richter gives the answer.
