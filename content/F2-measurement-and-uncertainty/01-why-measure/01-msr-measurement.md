---
title: What a measurement is
---

Every measurement starts with a decision: what exactly do you want to know? The VIM calls the answer the **measurand**, the quantity intended to be measured [@jcgm2012vim]. "The mass of this bag of flour" is a measurand. So is "the length of the front edge of this desk at the temperature of the room", and "the time of one swing of this pendulum with an amplitude of $5^\circ$". The words "intended to be" matter. The scale measures the force with which the bag presses on its pan, and the scale turns that force into a mass with a value of $g$ that the maker chose. What the scale responds to and what you want to know are not the same thing. A good description of the measurand is the first step to see where the two can part.

A measurement is a comparison with a unit. A ruler beside a pencil compares the length of the pencil with the millimetre marks of the ruler, which were themselves compared with a longer standard when the ruler was made (@fig:msr-ruler-compare). A kitchen scale compares the force of the bag with the force of masses that the maker used to set the scale up. A phone that times a pendulum compares the swing with the ticks of a quartz crystal, which in turn was set against a clock. Each comparison gives a count of units, and the number is only as good as the comparison and the unit.

::: figure fig:msr-ruler-compare {fig=f2-01-ruler-compare width=0.85}
A measurement as a comparison. The end of a pencil lies between the marks for 143 mm and 144 mm of a ruler, nearer to 144. The zoom below shows the end of the pencil and the two marks; the reader estimates the position of the end between them.
:::

## A result has three parts

The display of a scale shows a number and a unit. A complete **measurement result** has a third part, the uncertainty. The VIM defines the result as the set of values that can be attributed to the measurand, together with any other relevant information. In practice you write it as a value, an uncertainty and a unit:

- in words: the mass of the bag is 500 g, with a standard uncertainty of 3 g;
- with a sign: $m = (500 \pm 3)$ g, where the text says that the 3 g is a standard uncertainty;
- in the short form of the CODATA tables: $m = 500(3)$ g, where the digits in brackets are the standard uncertainty in the last digits of the value. So $h = 6.626\,070\,133(60) \times 10^{-34}$ J s means a standard uncertainty of $0.000\,000\,060 \times 10^{-34}$ J s.

The standard uncertainty of an estimate $x$ is written $u(x)$, always with its argument, and has the unit of $x$. @sec:msr-error-uncertainty says what it measures. A reader of the result can now draw it as an interval on a line: the value in the middle, and a bar of $u(x)$ on each side (@fig:msr-result-interval). The bar is not a fence. Values outside it are not ruled out; they are less likely than values inside it, and the chapters on distributions make that statement exact.

::: figure fig:msr-result-interval {fig=f2-01-result-interval width=0.85}
A result drawn on a line of mass. The value, 500 g, is the dot. The dark bar reaches one standard uncertainty, 3 g, on each side, and the light bar twice as far, 6 g. The shading fades away from the dot, because values far from it are less likely, not ruled out.
:::

A value without an uncertainty cannot be compared with anything. Is 497 g the same as 500 g? For a scale that reads to 0.01 g and has been checked to 0.02 g, they are different masses. For a kitchen scale checked to 3 g they may be the same mass. The two numbers are the same in both cases. Only the uncertainty tells you which case you are in.

## When do two results agree?

