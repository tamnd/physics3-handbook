---
title: Solutions
---

## Check yourself

::: answer chk:mtx-ready
1. $\mathbf{a} \cdot \mathbf{b} = 2 \times 1 + (-1) \times 4 + 3 \times 1 = 1$.
2. $5 \times 0.6 = 3$ along $x$, and $5 \times 0.8 = 4$ along $y$ if the vector points up, or $-4$ if it points down.
3. $\partial(x, y)/\partial(u, v) = 2 \times 3 - 1 \times 1 = 5$.
4. $V = RI = (\qty{2.0}{kΩ})(\qty{3.0}{mA}) = \qty{6.0}{V}$.
5. Add the two equations: $2x = 6$, so $x = 3$ and $y = 2$.
:::

::: answer chk:mtx-circuits
1. $(\qty{3.0}{kΩ})\,I = \qty{6.0}{V}$, so $I = \qty{2.0}{mA}$.
2. $R_8 = \qty{6.8}{kΩ}$, the spoke from the centre junction to the lower left corner, which loops 3 and 4 share.
3. Zero. The entry off the diagonal is minus the shared resistance, and they share none.
:::

::: answer chk:mtx-elimination
1. Subtract 3 times the first equation from the second: $-2y = -9$, so $y = 4.5$ and $x = 5 - 9 = -4$. Check: $3 \times (-4) + 4 \times 4.5 = 6$.
2. Swap the first row with a row below it that has an entry other than zero in the first column.
3. The second equation is a multiple of the first, so both give the same line, and each point of the line is an answer.
:::

::: answer chk:mtx-matrices
1. By rows, $(1 - 2,\ 3 - 4) = (-1, -1)$. By columns, $1 \times (1, 3) - 1 \times (2, 4) = (-1, -1)$.
2. $\mathsf{R}(180^\circ)$, with the rows $(-1, 0)$ and $(0, -1)$. It is a half turn, and it sends each vector to minus itself.
3. Yes. Each column has $0.36 + 0.64 = 1$, and the dot product of the columns is $-0.48 + 0.48 = 0$. It is $\mathsf{R}(53.1^\circ)$, and its inverse is its transpose, with the rows $(0.6, 0.8)$ and $(-0.8, 0.6)$.
:::

::: answer chk:mtx-determinant
1. $\det = 2 \times 4 - 1 \times 3 = 5$. The square has the area \qty{4}{cm^2}, so its image has \qty{20}{cm^2}.
2. $\cos^2\theta + \sin^2\theta = 1$.
3. $\det = k - 6$, so $k = 6$. Then the second line is parallel to the first, and the system has no answer.
:::

::: answer chk:mtx-structures
1. Each support carries \qty{5.0}{kN}. The truss is now the same on the two sides, and the turning effect about A gives $\qty{10}{kN} \times \qty{2.0}{m} = B_y \times \qty{4.0}{m}$.
2. $n = 3$, $\sum x_i = 3$, $\sum x_i^2 = 5$, $\sum y_i = 8$ and $\sum x_i y_i = 11$. The equations $3a + 3b = 8$ and $3a + 5b = 11$ give $b = 1.5$ and $a = 1.17$.
3. The residuals of a good model are the random errors of the measurement, and these have no pattern. A pattern shows a part of the trend that the model misses.
:::

::: answer chk:mtx-ill-conditioned
1. The matrix stretches $x$ by 2 and $y$ by 0.5, so $\kappa = 2/0.5 = 4$.
2. No. The error can grow by up to $10^6$, and $10^6 \times 0.1$ percent is far more than 100 percent. The answer may have no correct digit.
3. No. For an ill-conditioned system an answer far from the true one can have a small residual.
:::

## Circuits as systems

::: answer exr:mtx-two-cells
(a) The rows $(6, -4)$ and $(-4, 5)$, and $\mathbf{b} = (12, -6)$. (b) $I_1 = \qty{2.57}{mA}$, $I_2 = \qty{0.857}{mA}$, and $R_3$ carries \qty{1.71}{mA}. (c) Down, into the $+$ terminal: it is charged.
:::

::: solution exr:mtx-two-cells
(a) Loop 1 has $R_1 + R_3 = \qty{6.0}{kΩ}$ round it, and the battery of \qty{12.0}{V} pushes $I_1$ forward. Loop 2 has $R_2 + R_3 = \qty{5.0}{kΩ}$, and the battery of \qty{6.0}{V} pushes against $I_2$. With kΩ, mA and V,

