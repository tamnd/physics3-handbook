---
title: "Lab: fit Kleiber's data"
---

Kleiber had no computer. He divided by $m^{3/4}$ and saw that the numbers came out nearly equal. With his table and a spreadsheet you can ask more. Which exponent fits best, how well is it known, and does 2/3 fit as well?

::: lab lab:bio-kleiber-fit (Fit Kleiber's data) {kind=data data=kleiber-1932}
*Goal.* Fit a power law to the 13 groups of Kleiber's table of 1932. Give the exponent with its standard uncertainty, and test the exponents 2/3 and 3/4 by their residuals.

*Data.* The file `data/F1/kleiber-1932/extract/table1.csv` has one row for each group of Kleiber's Table 1 [@kleiber1932]. It gives the animal, mammal or bird, the mean mass in kilograms and the heat in kilocalories per day. The paper is open to read.

*Method.* (1) Change each heat to watts: multiply by \qty{4184}{J} and divide by \qty{86400}{s}. (2) Find $X = \log_{10}(m/\text{kg})$ and $Y = \log_{10}(P/\text{W})$ for each group. (3) Fit the line $Y = a + \alpha X$ by least squares, as in Chapter 4, with the standard uncertainty of the slope. (4) Find the residual $Y - a - \alpha X$ of each group and plot it against $X$. (5) Fix the slope at 2/3 and find the best $a$, which is the mean of $Y - 2X/3$. Find the sum $S$ of the squares of the residuals. Do the same for 3/4. (6) Find the exponent from two groups only, for a few pairs.

*Analysis.* The results of each step follow below. Compare them with your own.
:::

## The fit

The fit to the 13 groups gives
$$ \alpha = 0.738 \pm 0.007 , \qquad a = 0.552 \pm 0.012 . $$ {#eq:bio-lab-fit}
So the line passes through 3.56 W at 1 kg. The 95 % interval of the slope, with Student's factor 2.20 for 11 degrees of freedom, runs from 0.722 to 0.753. It holds 3/4 but not 2/3.

The residuals lie between $-0.057$ (the hen) and $+0.060$ (the steers of 342 kg). They show no trend with the mass and no gap between the birds and the mammals. Their standard deviation is 0.033 in $\log_{10} P$, which is a factor of $10^{0.033} = 1.08$. That is Kleiber's own spread of 8 %. The 10 mammals by themselves give $0.739 \pm 0.008$, so the three birds do not move the fit.

## 2/3 against 3/4

@fig:bio-lab-ssr shows the sum $S$ for every fixed slope. It is a parabola with its lowest point at the slope of the fit, where $S = 0.0123$. At 3/4 the sum is 0.0156, only a little higher. At 2/3 it is 0.122, ten times higher.

::: figure fig:bio-lab-ssr {fig=f1-08-lab-ssr width=0.8 interactive=bio-kleiber-fit}
The sum of the squares of the residuals of the best line with a fixed slope, against that slope, for Kleiber's 13 groups. The marks are at 2/3, 3/4 and the slope of the fit.
:::

How much higher is too high? Near its lowest point the sum grows as $S_\text{min} + S_{XX}(\alpha - \hat\alpha)^{2}$. Here $\hat\alpha$ is the slope of the fit, and $S_{XX}$ is the sum of the squares of $X - \bar X$. One standard uncertainty of the slope raises $S$ by about $S_\text{min}/11$, the variance of one residual. The slope 3/4 lies 1.7 standard uncertainties from the fit, and 2/3 lies 10. Kleiber's table rejects 2/3. It does not reject 3/4, and it would not reject 0.73 either.

## Two animals are not enough

Why not take the exponent from two animals, as Chapter 7 did for two sizes? The man and the woman give 1.51. The ring dove and the steer of 679 kg give 0.719. The male rat and the man give 0.736.

The answer lies in the scatter. Each point is off the line by about $s = 0.033$. So the error of the slope from two points is about $\sqrt{2}\, s$ over the difference of their $X$. The man and the woman differ in mass by only 0.055 in $X$, so their slope is uncertain by about 0.9. The dove and the steer differ by 3.66 in $X$, and their slope is uncertain by only 0.013. Two points can give a fair exponent only if they are far apart in mass. Even then, a fit to all the points also tests the law.

::: check chk:bio-kleiber-lab
1. Change 1632 kcal per day, the heat of Kleiber's man, to watts.
2. A fit gives $S_\text{min} = 0.020$ from 12 points, with $S_{XX} = 8.0$. Estimate the standard uncertainty of its slope.
3. Two animals differ by a factor of 10 in mass. Their points scatter by 0.033 about the line. About how uncertain is the exponent from these two points?
:::
