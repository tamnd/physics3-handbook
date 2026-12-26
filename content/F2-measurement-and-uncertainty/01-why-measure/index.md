---
title: Why measure
---

::: figure fig:msr-three-scales {fig=f2-01-opening width=1}
(a) One bag of flour on three kitchen scales, which read 497 g, 500 g and 503 g. (b) The three readings as points on a line of mass, each with a bar of one standard uncertainty, 3 g, on each side. The bars of the three readings overlap.
:::

Put one bag of flour on three kitchen scales, one after the other. The first scale reads 497 g, the second 500 g and the third 503 g (@fig:msr-three-scales a). The bag says 500 g. Which scale is right? Is the first one broken? Should you return the third to the shop? None of these questions has an answer yet, because the three numbers are not yet results. A reading of 497 g says what the display showed. It does not say how far the mass of the bag may be from 497 g.

Suppose you knew more. Suppose each scale had been checked against known masses, and each check showed that a reading can be off by about 3 g in either direction. Then the three readings become three statements with the same form. The mass is near 497 g, give or take 3 g; near 500 g, give or take 3 g; near 503 g, give or take 3 g. Drawn on a line, with a bar of 3 g on each side of each point, the three statements overlap (@fig:msr-three-scales b). The scales do not contradict each other. They agree as well as scales of that quality can agree, and the flour may well weigh 500 g.

The "give or take 3 g" is the subject of this book. It has a name, the uncertainty, and a method that tells you how to find it, how to carry it through a calculation and how to report it. The method is the one that national laboratories, calibration laboratories and the papers that report the constants of nature use. It is set out in two documents, the Guide to the Expression of Uncertainty in Measurement (the GUM) [@jcgm2008gum] and the International Vocabulary of Metrology (the VIM) [@jcgm2012vim]. This book uses their words.

We begin with the words and the frame: what a measurement is, and what makes a result complete. A complete result has three parts, a value, an uncertainty and a unit. The error of a measurement is never known, but its uncertainty can be stated, and that difference runs through the whole book. Then we ask where the units come from. Since 2019 the SI fixes the values of seven constants of nature, and the kilogram comes from the Planck constant. A chain of calibrations leads from those constants to the scale in your kitchen, and we follow it link by link. Along the way comes the question that the whole book answers, step by step: how well can a phone measure the acceleration of free fall $g$? In the lab you check a kitchen scale against coins of a known mass, and you write the first result of the book in words.

## Goals

After this chapter you can:

- name the measurand of a measurement, and write a complete result: a value, an uncertainty and a unit;
- decide whether two results of the same quantity are compatible, from the difference of their values and its standard uncertainty;
- tell a measurement error from a measurement uncertainty, and say why the first is never known and the second can be stated;
- use the words accuracy and precision as the VIM defines them;
- describe the SI of 2019, in which seven constants have exact values, and say how the second, the metre and the kilogram come from them;
- describe the Kibble balance and the silicon sphere, and read the measured values of the Planck constant that fixed its value;
- follow a chain of calibrations from the SI to your kitchen scale, and say what metrological traceability means;
- check a kitchen scale against coins of a known mass, and state how well the scale reads.

## Are you ready?

This chapter uses school measurement and school algebra: units and their prefixes, powers of ten, the mean of a few numbers and percentages (S23). Try the questions. If an answer is wrong, read the part of S23 that the question names.

::: check chk:msr-why-ready
1. Write 0.000 035 kg in grams and in milligrams, and 2.5 μg in kilograms. (S23, units and prefixes)
2. Write $6.626 \times 10^{-34}$ divided by $6.022 \times 10^{23}$ in powers of ten, to three digits. (S23, powers of ten)
3. Four students time one swing of a pendulum and get 1.81 s, 1.78 s, 1.84 s and 1.79 s. Find the mean and the spread from the smallest to the largest. (S23, repeated readings)
4. A scale reads 503 g for a bag of 500 g. By what percentage does it read high? (S23, percentages)
5. A ruler has marks every millimetre. The end of a pencil lies between the marks for 143 mm and 144 mm, nearer to 144. What do you write for the length, and why? (S23, reading a scale)
:::

## Predict

::: figure fig:msr-predict {fig=f2-01-predict width=1}
Two pairs of results, each drawn as a point with a bar of one standard uncertainty on each side. (a) The mass of a bag: 497 g and 503 g, each with the standard uncertainty 3 g. (b) The length of a desk: 1502.0 mm and 1504.0 mm, each with the standard uncertainty 0.5 mm.
:::

Before you read on, write down your answers to these questions about @fig:msr-predict. In pair (a) the two values differ by 6 g, and in pair (b) by 2.0 mm. Which pair disagrees more? Is it fair to compare a difference in grams with a difference in millimetres, and if not, what should you compare it with? Does either pair show that one of the two measurements has gone wrong? @sec:msr-measurement gives a rule for the answer, and @exr:msr-predict-check asks you to apply it.
