---
title: "Lab: a bond measured by radio"
---

The lines of the opening stand almost at 1, 2, 3 and 4. Why only almost? In this lab you take the small departure seriously. You start with fourteen radio frequencies and end with a colour of infrared light that no radio telescope can see. A pocket calculator, paper and a ruler are enough.

::: lab lab:agm-carbon-monoxide (What fourteen lines know) {kind=data data=jpl-co-rotation}
*Goal.* Find the length of the bond of carbon monoxide, and see how the molecule gets longer when it turns faster. From this find the stiffness of the bond and the frequency of its vibration.

*Where the numbers come from.* The lines of the gas were measured in laboratories. The catalogue of the Jet Propulsion Laboratory collects them [@pickett1998]. @tbl:agm-co-lines gives the first fourteen. Here $l$ belongs to the upper level. The errors are $\qty{0.013}{MHz}$ or less.

| $l$ | $\nu$ (MHz) | $l$ | $\nu$ (MHz) |
| --- | --- | --- | --- |
| 1 | 115271.202 | 8 | 921799.700 |
| 2 | 230538.000 | 9 | 1036912.393 |
| 3 | 345795.990 | 10 | 1151985.452 |
| 4 | 461040.768 | 11 | 1267014.486 |
| 5 | 576267.931 | 12 | 1381995.105 |
| 6 | 691473.076 | 13 | 1496922.909 |
| 7 | 806651.806 | 14 | 1611793.518 |

: Measured lines of carbon monoxide. {#tbl:agm-co-lines}

*Steps of the work.*

1. Compute $\nu/l$ for each line, to two decimals. For a stick of fixed length all results would be equal. What do you see instead?
2. Plot $\nu/l$ against $l^2$. Let the vertical axis run from 115120 to $\qty{115280}{MHz}$.
3. Lay a straight line through the points. Read its value $a$ at $l^2 = 0$ and its slope $-b$. The first and the last point are good enough for this.
4. For a stick at rest $a = \hbar^2/(hI)$. Find $I$ and the length $r_0$ of the bond as in @ex:agm-co-size.
5. Find the stiffness of the bond from $k = 2ha^2/(b\,r_0^2)$, and the frequency of the vibration from $f = \sqrt{2a^3/b}$. Both formulas are derived below. Try to find them first.
6. Compute the wavelength $c/f$ and the wave number $f/c$. Compare with the table of the levels that you used in @lab:qho-molecule.
7. Predict the line with $l = 15$ from $a$ and $b$.
:::

## Where the slope comes from

A molecule that turns is pulled apart, like two skaters who hold hands and spin. The bond is a spring with the stiffness $k$, so it gives way a little, and the moment of inertia grows. How does this change the energy?

::: derivation der:agm-stretch (A stick that gives way)
Let the bond be longer by $s$. The energy has the barrier term and the spring:
$$ E(s) = \frac{L^2}{2\mu(r_0 + s)^2} + \tfrac12ks^2 \approx \frac{L^2}{2I}\left(1 - \frac{2s}{r_0}\right) + \tfrac12ks^2 . $$
The lowest point lies at $s = L^2/(Ikr_0)$. There the energy is
$$ E = \frac{L^2}{2I} - \frac{L^4}{2I^2r_0^2k} . $$ {#eq:agm-stretched}
Now put in $L^2 = l(l + 1)\hbar^2$ and subtract the level $l - 1$. The first term gives $\hbar^2l/I$, as before. For the second one you need
$$ l^2(l + 1)^2 - (l - 1)^2l^2 = 4l^3 . $$
So
$$ \frac{\nu}{l} = a - b\,l^2 , \qquad a = \frac{\hbar^2}{hI} , \qquad b = \frac{2\hbar^4}{hI^2r_0^2k} = \frac{2ha^2}{r_0^2k} . $$ {#eq:agm-lab-line}
The last step uses $\hbar^2/I = ha$. Solve for $k$ and you have the first formula. For the vibration $f = \frac{1}{2\pi}\sqrt{k/\mu}$. With $\mu r_0^2 = I = h/(4\pi^2a)$ all lengths and masses drop out, and $f^2 = 2a^3/b$ is left.
:::

Look at the last formula once more. It holds nothing but frequencies. The molecule tells you how fast it vibrates while it only turns.

## What you should see

The values of $\nu/l$ fall from 115271.20 to $\qty{115128.11}{MHz}$, by about one part in 800. Against $l^2$ they lie on a straight line, @fig:agm-lab-line. No point is off by more than $\qty{0.01}{MHz}$.

::: figure fig:agm-lab-line {fig=q2-07-lab-line width=1}
The measured lines divided by $l$, against $l^2$. The line is the best fit to all fourteen points. The dashed line is what a stick of fixed length would give.
:::

| Quantity | Your value | Compare |
| --- | --- | --- |
| $a$ | $\qty{115271.93}{MHz}$ | |
| $b$ | $\qty{0.734}{MHz}$ | |
| $r_0$ | $\qty{113.1}{pm}$ | 112.8, the lowest point of the well |
| $k$ | $\qty{1876}{N/m}$ | 1902, from the infrared |
| $f$ | $\qty{64.6}{THz}$ | |
| $f/c$ | $\qty{2155}{cm^{-1}}$ | 2143 for the first step, 2170 for the parabola |
| line 15 | $\qty{1726602.3}{MHz}$ | 1726602.5 in the catalogue |

: The result of the lab. {#tbl:agm-lab-result}

*The colour.* A wave number of $\qty{2155}{cm^{-1}}$ means a wavelength of $\qty{4.64}{\micro m}$. The measured band has its middle at $\qty{4.67}{\micro m}$. You have found it with radio lines only, to better than one percent.

*Why not better?* The bond is not a perfect spring. The two numbers in the last column of the row $f/c$ show how much this matters. Your value lies between them.

*How much does it stretch?* From $s = L^2/(Ikr_0)$ the bond gets longer by $\qty{0.0007}{pm}$ for $l = 1$ and by $\qty{0.076}{pm}$ for $l = 14$. That is less than one part in a thousand, @fig:agm-lab-spring. The lines show it all the same, because a frequency can be measured to eight digits.

::: figure fig:agm-lab-spring {fig=q2-07-lab-spring width=0.85}
How much longer the bond of carbon monoxide gets when the molecule turns, from $s = L^2/(Ikr_0)$ with the numbers of @tbl:agm-lab-result.
:::

*What the last line tells.* You have predicted it from the others. The catalogue has a value from a larger fit for this line, and the two agree to $\qty{0.2}{MHz}$ in 1.7 million. The small rest has a cause too. We stopped at the term with $l^2$. At larger $l$ the next one, with $l^4$, begins to count.

::: check chk:agm-lab
1. A friend plots $\nu/l$ against $l$ and not against $l^2$. How would the friend notice that something is wrong?
2. Which of your results would change if you had taken the wrong isotope of carbon: $a$, $b$, $r_0$, $f$?
3. A much softer molecule has the same $a$. Is its $b$ larger or smaller?
:::
