---
title: A circuit as a system
---

Add one resistor to a circuit with two loops, and every current in it changes. So you cannot find one current first and the others afterward: you need all of them together. What you can do at once is write down what the circuit must obey. There are two rules, and each gives a linear equation in the currents. In this section we write these equations for two and three loops, and then we put them into the form of a matrix.

## The two rules of a circuit

The junction rule says that charge does not pile up at a junction. In a steady state, as much current flows out of a junction as flows in:
$$ \sum_\text{in} I = \sum_\text{out} I . $$ {#eq:mtx-junction}
The loop rule says that the electric potential has one value at each point. If you go round a closed loop and come back to where you started, the changes of the potential must add up to zero. A battery of the voltage $\mathcal{E}$ raises the potential by $\mathcal{E}$ from its $-$ terminal to its $+$ terminal. A resistor $R$ lowers it by $RI$ in the direction of its current $I$. Round each loop,
$$ \sum \mathcal{E} = \sum R I , $$ {#eq:mtx-loop}
with each voltage and each drop taken with its sign in the direction that you go round. Both rules are linear: the currents appear to the first power, times a resistance or times 1. E1, Chapter 6 uses the two rules for more circuits.

## Loop currents

You could give each resistor its own current and write the junction rule at each junction. There is a way with fewer unknowns. Give each loop of the circuit a current that goes round it, clockwise, as in @fig:mtx-two-loop a. A resistor that belongs to one loop carries this loop current, and a resistor between two loops carries the difference of their loop currents. Now the junction rule holds by itself, because each loop current that enters a junction also leaves it. Only the loop rule is left, one equation for each loop. This is the **loop current method**.

::: figure fig:mtx-two-loop {fig=f3-10-two-loop width=1}
A circuit with two loops. (a) The battery $\mathcal{E}_1 = \qty{9.0}{V}$, the cell $\mathcal{E}_2 = \qty{1.5}{V}$ and three resistors, with the loop currents $I_1$ and $I_2$ (accent). The middle resistor $R_3$ carries $I_1 - I_2$ downward. (b) The two loop equations as two lines in the plane of $(I_1, I_2)$. The lines cross at the solution.
:::

::: example ex:mtx-two-loop (The currents of two loops)
In @fig:mtx-two-loop a, $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.0}{kΩ}$ and $R_3 = \qty{3.0}{kΩ}$. The cell $\mathcal{E}_2$ pushes against the loop current $I_2$. Find the loop currents and the current in $R_3$.

*Estimate.* The battery of \qty{9}{V} drives a current through about \qty{3}{kΩ} in total, so $I_1$ is a few milliamperes, and $I_2$ is smaller.

*Equations.* Measure the resistances in kΩ, the currents in mA and the voltages in V, because \qty{1}{kΩ} times \qty{1}{mA} is \qty{1}{V}. Go round the left loop clockwise: the battery gives $+9.0$, $R_1$ drops $1.0\,I_1$ and $R_3$ drops $3.0\,(I_1 - I_2)$. Then go round the right loop clockwise: the cell gives $-1.5$, $R_2$ drops $2.0\,I_2$ and $R_3$ drops $3.0\,(I_2 - I_1)$. Collect the terms:
$$ \begin{aligned} 4.0\,I_1 - 3.0\,I_2 &= 9.0 , \\ -3.0\,I_1 + 5.0\,I_2 &= -1.5 . \end{aligned} $$ {#eq:mtx-two-loop}

*Solution.* Multiply the first equation by $3/4$ and add it to the second: $(5.0 - 2.25)\,I_2 = -1.5 + 6.75$, so $I_2 = 5.25/2.75 = 1.909$. Then $I_1 = (9.0 + 3.0 \times 1.909)/4.0 = 3.682$. The loop currents are \qty{3.68}{mA} and \qty{1.91}{mA}, and $R_3$ carries $I_1 - I_2 = \qty{1.77}{mA}$ downward.

*Check.* Go round the outside of the circuit, through the battery, $R_1$, $R_2$ and the cell, a loop that we have not used. The rule gives $9.0 - 1.5 = 1.0 \times 3.682 + 2.0 \times 1.909 = 7.500$, as it must.
:::

Each loop equation is a straight line in the plane of $(I_1, I_2)$, as in @fig:mtx-two-loop b. The solution is the point that lies on both lines. Two lines in a plane can also be parallel, or lie on top of each other, and @sec:mtx-elimination comes back to these cases.

## Three loops

@fig:mtx-three-loop shows a ladder of three loops with one battery. The resistors $R_\mathrm{a}$ and $R_\mathrm{b}$ sit between two loops each. The loop rule for each loop, with the resistances in kΩ, gives
$$ \begin{aligned} 4\,I_1 - 2\,I_2 &= 9 , \\ -2\,I_1 + 5\,I_2 - 2\,I_3 &= 0 , \\ -2\,I_2 + 6\,I_3 &= 0 . \end{aligned} $$ {#eq:mtx-three-loop}
Look at the first row: $4 = R_1 + R_\mathrm{a}$ is the sum of the resistances round loop 1, and $-2$ is minus the shared resistance $R_\mathrm{a}$. The middle loop touches both other loops, so its equation has all three currents, and each outer loop touches only the middle one. @sec:mtx-elimination solves this system.

::: figure fig:mtx-three-loop {fig=f3-10-three-loop width=1}
A ladder of three loops. The battery of \qty{9.0}{V} drives loop 1. The resistors $R_1 = \qty{2.0}{kΩ}$, $R_2 = \qty{1.0}{kΩ}$ and $R_3 = \qty{4.0}{kΩ}$ each belong to one loop, and the rungs $R_\mathrm{a} = R_\mathrm{b} = \qty{2.0}{kΩ}$ each belong to two loops. The loop currents $I_1$, $I_2$ and $I_3$ go clockwise.
:::

## The matrix form

The numbers in front of the unknowns of @eq:mtx-three-loop make a square array, and the right sides make a column. We write the system as
$$ \mathsf{A}\mathbf{x} = \mathbf{b} , \qquad \begin{pmatrix} 4 & -2 & 0 \\ -2 & 5 & -2 \\ 0 & -2 & 6 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \end{pmatrix} = \begin{pmatrix} 9 \\ 0 \\ 0 \end{pmatrix} . $$ {#eq:mtx-system}
The array $\mathsf{A}$ is a 3 by 3 matrix: it has three rows and three columns. Its entry $A_{ij}$ sits in the row $i$ and the column $j$. The column $\mathbf{x}$ holds the unknowns, and $\mathbf{b}$ holds the data. The product $\mathsf{A}\mathbf{x}$ is the column whose entry $i$ is the dot product of the row $i$ of $\mathsf{A}$ with $\mathbf{x}$:
$$ (\mathsf{A}\mathbf{x})_i = \sum_j A_{ij}\, x_j . $$ {#eq:mtx-matrix-vector}
So each row of $\mathsf{A}\mathbf{x} = \mathbf{b}$ is one equation of the system.

For a circuit you can read $\mathsf{A}$ from the diagram, without writing the equations first. The diagonal entry $A_{kk}$ is the sum of the resistances round loop $k$. The entry $A_{jk}$ off the diagonal is minus the resistance that loops $j$ and $k$ share, or zero. The entry $b_k$ is the sum of the battery voltages round loop $k$, each with its sign. A resistor shared by loops $j$ and $k$ appears in $A_{jk}$ and in $A_{kj}$, so the matrix is symmetric: $A_{jk} = A_{kj}$.

The five loops of @fig:mtx-opening give a 5 by 5 system in the same way. With the resistances in kΩ,
$$ \begin{pmatrix} 6.7 & -1.0 & 0 & -4.7 & 0 \\ -1.0 & 5.4 & -2.2 & 0 & 0 \\ 0 & -2.2 & 10.5 & -6.8 & -1.5 \\ -4.7 & 0 & -6.8 & 14.8 & -3.3 \\ 0 & 0 & -1.5 & -3.3 & 4.8 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \\ I_4 \\ I_5 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 9.0 \end{pmatrix} . $$ {#eq:mtx-opening-system}
The battery sits in loop 5, so $b_5$ is the only entry of $\mathbf{b}$ that is not zero. Many entries of $\mathsf{A}$ are zero, because each loop touches only a few others. In the network of a chip, with millions of loops, nearly all the entries of the matrix are zero.

::: check chk:mtx-circuits
1. A circuit has one loop: a battery of \qty{6.0}{V} and two resistors of \qty{1.0}{kΩ} and \qty{2.0}{kΩ}. Write its 1 by 1 system and find the current.
2. In @eq:mtx-opening-system, which resistor gives the entry $A_{34} = -6.8$? Use @fig:mtx-opening.
3. Two loops share no resistor. What is the entry $A_{12}$ of their matrix?
:::
