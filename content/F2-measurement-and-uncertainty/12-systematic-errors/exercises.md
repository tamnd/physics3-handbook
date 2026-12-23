---
title: Exercises
---

## Systematic errors and how to find them

::: exercise exr:sys-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) Does the mean of a thousand readings remove an error that is the same in every reading? (b) Did Michelson's interval of 1879 cover the modern speed of light? (c) Did the recommended values of the constants stay inside their earlier intervals? (d) Does agreement with the accepted value show that a result has no systematic error?
:::

::: exercise exr:sys-mse {level=2 kind=derivation}
Use the model of @eq:sys-model. (a) Show that $\bar{x} - \mu = b + \bar{e}$, and derive @eq:sys-mse from $\langle \bar{e} \rangle = 0$ and $\langle \bar{e}^2 \rangle = \sigma^2/n$. (b) A tape has $b = \qty{0.30}{mm}$ and $\sigma = \qty{1.5}{mm}$. Find the root mean square error of the mean for $n = 1$, 10, 100 and 1000. (c) At which $n$ do the two terms of @eq:sys-mse become equal? What do readings beyond that number buy?
:::

::: exercise exr:sys-cold-tape {level=1 kind=computation}
The tape of @ex:sys-tape reads a length on a cold morning. The mean of the readings is $\bar{x} = \qty{15.2300}{m}$, and the tape is at $t = 12.0$ °C with $u(t) = 1.0$ °C. (a) Find the correction, with its sign, and the corrected length. (b) Find $u(c)$ from the two inputs. (c) Why is the part of $u(\alpha)$ smaller than in @ex:sys-tape, although $u(\alpha)$ is the same?
:::

::: exercise exr:sys-amplitude-15 {level=2 kind=computation}
A pendulum is timed at an amplitude of 15 degrees, read from the phone with $u(\theta_0) = 2$ degrees. (a) Find the factor $(1 + \theta_0^2/16)^2$ that corrects $g$. (b) By what percentage is $g$ low without it? (c) Find the standard uncertainty of the factor from $u(\theta_0)$. Is it larger or smaller than the error that the correction removes?
:::

::: exercise exr:sys-coin-stacks {level=2 kind=context}
The reader of the coin lab measures stacks of 5, 10 and 20 coins with the cylinder model. (a) Does the density change with the number of coins? (b) Which condition would you change to expose the air in the stack? (c) Why does a stack of one coin, measured at its rim with the caliper, give the same error?
:::

::: exercise exr:sys-drift {level=2 kind=data}
A kitchen scale is switched on and a 200 g mass is read on it once a minute for 40 minutes (@fig:sys-exr-drift). The readings are simulated. Their mean is 200.0302 g and $s = \qty{0.0187}{g}$. (a) Find the standard uncertainty of the mean by Chapter 3. (b) A straight line through the readings has the slope $\qty{1.45e-3}{g/min}$ with $u = \qty{0.11e-3}{g/min}$, and its residuals scatter with $s = \qty{0.0081}{g}$. Is the drift real? (c) What does the mean of the 40 readings estimate, and which number of (a) and (b) describes the scale at rest? (d) How would you measure with this scale?
:::

::: figure fig:sys-exr-drift {fig=f2-12-exr-drift width=1}
Forty simulated readings of a 200 g mass on a kitchen scale that warms up, one a minute, with a display of 0.01 g. (a) The readings against the time from 0 to 40 minutes. They climb from about 200.00 g to about 200.06 g. (b) The same readings as a histogram in cells of 0.01 g, from 199.99 g to 200.07 g. The histogram shows a broad spread and no trace of the order.
:::

## Michelson and the history of the constants

