---
title: Structures and fits
---

You walk over a steel footbridge, and it holds. Each of its bars pushes or pulls, and at each joint these forces and your weight add up to zero. You can write one line of numbers for each balance, and there you have a linear system again, with forces in place of currents. In this section we solve it for a small frame. Then we meet a system of another kind, in which there are more measurements than unknowns: the best straight line through a set of data.

## The forces in a truss

A truss is a frame of straight bars joined at their ends by pins. When the loads act at the joints, each bar can only pull or push along its own line. A bar in tension pulls the joints at its ends toward each other, and a bar in compression pushes them apart. Call the force of a bar $T$, positive for tension. The joints are at rest, so the sum of the forces at each joint is zero, as in @eq:vec-equilibrium. @fig:mtx-truss shows a truss of three bars.

::: figure fig:mtx-truss {fig=f3-10-truss width=1}
A truss of three bars. (a) The joint A sits on a pin and B on a roller, \qty{4.0}{m} apart. The joint C is \qty{1.0}{m} to the right of A and \qty{1.5}{m} up, and it carries a load of \qty{10}{kN}. The bars AC and BC are in compression (accent), and AB is in tension (ink). (b) The forces at the joint C: the load and the pushes of the two bars add to zero.
:::

::: example ex:mtx-truss (A truss of three bars)
Find the forces in the three bars of @fig:mtx-truss and the forces of the supports.

*Estimate.* The load is nearer to A, so A carries more of it, about three quarters. Both slanted bars push up on C, and the steeper one, AC, carries most of the load. So its force is not far from the size of the load.

*Unknowns.* There are six: the forces $T_\mathrm{AC}$, $T_\mathrm{BC}$ and $T_\mathrm{AB}$ of the bars, the push $(A_x, A_y)$ of the pin and the push $B_y$ of the roller, which is upward only. The unit vector from A to C is $\hat{\mathbf{u}}_\mathrm{AC} = (1.0, 1.5)/1.803 = (0.555, 0.832)$. From B to C it is $\hat{\mathbf{u}}_\mathrm{BC} = (-3.0, 1.5)/3.354 = (-0.894, 0.447)$.

