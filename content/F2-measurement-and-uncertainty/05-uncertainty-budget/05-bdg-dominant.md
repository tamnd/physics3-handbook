---
title: The dominant input
---

In the budget of @ex:bdg-g-steps one input holds 97.8 percent of the variance. That is common, and it follows from the rule itself. Squares add, so a large term grows in weight and a small one shrinks. A contribution a third as large as the largest raises $u_\mathrm{c}$ by only 5.4 percent; one a tenth as large, by 0.5 percent. Five terms of 0.0080 m/s² or less together raise the 0.0702 m/s² of $d$ only to 0.0710 m/s².

## Rank by the contribution

To find the dominant input, rank the contributions $u_i(y)$, all in the unit of the output. Do not rank the standard uncertainties $u(x_i)$ of the inputs. Those are in millimetres, milliseconds, radians and pure numbers, and they cannot be compared. The amplitude has the largest relative uncertainty of the six, 4.8 percent, yet it contributes only 0.0017 m/s², since a factor of $\theta_0^2/16$ makes it matter little. The period is known to 0.007 percent, and enters squared: 0.014 percent of $g$. What matters is how far each input moves the output.

## A pencil for the centre of mass

The dominant term came from a guess, and a guess can be replaced by a measurement. Lay the phone in its bag flat on a round pencil, with the pencil across the long side of the phone. Roll the pencil until the phone balances. Then the centre of mass lies above the line of contact (@fig:bdg-pencil). Mark that line with a strip of tape, and read its distance from the top of the bag on the same tape that read $\ell$.

::: figure fig:bdg-pencil {fig=f2-05-pencil width=0.9 interactive=pencil-balance}
Finding the centre of mass with a pencil. (a) The phone in its bag lies across a round pencil and balances when the line of contact passes under its centre of mass, marked by a cross. (b) Moved 5 mm to the left, the phone tips to the left: its weight acts at the centre of mass, now to the left of the pencil. The distance $d$ runs from the top of the bag to the line of balance. In the moving figure, the reader slides the phone along the pencil and sees where it tips.
:::

The phone balances at $d = \qty{96.0}{mm}$, 4 mm above the middle. The balance point can be found to within about $\pm 2$ mm, since the phone stays balanced over a short range. That rectangle gives 1.155 mm. The two ends of the tape reading give 0.408 mm, and the class of the tape 0.289 mm. Together they give $u(d) = \qty{1.258}{mm}$, a fifth of the guess.

With the new $d$, the steps of @sec:bdg-combining give $g = \qty{9.8085}{m/s^2}$ and $u_\mathrm{c}(g) = \qty{0.0187}{m/s^2}$, a relative standard uncertainty of $1.9 \times 10^{-3}$ (@fig:bdg-before-after). The value moved by $-0.049$ m/s². That is 0.68 of the old $u_\mathrm{c}$, as it should be for a centre that the guess had placed 4 mm too low. The pencil made the budget almost four times smaller in a minute. It did not make $d$ negligible. With 67 percent of the variance, $d$ still dominates, now ahead of $r_\mathrm{g}^2$ with 18 percent and $\ell$ with 11 percent.

::: figure fig:bdg-before-after {fig=f2-05-before-after width=1 interactive=budget-bars}
The budget of the simulated pendulum before and after the pencil, as bars of the contributions to $g$ in m/s² on one scale. (a) Before: the bar of $d$ reaches 0.070, and $u_\mathrm{c} = 0.071$. (b) After: the bar of $d$ is 0.015, the bar of $r_\mathrm{g}^2$ is 0.008 and that of $\ell$ 0.006, and $u_\mathrm{c} = 0.019$. In the moving figure, sliders set the uncertainty of each input, the bars and $u_\mathrm{c}$ follow, and the largest bar is marked.
:::

## What to improve next

::: example ex:bdg-improve (Halve the first or halve the second)
After the pencil, the three largest contributions to $u_\mathrm{c}(g) = \qty{0.018651}{m/s^2}$ are $d$ with 0.015303 m/s², $r_\mathrm{g}^2$ with 0.007943 m/s² and $\ell$ with 0.006081 m/s². Find $u_\mathrm{c}$ if you halve the contribution of $d$, of $r_\mathrm{g}^2$ or of $\ell$, one at a time.

*Estimate.* Halving $d$ removes three quarters of 67 percent of the variance, half of it. Halving $r_\mathrm{g}^2$ removes three quarters of 18 percent, about a seventh.

*Solve.* Halving one contribution removes $\tfrac34 u_i^2(g)$ from $u_\mathrm{c}^2(g)$. For $d$,
$$ u_\mathrm{c} = \sqrt{0.018651^2 - \tfrac34 \times 0.015303^2}\ \mathrm{m/s^2} = \qty{0.01312}{m/s^2} , $$
a gain of 30 percent. For $r_\mathrm{g}^2$ the same step gives 0.01734 m/s², a gain of 7 percent, and for $\ell$ 0.01789 m/s², a gain of 4 percent.

*Check.* The gains follow the shares, as the estimate said, and @fig:bdg-returns shows them at the factor 2. Even removing $d$ completely would leave 0.0107 m/s²: the floor set by the other five inputs.
:::

@fig:bdg-returns shows the general pattern. Each input improved by a growing factor lowers $u_\mathrm{c}$ quickly at first, then towards the floor of the others. The first factor of two on the dominant input is worth most, and the tenth factor of two is worth almost nothing.

::: figure fig:bdg-returns {fig=f2-05-returns width=0.9}
Diminishing returns for the simulated pendulum after the pencil. The combined standard uncertainty of $g$ against the factor by which the uncertainty of one input is divided, from 1 to 10 on a logarithmic axis. Three curves are drawn: for $d$, which falls from 0.0187 m/s² towards 0.0107 m/s²; for $r_\mathrm{g}^2$, towards 0.0169 m/s²; and for $\ell$, towards 0.0176 m/s². A dashed line marks the target of 1 part in 1000, 0.0098 m/s².
:::

## When to stop

Stop when the result meets its purpose. The target of Chapter 1 is 1 part in 1000, $\qty{0.0098}{m/s^2}$ here, and @fig:bdg-returns shows that no single input reaches it. Dividing $u(d)$ by 4 and $u(r_\mathrm{g}^2)$ by 2 gives 0.0090 m/s², under the target. For $d$, that means a sharper edge than a round pencil. For $r_\mathrm{g}^2$, it means a measurement in place of the uniform slab: time the phone as a pendulum about a second point, as @exr:bdg-radius-gyration shows.

Stop also when the next step costs more than it gains. Beyond the floor of the other inputs, a better $d$ buys nothing. Then the budget has told you what to do next: improve the input that is now the largest.

::: check chk:bdg-dominant
1. Two contributions are 0.040 and 0.010. By what percentage does the smaller raise $u_\mathrm{c}$ above the larger one?
2. An input has a relative standard uncertainty of 5 percent, and another of 0.01 percent. Can you tell from these which one dominates? What else do you need?
3. In @ex:bdg-improve, what is $u_\mathrm{c}$ if you halve both $d$ and $r_\mathrm{g}^2$?
:::
