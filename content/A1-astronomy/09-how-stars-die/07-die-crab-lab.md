---
title: "Lab: the Crab pulsar slows down"
---

Every month since February 1982 the Jodrell Bank Observatory in England has timed the pulses of the Crab pulsar. Each month adds one line to a table: the date, the rate of turn and how fast that rate falls. In 44 years the period has grown from 33.268 to 33.860 milliseconds, by less than two percent. The supernova that made the pulsar was seen from China in 1054, which is 972 years before 2026. Can a table of periods tell the age of a star?

@sec:die-neutron-stars gave two formulas, the spin-down power @eq:die-spin-down-power and the characteristic age @eq:die-characteristic-age. Both need $\dot P$, the rate at which the period grows. M1 found it in @lab:crab-pulsar from the first and the last lines of the table. This lab uses all 560 lines: it fits a straight line, finds the uncertainty of the slope, and then looks at what the line misses.

## The record

The ephemeris of Jodrell Bank gives one line for the 15th of each month [@lyne1993]. Each line holds the rotation frequency $f$, its rate of change $\dot f$ and their uncertainties, and the period is $P = 1/f$. The table is kept up to date at http://www.jb.man.ac.uk/pulsar/crab.html. The book keeps a copy of its 560 lines, from 15 February 1982 to 15 October 2026, in `data/M1/crab-pulsar-ephemeris/`. Its file `crab-monthly.csv` has one row per month, dated by the Modified Julian Date (MJD), a count of days.

Six lines of the table, one every nine years or so:

| Date | MJD | $f$ (Hz) | $\sigma_f$ (Hz) | $\dot f$ ($10^{-10}$ Hz/s) | $P$ (ms) |
| --- | --- | --- | --- | --- | --- |
| 1982-02-15 | 45015 | 30.0592241133 | $3 \times 10^{-10}$ | $-3.8101$ | 33.267658 |
| 1991-04-15 | 48361 | 29.9495778381 | $2 \times 10^{-10}$ | $-3.7766$ | 33.389452 |
| 2000-08-15 | 51771 | 29.8388091390 | $2.1 \times 10^{-9}$ | $-3.7449$ | 33.513402 |
| 2009-07-15 | 55027 | 29.7338536727 | $1 \times 10^{-10}$ | $-3.7160$ | 33.631698 |
| 2018-02-24 | 58173 | 29.6332654878 | $2 \times 10^{-10}$ | $-3.6926$ | 33.745859 |
| 2026-10-15 | 61328 | 29.5331322520 | $1 \times 10^{-10}$ | $-3.6576$ | 33.860276 |

An error $\sigma_f$ in the frequency gives the error $\sigma_P = \sigma_f / f^2$ in the period. The largest error of the six lines, $\qty{2.1e-9}{Hz}$, gives $\qty{2.4e-12}{s}$, and no line of the record has more than $\qty{1.1e-11}{s}$. So each period is known to about $10^{-5}$ of a microsecond.

## A straight line and what it misses

If $\dot P$ were constant, the period would grow on a straight line, $P = P_0 + \dot P\,t$. The least squares line through the points gives the slope and its uncertainty, as F2, Chapter 9 shows. Measure $t$ in years, and the slope comes out in seconds per year. Divide it by the $\qty{3.1558e7}{s}$ of a year to get $\dot P$, a pure number, seconds gained per second.

A line that fits well leaves residuals, the data minus the line, that scatter at random about zero. A slow change of $\dot P$ leaves a pattern instead. Suppose that $\dot P$ itself changes at the steady rate $\ddot P$, so that the period follows a parabola and the best line cuts through it. Over a record of length $T$, the parabola sits $\ddot P\,T^2/12$ off the line at both ends and $\ddot P\,T^2/24$ the other way in the middle.

