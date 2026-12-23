---
title: "Lab: two numbers from the tables of 1869"
---

Van der Waals had no laboratory. He had a desk, an equation and other people's tables. In this lab you work as he did. You take six readings of Andrews, all of them well above \qty{31}{°C}, where carbon dioxide never becomes a liquid. From these you find $a$ and $b$, and from $a$ and $b$ the temperature below which it can become one.

::: lab lab:rgs-andrews (Van der Waals against the tables of Andrews) {kind=data data=andrews-1869}
*Goal.* Find the van der Waals constants of carbon dioxide from the isotherm at \qty{48.1}{°C}. Predict the critical point, and compare it with the one that Andrews saw. Then test the equation on his other isotherms.

*Data.* The file `isotherms.csv` in the data set `andrews-1869` holds the six tables of his paper [@andrews1869], 67 readings in all. Any spreadsheet can do the work. For the first part a pocket calculator is enough.

*Steps.*

1. Take the six rows with the nominal temperature \qty{48.1}{°C}. You need the columns `air_ratio`, `t_co2_C` and `l`.
2. Andrews gives the volume as $l$. It is the room that his gas fills, if it filled 17 000 at \qty{0}{°C} and \qty{1}{atm}. One mole of carbon dioxide fills \qty{22.263}{L} there. So multiply $l$ by $22\,263/17\,000 = 1.3096$ to get $V_\mathrm{m}$ in \unit{cm^3/mol}.
3. Multiply `air_ratio` by 1.013 to get the pressure in bar. Add 273.15 to `t_co2_C`.
4. Solve @eq:rgs-vdw for $a$. Choose a value of $b$, say \qty{36}{cm^3/mol}, and work out $a$ for each of the six readings.
5. Repeat with other values of $b$. If the equation is right, one $b$ gives the same $a$ for all six. Look for the $b$ with the smallest gap between the largest and the smallest $a$, and take the mean $a$.
6. Find $T_\mathrm{c}$ and $p_\mathrm{c}$ from @eq:rgs-critical.
7. Use your two constants to predict the pressures of the isotherms at 35.5 and \qty{13.1}{°C}. Plot them with his readings.
:::

## One value for all six

