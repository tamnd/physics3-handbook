---
title: The seasons in the air
---

Every year from May to September the air over Hawaii loses some of its carbon dioxide. By the next May it has all of it back, and a little more. Charles David Keeling began to measure it at Mauna Loa in 1958. Within a few years he saw both parts of this change: a cycle within each year, and a steady rise from year to year [@keeling1976]. Chapter 10 fitted a line to the yearly means. Here we take the monthly means and write the yearly cycle as a Fourier series with the period of one year.

## The record and the trend

The data set `mauna-loa-co2` holds the monthly means of 2015 to 2024, 120 values, each with its standard uncertainty [@noaagml2026]. The uncertainties are from \qty{0.08}{µmol/mol} to \qty{0.51}{µmol/mol}, with the mean \qty{0.23}{µmol/mol}. The record rises from \qty{400.18}{µmol/mol} in January 2015 to \qty{425.4}{µmol/mol} in December 2024, and it swings up and down each year, as @fig:fsr-co2-record a shows.

The rise is not periodic, so we remove it first. The line of least squares, by the method of @sec:mtx-structures with the time $t$ in years measured from 2020, is
$$ y(t) = \qty{412.74}{µmol/mol} + \qty{2.458}{µmol/mol} \times (t - 2020) . $$
The record minus the line, the detrended record $r(t)$ in @fig:fsr-co2-record b, has an rms value of \qty{2.24}{µmol/mol}. It looks periodic with the period $T = \qty{1}{yr}$.

::: figure fig:fsr-co2-record {fig=f3-14-co2-record width=1}
Ten years of monthly means of carbon dioxide at Mauna Loa, from `mauna-loa-co2` [@noaagml2026]. (a) The monthly means and the line of least squares. (b) The record minus the line, with the standard uncertainty of each month, and the yearly cycle with two harmonics (accent). (c) The residuals, the points of (b) minus the cycle. They are larger than the uncertainties, and they change slowly from year to year.
:::

## The coefficients from samples

An integral needs $r(t)$ at every time, and we have only 120 samples $r_k$, one at the middle of each month, $t_k$. So replace the integral in @eq:fsr-coefficients by the mean over the samples:
$$ a_n = \frac{2}{120}\sum_{k=1}^{120} r_k \cos\left(2\pi n t_k\right) , \qquad b_n = \frac{2}{120}\sum_{k=1}^{120} r_k \sin\left(2\pi n t_k\right) , $$ {#eq:fsr-sampled-coefficients}
with $t_k$ in years. The samples are spaced evenly over whole periods, 12 to a year. For such samples the orthogonality of @eq:fsr-orthogonality holds for the sums too, for the harmonics up to 5. So each sum picks out one coefficient, as the integral does. @exr:fsr-sampled-orthogonality asks you to show this for 12 samples.

::: example ex:fsr-co2-cycle (The yearly cycle of carbon dioxide)
Find the first two harmonics of the detrended record. How much of the variation do they explain, and when in the year is carbon dioxide highest and lowest?

*Coefficients.* The sums @eq:fsr-sampled-coefficients give $a_1 = -0.86$ and $b_1 = 2.80$, so the amplitude is $A_1 = \qty{2.93}{µmol/mol}$, the root of $0.86^2 + 2.80^2$. They give $a_2 = 0.73$ and $b_2 = -0.63$, so $A_2 = \qty{0.96}{µmol/mol}$. The harmonics 3 and 4 have \qty{0.03}{µmol/mol} and \qty{0.08}{µmol/mol}.

*Power.* By @eq:fsr-parseval, the harmonic 1 carries $2.93^2/2 = 4.29$ of the mean square $2.24^2 = 5.03$, which is 85.3 percent. The harmonic 2 carries 9.2 percent. Together they explain 94.5 percent of the variation.

*Timing.* The sum of the two harmonics has its maximum, \qty{3.22}{µmol/mol}, at 4.53 months after the start of the year, in the middle of May. Its minimum, \qty{-3.54}{µmol/mol}, is at 8.87 months, at the end of September. From peak to trough is \qty{6.76}{µmol/mol}.

*Check.* The mean of the ten Mays of @fig:fsr-co2-cycle a is \qty{3.22}{µmol/mol}, and the mean of the ten Septembers is \qty{-3.42}{µmol/mol}, close to the fit.
:::

::: figure fig:fsr-co2-cycle {fig=f3-14-co2-cycle width=1 interactive=fsr-seasons}
The yearly cycle. (a) The ten years of the detrended record folded into one year, each dot at its month, with only the first harmonic (dashed) and the sum of the first two harmonics (accent). (b) The amplitudes of the first four harmonics in µmol/mol.
:::

The cycle is not a pure sine. The fall from the peak in May to the trough in September takes about 4.3 months, and the climb back takes 7.7 months. The second harmonic gives the curve this lopsided shape. The cause is the plants of the northern half of the Earth, which has most of the land. From May to September they grow, and they take carbon dioxide from the air faster than decay gives it back. Over the winter decay wins, and the carbon dioxide slowly returns.

## What the residuals tell

With one harmonic, the rms of the residuals is \qty{0.86}{µmol/mol}. With two, it is \qty{0.53}{µmol/mol}, and the largest residual is \qty{1.36}{µmol/mol}. An rms of \qty{0.53}{µmol/mol} is still more than twice the mean uncertainty, \qty{0.23}{µmol/mol}. More harmonics do not help, because the harmonics 3 and 4 are almost zero. So the residuals are too large to be measurement noise, and they are not part of the yearly cycle either.

@fig:fsr-co2-record c shows what they are. They change slowly, and neighbouring months mostly have residuals of the same sign. The mean residual of each year is \qty{-0.67}{µmol/mol} in 2015, \qty{+0.28}{µmol/mol} in 2016 and \qty{+0.81}{µmol/mol} in 2024, with smaller values between. So the rise is not the same each year. The yearly mean went up by \qty{3.40}{µmol/mol} from 2015 to 2016 and by \qty{3.52}{µmol/mol} from 2023 to 2024. It went up by only \qty{1.96}{µmol/mol} from 2017 to 2018. The mean rise is \qty{2.46}{µmol/mol} per year. Over these ten years a parabola in place of the line changes the residuals little, as @exr:fsr-co2-quadratic shows. A Fourier series with the period of one year describes what repeats each year. What does not repeat, the changes from one year to the next, stays in the residuals.

Two programs of M2 do these sums for you. The simulation `series` of M2, Chapter 8 computes the partial sums of the square wave and of a pluck, with the Gibbs overshoot and Parseval's identity. The simulation `fourier` of M2, Chapter 9 finds the spectrum of a sampled signal, such as a month of the tides at Boston. Run them to check the numbers of this chapter.

::: check chk:fsr-seasons
1. The first harmonic has $a_1 = -0.86$ and $b_1 = 2.80$. In which month is it highest?
2. If you sample a signal with the period of one year only 4 times a year, which harmonics can you still find?
3. Why do we remove the trend before we find the Fourier coefficients?
:::