$$ \begin{pmatrix} 6 & -4 \\ -4 & 5 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \end{pmatrix} = \begin{pmatrix} 12 \\ -6 \end{pmatrix} . $$

(b) The determinant is $30 - 16 = 14$. By @eq:mtx-cramer, $I_1 = (60 - 24)/14 = \qty{2.57}{mA}$ and $I_2 = (-36 + 48)/14 = \qty{0.857}{mA}$. $R_3$ carries $I_1 - I_2 = \qty{1.71}{mA}$ downward.

(c) $I_2$ is positive, so it goes clockwise, down through the battery of \qty{6.0}{V}. It enters at the $+$ terminal, so the battery is charged. Check the power: the battery of \qty{12.0}{V} gives \qty{30.9}{mW}, the resistors take \qty{25.7}{mW}, and the charged battery takes \qty{5.1}{mW}.
:::

::: answer exr:mtx-bridge
(b) \qty{0.209}{mA} from B to D. (c) $R_4 = \qty{4.0}{kΩ}$.
:::

::: solution exr:mtx-bridge
(a) Loop 1 has $R_1 + R_\mathrm{g} + R_3 = 4$, loop 2 has $R_2 + R_4 + R_\mathrm{g} = 6$, and loop 3 has $R_3 + R_4 = 5$. Loops 1 and 2 share $R_\mathrm{g}$, loops 1 and 3 share $R_3$, and loops 2 and 3 share $R_4$:

$$ \begin{pmatrix} 4 & -1 & -2 \\ -1 & 6 & -3 \\ -2 & -3 & 5 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 9 \end{pmatrix} . $$

Each shared resistor appears twice, at the same place on the two sides of the diagonal.

(b) Add $1/4$ of the row 1 to the row 2, and $1/2$ of it to the row 3. Then add $3.5/5.75$ of the new row 2 to the row 3. The pivots are 4, 5.75 and 1.870, and the determinant is 43. Back substitution gives $I_3 = \qty{4.81}{mA}$, $I_2 = \qty{2.93}{mA}$ and $I_1 = \qty{3.14}{mA}$. The meter carries $I_1 - I_2 = \qty{0.209}{mA}$ from B to D.

(c) The meter reads zero when B and D have the same potential, so $R_1/R_2 = R_3/R_4$ and $R_4 = \qty{4.0}{kΩ}$. With $R_4 = 4$ the matrix has the rows $(4, -1, -2)$, $(-1, 7, -4)$ and $(-2, -4, 6)$, and the answer is $I_1 = I_2 = \qty{3.0}{mA}$, $I_3 = \qty{4.5}{mA}$. So $I_1 - I_2 = 0$.
:::

::: answer exr:mtx-count-loops
(a) $9 - 5 + 1 = 5$. (b) 9 unknowns, 4 junction equations and 5 loop equations. (c) 6.
:::

::: solution exr:mtx-count-loops
(a) The 8 resistors and the battery make $b = 9$ branches. The junctions are the four corners and the centre, $n = 5$. So $b - n + 1 = 5$.

(b) 9 unknowns. The 5 junctions give 4 independent equations, because the fifth follows from the others. The 5 loops give 5 equations, and $4 + 5 = 9$. The loop currents need only 5 unknowns.

(c) The cube has 12 edges and the battery one more, so $b = 13$, and it has $n = 8$ corners. You need $13 - 8 + 1 = 6$ loop currents.
:::

## Elimination

::: answer exr:mtx-eliminate
$(x, y, z) = (1, 2, 3)$, with the pivots 2, 2.5 and 5 and $\det = 25$.
:::

::: solution exr:mtx-eliminate
Subtract $1/2$ of the row 1 from the row 2, and $3/2$ of it from the row 3. The rows become $(0,\ 2.5,\ 2.5 \mid 12.5)$ and $(0,\ -2.5,\ 2.5 \mid 2.5)$. Add the new row 2 to the row 3: $(0,\ 0,\ 5 \mid 15)$. So $z = 3$, $y = (12.5 - 2.5 \times 3)/2.5 = 2$ and $x = (1 - 2 + 3)/2 = 1$. The pivots are 2, 2.5 and 5, and $\det = 25$. Check: $2 + 2 - 3 = 1$, $1 + 6 + 6 = 13$ and $3 - 2 + 3 = 4$.
:::

::: answer exr:mtx-pivot
(a) $x = 1.0001$, $y = 0.9999$. (b) $x = 0$, $y = 1.00$. (c) $x = 1.00$, $y = 1.00$.
:::

