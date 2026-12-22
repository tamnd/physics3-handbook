---
title: Exercises
---

## Circuits as systems

::: exercise exr:mtx-two-cells {level=1 kind=computation}
In @fig:mtx-exr-two-cells a battery of \qty{12.0}{V} and a battery of \qty{6.0}{V} feed the resistors $R_1 = \qty{2.0}{kΩ}$, $R_2 = \qty{1.0}{kΩ}$ and $R_3 = \qty{4.0}{kΩ}$. Both have the $+$ terminal at the top. (a) Write the loop equations for the clockwise loop currents $I_1$ and $I_2$ as $\mathsf{A}\mathbf{x} = \mathbf{b}$. (b) Solve them, and find the current in $R_3$. (c) Which way does the current go through the battery of \qty{6.0}{V}? Is that battery charged or discharged?
:::

::: figure fig:mtx-exr-two-cells {fig=f3-10-exr-two-cells width=0.7}
The two batteries of @exr:mtx-two-cells, with the clockwise loop currents $I_1$ and $I_2$ (accent).
:::

::: exercise exr:mtx-bridge {level=2 kind=computation}
The bridge of @fig:mtx-exr-bridge has the arms $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.0}{kΩ}$, $R_3 = \qty{2.0}{kΩ}$ and $R_4 = \qty{3.0}{kΩ}$, a meter of $R_\mathrm{g} = \qty{1.0}{kΩ}$ from B to D, and a battery of \qty{9.0}{V}. (a) Write the 3 by 3 system for the clockwise loop currents. Check that the matrix is symmetric. (b) Solve it by elimination, and find the current in the meter. (c) For which value of $R_4$ does the meter read zero? Check your value with the system.
:::

::: figure fig:mtx-exr-bridge {fig=f3-10-exr-bridge width=0.7}
The bridge of @exr:mtx-bridge. Loop 1 is the triangle ABD, loop 2 the triangle BCD, and loop 3 goes through $R_3$, $R_4$ and the battery. Each loop current goes clockwise.
:::

::: exercise exr:mtx-count-loops {level=1 kind=context}
A network has $b$ branches and $n$ junctions, and it is all in one piece. Then it has $b - n + 1$ independent loops. (a) Count the branches and the junctions of @fig:mtx-opening, with the battery as one branch, and check that it has 5 loops. (b) If you give each branch its own current, how many unknowns do you have? How many equations do the junctions give, and how many do the loops give? (c) Twelve resistors make the edges of a cube, and a battery joins two opposite corners. How many loop currents do you need?
:::

## Elimination

::: exercise exr:mtx-eliminate {level=1 kind=computation}
Solve the system $2x + y - z = 1$, $x + 3y + 2z = 13$, $3x - y + z = 4$ by elimination. Give the pivots, find the determinant from them, and check the answer by putting it back.
:::

::: exercise exr:mtx-pivot {level=2 kind=computation}
Take the system $0.0001\,x + y = 1$, $x + y = 2$. (a) Find its exact answer to five digits. (b) Eliminate without a swap, and round each result to three significant digits. What answer do you get? (c) Swap the two equations first, and do the same. Explain the difference.
:::

::: exercise exr:mtx-planes {level=2 kind=computation}
Each equation of three unknowns is a plane, as in @fig:mtx-exr-planes. For each system, eliminate, say whether the planes meet at one point, along a line or nowhere, and give all the answers. (a) $x + y + z = 3$, $x - y + z = 1$, $x + y - z = 1$. (b) $x + y + z = 3$, $x - y + z = 1$, $2x + 2z = 4$. (c) The same as (b), but with $2x + 2z = 5$.
:::

::: figure fig:mtx-exr-planes {fig=f3-10-exr-planes width=0.7}
Three planes that go through one line, as in part (b) of @exr:mtx-planes. The common line is in the accent.
:::

## Matrices as maps

::: exercise exr:mtx-rotate {level=1 kind=computation}
(a) Turn the vector $(2, 1)$ by $90^\circ$ and by $45^\circ$ counterclockwise, and check the lengths. (b) The matrix with the rows $(0.8, -0.6)$ and $(0.6, 0.8)$ is a rotation. Find its angle. (c) Show that $\mathsf{R}(\theta)\,\mathsf{R}(-\theta) = \mathsf{I}$.
:::