How $\dot P$ changes tells us how the star is braked. Write the braking as $\dot f \propto -f^{\,n}$, where $n$ is the braking index. A magnet turning in empty space loses energy as $f^4$, so $n = 3$ [@lorimer2004]. From $P = 1/f$ and two derivatives,
$$
n = 2 - \frac{P \ddot P}{\dot P^2}.
$$ {#eq:die-braking-index}
For $n = 3$ the product $P \dot P$ is constant, as @sec:die-neutron-stars assumed for the characteristic age. Then $\ddot P = -\dot P^2 / P$ is negative, so $\dot P$ falls slowly as the period grows.

## The lab

::: lab lab:die-crab-spindown (The Crab pulsar slows down) {kind=data data=crab-pulsar-ephemeris}
*Goal.* Find $\dot P$ of the Crab pulsar with its uncertainty from 44 years of timing. Then compare its characteristic age with the 972 years since 1054, and test whether $\dot P$ is constant.

*Kit.* A computer with a spreadsheet or Python.

*Data.* The 560 monthly lines of `data/M1/crab-pulsar-ephemeris/extract/crab-monthly.csv`, from the ephemeris of Jodrell Bank [@lyne1993]. The columns are the date, the MJD, the frequency $f$ with its error, and $\dot f$ with its error.

*Analysis.*

1. Turn each MJD into a year, $t = 2000 + (\mathrm{MJD} - 51544.5)/365.25$, and each frequency into a period, $P = 1/f$. Plot $P$ against $t$.
2. Fit a straight line by least squares, and find the slope and its uncertainty from the scatter of the residuals. Turn the slope into $\dot P$.
3. Plot the residuals against $t$. Is their scatter random, or does it follow a pattern over the years?
4. Fit the line again to each decade of the record, and compare the slopes.
5. Find $\tau_\mathrm{c}$ by @eq:die-characteristic-age for the last line, and the spin-down power by @eq:die-spin-down-power with $I = \qty{1e38}{kg.m^2}$.
6. Find $\dot P = -\dot f / f^2$ for each line, fit a line to it against time in seconds, and read off $\ddot P$ as its slope. Find $n$ by @eq:die-braking-index.

*Results.* @fig:die-crab-period shows the record and the fit. The 560 periods lie close to a line with the slope $\qty{13.2682}{\micro s}$ per year, uncertain by $\qty{0.0003}{\micro s}$ per year, so
$$
\dot P = \frac{\qty{13.2682e-6}{s}}{\qty{3.1558e7}{s}} = (4.2045 \pm 0.0010) \times 10^{-13}.
$$
The period grows by $\qty{4.2e-13}{s}$ every second, or 13 microseconds a year. The first and the last lines of the table gave $4.21 \times 10^{-13}$ in @lab:crab-pulsar.

::: figure fig:die-crab-period {fig=a1-09-crab-period width=1}
The period of the Crab pulsar from the monthly ephemeris of Jodrell Bank, 560 lines from 1982 to 2026 [@lyne1993]. (a) The period $P = 1/f$ grows from $\qty{33.268}{ms}$ to $\qty{33.860}{ms}$, with every third month drawn. The line is the least squares fit, with the slope $\qty{13.268}{\micro s}$ a year, or $\dot P = 4.204 \times 10^{-13}$. (b) The residuals, the data minus the line, in microseconds. They bend in an arch from $\qty{-0.24}{\micro s}$ up to $\qty{+0.10}{\micro s}$ and back, with steps at the glitches of 2004 and 2017. The errors of the periods are far smaller than the dots.
:::

The residuals are not random, as panel (b) shows. Their root mean square is $\qty{0.096}{\micro s}$, nearly ten thousand times the largest error of a period. They form an arch, $\qty{-0.24}{\micro s}$ at the start, $\qty{+0.10}{\micro s}$ in the middle years and $\qty{-0.22}{\micro s}$ at the end. Fits to single decades show the same thing: the slope falls from $4.213 \times 10^{-13}$ for 1982 to 1992 down to $4.198 \times 10^{-13}$ for 2017 to 2026. That is a fall of 0.35 percent, 150 times the uncertainty of the slope of the whole fit.

The quoted uncertainty, $1.0 \times 10^{-17}$, assumes a random scatter about a true line. Here the line is not the true curve, so $\dot P$ depends on the years you fit. The best number for today is the local value of the last line, $-\dot f/f^2 = 4.1935 \times 10^{-13}$.

The characteristic age for the last line, with the slope of the whole fit, is
$$
\tau_\mathrm{c} = \frac{P}{2 \dot P} = \frac{\qty{0.033860}{s}}{2 \times 4.2045 \times 10^{-13}} = \qty{4.027e10}{s} = \qty{1276}{yr}.
$$
The local $\dot P$ of the last line gives $\qty{1279}{yr}$. The pulsar is 972 years old, so the characteristic age is too large by about 300 years, or 31 percent.

The spin-down power for the last line is
$$
\dot E = \frac{4\pi^2 \times \qty{1e38}{kg.m^2} \times 4.2045 \times 10^{-13}}{(\qty{0.033860}{s})^3} = \qty{4.28e31}{W},
$$
from a store of $E_\mathrm{rot} = 2\pi^2 I / P^2 = \qty{1.72e42}{J}$. The light of the nebula, $\qty{1.3e31}{W}$ [@hester2008], is 30 percent of it, as @ex:die-crab-power found.

The arch comes from the slow fall of $\dot P$. A line through the 560 local values of $\dot P$ has the slope $\ddot P = \qty{-1.34e-24}{s^{-1}}$. The record lasts $T = \qty{1.41e9}{s}$, so the ends lie $\ddot P\,T^2/12 = \qty{-0.22}{\micro s}$ off the line and the middle $\qty{+0.11}{\micro s}$, the arch of @fig:die-crab-period. By @eq:die-braking-index, with the mean $P = \qty{0.0335}{s}$ and $\dot P = 4.20 \times 10^{-13}$,
$$
n = 2 - \frac{\qty{0.0335}{s} \times (\qty{-1.34e-24}{s^{-1}})}{(4.20 \times 10^{-13})^2} = 2.25.
$$
The index is less than 3, so the Crab is not braked like a magnet turning in empty space.

*What the method cannot do.* The characteristic age assumes $n = 3$ and a birth period much shorter than today's, and neither holds for the Crab. For a constant $n$ the true age is $t = \tau_\mathrm{c} \cdot \frac{2}{n-1}\left[1 - (P_0/P)^{n-1}\right]$, where $P_0$ is the period at birth [@lorimer2004]. Put in $t = \qty{972}{yr}$ and solve for $P_0$: for $n = 3$ the pulsar was born with $P_0 = \qty{16.5}{ms}$, and for $n = 2.25$ with $\qty{20.2}{ms}$. Either way it turned only 1.7 to 2 times as fast as today, so the age from $P/(2\dot P)$ comes out too large.

The index itself is uncertain, since fits to the stretches between the large glitches of 1989, 2004 and 2017 give $n$ from 2.28 to 2.55. After each glitch $\dot f$ takes years to settle, and a fit across the glitches mixes them in. The power rests on $I = \qty{1e38}{kg.m^2}$, known to a factor of about 2, so $\dot E$ is uncertain by the same factor. The age needs no $I$, since $P$ and $\dot P$ come from the timing of the pulses.
:::

The record of one pulsar thus gives a slope to five digits and an age within a third of the truth. Most pulsars have no supernova of known date, and their characteristic ages, as in @fig:die-ppdot, are only a guide.
