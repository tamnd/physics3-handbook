---
title: "Lab: the vacuum permittivity from kitchen foil"
---

You have used the constant $\varepsilon_0$ since Chapter 1. Now you measure it, with two sheets of kitchen foil, some printer paper and a [multimeter]{.idx}. A capacitor of two plates has $C = \varepsilon_0 A/d$ (@eq:cap-plates), so a plot of $C$ against $A/d$ is a straight line with the slope $\varepsilon_0$. The meter and its leads add a capacitance of their own, and the edges of the plates add some more. Both add the same amount at each gap, so they move the line up but do not change its slope.

::: lab lab:cap-epsilon0 (The vacuum permittivity from a foil capacitor) {kind=home kit=maker}
*Kit.* Kitchen foil; two flat, stiff boards about \qty{25}{cm} square, such as the backs of two picture frames; clear tape; a ream of 500 sheets of printer paper; a ruler; a few heavy books. You also need the multimeter of the maker kit, with a capacitance range that reads to \qty{1}{pF}, and two leads with crocodile clips.

*Steps.*

1. Measure the thickness of the ream with the ruler, and divide by 500 to get the thickness $t$ of one sheet. A ream of \qty{50}{mm} gives $t = \qty{0.100}{mm}$.
2. Cut two squares of foil, \qty{20.0}{cm} on a side, each with a narrow tab on one edge for a clip. Tape each square flat on the middle of a board, foil side up, and smooth out the wrinkles. Measure the sides of the foil.
3. Make four spacers: stacks of 10 small squares of paper, about \qty{2}{cm} on a side. Put one on each corner of the lower board, outside the foil. Lay the upper board on them, foil side down, with the two squares of foil one above the other and the tabs on opposite sides. Put a book on top. @fig:cap-lab-setup shows the set-up.
4. Clip the leads to the two tabs and to the meter. Set the meter to its lowest capacitance range. Do not use its REL button to zero it: the fit finds the extra capacitance. Write down the reading.
5. Repeat with spacers of 15, 20, 30 and 40 sheets. The gap is $d = Nt$ for a stack of $N$ sheets.
6. Last, take out the spacers and lay a stack of 20 whole sheets on the lower foil, so that paper fills the gap. Put the upper board and the books on it, and write down the reading.

::: safety
The cut edges of foil can cut a finger: handle the squares by their faces. Put the books on a firm table where they cannot fall on hands or feet. The meter puts only a small voltage of its own on the foil: never connect the foil, or the meter on its capacitance range, to a battery, a charger or a socket.
:::
:::

## The analysis

If you did the lab, use your own readings. The readings below are simulated. We made them from four parts. The first is $\varepsilon_0 A/d$ with $A = \qty{0.0400}{m^2}$. The second is an edge capacitance from the results for strips in @sec:cap-capacitance, taken along the four edges (about \qty{8}{pF} at each gap). The third is \qty{13}{pF} for the meter and the leads. The last is an error of \qty{0.05}{mm} in each gap (the foil is not flat, and the spacers squash) and an error of \qty{1}{pF} in each reading.

| $N$ | 10 | 15 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| $d$ (mm) | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
| $A/d$ (m) | 40.00 | 26.67 | 20.00 | 13.33 | 10.00 |
| $C$ (pF) | 371 | 251 | 198 | 142 | 108 |
| $\delta C$ (pF) | 17.6 | 7.8 | 4.6 | 2.3 | 1.5 |

The error $\delta C$ of each point comes from the error of \qty{0.05}{mm} in its gap: $\delta C/C = \delta d/d$ for the part $\varepsilon_0 A/d$, which is the reading less the stray capacitance of about \qty{20}{pF}. The reading error of \qty{1}{pF} is added to it in quadrature. A gap of \qty{1.0}{mm} has an error of 5 %, a gap of \qty{4.0}{mm} only 1.2 %. So the points at small $A/d$ count more. Fit the line $C = \varepsilon_0 (A/d) + C_\mathrm{s}$ by [least squares]{.idx} with the weights $1/\delta C^2$ (math3:P2, Chapter 10). For these readings,
$$ \text{slope} = \qty{8.88(30)e-12}{F/m} , \qquad C_\mathrm{s} = \qty{20(4)}{pF} , $$
and $\chi^2 = 3.3$ for 3 degrees of freedom, so the scatter is the size that the error bars predict (@fig:cap-lab-fit, @fig:cap-lab-residuals). The intercept $C_\mathrm{s}$ is the [stray capacitance]{.idx} of the meter, the leads and the edges. It agrees with the value that we put in, about \qty{21}{pF}.

::: figure fig:cap-lab-setup {fig=e1-05-lab-setup width=1}
The set-up, to scale in the side view, except the gap, which is drawn ten times larger. Two squares of foil, \qty{20.0}{cm} on a side, are taped to two boards. Four stacks of paper outside the foil hold the boards a gap $d$ apart, and a book presses them. Two leads join the tabs of the foil to the multimeter.
:::

::: figure fig:cap-lab-fit {fig=e1-05-lab-fit width=0.8}
The simulated readings of the lab, $C$ against $A/d$, with their error bars, and the weighted least-squares line. Its slope is $\varepsilon_0 = \qty{8.88e-12}{F/m}$. The line meets the axis $A/d = 0$ at the stray capacitance $C_\mathrm{s} = \qty{20}{pF}$.
:::

The slope has one more error that the scatter cannot show. Each gap is $Nt$, so an error in $t$ shifts all the points of the plot by the same factor, and the line stays straight. The ream is $\qty{50}{mm}$ thick to within about \qty{1}{mm}, an error of 2 % in $t$ and so in the slope. The sides of the foil, \qty{200}{mm} to within \qty{1}{mm}, give 0.7 % more. These errors are the same for all points, so they add to the error of the fit, 3.4 %, in quadrature, not to the error of each point. The result is
$$ \varepsilon_0 = \qty{8.9(4)e-12}{F/m} , $$
with an error of 4 %. It agrees with the [CODATA]{.idx} value $\const{epsilon_0}$ within its error.

::: figure fig:cap-lab-residuals {fig=e1-05-lab-residuals width=0.8}
The residuals of the fit: each reading minus the line, with its error bar. The points scatter about zero with no trend; one of the five is more than one error bar away, about what chance gives.
:::

Now fill the gap with paper. With 20 sheets in it, the simulated reading is \qty{498}{pF}. Take away the stray capacitance and divide by the value of the fitted line for air at the same gap, $\qty{8.88}{pF/m} \times \qty{20.0}{m} = \qty{177.6}{pF}$:
$$ \kappa = \frac{\qty{498}{pF} - \qty{20}{pF}}{\qty{177.6}{pF}} = 2.69 \pm 0.07 . $$
The thickness $t$ and the area $A$ cancel in this ratio, so its error comes from the fit only. The errors of the slope and the intercept are linked (a steeper line meets the axis lower), so they partly cancel in $\kappa$. [Paper]{.idx key="paper" sub="dielectric constant of"} is a mesh of cellulose fibres with air between them, and it takes up water from the air. So $\kappa$ of paper depends on the paper and on the day, and your value may differ from this one. Chapter 12 uses your value of $\varepsilon_0$, with the value of $\mu_0$ from Chapter 8, to compute the speed of light.

::: check chk:cap-epsilon0-lab
1. Why does the stray capacitance change the intercept and not the slope?
2. With the readings of the table, what would the meter read for a gap of 25 sheets?
3. A friend measures the ream as \qty{48}{mm}. How does her value of $\varepsilon_0$ change? How does her value of $\kappa$ change?
:::
