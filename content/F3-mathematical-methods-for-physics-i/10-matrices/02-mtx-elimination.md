---
title: Elimination
---

With two unknowns you can put one equation into the other and be done. Try the same with the five loops of the opening, in any order that comes to mind, and you soon write the same line twice. What you need is a fixed order of the steps. The step itself you know: in @eq:mtx-two-loop you added a multiple of one equation to the other, and one unknown was gone. Gaussian elimination repeats this step until each equation has one unknown less than the one above it. Then you find the unknowns from the bottom up. In this section we solve the three loops of @eq:mtx-three-loop by hand, and the five loops with a program.

## Rows that change

Three operations change the equations of a system but not its solution. You can add a multiple of one equation to another, swap two equations, or multiply an equation by a number that is not zero. Each operation acts on a row of the matrix $\mathsf{A}$ and on the same row of $\mathbf{b}$. So we write $\mathbf{b}$ as an extra column of $\mathsf{A}$, behind a bar, and we work on the rows of this augmented matrix.

Elimination clears the entries below the diagonal, one column at a time. In the column $k$ the diagonal entry is the pivot. To clear the entry $A_{ik}$ below it, subtract $A_{ik}/A_{kk}$ times the row $k$ from the row $i$. @fig:mtx-elimination shows the two steps for the three loops.

::: figure fig:mtx-elimination {fig=f3-10-elimination width=1}
Elimination on the augmented matrix of @eq:mtx-system. Each step adds a multiple of the pivot row to a row below it, and the new zeros are in the accent. After two steps the matrix is upper triangular, with the pivots 4, 4 and 5 on its diagonal.
:::

::: example ex:mtx-elimination (Three loops by elimination)
Solve @eq:mtx-three-loop for the loop currents of @fig:mtx-three-loop, and find the currents in the rungs.

*Estimate.* Most of the battery voltage falls across loop 1, which has \qty{4}{kΩ} round it, so $I_1$ is a little more than $\qty{9}{V}/\qty{4}{kΩ} = \qty{2.2}{mA}$. Each loop further from the battery gets less.

*Step 1.* The pivot of the first column is 4. Add $1/2$ times the row 1 to the row 2. The row 2 becomes $(0,\ 4,\ -2 \mid 4.5)$. The row 3 has a zero in the first column already.

