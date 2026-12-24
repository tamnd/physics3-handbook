---
title: Reporting a result
---

::: figure fig:rpt-opening {fig=f2-13-opening width=1}
Five ways to write the value of $g$ from the lab of Chapter 12, whose estimate is 9.822150 m/s² with $u_\mathrm{c} = \qty{0.014313}{m/s^2}$. On the left, each statement as it is written. On the right, what it says on a line from 9.78 to 9.86 m/s². (a) The value with no uncertainty, a bare dot. (b) Every digit of the calculator, a dot again. (c) A bar of $\pm 0.01$, which the reader cannot interpret, since the statement does not say what the 0.01 is. (d) The expanded uncertainty with no coverage factor, so the bar has no stated probability. (e) The complete statement, with $U$, $k = 2$ and a coverage probability of about 95 percent, and the same result in the concise form.
:::

The lab of Chapter 12 ended with a number, $g = \qty{9.822150}{m/s^2}$, and a standard uncertainty, $\qty{0.014313}{m/s^2}$. Neither is yet a result that someone else can use. A reader needs to know what the uncertainty means and which digits carry information. She also needs an interval that is likely to hold the value, with its probability. @fig:rpt-opening shows five ways to write the same measurement, and only the last answers all three questions.

A standard uncertainty is a standard deviation. The interval of $\pm u$ holds the value with about 68 percent probability, and only when the output is close to normal. Most users want a higher probability, often 95 percent. The GUM gives such an interval through the **expanded uncertainty** $U = k\,u_\mathrm{c}$, where $k$ is the coverage factor [@jcgm2008gum]. The right $k$ depends on the shape of the output and on how well $u_\mathrm{c}$ itself is known. The digits of the report depend on that too, since an uncertainty that is uncertain by a quarter has no use for a third digit.

We start with the expanded uncertainty and the conditions under which $k = 2$ gives about 95 percent. Then come the degrees of freedom of a whole budget and the $t$ factor that they choose. Next are the rules for digits, the concise notation of CODATA, and the harm of rounding too early. The last part of this half is about plots, and what error bars do and do not show. The second half of the chapter writes the notebook of a measurement and builds the model of normal gravity of the Earth. It then reports the milestone of the book against that model.

## Goals

After this chapter you can:

- form an expanded uncertainty $U = k\,u_\mathrm{c}$, and state the coverage probability that it carries and the conditions under which that probability holds;
- find the effective degrees of freedom of a budget by the Welch-Satterthwaite formula, and choose the coverage factor from the $t$ distribution;
- round an uncertainty to two significant digits and the value to match, write a result in the concise notation, and keep all digits in the intermediate steps;
- draw a plot whose error bars say what they are, and judge two results by $\zeta$ rather than by whether their bars overlap;
- keep a notebook from which someone else can check a result: the conditions, the raw readings, the mistakes struck out, the model and the versions of the files;
- find the normal gravity at a latitude and a height, and report a measured $g$ with its final budget, its expanded uncertainty checked by simulation, and its $\zeta$ against the model.

## Are you ready?

This chapter uses the combined standard uncertainty (@sec:bdg-combining), the $t$ distribution (@sec:dis-gaussian), the coverage interval of a simulation (@sec:mcp-coverage) and the compatibility of two results (@sec:cmb-two-results). Try the questions.

::: check chk:rpt-ready
1. A budget has three independent inputs whose contributions to $u_\mathrm{c}$ are 0.3, 0.4 and 1.2 mm. Find $u_\mathrm{c}$. (@sec:bdg-combining)
2. Five readings with Gaussian errors give a mean $\bar{q}$ and the standard uncertainty $s(\bar{q})$. With what probability does $\bar{q} \pm 2s(\bar{q})$ hold the mean $\mu$? (@sec:dis-gaussian)
3. A simulation gives $10^6$ values of an output. How do you find the probabilistically symmetric 95 percent coverage interval? (@sec:mcp-coverage)
4. Two results of $g$ are $\qty{9.81}{m/s^2}$ and $\qty{9.86}{m/s^2}$, each with $u = \qty{0.02}{m/s^2}$, and they share no input. Are they compatible? (@sec:cmb-two-results)
:::

## Predict

Before you read on, write down your answers. (1) Does an interval of $\pm 2u_\mathrm{c}$ always hold the value with 95 percent probability? (2) A standard uncertainty comes out of the calculator as 0.014312944 m/s². How many of its digits should you print? (3) Two results are plotted with bars of one standard uncertainty, and the bars do not overlap. Do the results disagree? (4) Your value of $g$ agrees with the normal gravity of your town. Does that show that your budget is right? @sec:rpt-expanded, @sec:rpt-rounding, @sec:rpt-plots and @sec:rpt-milestone-lab give the answers, and @exr:rpt-predict-check asks you to check yours.
