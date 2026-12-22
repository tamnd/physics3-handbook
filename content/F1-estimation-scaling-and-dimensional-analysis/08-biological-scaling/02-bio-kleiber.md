---
title: Kleiber's law
---

A warm animal at rest still uses energy. Its heart beats, it breathes, and its cells keep their salts and their proteins in order. Nearly all this energy ends as heat. How does the power of this work depend on the size of the animal? The first answer came in the 1880s, and it came from the surface.

## The surface law

To compare animals, physiologists measure the **metabolic rate**: the power at which an animal uses energy, in watts. The basal rate is measured at rest, after a fast, and in air so warm that the animal makes no extra heat to stay warm. All the rates in this chapter are basal or close to it.

In 1883 Max Rubner measured fasting dogs from 3 kg to 31 kg [@kleiber1947]. Each kilogram of a small dog made more heat than each kilogram of a large one. But each square metre of skin made about the same heat in all of them. Rubner gave the rule of 1000 kcal for each square metre each day. One kilocalorie is 4184 J, so the rule is 48 W for each square metre.

Voit's table of 1901 seemed to extend the rule from dogs to all warm animals. A horse, a man, a dog and a hen all made close to 1000 kcal for each square metre each day (@fig:bio-voit). The reason looked plain. A warm body loses heat through its skin, so it must make heat in proportion to its surface. For animals of one shape the surface grows as $m^{2/3}$, so the power should too.

::: figure fig:bio-voit {fig=f1-08-voit width=0.8}
The heat of rest for each square metre of skin per day, against the mass. The black dots are Voit's values of 1901; the value of the horse is a lower limit. The hollow dots are later values from Kleiber's review of 1947. The dashed line is Rubner's rule.
:::

But the surface of an animal is hard to measure. Its legs, ears and folds make it larger than that of a smooth body. Physiologists used Meeh's formula of 1879, $A = K m^{2/3}$, with a constant $K$ for each kind of animal [@kleiber1947]. Different choices of $K$ moved the heat for each square metre. The later and more careful values of @fig:bio-voit are not constant: they rise with the mass.

## Kleiber's table

In 1932 Max Kleiber, at the University of California, went back to the measured powers [@kleiber1932]. He took 13 groups of animals from careful studies, from a ring dove of 0.15 kg to a steer of 679 kg. His idea was to drop the surface and look for the power of the mass that the data follow. The data set `kleiber-1932` holds his table, and @fig:bio-kleiber plots it.

::: figure fig:bio-kleiber {fig=f1-08-kleiber width=1}
Kleiber's 13 groups, on log axes, with mammals as black dots and birds as hollow dots. The line in the accent is the fit by least squares. The dashed line is the best line of slope 2/3. Below: the residuals of the fit (dots) and of the line of slope 2/3 (crosses).
:::

On log axes the 13 groups lie on a line. Its slope, from the fit of @sec:bio-kleiber-lab, is $0.738 \pm 0.007$. The best line of slope 2/3 misses in a regular way. It is too high for the small animals and too low for the large ones. The power grows faster than the surface. Kleiber divided the heat of each group by $m^{3/4}$. He found nearly the same value for all, 71.8 kcal per day, with a spread of 8 % [@kleiber1932].