*Equations.* At each joint, the $x$ and $y$ sums are zero. A bar in tension pulls the joint C toward A, along $-\hat{\mathbf{u}}_\mathrm{AC}$. The six equations, with the forces in kN, are
$$ \begin{aligned} \text{C:}&\quad -0.555\,T_\mathrm{AC} + 0.894\,T_\mathrm{BC} = 0 , && -0.832\,T_\mathrm{AC} - 0.447\,T_\mathrm{BC} = 10 , \\ \text{B:}&\quad -0.894\,T_\mathrm{BC} - T_\mathrm{AB} = 0 , && 0.447\,T_\mathrm{BC} + B_y = 0 , \\ \text{A:}&\quad 0.555\,T_\mathrm{AC} + T_\mathrm{AB} + A_x = 0 , && 0.832\,T_\mathrm{AC} + A_y = 0 . \end{aligned} $$ {#eq:mtx-truss}

*Solution.* The two equations at C have only two unknowns. The first gives $T_\mathrm{BC} = 0.620\,T_\mathrm{AC}$, and then the second gives $T_\mathrm{AC} = -10/1.109 = \qty{-9.01}{kN}$ and $T_\mathrm{BC} = \qty{-5.59}{kN}$. With these, the joint B gives $T_\mathrm{AB} = \qty{5.00}{kN}$ and $B_y = \qty{2.50}{kN}$, and the joint A gives $A_x = 0$ and $A_y = \qty{7.50}{kN}$. The bars AC and BC are in compression, and the bar AB is in tension.

*Check.* The supports carry $7.50 + 2.50 = \qty{10.0}{kN}$, the load. Take the turning effect about A: the load gives $\qty{10}{kN} \times \qty{1.0}{m}$, and the roller gives $\qty{2.50}{kN} \times \qty{4.0}{m}$, the same.
:::

The six equations make a system $\mathsf{A}\mathbf{x} = \mathbf{b}$ with a 6 by 6 matrix. We could solve it joint by joint, because the joint C has only two unknowns. A larger truss often gives you no such easy start, and you solve its system as a whole. A bridge of 50 joints gives 100 equations, and a program solves them at once. If the determinant of the matrix is zero, the frame can move without a change in the length of its bars. Four bars that make a square with pins at its corners are an example: push at one corner, and the square leans over. Such a frame is a mechanism, and it cannot carry a load in general.

## A straight line through data

You measure a quantity $y$ at the values $x_1, \ldots, x_n$ and draw the $n$ points. They lie nearly on a line, but no line goes through all of them. Which line $y = a + bx$ is the best? For each point the residual $r_i = y_i - a - b x_i$ tells by how much the line misses. The method of least squares takes the line with the smallest sum $\sum r_i^2$. There the derivatives with respect to $a$ and $b$ are zero:
$$ \frac{\partial}{\partial a} \sum r_i^2 = -2 \sum r_i = 0 , \qquad \frac{\partial}{\partial b} \sum r_i^2 = -2 \sum x_i\, r_i = 0 . $$
Put in $r_i$, and you get two linear equations for $a$ and $b$, the normal equations:
$$ \begin{pmatrix} n & \sum x_i \\ \sum x_i & \sum x_i^2 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} \sum y_i \\ \sum x_i y_i \end{pmatrix} . $$ {#eq:mtx-normal}
In matrix form, put the rows $(1, x_i)$ in an $n$ by 2 matrix $\mathsf{X}$. Then @eq:mtx-normal is $\mathsf{X}^\mathsf{T}\mathsf{X}\,\mathbf{p} = \mathsf{X}^\mathsf{T}\mathbf{y}$, with $\mathbf{p} = (a, b)$. The same form holds for any model that is linear in its parameters, such as a parabola $a + bx + cx^2$ with three parameters.

## The trend of carbon dioxide

How fast does the carbon dioxide in the air rise? The data set `mauna-loa-co2` holds its mean for each year at Mauna Loa, Hawaii, from 1959 to 2025 [@noaagml2026]. Each value is a mole fraction in dry air, in µmol/mol, also called parts per million, with a standard uncertainty of \qty{0.12}{µmol/mol}. @fig:mtx-co2-fit shows the years from 1990 to 2020 with the line of least squares.

::: figure fig:mtx-co2-fit {fig=f3-10-co2-fit width=1}
The trend of carbon dioxide at Mauna Loa, from the data set `mauna-loa-co2`. (a) The mean of each year from 1990 to 2020 (dots) and the straight line of least squares (accent), with a slope of \qty{2.01}{µmol/mol} per year. (b) The residuals: they fall and then rise, a curve and not a scatter about zero.
:::

::: example ex:mtx-co2 (The trend of carbon dioxide)
Find the straight line of least squares through the 31 yearly means from 1990 to 2020, with $x$ the years after 1990.

*Estimate.* The value rose from \qty{354.45}{µmol/mol} in 1990 to \qty{414.21}{µmol/mol} in 2020, by about 60 in 30 years. So the slope is near 2 per year, and the intercept near 354.

*Sums.* With $x_i = 0, 1, \ldots, 30$: $n = 31$, $\sum x_i = 465$ and $\sum x_i^2 = 9455$. From the data set, $\sum y_i = 11811.87$ and $\sum x_i y_i = 182173.79$, in µmol/mol and µmol/mol times years.

*Solution.* By @eq:mtx-inverse, the determinant of the matrix of @eq:mtx-normal is $31 \times 9455 - 465^2 = 76880$. Then
$$ b = \frac{31 \times 182173.79 - 465 \times 11811.87}{76880} = 2.014 , \qquad a = \frac{11811.87 - 465\,b}{31} = 350.81 . $$
The trend is $y = 350.81 + 2.014\,x$, a rise of \qty{2.01}{µmol/mol} each year.

*Check.* The line goes through the mean point, $(15, 381.03)$, as the first normal equation says: $350.81 + 2.014 \times 15 = 381.02$.
:::

The residuals in @fig:mtx-co2-fit b tell you more than the line does. They are \qty{3.6}{µmol/mol} in 1990, near \qty{-1.5}{µmol/mol} in the middle years and \qty{3.0}{µmol/mol} in 2020. Their spread is \qty{1.5}{µmol/mol}, more than ten times the uncertainty of each value, and they follow a curve. So a straight line is not the right model: the rise of carbon dioxide gets faster with the years. The line predicts \qty{421.3}{µmol/mol} for 2025, and the data set gives \qty{427.35}{µmol/mol}. @exr:mtx-co2-quadratic fits a parabola, which has three parameters and a 3 by 3 system.

::: check chk:mtx-structures
1. Move the joint C of @fig:mtx-truss to the point above the middle of AB, at the same height. How do the supports share the load of \qty{10}{kN} now?
2. Write the normal equations @eq:mtx-normal for the three points $(0, 1)$, $(1, 3)$ and $(2, 4)$, and solve them.
3. Why are the residuals of a good fit spread on both sides of zero, with no pattern?
:::
