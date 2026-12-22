---
title: Correlation
---

::: figure fig:cov-opening {fig=f2-07-opening width=1}
Two lengths read with one tape. (a) A cloth tape lies along a shelf of 1.200 m and a box of 0.800 m. If the tape is stretched, it reads both lengths short by the same fraction. (b) The errors of the two lengths for 400 simulated tapes of the same make, one point for each tape, in millimetres. The points lie close to a line through the origin with the slope $0.800/1.200$, and the correlation coefficient of the cloud is 0.93.
:::

You measure a shelf and a box with one cloth tape: 1.200 m and 0.800 m. The tape may be stretched or shrunk by up to 0.2 percent, and you do not know which. If it is stretched, both readings are short, each by the same fraction of its length. So the two errors are not two separate draws. They share a cause.

Chapter 6 assumed that no two inputs share an error. Here they do, and the answer changes. The sum of the two lengths gets the shared error twice, so it is known worse than Chapter 6 would say. The difference loses it and is known much better. @fig:cov-opening shows why: across many tapes, the pairs of errors fall along a line, not in a round cloud.

How large is that shared part, and what does it do to a result? This chapter answers both questions. It starts with the shared causes that turn up in a laboratory: one tape, one scale, one thermometer. Then it puts a number on the shared part, the estimated covariance of two estimates. Scaled by the two uncertainties, this becomes the correlation coefficient. Both come from paired readings or from a shared input. With the covariance, the law of propagation gains a cross term for each pair of inputs. The sign of that term decides whether a shared error grows or cancels. So for ratios and products, the same rule tells when a shared calibration helps and when it hurts. Written as a matrix, the law brings back the pendulum of Chapter 5. The constants of CODATA then show a ratio known better than either of its parts. Finally, the lab measures the density of a coin, with one caliper for two lengths.

## Goals

After this chapter you can:

- recognise a shared error: a common instrument, calibration, reference or condition;
- compute an estimated covariance and a correlation coefficient from paired readings and from a shared input;
- use the law of propagation with the covariance terms, and see that a shared error grows in a sum and cancels in a difference;
- write the law in matrix form with the uncertainty matrix;
- measure the density of a coin with inputs that share an instrument, and find when the correlation matters.

## Are you ready?

This chapter uses the law of propagation of uncertainty and its relative form for products of powers (@sec:prp-law, @sec:prp-products). It also uses the experimental standard deviation (@sec:rep-standard-deviation), the budget of the pendulum (@sec:bdg-pendulum-lab), and the product of a row, a matrix and a column. Try the questions.

::: check chk:cov-ready
1. Two independent inputs have $u(x_1) = 0.3$ and $u(x_2) = 0.4$. Find the standard uncertainty of $x_1 + x_2$ and of $x_1 - x_2$. (@sec:prp-law)
2. For $y = x_1/x_2$, each input is known to 1 percent and the two are independent. Find $u_\mathrm{r}(y)$. (@sec:prp-products)
3. Find the experimental standard deviation of the readings 2, 4, 6. (@sec:rep-standard-deviation)
4. Find the product $\begin{pmatrix} 1 & 2 \end{pmatrix} \begin{pmatrix} 4 & 1 \\ 1 & 9 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \end{pmatrix}$.
:::

## Predict

Before you read on, write down your answers. (1) Two lengths are read with one tape that may be stretched. Is their difference known better, worse, or as well as Chapter 6 would say? (2) You weigh two objects on one kitchen scale whose calibration is off by up to 1 percent. Is the ratio of the two masses known to about 1, 1.4 or 0.03 percent? (3) Does a correlation always make a result less certain? @sec:cov-law, @sec:cov-ratio and @sec:cov-misconceptions give the answers, and @exr:cov-predict-check asks you to check yours.