::: law law:bio-kleiber (Kleiber's law) {evidence=lab:bio-kleiber-fit lean="none: an empirical law fitted to data"}
The basal metabolic rate of a grown mammal or bird is about proportional to the 3/4 power of its mass. Kleiber found it for masses from 0.15 kg to 679 kg.
:::

With the constant from Kleiber's table, and with the mass $m$ in kilograms, the law is
$$ P = C m^{3/4} , \qquad C = \qty{3.48}{W} . $$ {#eq:bio-kleiber}
This is **Kleiber's law**. It is a fit to data, not a result of theory. It holds for grown animals at rest, compared across species, and only on average.

::: example ex:bio-person (The power of a person at rest)
Find the basal power of a person of 70 kg from @eq:bio-kleiber. Compare it with the value for the human in the data set `mammal-bmr`, 82.8 W at 70 kg.

*The law.* $P = 3.475 \times 70^{3/4} = \qty{84.1}{W}$, with the unrounded constant of Kleiber's table.

*Meaning.* The law of 1932 hits the human value within 2 %. That agreement is partly luck. The next part shows that one species can lie 40 % above or below the line of a modern fit.
:::

## A modern table

Kleiber had 13 groups, and only 10 of them were mammals. The data set `mammal-bmr` holds 422 species of mammals from the AnAge database of 2023 [@demagalhaes2024]. They run from a shrew of 2.4 g to an elephant of 3.7 t, a range of more than a million in mass. @fig:bio-compilation shows them.

::: figure fig:bio-compilation {fig=f1-08-compilation width=1}
The 422 mammals of `mammal-bmr` on log axes. The line in the accent is the fit of a straight line, and the dashed curve the fit of a parabola in the logarithms. Below: the residuals of the line. The black dots with bars are the mean residual in each decade of mass.
:::

The fit of a straight line gives the exponent $0.709 \pm 0.008$, below Kleiber's value. The residuals have a standard deviation of 0.19 in $\log_{10} P$. So a single species often lies a factor of 1.5 above or below the line. The person of @ex:bio-person is one of them: the line gives 58 W at 70 kg, and the human value is 43 % higher.

Is the exponent 2/3 or 3/4, then? @fig:bio-exponents gives the answers of several studies. The 422 mammals of AnAge agree with the larger studies of 391 to 636 species [@dodds2001; @savage2004; @kolokotrones2010]. White and Seymour found 0.69 for 619 species, and their interval excluded both 2/3 and 3/4 [@white2003]. On Kleiber's own data they found 0.737, close to our fit.

::: figure fig:bio-exponents {fig=f1-08-exponents width=1}
The exponent of the basal metabolic rate of mammals in six fits, each with its 95 % interval. The first and the last row are the fits of this chapter. The dashed lines mark 2/3 and 3/4.
:::

## The line is curved

Why does the answer depend on the study? Look again at the lower panel of @fig:bio-compilation. The mean residuals are not flat. They are positive for the smallest and the largest animals and negative in between. The points do not lie on a straight line but on a curve that bends upward.

A parabola in the logarithms tests this:
$$ \log_{10} P = c_0 + c_1 \log_{10} m + c_2 (\log_{10} m)^{2} , $$ {#eq:bio-parabola}
with $P$ in watts and $m$ in kilograms. The fit gives $c_2 = 0.036 \pm 0.005$, more than six standard uncertainties above zero. Kolokotrones and colleagues found $0.032 \pm 0.005$ for 636 species [@kolokotrones2010]. The slope of the parabola is the local exponent, $c_1 + 2 c_2 \log_{10} m$. It runs from about 0.53 for a shrew of 3 g to about 0.97 for an elephant of 3 t.

So "the exponent" of mammals depends on which masses are in the data. The 357 species of Heusner below 10 kg give 0.668, near 2/3 [@dodds2001]. Kleiber's table has few small animals and many large ones, and it gives 0.74. Neither number is wrong. Each describes its own range.

::: example ex:bio-whale (How much power does a blue whale use?)
AnAge gives a blue whale the mass 136 t. Nobody can put a whale in a chamber to measure its basal rate. Estimate the rate from the laws of this section.

*Kleiber's law.* $P = 3.475 \times 136\,000^{3/4} = \qty{24.6}{kW}$.

*The straight fit to `mammal-bmr`.* $P = \qty{12.4}{kW}$.

*The parabola of @eq:bio-parabola.* $P = \qty{112}{kW}$.

*Meaning.* Near 1 kg the three laws differ by less than a factor of 1.4, but here they differ by a factor of 9. The whale is 37 times heavier than the largest animal in the table. A law fitted to data says little far outside the data, and the curvature makes this worse.
:::

::: check chk:bio-kleiber
1. By @eq:bio-kleiber, how many times more power does a steer of 600 kg use than a sheep of 50 kg?
2. Two species of 4 kg use 12 W and 15 W at rest. Does this disagree with Kleiber's law?
3. Why does the exponent of the mammals below 10 kg differ from that of Kleiber's table?
:::
