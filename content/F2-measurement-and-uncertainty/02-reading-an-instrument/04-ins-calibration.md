---
title: Calibration
---

Resolution says how finely an instrument reads. It says nothing about whether the readings are right. A caliper whose jaws are worn can show 23.25 mm with full confidence for a coin of 23.22 mm. To learn that, you compare the instrument with something better.

**Calibration** is that comparison, done under stated conditions: it relates the values of standards, with their uncertainties, to the readings of the instrument, and uses the relation to get a result from a reading [@jcgm2012vim]. A calibration laboratory measures gauge blocks of known length with the caliper and reports, at each length, the error of indication: the reading minus the value of the standard. The report is the calibration certificate (@fig:ins-certificate).

::: figure fig:ins-certificate {fig=f2-02-certificate width=1}
A calibration certificate of a digital caliper, drawn, not copied from a real one. A table gives the reading of the caliper on a gauge block at the nominal lengths 0 mm, 25 mm, 50 mm, 100 mm and 150 mm. Beside each are the error of indication and its expanded uncertainty $U = 0.02$ mm with $k = 2$. The line at 25 mm, with the error $+0.03$ mm, is marked, and arrows lead from it to the correction $C = -0.03$ mm and to $u(C) = U/k = 0.01$ mm.
:::

## The correction

An error of indication that the certificate states is a known systematic error, and you remove it. The **correction** is the value added to a reading to make up for a known systematic error [@jcgm2012vim]: here it is minus the error of indication. The corrected result is
$$ y = r + C , \qquad u^2(y) = u^2(r) + u^2(C) . $$ {#eq:ins-corrected}
The certificate gives $u(C)$ as $U/k$ (@eq:ins-normal). The rule for $u(y)$ is the rule for a sum of two independent quantities, so it has the condition of @eq:msr-u-difference: the error of your reading and the error of the calibration must be independent. Two more conditions belong to the correction itself. It holds at the length where it was measured, or between two calibration points if the error changes smoothly. And it holds only while the instrument is as it was: a caliper that has been dropped since its calibration needs a new one.

A correction is not an uncertainty. Leaving out a known correction of $-0.03$ mm and adding 0.03 mm to the uncertainty instead gives a wrong value with a blurred interval. The GUM asks that every known significant systematic effect be corrected, and that only the uncertainty of the correction stay in the budget [@jcgm2008gum].

::: example ex:ins-certificate (A caliper with a certificate)
The caliper of @fig:ins-certificate reads 25.04 mm on a pin. Its resolution is 0.01 mm. Find the corrected length and its standard uncertainty.

*Estimate.* The correction moves the value by 0.03 mm. The certificate gives 0.01 mm, and the resolution gives about 0.003 mm, so the certificate dominates.

*The correction.* The error of indication at 25 mm is $+0.03$ mm, so $C = -0.03$ mm and $u(C) = 0.02/2 = 0.01$ mm.

*The reading.* The display rounds, so $a = 0.005$ mm and $u(r) = 0.005/\sqrt{3} = 0.002\,89$ mm.

*The result.* By @eq:ins-corrected, $y = 25.04 - 0.03 = 25.01$ mm and
$$ u(y) = \sqrt{(\qty{0.01}{mm})^2 + (\qty{0.00289}{mm})^2} = \qty{0.0104}{mm} , $$
so $y$ = 25.010(10) mm.

*Check.* The resolution adds only 4 percent, as the estimate expected: a term less than a third of the largest changes the sum of squares little.
:::

## Classes and specifications

Most instruments have no certificate of their own, only a statement for a whole class. A tape measure sold in the European Union for trade carries a class mark. The **maximum permissible error** of its class is the largest error, of either sign, that the law allows [@jcgm2012vim]. For tapes it is $\pm(a_0 + b_0 L)$ mm, where $L$ is the length in metres rounded up to the next whole metre, $a_0 = 0.3$ mm and $b_0 = 0.2$ mm per metre for class II [@eu2014mid]. At 2 m that is $\pm 0.7$ mm.

The maximum permissible error is a limit for every tape of the class, not a measurement of your tape. It gives no correction, because the sign of the error of your tape is not known. With nothing else known, take a rectangle with $a = 0.7$ mm, so $u = 0.7/\sqrt{3} = 0.40$ mm, and add the rounding of your reading. The same holds for a specification of the maker, as "$\pm 0.5$ percent of the reading" for a voltmeter: a bound on the error of any meter of that model, under the conditions the maker states.

A cheap ruler has no class mark at all. You can check it yourself against a better instrument. @fig:ins-ruler-caliper and the table give simulated readings, not a measurement: six objects measured with a 30 cm ruler, read to half a millimetre, and with a caliper, read to 0.01 mm.

| Object | Caliper (mm) | Ruler (mm) | Ruler minus caliper (mm) |
| --- | --- | --- | --- |
| 1 | 23.25 | 23.0 | $-0.25$ |
| 2 | 41.30 | 41.0 | $-0.30$ |
| 3 | 53.98 | 54.0 | $+0.02$ |
| 4 | 85.60 | 85.5 | $-0.10$ |
| 5 | 112.45 | 112.0 | $-0.45$ |
| 6 | 148.70 | 148.0 | $-0.70$ |

Each ruler length is the difference of two readings with $a = 0.25$ mm, so by @eq:ins-triangular its standard uncertainty is $0.5/\sqrt{6} = 0.20$ mm. The differences drift down as the length grows, to $-0.70$ mm at 149 mm, which is 3.4 standard uncertainties. The ruler reads short: its marks are printed a little too far apart. A line through zero fits the differences with a slope of $-3.8$ parts per thousand (Chapter 9 shows how to fit it). The remedy is a correction proportional to the length.

::: figure fig:ins-ruler-caliper {fig=f2-02-ruler-caliper width=0.8}
A ruler checked against a caliper, with simulated readings. The difference, ruler minus caliper, for six objects from 23 mm to 149 mm, each with a bar of one standard uncertainty, 0.20 mm. A dashed line through zero with the slope $-3.8$ parts per thousand runs among the points.
:::

::: check chk:ins-calibration
1. A certificate gives the error of indication of a balance at 200 g as $-0.012$ g, with $U = 0.004$ g and $k = 2$. The balance reads 199.993 g. Give the corrected mass and the standard uncertainty of the correction.
2. Why does a maximum permissible error give no correction?
3. Find the maximum permissible error of a 5 m tape of class II, and the standard uncertainty that it gives with a rectangle.
:::