::: exercise exr:sys-michelson-temp {level=2 kind=data}
Michelson wrote down the temperature of each of his 100 sets, from 58 °F to 90 °F (@fig:sys-exr-temp). A straight line through all 100 values in air has the slope $\qty{2.42}{km/s}$ per °F, with $u = 0.89$ km/s per °F. (a) How many standard uncertainties is the slope from zero? How much would $V$ change over the 32 °F of the run? (b) Take away the mean of each day from the values and from the temperatures. The line through what is left has the slope $0.34$ km/s per °F, with $u = 1.08$. What has happened to the effect? (c) The temperature changed mostly from day to day. Name another condition that changed with the day and could cause the same pattern. (d) What experiment would separate the temperature from the day?
:::

::: figure fig:sys-exr-temp {fig=f2-12-exr-temp width=1}
Michelson's values of 1879 against the temperature of each set. (a) The 100 values in air, as printed, from 299 620 to 300 070 km/s, against the temperature from 58 °F to 90 °F. The straight line of least squares rises by 77 km/s over the run. (b) The values less the mean of their day, against the temperature less the mean of its day. The line through the origin has the slope 0.34 km/s per °F and is almost flat.
:::

::: exercise exr:sys-alpha-term {level=3 kind=derivation}
The fine-structure constant came from the magnetic moment anomaly of the electron, $a_\mathrm{e} = \tfrac12 (\alpha/\pi) + \dots + A_1^{(8)} (\alpha/\pi)^4 + \dots$, with $a_\mathrm{e}$ measured. Between the adjustments of 2006 and 2010 the coefficient $A_1^{(8)}$ changed from $-1.7283(35)$ to $-1.9144(35)$ [@mohr2012, p. 1546]. (a) Hold $a_\mathrm{e}$ fixed and keep only the first term in its derivative. Show that a change $\delta A$ in the coefficient changes $\alpha$ by $\delta\alpha/\alpha = -2\,\delta A\,(\alpha/\pi)^3$. (b) Evaluate it with $\alpha^{-1} = 137.036$. (c) Compare it with the shift of @ex:sys-shift, $\Delta\alpha^{-1}/\alpha^{-1} = -4.41 \times 10^{-9}$. What does the rest of the shift come from?
:::

::: exercise exr:sys-viscosity {level=2 kind=computation}
Millikan's charge depends on the viscosity $\eta$ of air as $e \propto \eta^{3/2}$. He used $\eta = 1824 \times 10^{-7}$ in cgs units [@millikan1917, p. 233] and found $e = 4.774 \times 10^{-10}$ esu. The exact value is $4.803\,20 \times 10^{-10}$ esu. (a) Which $\eta$ would have given the exact value? (b) Birge's review of 1941 quotes newer measurements near $1830.0 \times 10^{-7}$ [@birge1941, p. 119]. What value of $e$ does that give, and what fraction of Millikan's gap does it close? (c) Millikan quoted his result to one part in a thousand. What does (b) say about a budget that leaves out the uncertainty of one input?
:::

::: exercise exr:sys-rydberg {level=2 kind=data}
@fig:sys-exr-rydberg shows the Rydberg constant in the adjustments from 1998 to 2022. (a) Find the shift from 2014 to 2018 in units of the uncertainty of 2014. (b) The five values from 1998 to 2014 agree with each other within their uncertainties. Why is that no evidence that they are right? (c) The value of 2022 lies 351 below that of 2014, in units of $10^{-6}$ m⁻¹. Using the uncertainties of both, find $\lvert \zeta \rvert$ of @sec:cmb-two-results.
:::

::: figure fig:sys-exr-rydberg {fig=f2-12-exr-rydberg width=1}
The Rydberg constant $R_\infty$ in the CODATA adjustments from 1998 to 2022, from `codata-history`. It is drawn as the difference from the value of 2022 in units of $10^{-6}$ m⁻¹, with bars of one standard uncertainty. The five values from 1998 to 2014 lie between 351 and 392. The values of 2018 and 2022 lie at 3 and 0.
:::

