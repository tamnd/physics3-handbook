---
title: "Lab: check a kitchen scale"
---

A kitchen scale shows a mass to 1 g. How far can you trust that last digit? This lab checks the scale against a reference you can buy at any bank: new coins of one kind, whose mint states a nominal mass and a tolerance. The coins are the last rung of a traceability chain (@sec:msr-traceability). The chain runs from the SI to the national laboratory of the country of the mint, to the balances of the mint, to the coins, and from the coins to your scale. You weigh 1, 2, 5, 10 and 20 coins, and compare each reading with the nominal mass of the stack. Then you write the first result of this book: a statement, in words, of how well your scale reads (@fig:msr-scale-lab-setup).

::: figure fig:msr-scale-lab-setup {fig=f2-01-lab-setup width=0.9}
The set-up of the lab. A kitchen scale on a firm, level table, with a stack of coins in the middle of its pan. Beside it, the rest of the 20 coins in a row, and a sheet with a table of the number of coins, the nominal mass and three readings.
:::

::: lab lab:msr-scale-check (Check a kitchen scale) {kind=home kit=kitchen}
*Goal.* Weigh stacks of 1, 2, 5, 10 and 20 coins of one kind, compare the readings with the nominal mass of each stack, and decide whether the scale reads correctly within the uncertainty of the coins.

*Kit.* A kitchen scale that reads to 1 g, with a tare button. Twenty new coins of one kind, from different rolls or years if you can get them, with the nominal mass and the tolerance from the web page of the mint. A firm, level table. Paper and a pencil, or a spreadsheet.

*Steps.*

1. Look up the nominal mass $m_0$ of one coin and its tolerance $\pm a$. If the mint gives no tolerance, write that down: the reference then has an unknown uncertainty, and the lab tells you less.
2. Put the scale on the table, away from a draught and from a fridge or a washing machine that shakes the floor. Switch it on, wait a minute, and press the tare button with the pan empty. Check that it reads 0 g.
3. Put one coin in the middle of the pan. Write down the reading. Lift the coin off, check that the scale returns to 0 g, and put it back. Do this three times in all.
4. Repeat step 3 with stacks of 2, 5, 10 and 20 coins. Keep each stack in the middle of the pan.
5. For each stack of $n$ coins, compute the nominal mass $n m_0$, the mean of the three readings, and the difference between them.
6. Compute the standard uncertainty of the nominal mass of each stack as $\sqrt{n}\, a/\sqrt{3}$ (@ex:msr-coins), for coins that are independent of each other. Add the uncertainty of the display: a reading to 1 g has a standard uncertainty of about 0.3 g, as Chapter 2 shows. Combine the two as in @eq:msr-u-difference, since the coins and the display have independent errors.
7. Draw the differences against $n$, each with a bar of its combined standard uncertainty, as in @fig:msr-lab-results.

::: safety
Coins are small enough to swallow: keep them away from small children, and count them back into their bag when you finish. Do not load the scale beyond the maximum on its label.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for coins of nominal mass 5.000 g with a tolerance of $\pm 0.20$ g, whose true masses scatter by a few hundredths of a gram. The simulated scale reads 0.6 percent high, has a noise of a few tenths of a gram, and rounds to 1 g. Make your own runs and use your own numbers.

| $n$ | Nominal mass (g) | Readings (g) | Mean (g) | Mean minus nominal (g) | $u$ of the nominal mass (g) | Combined $u$ (g) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5.000 | 5, 5, 5 | 5.00 | 0.00 | 0.12 | 0.31 |
| 2 | 10.000 | 10, 10, 10 | 10.00 | 0.00 | 0.16 | 0.33 |
| 5 | 25.000 | 25, 26, 25 | 25.33 | +0.33 | 0.26 | 0.39 |
| 10 | 50.000 | 51, 50, 50 | 50.33 | +0.33 | 0.37 | 0.47 |
| 20 | 100.000 | 100, 100, 101 | 100.33 | +0.33 | 0.52 | 0.59 |

The column "$u$ of the nominal mass" is $\sqrt{n} \times 0.20\ \mathrm{g}/\sqrt{3}$. The column "Combined $u$" adds the 0.29 g of the display: for one coin, $\sqrt{0.115^2 + 0.289^2}$ g is 0.31 g. The display uncertainty is not divided by $\sqrt{3}$ for three readings, because the readings of a scale that rounds to 1 g repeat the same rounding: their errors are not independent.

::: figure fig:msr-lab-results {fig=f2-01-lab-results width=0.9}
Simulated readings of @lab:msr-scale-check: the mean reading minus the nominal mass of the stack, against the number of coins, from 1 to 20. Each open circle has a bar of one combined standard uncertainty, from 0.31 g at one coin to 0.59 g at twenty. The dashed line at zero is a scale that reads correctly; the grey band is $\pm 2$ combined standard uncertainties.
:::

*Do the readings agree with the coins?* Every difference in the table is smaller than its combined standard uncertainty, and so well inside the limit of $2u$ of @eq:msr-compatible. The scale and the coins are compatible at every load from 5 g to 100 g (@fig:msr-lab-results).

*What the lab cannot see.* The simulated scale reads 0.6 percent high, which is 0.6 g at 100 g. The lab finds $+0.33$ g with a standard uncertainty of 0.59 g: the error is there, and the check is not good enough to show it. To see an error of 0.6 g, the reference would need a standard uncertainty of about 0.2 g at 100 g. It could come from better coins, from weights with a certificate, or from a larger load if the scale allows it. A check finds only the errors larger than its own uncertainty.

*The first result.* Written in words, with the uncertainty it has earned:

> Between 5 g and 100 g, my kitchen scale agrees with stacks of new coins to within 0.4 g. At 100 g it reads 100.3 g for coins of nominal mass 100.0 g. The comparison has a combined standard uncertainty of 0.6 g, from the tolerance of the coins and the resolution of the display. The scale reads correctly to about 1 g in this range. The check is traceable to the SI through the mint, as far as the tolerance of the coins holds for new coins.

That is a modest result, and it is honest. Each of its numbers says where it came from, and a reader can check every step. The rest of this book builds the tools that make such statements exact. Chapter 2 turns the resolution and the tolerance into standard uncertainties, Chapter 3 treats repeated readings, and Chapter 9 fits a straight line through the differences to find the error of scale.
