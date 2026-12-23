---
title: Michelson's speed of light
---

In June 1879 Albert Michelson, a young instructor at the Naval Academy in Annapolis, measured the speed of light along the sea wall. He made 100 determinations in four weeks. His result in vacuum was 299 944 km/s, with a limiting error of 51 km/s [@michelson1880]. The speed of light is 299 792.458 km/s, exact since 1983, when the metre was defined from it. Michelson's value is 152 km/s too high, three times his limiting error. This section reads his table again and asks what the stated error covered.

## The rotating mirror

@fig:sys-michelson-setup shows the method, which Michelson took from Foucault and improved. Light from a slit falls on a mirror that turns about 257 times a second. The mirror sends it through a lens of 150 feet focal length to a fixed mirror, $\ell = 605.4$ m away. The lens forms an image of the slit on the fixed mirror, and the light returns along its path. In the time $2\ell/V$ of the round trip, the mirror turns through the angle $2\pi n \cdot 2\ell/V$, where $n$ is its rate of turning. The returning light is turned through twice that angle,
$$ \varphi = \frac{8\pi n \ell}{V} , \qquad \tan\varphi = \frac{d}{r} . $$ {#eq:sys-michelson}
Here $d$ is the distance of the returned image from the slit, read with a micrometer, and $r$ is the distance from the turning mirror to the slit.

::: figure fig:sys-michelson-setup {fig=f2-12-michelson-setup width=1}
Michelson's arrangement of 1879 as a schematic, not to scale. Light from a slit falls on a rotating mirror, which sends it through a lens to a fixed mirror 605 m away. A dashed line marks the returning light. While the light travels, the mirror turns, so the returned image lands a distance $d$ from the slit. The angle $\varphi$ between the two rays and the distance $r$ from the mirror to the slit are marked.
:::

The first set of the table shows the sizes. With $n = 257.36$ per second, $r = 28.672$ feet, 8.739 m, and a deflection of about 114 mm, the angle is $\varphi = 0.0130$ rad. Then @eq:sys-michelson gives $V \approx 3.0 \times 10^5$ km/s. Michelson measured the distance between the mirrors, the rate of the mirror and the radius to a few parts in $10^5$. He timed the mirror against a tuning fork, which he compared with a standard fork.

## The 100 values

::: example ex:sys-michelson (Michelson's mean and the speed of light)
Michelson's table lists 100 values of $V$ in air [@michelson1880, pp. 135 to 138]. Find their mean and its standard uncertainty. Add Michelson's two corrections, and find the distance of the result from $c$ in units of that uncertainty.

*Estimate.* The values run from 299 620 km/s to 300 070 km/s, so $s$ is of the order of 100 km/s. The mean of 100 should then have $u$ near 10 km/s.

*Mean and Type A uncertainty.* The mean is $\bar{V} = \qty{299852.4}{km/s}$, with $s = \qty{79.0}{km/s}$. So $u(\bar{V}) = 79.0/\sqrt{100}$ km/s $= \qty{7.9}{km/s}$.

*Corrections.* Michelson added 12 km/s for the temperature of his scale and screw, and 80 km/s for the slower light in air [@michelson1880, p. 141]. That gives 299 944.4 km/s in vacuum.

*Distance.* The result lies $299\,944.4 - 299\,792.458 = \qty{151.9}{km/s}$ above $c$. That is $151.9/7.9 = 19.2$ standard uncertainties of the mean.

*Meaning.* A normal error as large as 19 standard uncertainties has a probability below $10^{-80}$. So the result has an error that the scatter of the 100 values does not show, a systematic error of about 150 km/s.
:::

::: figure fig:sys-michelson-hist {fig=f2-12-michelson-hist width=1}
Michelson's 100 values of 1879, each raised by his corrections of 12 km/s for the temperature and 80 km/s for the vacuum. They are drawn as a histogram in cells of 50 km/s from 299 700 to 300 200 km/s. The peak of 30 values lies between 299 900 and 299 950. Under the histogram, a short bar marks the mean, 299 944.4, with $\pm 2$ standard uncertainties of the mean. A longer bar marks Michelson's result with his limiting error of $\pm 51$ km/s. A dashed line marks $c$, in the left tail.
:::

Michelson did not claim a standard uncertainty. He listed the largest error that each constant could have. They were the distance, the rate of the fork, the rate of the mirror, the screw of the micrometer and the radius. He added them as if all had the same sign, which gave 0.000 15 of the result. To that he added the probable error of the mean, 0.000 02. His $\pm 51$ km/s was a bound "in the most unfavorable case" [@michelson1880, p. 141]. As @fig:sys-michelson-hist shows, even that bound missed $c$.

## Day by day

The 100 values were taken on 18 days. @fig:sys-michelson-days plots them in the order of the table, with the mean of each day. The daily means run from 299 740 km/s to 299 958 km/s. Within a day the values scatter with a pooled standard deviation of 62.5 km/s. If the days differed only by that scatter, their means would scatter by about 32 km/s. They scatter by 58.6 km/s.

::: figure fig:sys-michelson-days {fig=f2-12-michelson-days width=1}
Michelson's 100 values in air, as printed, in km/s from 299 600 to 300 100, against the number of the set from 1 to 100. A short bar over the sets of each of the 18 days marks the mean of that day, from 299 740 to 299 958. A dashed line marks the mean of all 100 values, 299 852.4.
:::

So something changed from day to day, and the 100 values are not independent. Treat each day as one reading instead. The 18 daily means give $u = 58.6/\sqrt{18}$ km/s $= \qty{13.8}{km/s}$, nearly twice the value of @ex:sys-michelson. Even so, the result is still 11 of these from $c$.

Michelson looked for such effects himself, by the first test of @sec:sys-finding. He sorted his values by the radius, the rate of the mirror, the temperature and the quality of the image [@michelson1880, p. 139]. The 54 sets with a radius of 28.5 feet gave 299 873 km/s, and the 46 with 33.3 feet gave 299 828 km/s. The difference is 45 km/s, three times its standard uncertainty. But the second radius was used only in the later days. A change of condition that coincides with a change of day cannot be told from it.

## The correction he missed

In 1891 Michelson reported two errors in his work of 1879 [@michelson1891, p. 243]. He had measured the radius along the hypotenuse of a triangle instead of its base. And the correction of 12 km/s for the temperature should not have been made. Together they lowered his result by 34 km/s, to $299\,910 \pm 50$ km/s. That is still 117.5 km/s above $c$, and 2.35 times his bound. MacKay and Oldford, who read the paper again in 2000, found no reason in it for the rest [@mackay2000].

Michelson was a careful experimenter, and he went on to measure $c$ for fifty more years. His work of 1879 shows the limit of any careful measurement. The scatter of the values measured the random errors well, and the bound added every error that he had thought of. The error that mattered was one he had not thought of.

::: check chk:sys-michelson
1. By what fraction does $\varphi$ change when $V$ changes by 150 km/s? How large is that change of a deflection of 114 mm?
2. Why is $u = \qty{13.8}{km/s}$ from the daily means larger than the 7.9 km/s from all 100 values?
3. Michelson's bound of $\pm 51$ km/s was meant as a worst case. Name the two assumptions that made it fail.
:::