::: exercise exr:sys-tails {level=3 kind=data}
@fig:sys-exr-tails shows Bailey's fractions of pairs of measurements of constants that disagree by more than $z$, against a normal law [@bailey2017, p. 5]. (a) For $z = 3$ and $z = 10$, how many times more often than the normal law do the constants disagree? (b) Suppose half of all pairs follow a normal law with standard deviation 1, and half one with standard deviation 3. The budgets of the second half missed an error. Find the fraction beyond 3 and beyond 10. (c) Which of Bailey's two fractions does the mixture of (b) explain, and which not? What does that say about the sizes of the missed errors?
:::

::: figure fig:sys-exr-tails {fig=f2-12-exr-tails width=1}
How often two measurements of the same constant disagree by more than $z$, on a scale of powers of ten. The dots are Bailey's fractions for 320 measurements of seven constants, 0.42, 0.22, 0.14, 0.078 and 0.029 at $z = 1$, 2, 3, 5 and 10. The curve is the chance for a normal law, which falls to $10^{-23}$ at $z = 10$.
:::

::: exercise exr:sys-kj {level=2 kind=computation}
From 1990 to 2019 voltages were measured in terms of $K_\mathrm{J\text{-}90} = \qty{483597.9}{GHz/V}$, and resistances in terms of $R_\mathrm{K\text{-}90} = \qty{25812.807}{\Omega}$. Since 2019 the SI gives $K_\mathrm{J} = 2e/h = \qty{483597.848}{GHz/V}$ to nine digits. (a) A Josephson array gives $V = nf/K_\mathrm{J}$. A cell was given $1.018\,000\,00$ V by the conventional value. What is its voltage in the SI? (b) The conventional $R_\mathrm{K\text{-}90}$ was too small by 1.78 parts in $10^8$. By what fraction did a power $V^2/R$ measured with both conventional values change in 2019? (c) Why did the laboratories keep the conventional values for 29 years, although they knew they were not exact?
:::

## The neutron, blind analysis and the lab

::: exercise exr:sys-neutron-drop {level=2 kind=data}
The eight bottle results of @sec:sys-neutron are below, with $u$ as there [@navas2024; @serebrov2018; @ezhov2018; @serebrov2005].

| Result | $\tau_\mathrm{n}$, s | $u$, s |
| --- | --- | --- |
| GONZALEZ 21 | 877.75 | 0.339 |
| EZHOV 18 | 878.3 | 1.887 |
| PATTIE 18 | 877.7 | 0.767 |
| SEREBROV 18 | 881.5 | 0.922 |
| ARZUMANOV 15 | 880.2 | 1.200 |
| STEYERL 12 | 882.5 | 2.052 |
| PICHLMAIER 10 | 880.7 | 1.769 |
| SEREBROV 05 | 878.5 | 0.762 |

(a) Leave out SEREBROV 18, which adds most to $\chi^2$. Find the weighted mean of the other seven, its $u$, $\chi^2$ and the Birge ratio. (b) Test the new mean against the beams, $887.966 \pm 2.038$ s. (c) Is it fair to leave out a result because it adds most to $\chi^2$?
:::

::: exercise exr:sys-phone-height {level=2 kind=derivation}
(a) Derive @eq:sys-phone-height for a phone at the height $h_\mathrm{p}$ on the line of the fall. (b) The phone of Chapter 8 lay on the table, at $h_\mathrm{p} = H = \qty{1.000}{m}$. By how much was each time too long, for $c_\text{s} = \qty{343}{m/s}$? (c) In the lab the phone sits 20 cm to the side of the line of the fall, at the height $H/2$. Do the two sounds still travel equally far?
:::

::: exercise exr:sys-blind-plan {level=2 kind=context}
Plan a blind analysis for Part A of the lab. A friend adds one secret number $\delta$, between $-5$ and $+5$ ms, to all five mean periods before you see them. (a) Which results of Part A change, and by how much at most? Look at $T_0$, the slope, $k$ and $g$. (b) Which checks can you still make? (c) When should you ask your friend for $\delta$?
:::