Two results $x_1$ and $x_2$ of the same measurand have the difference $d = x_2 - x_1$. If both measured the same quantity well, $d$ should be near zero, but not exactly zero, because each value has its own uncertainty. The question is whether $d$ is large compared with what the two uncertainties allow. When the two results are independent, so that no error is shared by both, the standard uncertainty of the difference is
$$ u(d) = \sqrt{u^2(x_1) + u^2(x_2)} . $$ {#eq:msr-u-difference}
This rule needs two conditions. First, the two results must be independent: different instruments, different calibrations, no shared reference. When both results use the same reference, a part of their errors is the same in both and cancels in the difference, and @eq:msr-u-difference gives too large a $u(d)$. @ex:msr-two-desks in the next section shows the case. Second, $u(x_1)$ and $u(x_2)$ must be standard uncertainties, not ranges or tolerances. Chapter 6 shows where the rule comes from, and Chapter 7 gives the version for results that share an error.

The VIM calls two results *compatible* when $\lvert d \rvert$ is smaller than a chosen multiple of $u(d)$. The multiple is a convention. This book uses 2: two results are compatible when
$$ \lvert x_2 - x_1 \rvert \le 2\, u(d) . $$ {#eq:msr-compatible}
A difference of more than $2u(d)$ does not show that one result is wrong. It is a signal to look for a cause: a mistake, an effect that one measurement missed, or a measurand that was not the same in both. A difference of less than $2u(d)$ does not show that both are right; both may share an error that neither uncertainty covers. @fig:msr-compatible shows the rule. Chapter 4 says how often a difference larger than $2u(d)$ turns up by chance when nothing is wrong: about once in twenty pairs, for results whose errors follow the normal distribution.

::: figure fig:msr-compatible {fig=f2-01-compatible width=1 interactive=compatible-results}
Two results and their difference. (a) Two results 4 units apart, each with a standard uncertainty of 2.5 units: the difference is 1.13 times its standard uncertainty 3.54, so the results are compatible. (b) Two results 4 units apart, each with a standard uncertainty of 1 unit: the difference is 2.83 times its standard uncertainty 1.41, so they are not compatible. In each panel the lower line shows the difference with its bar of $\pm 2u(d)$, and the dashed line marks zero.
:::

::: example ex:msr-three-scales (Three scales and one bag)
The three scales of @fig:msr-three-scales read $m_1 = \qty{497}{g}$, $m_2 = \qty{500}{g}$ and $m_3 = \qty{503}{g}$ for one bag. Each scale was checked against known masses by a different shop, and each reading has a standard uncertainty of 3 g. Are the scales in conflict?

*Estimate.* The largest difference, 6 g, is twice the uncertainty of one reading. But the difference carries the uncertainty of both readings, so it is allowed more than 3 g. A guess: the readings agree.

*The largest difference.* The first and the third scales differ by
$$ \Delta m = m_3 - m_1 = \qty{6}{g} . $$
The two checks were made by different shops, so the results are independent, and @eq:msr-u-difference gives the standard uncertainty of the difference: $\sqrt{3^2 + 3^2}\ \mathrm{g} = \qty{4.24}{g}$. The limit of @eq:msr-compatible is twice that, 8.49 g. The difference of 6 g is below it, and it is 1.41 times its standard uncertainty.

*The other pairs.* The first and the second scales, and the second and the third, differ by 3 g, which is 0.71 times the same $u(d)$.

*Check.* All three pairs are compatible, as the estimate said: the three scales agree to the quality that their checks claim, and none of them is shown to be broken. If one shop had made all three checks with one set of masses, the three readings would share the error of those masses, and the difference would have a smaller uncertainty than 4.24 g. Then the test would be stricter (@ex:msr-two-desks).
:::

## The measurand must be defined well enough

A measurand is never defined perfectly. "The length of the table" leaves open which edge, at what height, at what temperature, and whether the rounded corner counts. Each open choice can change the value. The VIM calls the spread that comes from an incomplete definition the definitional uncertainty. It is the smallest uncertainty that any measurement of that measurand can have, however good the instrument. So you define the measurand only as far as the purpose needs: well enough that the open choices change the value by much less than the uncertainty you want.

::: example ex:msr-table-length (The length of a table, to the millimetre)
You want the length of a wooden table to 1 mm, for a glass top that must fit. A steel tape gives 1503 mm along the front edge and 1506 mm along the back edge. The edges of the top are rounded over 2 mm. The room may be $\qty{5}{K}$ warmer or cooler on the day the glass is cut. Which of these choices must the measurand fix?

*Estimate.* Errors of 1 mm matter, so any choice that moves the value by more than about 0.3 mm must be fixed.

*The two edges.* The front and the back differ by
$$ \Delta L = \qty{1506}{mm} - \qty{1503}{mm} = \qty{3}{mm} . $$
The table is not a perfect rectangle. "The length of the table" without an edge is defined only to 3 mm, which is three times the uncertainty you want. The measurand must name the edge: for a glass top, the longer of the two.

*The rounded corners.* Measured from the start of the curve or from the outer face, the length changes by up to 2 mm at each end. The measurand must say: from outer face to outer face, at the height of the top surface.

*The temperature.* Wood along its grain expands by about $\alpha = \qty{4e-6}{1/K}$, so a change of $\Delta\theta = \qty{5}{K}$ changes the length $L = \qty{1.506}{m}$ by
$$ \delta L = \alpha L \Delta\theta = \qty{3.0e-5}{m} , $$
or 0.03 mm. That is far below 1 mm, and the measurand need not name a temperature. The steel tape expands about three times as much as the wood, which is also far below 1 mm.

*Check.* The measurand "the length of the back edge of the top, from outer face to outer face" fixes every choice that moves the value by 0.3 mm or more. A glass maker who wants 0.01 mm would also need to fix the temperature and the humidity, because wood swells with moisture far more than it expands with heat.
:::

::: check chk:msr-measurement
1. Write the result "the period is 1.794 s with a standard uncertainty of 0.012 s" in the short form with brackets, and draw it as an interval.
2. Two results for one mass are 250.4(2) g and 250.9(2) g, from independent balances. Are they compatible by @eq:msr-compatible?
3. Name two choices that the measurand "the diameter of this coin" leaves open, and say which one matters for a coin that is slightly oval.
:::