::: solution exr:mtx-pivot
(a) Subtract the first equation from the second: $0.9999\,x = 1$, so $x = 1.0001$ and $y = 2 - x = 0.9999$.

(b) Subtract $10000$ times the row 1 from the row 2: $-9999\,y = -9998$, which rounds to $-1.00 \times 10^4\,y = -1.00 \times 10^4$. So $y = 1.00$, and $x = (1 - 1.00)/0.0001 = 0$. The value of $x$ is wrong.

(c) After the swap, subtract $0.0001$ times the new row 1 from the new row 2: $0.9999\,y = 0.9998$, which rounds to $1.00\,y = 1.00$. So $y = 1.00$ and $x = 2 - 1.00 = 1.00$, correct to three digits. The small pivot of (b) gives a large multiplier, and the rounding then wipes out what the second equation said. The new row 2 holds only the first equation, and $x$ comes from the difference of two nearly equal numbers, divided by a small pivot.
:::

::: answer exr:mtx-planes
(a) The point $(1, 1, 1)$. (b) The line $(2 - t, 1, t)$. (c) No answer.
:::

::: solution exr:mtx-planes
(a) Subtract the row 1 from the rows 2 and 3: $-2y = -2$ and $-2z = -2$. So $y = 1$, $z = 1$ and $x = 1$. The planes meet at the point $(1, 1, 1)$.

(b) Subtract the row 1 from the row 2, and 2 times the row 1 from the row 3. Both give $-2y = -2$, and the last row becomes $(0,\ 0,\ 0 \mid 0)$. So $y = 1$ and $x + z = 2$. The planes meet along the line $(2 - t,\ 1,\ t)$ for each $t$. The third equation is the sum of the first two.

(c) The last row becomes $(0,\ 0,\ 0 \mid 1)$, which says $0 = 1$. The planes have no common point. Each pair meets along a line, and the three lines are parallel.
:::

## Matrices as maps

::: answer exr:mtx-rotate
(a) $(-1, 2)$ and $(0.707, 2.121)$, both of the length $\sqrt{5}$. (b) $36.9^\circ$.
:::

::: solution exr:mtx-rotate
(a) $\mathsf{R}(90^\circ)(2, 1) = (-1, 2)$. $\mathsf{R}(45^\circ)(2, 1) = (0.7071 \times 2 - 0.7071,\ 0.7071 \times 2 + 0.7071) = (0.707, 2.121)$. The lengths are $\sqrt{5}$, as for $(2, 1)$.

(b) $\cos\theta = 0.8$ and $\sin\theta = 0.6$, so $\theta = 36.9^\circ$.

(c) The product has the entries $\cos^2\theta + \sin^2\theta = 1$ on the diagonal, and $\cos\theta\sin\theta - \sin\theta\cos\theta = 0$ off it. So it is $\mathsf{I}$: a turn by $-\theta$ undoes a turn by $\theta$.
:::

::: answer exr:mtx-order
(b) $(-4, 0)$ and $(-2, 0)$: the pole has the length 4 in (b) and 2 in (c). (c) For example $2\,\mathsf{I}$.
:::

::: solution exr:mtx-order
(a) The products are those of @eq:mtx-order. For example, the row 1 of $\mathsf{S}$ times the column 2 of $\mathsf{R}$ is $2 \times (-1) + 0 \times 0 = -2$.

(b) $\mathsf{S}\mathsf{R}(0, 2) = \mathsf{S}(-2, 0) = (-4, 0)$, so in (b) the pole has the length 4. $\mathsf{R}\mathsf{S}(0, 2) = \mathsf{R}(0, 2) = (-2, 0)$, so in (c) it keeps the length 2.

(c) A stretch by the same factor along both axes, such as $\mathsf{S}' = 2\,\mathsf{I}$. It is $2$ times each vector, so the order with $\mathsf{R}$ does not matter.
:::

::: answer exr:mtx-tilted-axes
(b) \qty{-20.7}{N} along $x'$ and \qty{-44.4}{N} along $y'$. (c) \qty{49.0}{N} in both.
:::

::: solution exr:mtx-tilted-axes
(a) $mg = (\qty{5.0}{kg})(\const{g}) = \qty{49.0}{N}$, so the weight is $(0, \qty{-49.0}{N})$.