Step 4 uses the equation in the form
$$ a = V_\mathrm{m}^2\left(\frac{RT}{V_\mathrm{m} - b} - p\right) . $$ {#eq:rgs-a-of-b}
Here is the first row. $l = 231.5$ gives $V_\mathrm{m} = \qty{303.2}{cm^3/mol}$, and 62.60 atmospheres are \qty{63.4}{bar}. With $T = \qty{321.1}{K}$ and $b = \qty{36}{cm^3/mol}$, the bracket is $99.9 - 63.4 = \qty{36.5}{bar}$, and $a = \qty{0.335}{Pa.m^6/mol^2}$. The next table shows all six rows for three values of $b$.

| $V_\mathrm{m}$ (\unit{cm^3/mol}) | $p$ (bar) | $a$ for $b = 36$ | $a$ for $b = 40.7$ | $a$ for $b = 46$ |
| --- | --- | --- | --- | --- |
| 303.2 | 63.4 | 0.335 | 0.352 | 0.371 |
| 263.8 | 69.4 | 0.333 | 0.350 | 0.371 |
| 222.6 | 76.6 | 0.330 | 0.348 | 0.370 |
| 178.8 | 85.5 | 0.325 | 0.345 | 0.370 |
| 132.0 | 96.5 | 0.317 | 0.342 | 0.373 |
| 88.0 | 110.8 | 0.312 | 0.352 | 0.407 |

: The constant $a$ in \unit{Pa.m^6/mol^2} from each reading of Andrews at \qty{48.1}{°C}, for three values of $b$ in \unit{cm^3/mol}. {#tbl:rgs-lab-a}

With a small $b$ the value of $a$ falls as the gas gets denser. With a large $b$ it shoots up at the dense end. The gap is smallest, \qty{3}{\%}, at $b = \qty{40.7}{cm^3/mol}$, with the mean $a = \qty{0.348}{Pa.m^6/mol^2}$ (@fig:rgs-lab-fit). The critical point follows:
$$ T_\mathrm{c} = \frac{8 \times 0.348}{27 \times 8.314 \times 40.7\times 10^{-6}} = \qty{304.7}{K} , \qquad p_\mathrm{c} = \frac{0.348}{27 \times (40.7\times 10^{-6})^2} = \qty{7.8e6}{Pa} . $$
That is \qty{31.6}{°C} and 77 atmospheres. Andrews saw the surface vanish at \qty{30.92}{°C}, a little above 73 atmospheres. Six readings of a gas at \qty{48}{°C} have told you where its liquid ends.

::: figure fig:rgs-lab-fit {fig=t1-13-lab-fit width=1 interactive=rgs-andrews}
The analysis of @lab:rgs-andrews. (a) The constant $a$ from each of the six readings at \qty{48.1}{°C}, for three values of $b$. Where the equation holds, the points lie on a level line. (b) The readings of Andrews at three temperatures and the isotherms from $a = \qty{0.348}{Pa.m^6/mol^2}$ and $b = \qty{40.7}{cm^3/mol}$. Only the readings at \qty{48.1}{°C} were used for the fit. In the moving figure you search for $a$ and $b$ yourself.
:::

## How far to trust it

A hit to within one degree should make you suspicious. Do the fit again without the densest reading. The first five rows agree best with $b = \qty{45.2}{cm^3/mol}$ and $a = 0.367$, and then to better than \qty{1}{\%}. But now $T_\mathrm{c}$ comes out at \qty{16}{°C}. The last three rows want $b = 39.3$ and give \qty{33}{°C}. The two constants pull against each other. A larger $b$ is made good by a larger $a$, and only a dense gas can tell them apart. An honest result is $T_\mathrm{c}$ between 16 and \qty{33}{°C}, and luck did the rest.

There is a message in this drift. The denser the gas, the smaller is the $b$ that it wants. In a thin gas two molecules close off a sphere of radius $2r$ (@fig:rgs-pair). In a dense gas these spheres overlap, and each molecule closes off less than $4v_0$. Van der Waals knew it. This is the question about $b$ that he could not let go.

*The pressures.* Andrews had no pressure gauge. He squeezed a second tube, filled with air, with the same water, and took the shrinking of the air as the pressure. That is Boyle's law, and air is a real gas too. He says so himself: by the measurements of others the error should be about one atmosphere near 107. If all pressures were \qty{1}{\%} lower, $b$ would rise to 41.6 and $T_\mathrm{c}$ would move by only \qty{0.3}{K}. The choice of the rows matters far more than the gauge.

*The other isotherms.* Panel (b) of @fig:rgs-lab-fit is the real test, since these readings were not used. At \qty{35.5}{°C} the curve follows the gas to within \qty{4}{\%} as far as $V_\mathrm{m} = \qty{110}{cm^3/mol}$. Then the substance is as dense as a liquid, and the equation goes wrong. At \qty{71.5}{cm^3/mol} it gives \qty{152}{bar} where Andrews read 88. At \qty{13.1}{°C} the level line lies at \qty{60}{bar} instead of 50, and the liquid takes half as much room again as the real one. Two numbers from a warm gas predict that there is a liquid and up to which temperature. They do not predict its density.

::: check chk:rgs-andrews-lab
1. Why does the lab start from the isotherm at \qty{48.1}{°C} and not from the one at \qty{13.1}{°C}?
2. Which of the six readings settles $b$, and why not the first?
3. What would the table of $a$ look like for an ideal gas with $b = 0$?
4. On the isotherm of \qty{35.5}{°C} there is a reading with $l = 232.5$ and 56.80 atmospheres. Work out $a$ with $b = \qty{40.7}{cm^3/mol}$.
:::
