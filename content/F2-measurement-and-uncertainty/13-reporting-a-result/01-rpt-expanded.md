---
title: Expanded uncertainty and coverage
---

A budget ends with a combined standard uncertainty $u_\mathrm{c}$ (@sec:bdg-combining). The law of propagation gives a standard deviation, not an interval with a probability (@sec:prp-law). Yet the users of a result usually ask for an interval. An engineer checks a part against a tolerance, and a referee asks whether two laboratories agree. Each wants a range that holds the value with a stated probability.

## The expanded uncertainty

The GUM forms that range by stretching $u_\mathrm{c}$ by a factor:
$$ U = k\, u_\mathrm{c}(y) , \qquad y - U \le Y \le y + U . $$ {#eq:rpt-expanded}
Here $y$ is the estimate and $Y$ the measurand. The VIM calls $U$ the expanded uncertainty, the product of a combined standard uncertainty and a factor larger than one [@jcgm2012vim]. That factor $k$ is the **coverage factor**. The interval from $y - U$ to $y + U$ is a coverage interval (@sec:mcp-coverage), and the probability that it holds the value is its coverage probability $p$. A report gives $U$, $k$ and $p$ together, since $U$ means nothing without the other two [@jcgm2008gum].

The link between $k$ and $p$ comes from the distribution of the output. For a normal output, $p = \operatorname{erf}(k/\sqrt{2})$, the rule behind @eq:dis-gaussian-fractions. So $k = 1$, 2 and 3 give 68.27, 95.45 and 99.73 percent. A coverage probability of exactly 95 percent needs $k = 1.960$, and 99 percent needs $k = 2.576$. Most laboratories and certificates use $k = 2$ and say "about 95 percent".

## When k = 2 means 95 percent

That habit rests on two conditions. First, the output must be close to normal. The central limit theorem makes it so when several inputs of similar size combine, whatever their own shapes (@sec:dis-clt). It fails when one input with another shape dominates the budget. Second, $u_\mathrm{c}$ must be well known, which means many degrees of freedom. @sec:rpt-dof treats the second condition, and the rest of this section the first.

Suppose one rectangular input dominates, so that the output is nearly rectangular. Its half-width is $\sqrt{3}\,u$ (@sec:ins-rectangular), so $\pm k u$ holds the fraction $k/\sqrt{3}$ for $k \le \sqrt{3}$. Then $\pm 2u$ holds the whole distribution, and 95 percent needs only $k = 0.95\sqrt{3} = 1.645$. Two equal rectangles add to a triangle. For it 95 percent needs $k = 1.902$, and $\pm 2u$ holds 96.6 percent. A Student $t$ with four degrees of freedom has heavier tails. It needs $k = 2.776$, and $\pm 2u$ holds only 88.4 percent. @fig:rpt-shapes draws $p$ against $k$ for the four shapes. A flat output needs a smaller $k$ than the normal, and a heavy-tailed one a larger $k$.

::: figure fig:rpt-shapes {fig=f2-13-shapes width=1}
The coverage probability $p$ of the interval $\pm k u$ against the coverage factor $k$, for four distributions with the same standard deviation $u$. The rectangle rises in a straight line and reaches 1 at $k = 1.73$. The triangle reaches 1 at $k = 2.45$. The normal curve passes 0.9545 at $k = 2$, and the Student $t$ with four degrees of freedom lies lowest, at 0.884 for $k = 2$. A dashed horizontal line marks $p = 0.95$ and a dashed vertical line $k = 2$.
:::

So a stated $p$ is a claim about the shape of the output. When the shape is in doubt, the Monte Carlo method of Chapter 11 finds the interval without any $k$. Report it with its name and its probability, as the probabilistically symmetric 95 percent coverage interval, or the shortest one (@sec:mcp-coverage).

::: example ex:rpt-pendulum (The milestone with an expanded uncertainty)
Chapter 7 gave the pendulum of Chapter 5 the estimate $g = \qty{9.808494}{m/s^2}$, with $u_\mathrm{c} = \qty{0.019301}{m/s^2}$ when the covariance of the two lengths is included (@sec:cov-matrix). Form the expanded uncertainty with $k = 2$, and judge whether the interval holds about 95 percent.

*Expand.* $U = 2 \times 0.019301\ \mathrm{m/s^2} = \qty{0.038602}{m/s^2}$. The interval runs from $9.769892$ to $\qty{9.847096}{m/s^2}$.

*Check the shape.* The largest input, the length $d$, holds 67 percent of the variance in Chapter 5 (@sec:bdg-pendulum-lab). Most of it comes from the rectangle of $\pm 2$ mm for the balance point. So the output is a normal shape mixed with a flat one, and flatter than normal. The simulation of @sec:mcp-milestone-lab saw this. Its 95 percent interval ran from 9.7716 to $\qty{9.8455}{m/s^2}$, and the law's interval of $\pm 1.960\,u_\mathrm{c}$ from 9.7707 to $\qty{9.8463}{m/s^2}$.

*Meaning.* The simulated interval is about $\pm 1.91\,u_\mathrm{c}$ wide, so $\pm 2u_\mathrm{c}$ holds a little more than 95 percent. The difference shows only in the third digit of $U$. So the result can be written $g = (9.808 \pm 0.039)\ \mathrm{m/s^2}$ with $k = 2$ and a coverage probability of about 95 percent.
:::

## The statement of a result

The GUM asks for a statement that leaves the reader nothing to guess [@jcgm2008gum]. For the milestone it reads as follows. "$g = (9.808 \pm 0.039)\ \mathrm{m/s^2}$, where the number after $\pm$ is the expanded uncertainty $U = k u_\mathrm{c}$. It is based on $u_\mathrm{c} = \qty{0.019}{m/s^2}$ and $k = 2$. The interval is estimated to have a coverage probability of about 95 percent." A shorter form keeps the same facts: $g = (9.808 \pm 0.039)\ \mathrm{m/s^2}$, $k = 2$, $p \approx 95$ percent.

The sign $\pm$ belongs to the expanded uncertainty. The GUM advises against it for a standard uncertainty, since readers take $\pm$ for an interval of high probability. Chapter 1 promised to show the trouble with "the error is $\pm 3$ g" (@sec:msr-error-uncertainty). The 3 g could be a standard uncertainty, an expanded one with $k = 2$, or a limit of error. It could also be a probable error, as in the older papers of Chapter 12. Those readings hold the value with about 68, 95, 100 and 50 percent. One sentence admits four meanings, and only the writer knows which one was meant.

::: check chk:rpt-expanded
1. A calibration certificate gives $U = \qty{0.06}{mm}$ with $k = 2$. What standard uncertainty do you put in your budget?
2. One rectangular input dominates a budget with $u_\mathrm{c} = \qty{0.30}{g}$. What fraction does $\pm 2u_\mathrm{c}$ hold, and what $U$ gives 95 percent?
3. For a normal output, what coverage probability do $k = 1.645$ and $k = 2.576$ give?
:::
