---
title: "Lab: an oil capacitor"
---

The opening claimed that cooking oil lets a capacitor hold three times the charge. This lab measures the factor. A capacitor of foil stands in a box, and oil is poured in a few centimetres at a time. If the oil fills the fraction $f$ of the height of the plates, the part below the surface is a capacitor with oil and the part above is one with air, side by side. The two add, and the reading of the meter is
$$ C(f) = C_\mathrm{L} + C_\mathrm{a}\left[1 + (\varepsilon_\mathrm{r} - 1)f\right] , $$ {#eq:fim-lab-line}
where $C_\mathrm{a}$ is the capacitance of the plates in air and $C_\mathrm{L}$ that of the meter and its leads. A plot of $C$ against $f$ is a straight line. Its slope divided by its intercept less $C_\mathrm{L}$ is $\varepsilon_\mathrm{r} - 1$, and the area of the plates and the gap between them cancel.

::: lab lab:fim-oil-capacitor (The permittivity of cooking oil) {kind=home kit=maker}
*Goal.* Measure the capacitance of three interleaved plates of foil as cooking oil rises between them, and find the relative permittivity of the oil with its uncertainty.

*Kit.* Kitchen foil and clear tape. Two stiff plastic sheets about \qty{17}{cm} square, such as the lids of food boxes, and a third, thin one, such as a document sleeve. Thin cocktail straws about \qty{2}{mm} across. A narrow plastic box at least \qty{18}{cm} tall and \qty{18}{cm} long, or a tall jug with flat sides. About \qty{1.5}{L} of corn or sunflower oil, at room temperature. A ruler, a felt pen, and the multimeter of the maker kit, with a capacitance range that reads to \qty{1}{pF}, and two leads with crocodile clips.

*Steps.*

1. Estimate first. Two gaps of $d = \qty{2}{mm}$ between plates of $A = \qty{15}{cm} \times \qty{15}{cm}$ work side by side, so $C_\mathrm{a} \approx 2\varepsilon_0A/d = \qty{199}{pF}$. With oil of $\varepsilon_\mathrm{r} = 3$ the plates should read about three times as much.
2. Make the outer plates. Tape a square of foil \qty{15.0}{cm} on a side to one face of each stiff sheet, with a narrow tab of foil at the top edge for a clip. Make the middle plate. Wrap the thin sheet in foil on both faces, and fold the foil round its edges so that the two faces touch, with a tab on the top edge. Smooth out the wrinkles.
3. Cut the straws into pieces \qty{3}{cm} long. Tape four to the foil of each outer plate, near the corners. Stack the plates with the middle plate between the two foil faces, the straws holding the gaps. Tape the stack round its sides, and join the tabs of the two outer plates with a short strip of foil. @fig:fim-lab shows the stack in its box.
4. Stand the stack upright in the box. Tape the ruler to the outside of the box, with its zero level with the lower edge of the foil. Mark the levels 2.5, 5, 7.5, 10, 12.5 and \qty{15}{cm} on the box with the pen.
5. Clip the leads to the meter and set it to its lowest capacitance range. Do not use its REL button. With the clips open and held where they will hang during the readings, take five readings: this is $C_\mathrm{L}$.
6. Clip one lead to the tab of the middle plate and one to the joined tabs of the outer plates. Read $C$ with the box empty.
7. Pour oil slowly down one side of the box until it reaches the first mark, wait a minute for the bubbles between the plates to rise, and read $C$. Repeat at each mark, up to the top edge of the foil. Keep the leads in the same place throughout.
8. Plot $C$ against $f = h/\qty{15}{cm}$, fit a straight line, and find $\varepsilon_\mathrm{r}$ from @eq:fim-lab-line.

::: safety
Oil on the floor is slippery: work on a tray, and wipe up spills at once with paper, then with soapy water. Do not heat the oil. The meter puts only a small voltage on the plates: never connect them, or the meter on its capacitance range, to a battery, a charger or a socket. The cut edges of foil can cut a finger. When you are done, pour the oil back into its bottle for disposal; do not pour it down a sink.
:::
:::

::: figure fig:fim-lab {fig=e4-03-lab width=1}
(a) The set-up from the side. Three plates of foil, \qty{15}{cm} square with gaps of \qty{2}{mm} held by pieces of straw, stand in a narrow box, with the oil at the height $h$. The middle plate is one terminal and the two outer plates, joined, are the other. The leads run to the meter. (b) The simulated readings $C$ against the filled fraction $f$, with their error bars, and the weighted least-squares line, which meets $f = 0$ at \qty{220.5}{pF} and has the slope \qty{405.9}{pF}. The grey band at the bottom is $C_\mathrm{L} = \qty{14.0}{pF}$.
:::

## The analysis

*Simulated readings.* The readings below are simulated, not measured. They were computed from @eq:fim-lab-line with $C_\mathrm{L} = \qty{14}{pF}$, $C_\mathrm{a} = \qty{206}{pF}$ and $\varepsilon_\mathrm{r} = 2.96$. The simulation adds a random error of \qty{1}{mm} in each level and \qty{1}{pF} in each reading, and rounds each reading to \qty{1}{pF}, as the meter does. Make your own and use your own numbers.

The five readings with the clips open are 14, 14, 14, 13 and \qty{15}{pF}, so $C_\mathrm{L} = \qty{14.0(4)}{pF}$.

| $h$ (\unit{cm}) | 0 | 2.5 | 5.0 | 7.5 | 10.0 | 12.5 | 15.0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f$ | 0 | 0.167 | 0.333 | 0.500 | 0.667 | 0.833 | 1.000 |
| $C$ (\unit{pF}) | 220 | 290 | 356 | 423 | 487 | 561 | 627 |

With the box empty, $C - C_\mathrm{L} = \qty{206}{pF}$, against the estimate of \qty{199}{pF}. The extra 3.5 % is the field at the edges of the plates, which the estimate leaves out.

*The fit.* Each reading has an error from the \qty{1}{pF} of the meter and from the \qty{1}{mm} of the level, which gives $\qty{1}{mm}/\qty{150}{mm}$ of the slope, about \qty{2.7}{pF}. Together they give \qty{2.9}{pF} for each point. The weighted least-squares line [@taylor1997] has
$$ C(0) = \qty{220.5(20)}{pF} , \qquad \text{slope} = \qty{405.9(33)}{pF} , $$
and $\chi^2 = 3.2$ for 5 degrees of freedom. The scatter is the size that the error bars predict, and the line is straight: the oil adds the same capacitance for each centimetre it rises, as @eq:fim-lab-line says.

*The permittivity.* From @eq:fim-lab-line, $\varepsilon_\mathrm{r} - 1$ is the slope divided by $C(0) - C_\mathrm{L} = \qty{206.5}{pF}$:
$$ \varepsilon_\mathrm{r} = 1 + \frac{\qty{405.9}{pF}}{\qty{206.5}{pF}} = 2.97 \pm 0.03 . $$
The error comes from the errors of the slope and the intercept, with their link in the fit taken into account, and from $C_\mathrm{L}$. The area and the gap cancel, and so does any error in the scale of the meter, since every reading is on the same range. Measured with a bridge, corn oil has $\varepsilon_\mathrm{r} = 2.96$ at \qty{25}{°C}, almost the same from \qty{330}{Hz} to \qty{3}{MHz} [@shah2011]. The result agrees within its error.

*What is left out.* The straws fill part of the gaps. Four pieces \qty{3}{cm} long and \qty{2}{mm} wide in each gap cover about 1 % of the area of the plates. Counted as solid plastic with $\varepsilon_\mathrm{r}$ near 2.3, they would lower the measured $\varepsilon_\mathrm{r}$ by about 0.04. They are hollow and fill with oil, so the true effect is smaller. The permittivity of oil falls by about 0.003 for each kelvin it warms [@shah2011], so the temperature of the oil should be noted. Bubbles trapped between the plates act like the straws, and a reading that drifts up for a minute after a pour shows them rising.

The ratio of the two end readings, after the leads, gives the same number in one step: $(627 - 14.0)/(220 - 14.0) = 2.98$. The fit uses all seven readings and shows that the line is straight. A ratio from two readings could hide a bubble or a plate that moved.

::: check chk:fim-oil-lab
1. Why does the area of the plates not appear in the result, and why does $C_\mathrm{L}$ still matter?
2. With the readings of the table, what would the meter read with the oil at \qty{9}{cm}?
3. A friend forgets to subtract $C_\mathrm{L}$. Does her value of $\varepsilon_\mathrm{r}$ come out too large or too small, and by how much?
:::