(b) $\mathsf{R}(25^\circ)^\mathsf{T}$ has the rows $(\cos 25^\circ, \sin 25^\circ)$ and $(-\sin 25^\circ, \cos 25^\circ)$. The components are $-mg\sin 25^\circ = \qty{-20.7}{N}$ along $x'$, down the ramp, and $-mg\cos 25^\circ = \qty{-44.4}{N}$ along $y'$, into the ramp.

(c) $\sqrt{20.7^2 + 44.4^2}\ \mathrm{N} = \qty{49.0}{N}$. The transpose of a rotation is a rotation, so it keeps the length.
:::

## The determinant

::: answer exr:mtx-det3
8, with the pivots 2, 2.5 and 1.6. The volume is 8.
:::

::: solution exr:mtx-det3
(a) $2\,(3 \times 2 - 1 \times 1) - 1\,(1 \times 2 - 1 \times 0) + 0 = 10 - 2 = 8$.

(b) Subtract $1/2$ of the row 1 from the row 2: $(0, 2.5, 1)$. Subtract $1/2.5$ of the new row 2 from the row 3: $(0, 0, 1.6)$. The pivots 2, 2.5 and 1.6 have the product 8.

(c) The volume is $\lvert \det \rvert = 8$.
:::

::: answer exr:mtx-shear-reflect
(b) The determinants are 1, $-1$ and 0. (c) $-1$.
:::

::: solution exr:mtx-shear-reflect
(a) The shear sends $\mathbf{e}_1$ to $(1, 0)$ and $\mathbf{e}_2$ to $(1, 1)$. The mirror in the line $y = x$ swaps them, so its columns are $(0, 1)$ and $(1, 0)$. The third map sends both to $(1, 0.5)$, so its columns are $(1, 0.5)$ and $(1, 0.5)$.

(b) The determinants are $1$, $-1$ and $0$. The shear keeps areas, the mirror keeps them and flips the plane, and the third map flattens the square onto the segment from $(0, 0)$ to $(2, 1)$. The shear and the mirror have inverses. The inverse of the shear has the columns $(1, 0)$ and $(-1, 1)$, and the mirror is its own inverse. The third map has none.

(c) $\det = 1 \times (-1) = -1$. The product of the mirror and the shear has the columns $(0, 1)$ and $(1, 1)$, and $0 \times 1 - 1 \times 1 = -1$.
:::

::: answer exr:mtx-cramer
(a) $x = 1$, $y = 2$. (b) $I_2 = (27 - 4\,\mathcal{E}_2)/11$ mA, zero for $\mathcal{E}_2 = \qty{6.75}{V}$.
:::

::: solution exr:mtx-cramer
(a) $\det \mathsf{A} = 3 \times (-1) - 2 \times 1 = -5$. Then $x = (7 \times (-1) - 2 \times (-1))/(-5) = 1$ and $y = (3 \times (-1) - 7 \times 1)/(-5) = 2$.

(b) The right side is $(9.0, -\mathcal{E}_2)$, so $I_2 = (4.0 \times (-\mathcal{E}_2) + 3.0 \times 9.0)/11.0 = (27 - 4\,\mathcal{E}_2)/11$ in mA, with $\mathcal{E}_2$ in V. It is zero for $\mathcal{E}_2 = \qty{6.75}{V}$.

(c) With no current in $R_2$, $R_1$ and $R_3$ carry the same current $\qty{9.0}{V}/\qty{4.0}{kΩ} = \qty{2.25}{mA}$. The voltage across $R_3$ is then \qty{6.75}{V}, and the cell balances it.
:::

## Structures, fits and the computer

::: answer exr:mtx-bracket
(a) $T_\mathrm{AC} = \qty{3.61}{kN}$ and $T_\mathrm{BC} = \qty{-3.00}{kN}$. (b) AC. (c) $\det = h/\sqrt{1.44 + h^2}$, and the forces grow as $1/h$.
:::

::: solution exr:mtx-bracket
(a) Take C as the origin of the forces. A bar in tension pulls C toward its other end. The unit vector from C to A is $(-1.2, 0.80)/1.442 = (-0.832, 0.555)$, and from C to B it is $(-1, 0)$. With the forces in kN,

$$ -0.832\,T_\mathrm{AC} - T_\mathrm{BC} = 0 , \qquad 0.555\,T_\mathrm{AC} = 2.0 . $$

So $T_\mathrm{AC} = \qty{3.61}{kN}$ and $T_\mathrm{BC} = \qty{-3.00}{kN}$.

(b) AC is in tension, and BC is in compression: it pushes C away from the wall.