::: exercise exr:mtx-order {level=1 kind=computation}
Take $\mathsf{R}$ and $\mathsf{S}$ of @eq:mtx-order. (a) Compute $\mathsf{S}\mathsf{R}$ and $\mathsf{R}\mathsf{S}$ by @eq:mtx-product. (b) The pole of the flag in @fig:mtx-predict goes from $(0, 0)$ to $(0, 2)$. Find the image of its top under each product, and the length of the pole in (b) and in (c) of the figure. (c) Find a stretch $\mathsf{S}'$ other than $\mathsf{I}$ with $\mathsf{S}'\mathsf{R} = \mathsf{R}\mathsf{S}'$.
:::

::: exercise exr:mtx-tilted-axes {level=2 kind=computation}
A box of \qty{5.0}{kg} sits on a ramp that rises at $25^\circ$, as in @fig:mtx-exr-tilted-axes. The axis $x'$ points up the ramp and $y'$ points out of it, so the new axes are the old ones turned by $25^\circ$. (a) Write the weight $(0, -mg)$ in the old axes, with $g = \const{g}$. (b) Find its components along $x'$ and $y'$ as $\mathsf{R}(25^\circ)^\mathsf{T}$ times the weight. (c) Check that the length of the weight is the same in both sets of axes.
:::

::: figure fig:mtx-exr-tilted-axes {fig=f3-10-exr-tilted-axes width=0.7}
The box on the ramp of @exr:mtx-tilted-axes, with the axes $x$, $y$ and the turned axes $x'$, $y'$ (accent), and the weight of the box.
:::

## The determinant

::: exercise exr:mtx-det3 {level=1 kind=computation}
Find the determinant of the matrix with the rows $(2, 1, 0)$, $(1, 3, 1)$ and $(0, 1, 2)$. (a) Expand along the first row by @eq:mtx-det3. (b) Eliminate, and multiply the pivots. (c) What is the volume of the box with slanted sides on the three columns?
:::

::: exercise exr:mtx-shear-reflect {level=2 kind=computation}
@fig:mtx-exr-shear-reflect shows the unit square and its images under three maps. (a) From the images of $\mathbf{e}_1$ and $\mathbf{e}_2$, write the matrix of each map. (b) Find the determinant of each, and say which maps have an inverse. Find the inverses. (c) Find the determinant of the shear followed by the mirror, by @eq:mtx-det-product, and check it with the product matrix.
:::

::: figure fig:mtx-exr-shear-reflect {fig=f3-10-exr-shear-reflect width=1}
The unit square (grey) and its image (accent) under three maps of @exr:mtx-shear-reflect. (a) A shear. (b) A mirror. (c) A map that flattens the square.
:::

::: exercise exr:mtx-cramer {level=1 kind=computation}
(a) Solve $3x + 2y = 7$, $x - y = -1$ by Cramer's rule. (b) In @ex:mtx-two-loop, keep the battery of \qty{9.0}{V} and let the voltage $\mathcal{E}_2$ of the cell change. Use Cramer's rule to write $I_2$ as a function of $\mathcal{E}_2$. For which $\mathcal{E}_2$ is there no current in $R_2$? (c) Explain the answer of (b) from the voltage across $R_3$.
:::

## Structures, fits and the computer

::: exercise exr:mtx-bracket {level=2 kind=computation}
A shelf bracket has two bars, as in @fig:mtx-exr-bracket. The bar BC is level and \qty{1.2}{m} long, and the bar AC goes to the wall at A, \qty{0.80}{m} above B. A load of \qty{2.0}{kN} hangs at C. (a) Write the balance of forces at C as a 2 by 2 system for $T_\mathrm{AC}$ and $T_\mathrm{BC}$, and solve it. (b) Which bar is in tension? (c) Let the height of A be $h$. Find the determinant of the system as a function of $h$, and say what happens to the forces as $h$ goes to zero.
:::

::: figure fig:mtx-exr-bracket {fig=f3-10-exr-bracket width=0.6}
The shelf bracket of @exr:mtx-bracket: the bars AC and BC, pinned to the wall at A and B, with a load at C.
:::

