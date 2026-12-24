---
title: Digits, rounding and the written result
---

The calculator gives the lab of Chapter 12 the standard uncertainty 0.014312944 m/s². How many of those digits mean something? The answer comes from the uncertainty of the uncertainty.

## How well an uncertainty is known

A standard deviation from $n$ readings scatters from one set of readings to the next. For Gaussian errors its relative standard deviation is close to
$$ \frac{\sigma(s)}{\langle s \rangle} \approx \frac{1}{\sqrt{2\nu}} , \qquad \nu = n - 1 . $$ {#eq:rpt-uu}
The GUM tabulates the exact values: 76 percent for two readings, 36 for five, 24 for ten and 10 for fifty [@jcgm2008gum]. @fig:rpt-uu shows them beside @eq:rpt-uu. The Welch-Satterthwaite formula is built so that the same relation holds for $u_\mathrm{c}$ with $\nu_\mathrm{eff}$ in place of $\nu$. So the milestone, with $\nu_\mathrm{eff} = 273$, knows its $u_\mathrm{c}$ to about $1/\sqrt{546}$, or 4.3 percent. Ten readings know their $u$ to about a quarter.

::: figure fig:rpt-uu {fig=f2-13-uu width=1}
The relative standard deviation of a standard deviation $s$, against the number of readings $n$ on a logarithmic axis from 2 to 100. The solid curve is the exact value for Gaussian errors. The dashed curve is the approximation $1/\sqrt{2(n-1)}$, which lies a little below it for small $n$. Dots mark the values of the GUM table: 0.76 at $n = 2$, 0.36 at 5, 0.24 at 10 and 0.10 at 50.
:::

## Two significant digits

So the third digit of an uncertainty is noise, and often the second one too. The GUM gives the rule: quote $u_\mathrm{c}$ and $U$ to at most two significant digits [@jcgm2008gum]. Two digits rather than one, because rounding to one digit can change $u$ by a third. Rounding 0.15 gives 0.1 or 0.2. Two digits change it by at most 5 percent, which is less than its own uncertainty in almost every budget. The GUM allows rounding up rather than to the nearest digit, as 10.47 mΩ to 11 mΩ. Common sense still rounds 28.05 kHz down to 28 kHz.

The value is then rounded to the same decimal place as its uncertainty. The GUM's example has $y = \qty{10.05762}{\ohm}$ with $u_\mathrm{c} = 27$ mΩ, so $y$ becomes $\qty{10.058}{\ohm}$. A correlation coefficient whose size is near 1 gets three digits. The reason is that $r = 0.99$ and $r = 0.999$ give uncertainties of a difference that differ by a factor of 3.2 [@jcgm2008gum]. CODATA prints its correlations to five digits, and Chapter 7 showed that even those can decide the uncertainty of a ratio (@sec:cov-codata). Two results that share inputs are reported each with its $u$, and with their correlation coefficient. The pendulum and the ball of Chapter 12 share the class of the tape, and their correlation is $r = 0.051$.

::: example ex:rpt-lab-digits (Writing the result of the lab)
The lab of Chapter 12 gave $g = \qty{9.822150034}{m/s^2}$ with $u_\mathrm{c} = \qty{0.014312944}{m/s^2}$. Write it with an expanded uncertainty for $k = 2$, and in the concise form.

*Expand first.* $U = 2 \times 0.014312944\ \mathrm{m/s^2} = \qty{0.028625887}{m/s^2}$.

*Round the uncertainties.* To two digits, $u_\mathrm{c} = \qty{0.014}{m/s^2}$ and $U = \qty{0.029}{m/s^2}$.

*Round the value.* The last digit of $U$ is in the third decimal, so $g = \qty{9.822}{m/s^2}$.

*Write.* $g = (9.822 \pm 0.029)\ \mathrm{m/s^2}$ with $k = 2$ and $p \approx 95$ percent. In the concise form it is $g = 9.822(14)\ \mathrm{m/s^2}$.

*Check.* Twice the rounded $u_\mathrm{c}$ is 0.028, which is wrong in its last digit. Multiply first, and round only what you print.
:::

## Keep the digits until the end

Rounding belongs to the printed result and to nothing before it. Each early rounding adds an error that the budget does not hold. The line of the amplitude lab gave $T_0 = \qty{1.798621}{s}$ and $g = \qty{9.808345}{m/s^2}$ with $u_\mathrm{c} = \qty{0.019268}{m/s^2}$ (@sec:sys-amplitude-lab). Round $T_0$ to 1.80 s before computing $g$, and $g$ falls by $\qty{0.015024}{m/s^2}$, 0.78 of its standard uncertainty. Round it to 1.799 s, and $g$ falls by $\qty{0.0041}{m/s^2}$, still a fifth of $u_\mathrm{c}$. A computer keeps sixteen digits for free. Keep them all in every intermediate step, and round only at the end.

## The concise notation

CODATA 2022 gives the constant of gravitation as $G = 6.674\,30(15) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ [@mohr2025]. The digits in parentheses are the standard uncertainty in units of the last digits of the value. So here $u = 0.000\,15 \times 10^{-11}$ in the same unit. This is the **concise notation**, which Chapter 7 used for the masses of CODATA. It always carries a standard uncertainty, never an expanded one. The relative standard uncertainty is $u_\mathrm{r} = 0.000\,15/6.674\,30 = 2.2 \times 10^{-5}$. The lab result reads $g = 9.822(14)\ \mathrm{m/s^2}$, which says $u_\mathrm{c} = \qty{0.014}{m/s^2}$.

The concise form avoids the sign $\pm$, so the reader cannot mistake a standard uncertainty for an expanded one. It also saves the repeated zeros of a small $u$. Its one demand is that the value end at the same decimal place as the digits in parentheses.

::: check chk:rpt-rounding
1. A length comes out as $y = \qty{3.14159}{m}$ with $u = \qty{0.002718}{m}$. Write it with $u$ rounded to two digits.
2. Write $G = 6.674\,255(92) \times 10^{-11}$, from the table of `codata-g`, as a value and a standard uncertainty, and find $u_\mathrm{r}$.
3. How well do ten readings know their own standard deviation?
:::
