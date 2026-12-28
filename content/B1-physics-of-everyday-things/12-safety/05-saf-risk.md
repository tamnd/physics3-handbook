---
title: Speed and risk
---

The first sections followed the forces in one crash. This section looks at many crashes at once, and asks how the speed changes the harm. There are two kinds of evidence. One comes from crashes that experts studied at the scene, where the speed of each impact is known. The other comes from roads where the mean speed of the traffic went up or down. There the deaths were counted before and after the change.

## The energy grows as the square

A car that hits a person or a wall brings its kinetic energy $\tfrac12 m v^2$ to the crash. The energy grows as the square of the speed. A car at $\qty{50}{km/h}$ has $(50/30)^2 = 2.8$ times the energy of the same car at $\qty{30}{km/h}$. A person on foot has no crumple zone and no belt. When the front of a car hits a person, it pushes the body up to its own speed. The body then hits the bonnet, the windscreen or the road. So the speed of the impact sets the size of every later blow.

## The risk curve of pedestrians

Richards gathered the pedestrians hit by the front of a car in Great Britain from 2000 to 2009, from two sources [@richards2010]. Teams of the On the Spot study went to crashes within minutes. They judged the impact speed from the marks on the road and on the car. Police files of fatal crashes gave the rest. The sample holds 197 pedestrians of all ages, of whom 66 died. Richards fitted a logistic curve to the risk of death $P$ against the impact speed $v$:
$$ P = \frac{1}{1 + e^{-z}} , \qquad z = -7.850 + 0.1095\, \frac{v}{\qty{1}{km/h}} . $$ {#eq:saf-risk}
The logistic curve rises from 0 to 1 in the shape of an S (math3:P2). At $\qty{30}{km/h}$ the fit gives a risk of $1.0\,\%$. At $\qty{50}{km/h}$ it gives $8.5\,\%$, and at $\qty{80}{km/h}$, $71\,\%$. Half of the pedestrians die at $7.850/0.1095 = \qty{72}{km/h}$. Each $\qty{10}{km/h}$ more multiplies the odds of death, $P/(1 - P)$, by $e^{1.095} = 3.0$.

The curve is not exact. With 66 deaths in the sample, the fit has a wide range of error. At $\qty{48}{km/h}$ (30 miles per hour) the best value is $7.1\,\%$, but the range of $95\,\%$ confidence runs from 2.5 to $19\,\%$. At $\qty{64}{km/h}$ the best value is $31\,\%$, and the range runs from 7.8 to $70\,\%$. @fig:saf-risk shows the curve with these ranges. It also shows the risks at 30 and 40 miles per hour from two other studies, which Richards fitted in the same way. The study of Ashton and Mackay in Great Britain in the 1970s gives higher risks. The German study GIDAS, of 490 pedestrians aged 15 and over hit from 1999 to 2007, gives lower ones [@rosen2009]. The ranges of each curve enclose the other curves.

::: figure fig:saf-risk {fig=b1-12-risk width=0.9 interactive=saf-risk}
The risk of death of a pedestrian hit by the front of a car, against the impact speed. The curve is the logistic fit of @eq:saf-risk to 197 pedestrians of all ages in Great Britain, 2000 to 2009, weighted to the national numbers. The bars are its ranges of $95\,\%$ confidence [@richards2010]. The open circles are the study of Ashton and Mackay (Great Britain, 1970s, all ages) at 30 and 40 miles per hour. The filled dots are GIDAS (Germany, 1999 to 2007, ages 15 and over) at the same speeds [@richards2010; @rosen2009]. Both are drawn a little to each side of the speed, so that they do not cover the bars.
:::

Go back to the two cars of @ex:saf-sixty. The car at $\qty{50}{km/h}$ stops short of the child. The car at $\qty{60}{km/h}$ hits the child at $\qty{44}{km/h}$, where the curve gives a risk of about $5\,\%$. The sample mixes all ages. The risk depends on the age, the build and the shape of the car as well as on the speed. But $\qty{10}{km/h}$ more on the dial turned no impact at all into an impact with a risk of death of one in twenty.

## Why the older curves were too high

In-depth studies go to the worst crashes, and the police files add only crashes in which someone died. In the sample of Richards, 66 of 197 pedestrians died, a third. On the roads of Great Britain in 2005 to 2007, of the pedestrians hurt by the front of a car, $2.4\,\%$ died. So each death in the sample stands for 5.26 deaths on the road, and each survivor stands for 109 survivors [@richards2010]. Richards weighted the sample with these numbers before the fit.

Without the weights, the sample would hold about $109/5.26 = 21$ times too many deaths for each survivor. A fit would then give odds of death about 21 times too large at every speed. At $\qty{48}{km/h}$ the odds $0.071/0.929 = 0.076$ would become $1.6$, a risk of $1.6/2.6 = 62\,\%$ in place of $7\,\%$. This is outcome-based sampling, and it is why the older curves overstate the risk. Pasanen fitted the data of Ashton and Mackay in 1992 without weights. His curve has been quoted widely, by the European Transport Safety Council in 1995 and the World Health Organization in 2004, among others [@richards2010]. Weighted in the same way, the data of Ashton and Mackay give $9\,\%$ at $\qty{48}{km/h}$ and $50\,\%$ at $\qty{64}{km/h}$. The fall since the 1970s also comes from better cars and better medical care.

Even the weighted curve may be a little high. Some slight and serious injuries are never reported to the police, so the national numbers that set the weights have too few survivors. The curve is also the risk of death for a pedestrian who was hurt. A person who was hit and not hurt is not in the numbers.

## The power model

The second kind of evidence counts the deaths on whole roads. Göran Nilsson proposed a rule for a road whose mean speed of traffic changes from $v_1$ to $v_2$. The number of deaths changes as a power of the ratio:
$$ \frac{N_2}{N_1} = \left( \frac{v_2}{v_1} \right)^{k} . $$ {#eq:saf-power}
This is a measured rule, not a law of physics (math3:S18). Elvik fitted it to 115 studies with 526 estimates, from roads where the speed changed [@elvik2009]. For the number of people killed he found $k = 4.3$ on all roads, with a range of $95\,\%$ confidence from 3.7 to 4.9. On rural roads and motorways $k = 4.6$, from 4.0 to 5.2. On urban and residential roads $k = 3.0$, but the range runs from $-0.5$ to $6.5$, so the data fix it poorly.

A cut of the mean speed by $10\,\%$ then gives $0.9^{4.3} = 0.64$ of the deaths, about a third fewer, with a range from 0.60 to 0.68. @fig:saf-power shows the rule. A rough reason for a power near 4 is that two things grow as the square of the speed. The stopping distance of @sec:saf-stopping, and so the chance that a danger comes too late to avoid, grows nearly as $v^2$. The energy of each crash grows as $v^2$. The product grows as $v^4$. This is a heuristic, not a derivation, and the measured $k$ need not be 4.

::: figure fig:saf-power {fig=b1-12-power width=0.8}
The number of deaths on a road against the change of its mean speed, both as ratios to the values before, from @eq:saf-power. The solid curve is $k = 4.3$ for all roads, and the band is its range of $95\,\%$ confidence, 3.7 to 4.9 [@elvik2009]. The dashed curve is $k = 3.0$ for urban and residential roads, whose range of confidence is wider than the plot.
:::

Elvik warns that one power does not fit every road. The same relative change of speed has a smaller effect when the speed is low, below about $\qty{60}{km/h}$, than when it is high. The exponents have also become smaller over the years [@elvik2009]. So the rule is good for the size of an effect on a fast road, and less good on a slow street. There the risk curve of the pedestrian says more.

::: check chk:saf-risk
1. By @eq:saf-risk, find the risk of death of a pedestrian hit at $\qty{40}{km/h}$.
2. The mean speed on a rural road falls from 90 to $\qty{81}{km/h}$. By @eq:saf-power with $k = 4.6$, by what fraction do the deaths fall?
3. A study goes only to crashes in which someone died or was badly hurt. Why does a curve fitted to it without weights overstate the risk?
:::