*Step 2.* The pivot of the second column is now 4. Add $1/2$ times the new row 2 to the row 3. The row 3 becomes $(0,\ 0,\ 5 \mid 2.25)$. The system is now triangular:
$$ 4\,I_1 - 2\,I_2 = 9 , \qquad 4\,I_2 - 2\,I_3 = 4.5 , \qquad 5\,I_3 = 2.25 . $$ {#eq:mtx-triangular}

*Back substitution.* The last equation gives $I_3 = 0.45$. The middle one gives $I_2 = (4.5 + 2 \times 0.45)/4 = 1.35$, and the first gives $I_1 = (9 + 2 \times 1.35)/4 = 2.925$. The loop currents are \qty{2.93}{mA}, \qty{1.35}{mA} and \qty{0.45}{mA}. The rung $R_\mathrm{a}$ carries $I_1 - I_2 = \qty{1.58}{mA}$ and the rung $R_\mathrm{b}$ carries $I_2 - I_3 = \qty{0.90}{mA}$.

*Check.* Put the currents back into the second row of @eq:mtx-three-loop: $-2 \times 2.925 + 5 \times 1.35 - 2 \times 0.45 = -5.85 + 6.75 - 0.90 = 0$, as it must be.
:::

This check costs little, and it finds most slips of arithmetic. What is left over when you put an answer $\mathbf{x}$ back is the residual:
$$ \mathbf{r} = \mathbf{b} - \mathsf{A}\mathbf{x} . $$ {#eq:mtx-residual}
It is zero for the exact answer. Compute it with the matrix $\mathsf{A}$ that you started from. A slip in the elimination also spoils the triangular matrix, and a check with that matrix would not show it.

## A zero pivot

If a pivot is zero, the next step would divide by zero. Swap the row of the pivot with a row below it that has an entry other than zero in that column, and go on. A computer also swaps when the pivot is small, because a division by a small number makes the rounding errors large. It takes as the pivot the entry of the largest size in the column, on or below the diagonal. This is partial pivoting.

If each entry of the column on and below the diagonal is zero, no swap helps. Then the system has no single answer. @fig:mtx-lines shows the three cases for two unknowns. Two lines cross at one point, or they are parallel and never meet, or they are the same line. Elimination tells you which case you have. For parallel lines the last row becomes $0 = c$ with $c$ not zero, which no choice of the unknowns can satisfy. For two equal lines it becomes $0 = 0$, which says nothing new.

::: figure fig:mtx-lines {fig=f3-10-lines width=1}
The three cases of two equations in two unknowns. (a) The lines cross, and the system has one answer. (b) The lines are parallel: elimination gives $0 = 1$, and the system has no answer. (c) The two equations give the same line: elimination gives $0 = 0$, and each point of the line is an answer.
:::

In three unknowns, each equation is a plane in space. Three planes can meet at one point, along a line, or nowhere. A circuit of resistors with a battery always has one set of currents, so there a swap, if you need one, always helps. @exr:mtx-planes shows the other cases.

## The solution by computer

A program does the same steps, for any number of unknowns and without getting tired. The function `Solve` of the example `loopcurrents` takes the matrix as a list of rows and the data as a column. It copies them into an augmented matrix `m`, and then it eliminates with partial pivoting and does the back substitution:

```go file=examples/F3/loopcurrents/loopcurrents.go region=solve
for k := 0; k < n; k++ {
    p := k // the row with the largest entry in column k
    for i := k + 1; i < n; i++ {
        if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
            p = i
        }
    }
    if m[p][k] == 0 {
        return nil, ErrSingular
    }
    m[k], m[p] = m[p], m[k]
    for i := k + 1; i < n; i++ { // clear column k below the pivot
        f := m[i][k] / m[k][k]
        for j := k; j <= n; j++ {
            m[i][j] -= f * m[k][j]
        }
    }
}
x := make([]float64, n)
for i := n - 1; i >= 0; i-- { // back substitution, from the last row up
    s := m[i][n]
    for j := i + 1; j < n; j++ {
        s -= m[i][j] * x[j]
    }
    x[i] = s / m[i][i]
}
```

For the five loops of @eq:mtx-opening-system, `Solve` gives the loop currents \qty{3.589}{mA}, \qty{2.459}{mA}, \qty{4.406}{mA}, \qty{4.593}{mA} and \qty{6.409}{mA}. The residual of @eq:mtx-residual is less than $10^{-14}$ in each row, the size of the rounding errors. So now you know what the multimeter should read. The current in each resistor is a loop current or the difference of two. The battery carries $I_5 = \qty{6.41}{mA}$, and $R_8$ carries $I_3 - I_4 = \qty{-0.19}{mA}$. The minus sign says that this current flows from loop 4 into loop 3, against the arrow of loop 3. These are the values in @fig:mtx-opening b. A library such as Gonum for Go does the same work in one call, with more care for large systems.

How long does elimination take? To clear the first column of an $n$ by $n$ matrix, you change about $n^2$ entries. For each later column the block that is left is smaller, and the sum over all columns is about $n^3/3$ multiplications. A system of 1000 unknowns needs about $3 \times 10^8$ of them, less than a second on a laptop. A matrix with many zeros needs far fewer. In a long ladder like that of @fig:mtx-three-loop each row has at most three entries other than zero, and elimination takes about $3n$ steps.

::: check chk:mtx-elimination
1. Solve $x + 2y = 5$, $3x + 4y = 6$ by elimination, and check by putting the answer back.
2. The first pivot of a system is zero. What do you do?
3. Elimination on two equations gives the last row $(0,\ 0 \mid 0)$. How many answers does the system have?
:::