(c) With $L = \sqrt{1.44 + h^2}$, the matrix has the rows $(-1.2/L, -1)$ and $(h/L, 0)$, and its determinant is $h/L$. Then $T_\mathrm{AC} = 2.0\,L/h$ and $T_\mathrm{BC} = -2.4/h$. As $h$ goes to zero, the determinant goes to zero and the forces grow as $1/h$. At $h = 0$ both bars lie along one line, and no force along them can hold a vertical load.
:::

::: answer exr:mtx-co2-quadratic
$y = 379.46 + 2.014\,x + 0.0196\,x^2$, with residuals of \qty{0.44}{µmol/mol}. The rise is \qty{1.43}{µmol/mol} per year in 1990 and \qty{2.60}{µmol/mol} per year in 2020, and the value of 2025 is \qty{427.6}{µmol/mol}.
:::

::: hint exr:mtx-co2-quadratic
With $x$ from $-15$ to 15, each sum of an odd power of $x$ is zero: $\sum x_i = \sum x_i^3 = 0$. Then the second normal equation holds only $b$, and it gives the slope of @ex:mtx-co2. The first and the third hold $a$ and $c$. You need $\sum x_i^2 = 2480$, $\sum x_i^4 = 356624$, and from the data set $\sum y_i = 11811.87$, $\sum x_i y_i = 4995.74$ and $\sum x_i^2 y_i = 948050.78$. Compare the spread of the residuals with the uncertainty of \qty{0.12}{µmol/mol} of each value.
:::

::: answer exr:mtx-go-solver
(b) \qty{-0.573}{mA}. (c) For large $n$, about 8 times the time for each doubling of $n$.
:::

::: solution exr:mtx-go-solver
(a) The program builds the matrix and the right side of @eq:mtx-opening-system as slices, calls `Solve`, and then `Residual`. It prints the loop currents of @sec:mtx-elimination, \qty{3.589}{mA} to \qty{6.409}{mA}, with residuals near $10^{-15}$.

(b) The entries that hold $R_8$ change: $A_{33} = 1.5 + 1.0 + 2.2 = 4.7$, $A_{44} = 3.3 + 4.7 + 1.0 = 9.0$ and $A_{34} = A_{43} = -1.0$. The loop currents become \qty{3.714}{mA}, \qty{2.403}{mA}, \qty{4.210}{mA}, \qty{4.783}{mA} and \qty{6.479}{mA}. $R_8$ now carries $I_3 - I_4 = \qty{-0.573}{mA}$, three times as much as before, again from loop 4 into loop 3.

(c) The added diagonal keeps the pivots far from zero. For large $n$ the time grows by about 8 each time $n$ doubles, as $n^3$ says. For small $n$ the start of the program and the copy of the matrix take a large part of the time, and the growth is slower.
:::

## When a system is fragile

::: answer exr:mtx-near-parallel
(a) The determinant is $\varepsilon$. (c) $\delta = 0.001$, or 0.05 percent.
:::

::: solution exr:mtx-near-parallel
(a) $1 + 1 = 2$ and $1 + (1 + \varepsilon) = 2 + \varepsilon$. The determinant is $(1 + \varepsilon) - 1 = \varepsilon$.

(b) Subtract the first equation from the second: $\varepsilon\,y = \varepsilon + \delta$, so $y = 1 + \delta/\varepsilon$, and $x = 2 - y = 1 - \delta/\varepsilon$.

(c) $\delta = \varepsilon = 0.001$. That is $0.001/2.001$, or 0.05 percent, of the right side.
:::

::: answer exr:mtx-centring
(b) $a = 381.03$ and $b = 2.014$, the same line. (c) $\kappa = 1170$ and 80.
:::

::: solution exr:mtx-centring
(a) With $\sum x_i = 0$, the matrix of @eq:mtx-normal is diagonal, with the entries $n$ and $\sum x_i^2$. So $n a = \sum y_i$ and $b \sum x_i^2 = \sum x_i y_i$.

(b) $a = 11811.87/31 = 381.03$ and $b = 4995.74/2480 = 2.014$. The slope is the same as in @ex:mtx-co2, and $381.03 - 15 \times 2.014 = 350.81$ is the intercept of 1990. It is the same line, with the zero of $x$ moved by 15 years.

(c) The matrix of @ex:mtx-co2 has the eigenvalues 9478 and 8.1, so $\kappa = 1170$. The diagonal matrix has $\kappa = 2480/31 = 80$.
:::

## The network lab