::: exercise exr:mtx-co2-quadratic {level=3 kind=data}
Fit the parabola $y = a + bx + cx^2$ to the yearly means of `mauna-loa-co2` from 1990 to 2020, with $x$ the years after 2005. (a) Write the 3 by 3 normal equations $\mathsf{X}^\mathsf{T}\mathsf{X}\,\mathbf{p} = \mathsf{X}^\mathsf{T}\mathbf{y}$, with the rows $(1, x_i, x_i^2)$ in $\mathsf{X}$. Which entries are zero, and why? (b) Solve them, and plot the residuals. Compare their spread with that of the straight line of @ex:mtx-co2. (c) Find the rate of the rise in 1990 and in 2020 from the derivative $b + 2cx$. (d) Predict the value of 2025 and compare it with the data set.
:::

::: exercise exr:mtx-go-solver {level=2 kind=computation}
Write a Go program that solves the system @eq:mtx-opening-system of the opening. Use the function `Solve` of the example `loopcurrents`, or the package `mat` of Gonum. (a) Print the loop currents and the residual of each row. (b) Change $R_8$ from \qty{6.8}{kΩ} to \qty{1.0}{kΩ}, build the matrix again by the rules of @sec:mtx-circuits, and find the new current in $R_8$. (c) Fill a matrix of the size $n$ with random numbers, and add $n$ to each diagonal entry. Time the solution for $n = 200$, 400 and 800. Does the time grow as $n^3$?
:::

## When a system is fragile

::: exercise exr:mtx-near-parallel {level=2 kind=derivation}
Take the system $x + y = 2$, $x + (1 + \varepsilon)\,y = 2 + \varepsilon$, with $\varepsilon$ small and not zero. (a) Show that its answer is $(1, 1)$ for each $\varepsilon$, and find its determinant. (b) Add $\delta$ to the right side of the second equation. Show that $y$ becomes $1 + \delta/\varepsilon$. (c) For $\varepsilon = 0.001$, which change $\delta$ moves $y$ by 1? What is that change as a percentage of the right side?
:::

::: exercise exr:mtx-centring {level=2 kind=data}
(a) Show that if the $x_i$ are measured from their mean, so that $\sum x_i = 0$, the normal equations @eq:mtx-normal give $a = \bar{y}$, the mean of the $y_i$, and $b = \sum x_i y_i / \sum x_i^2$. (b) Do the fit of @ex:mtx-co2 again with $x$ the years after 2005. Use $\sum x_i y_i = 4995.74$ and $\sum x_i^2 = 2480$, and compare with @ex:mtx-co2. (c) Find the condition number of each of the two matrices of the normal equations.
:::

## The network lab

::: exercise exr:mtx-lab-analysis {level=2 kind=data}
Use the readings of the table in @lab:mtx-network. (a) Find the current $V/R$ in each resistor. (b) Build the matrix of @eq:mtx-opening-system with the measured resistances, and solve it with the measured \qty{9.42}{V} of the battery. Find the current in each resistor and compare it with (a). (c) Check the loop rule round each of the five loops with the measured voltages, and the junction rule at the centre. Which reading would you take again?
:::

::: exercise exr:mtx-lab-tolerance {level=2 kind=computation}
In the network of @fig:mtx-opening, with the marked values and \qty{9.0}{V}, the current in $R_8$ is \qty{0.188}{mA}. (a) Raise $R_3$ by 1 percent, solve again, and find the change of the current in $R_8$ in percent. Do the same for $R_1$, and find the change of the current in $R_1$ too. (b) Each resistor has a tolerance of 5 percent. Set each one to the end of its range that lowers the current in $R_8$, and then to the end that raises it. Find the two currents. (c) Why is the current in $R_8$ so much more sensitive than the current in $R_1$?
:::

::: exercise exr:mtx-lab-ammeter {level=2 kind=computation}
You measure the current in $R_1$ of @lab:mtx-network with the meter on its range for current, which has a resistance of \qty{10}{Ω}. The meter goes in series with $R_1$. (a) Which entries of the matrix of @eq:mtx-opening-system change, and by how much? (b) With the marked values and \qty{9.0}{V}, find the current in $R_1$ with and without the meter. (c) Compare the change with the differences of the lab. Does the meter disturb the measurement?
:::