::: answer exr:mtx-lab-analysis
(a) The column $V/R$ of the table. (b) The loop currents are \qty{3.729}{mA}, \qty{2.524}{mA}, \qty{4.554}{mA}, \qty{4.772}{mA} and \qty{6.640}{mA}, and the readings are lower by 0.24 to 0.51 percent. (c) Loop 5 misses by \qty{0.030}{V}, the other loops by \qty{0.008}{V} or less; take the battery again.
:::

::: solution exr:mtx-lab-analysis
(a) For example $\qty{3.68}{V}/\qty{0.990}{kΩ} = \qty{3.717}{mA}$ for $R_1$, and $\qty{1.432}{V}/\qty{6.61}{kΩ} = \qty{0.217}{mA}$ for $R_8$.

(b) With the measured values the diagonal of the matrix is 6.713, 5.503, 10.301, 14.72 and 4.871. The entries off it are $-1.013$, $-4.71$, $-2.22$, $-6.61$, $-1.471$ and $-3.40$, at the same places as in @eq:mtx-opening-system. Elimination gives the loop currents of the answer. Then $R_8$ carries $I_4 - I_3 = \qty{0.218}{mA}$, $R_3$ carries $I_5 - I_3 = \qty{2.086}{mA}$, and so on, as in the column "System". Each reading is lower than the system, by 0.38 percent on the average.

(c) Round loop 1, $V_1 + V_6 - V_5 = 3.68 + 1.218 - 4.89 = \qty{0.008}{V}$. Loops 2, 3 and 4 give $-0.008$, $-0.002$ and \qty{-0.008}{V}. Round loop 5, $9.42 - 6.33 - 3.06 = \qty{0.030}{V}$, almost four times the largest of the others. At the centre, \qty{2.240}{mA} comes in and \qty{2.240}{mA} goes out. Take the voltage of the battery again, and then $V_3$ and $V_4$.
:::

::: answer exr:mtx-lab-tolerance
(a) $-1.27$ percent for $R_3$; $-0.71$ percent for $R_1$, and $-0.47$ percent in the current of $R_1$. (b) \qty{0.131}{mA} and \qty{0.248}{mA}, $-30$ and $+32$ percent.
:::

::: solution exr:mtx-lab-tolerance
(a) With $R_3 = \qty{1.515}{kΩ}$ the entries $A_{33}$ and $A_{55}$ grow by 0.015, and $A_{35}$ and $A_{53}$ fall by 0.015. The current in $R_8$ falls by 1.27 percent. With $R_1 = \qty{1.01}{kΩ}$ only $A_{11}$ changes. The current in $R_8$ falls by 0.71 percent, and the current in $R_1$ by 0.47 percent.

(b) Find the sign of the change for each resistor as in (a). The current in $R_8$ falls when $R_1$, $R_3$, $R_5$, $R_6$ or $R_8$ grows and when $R_2$, $R_4$ or $R_7$ shrinks. With each resistor 5 percent off in the direction that lowers it, the current is \qty{0.131}{mA}, 30 percent low. In the other directions it is \qty{0.248}{mA}, 32 percent high.

(c) The current in $R_8$ is $I_4 - I_3$, the difference of \qty{4.59}{mA} and \qty{4.41}{mA}. A change of 1 percent in $I_3$ only, \qty{0.044}{mA}, is 23 percent of the difference. The current in $R_1$ is the loop current $I_1$, and its relative error is that of $I_1$.
:::

::: answer exr:mtx-lab-ammeter
(a) Only $A_{11}$, by 0.010. (b) \qty{3.589}{mA} without and \qty{3.572}{mA} with the meter, 0.47 percent less. (c) As large as the differences of the lab, so it does.
:::

::: solution exr:mtx-lab-ammeter
(a) $R_1$ is in loop 1 only, so the meter adds \qty{0.010}{kΩ} to the sum round loop 1. The entry $A_{11}$ grows from 6.7 to 6.71, and no other entry changes.

(b) Without the meter, $I_1 = \qty{3.589}{mA}$, as in @sec:mtx-elimination. Solve again with $A_{11} = 6.71$: $I_1 = \qty{3.572}{mA}$. The current is 0.47 percent less.

(c) The differences between the readings and the system in @lab:mtx-network are 0.24 to 0.51 percent. The meter on its range for current changes the current that it measures by as much. So the lab measures $V$ with the voltmeter, which takes less than \qty{1}{µA}, and finds $I$ as $V/R$.
:::
