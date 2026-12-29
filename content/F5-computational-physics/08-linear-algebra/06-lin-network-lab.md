---
title: "Lab: a network of resistors"
---

A circuit simulator such as SPICE does for a whole chip what @sec:ckt-node-voltages does by hand for a few resistors. It writes one balance of current for each node, collects the balances into a matrix of conductances, and solves. The solve itself is good to about 16 digits. So when a prediction and a voltmeter disagree, the fault lies in the numbers that went in, or in what the model leaves out. This lab builds a network of six resistors on a breadboard, predicts the voltages of its three free nodes, and measures them. Before anything is built, the program works out how large each difference should be, cause by cause. The readings are then checked against that list.

::: lab lab:lin-resistor-network (A network of resistors) {kind=home kit=maker}
*Goal.* Build the network of @fig:lin-lab (a). Predict the voltages of the nodes b, c and d and the current in the branch d-g by solving a linear system. Measure them, and explain each difference by a cause found before the measurement.

*Kit.* Two AA cells in a holder with leads, about 3 V. Six resistors of 0.25 W, of 5 % or 1 % tolerance. Two are of 1.0 kΩ, and one each of 2.2 kΩ, 4.7 kΩ, 3.3 kΩ and 1.5 kΩ. A breadboard and jumper wires. The digital multimeter of the maker kit. A meter of 6000 counts reads 3 V to 1 mV and 5 kΩ to 1 Ω, as this lab assumes. The manual of the meter, for the resistance of its mA range. A computer with Go, to run the tests of the handbook.

*Steps.*

1. Measure each resistor out of the circuit, on the range of the meter that holds all six, here 6 kΩ. Lay the resistor on the table, or hold it by its body. Fingers across both leads add a path in parallel. Write each reading to the last count.
2. Build the network on the breadboard as in @fig:lin-lab (a), with the battery not yet joined. Put a short jumper wire between the lower end of the resistor d-g and the wire g. The ammeter will take its place in step 5.
3. Join the battery. Put the black probe on g and set the meter to the range of 6 V. Read the voltage of a, at the + lead of the holder, and then the voltages of b, c and d.
4. Read the voltage of a again. If it has changed by more than a count, note both readings and use their mean.
5. Set the meter to its range of 6 mA, with the red lead in the socket for mA. Take out the jumper wire of step 2 and put the meter in its place. Read the current. Then put the jumper wire back, and move the red lead back to the socket for volts.
6. Find the resistance of the mA range in the manual of the meter. If the manual does not give it, set the meter to mA, with its probes in the sockets for mA. Then measure across its probes with a second meter on its range for ohms.
7. Take out the battery. Run `TestMyNetwork` with your readings, as below.

::: safety
Two AA cells cannot hurt you through the skin, but they can drive a large current through a short. Never touch the two leads of the holder together. Never put the meter on its range for current across the battery or across a resistor. An ammeter is a small resistance, so it shorts the cells, and its fuse blows. Before each reading of a voltage, check that the red lead is in the socket for volts.
:::
:::

## The equations of the network

Kirchhoff's rule says that the currents that leave a node add up to zero (@sec:cur-circuits). Take the wire g as the ground, at 0 V. The battery fixes the voltage $V_a$ of node a. The three voltages $V_b$, $V_c$ and $V_d$ are the unknowns. Write $G = 1/R$ for the conductance of each resistor. At node b, the current to a is $G_{ab}(V_b - V_a)$, the current to c is $G_{bc}(V_b - V_c)$, and the current to d is $G_{bd}(V_b - V_d)$. Their sum is zero. Move the known term $G_{ab}V_a$ to the right side, and do the same at c and d:

$$ \begin{pmatrix} G_{ab} + G_{bc} + G_{bd} & -G_{bc} & -G_{bd} \\ -G_{bc} & G_{ac} + G_{bc} + G_{cd} & -G_{cd} \\ -G_{bd} & -G_{cd} & G_{bd} + G_{cd} + G_{dg} \end{pmatrix} \begin{pmatrix} V_b \\ V_c \\ V_d \end{pmatrix} = \begin{pmatrix} G_{ab}V_a \\ G_{ac}V_a \\ 0 \end{pmatrix} . $$ {#eq:lin-network}

This is the matrix of @sec:ckt-node-voltages. It is the matrix of the grid of @fig:lin-opening on a small scale, with g in the place of bus 1. It is symmetric. In each row, the diagonal entry is larger than the sum of the sizes of the others. Each row holds a conductance to a or to g that appears nowhere else. A matrix with this property is not singular, and elimination needs no row swaps on it. The test file builds the matrix and solves it with `Solve` of @sec:lin-elimination:

```go file=examples/F5/linsolve/lab_test.go region=labsolve
// network gives the three balances of current at b, c and d, as a matrix of conductances and a right side, for the
// resistances r (ohms) and the voltage va of node a. A meter of input resistance rm on node k (0, 1, 2 for b, c, d)
// adds a path to the ground there; pass k = -1 for none. The burden rs of an ammeter in series with the resistor
// d-g adds to it.
func network(r []float64, va float64, k int, rm, rs float64) ([][]float64, []float64) {
    g := make([]float64, 6)
    for i := range g {
        g[i] = 1 / r[i]
    }
    g[5] = 1 / (r[5] + rs)
    a := [][]float64{
        {g[0] + g[2] + g[3], -g[2], -g[3]},
        {-g[2], g[1] + g[2] + g[4], -g[4]},
        {-g[3], -g[4], g[3] + g[4] + g[5]},
    }
    if k >= 0 {
        a[k][k] += 1 / rm
    }
    return a, []float64{g[0] * va, g[1] * va, 0}
}

// nodeVoltages solves the balances for the voltages of b, c and d.
func nodeVoltages(r []float64, va float64, k int, rm, rs float64) []float64 {
    v, _ := Solve(network(r, va, k, rm, rs))
    return v
}
```

The two extra arguments let the program model the meters. A voltmeter of input resistance $R_\mathrm{m}$ on node k adds the conductance $1/R_\mathrm{m}$ to the diagonal entry of that node. An ammeter in series with the resistor d-g adds its resistance, its *burden resistance*, to that resistor.

## The differences, worked out before the design is fixed

`Example_labDesign` runs the model with the nominal resistances and $V_a = 3.1$ V. It predicts $V_b = 2.538$ V, $V_c = 1.993$ V and $V_d = 1.065$ V. Then it changes one cause at a time and records how far each voltage moves.

*The solve.* The condition number of the matrix is $\kappa_\infty = 4.5$. By @sec:lin-condition, the solve itself loses less than one of the 16 digits. Its error is far below a microvolt. Any difference that the lab finds is not the solver's.

*The tolerance of the resistors.* A resistor of 5 % may lie anywhere within 5 % of its value. The program tries every combination of the six at +5 % or -5 %, 64 in all. The worst moves $V_b$, $V_c$ and $V_d$ by 53, 76 and 71 mV. That is more than fifty counts of the meter. So the prediction from the colour code is not good enough, and step 1 measures each resistor. A reading to 1 Ω is 0.1 % of 1 kΩ. The worst case of 0.1 % in every resistor moves the voltages by 1.0, 1.5 and 1.4 mV, about one count. The bound of @sec:lin-condition is met too. A relative change in the conductances can move the voltages by up to about $\kappa$ times as much. The worst case of 5 % moves $V_d$ by 6.7 %, less than $4.5 \times 5\,\% = 22\,\%$.

*The meter on the ohm range.* The percent part of a meter's accuracy is mostly a scale factor. It is the same for every reading on a range (@sec:ckt-multimeter). The voltages of @eq:lin-network depend only on the ratios of the resistances. A factor common to all six cancels.

*The meter on a node.* A voltmeter of 10 MΩ draws a little current from the node it reads. It lowers $V_b$, $V_c$ and $V_d$ by 0.18, 0.19 and 0.07 mV, less than a count. That is why the resistors lie between 1 and 10 kΩ. The loading error grows in proportion to them. Resistors a hundred times larger would give a loading error near 18 mV, as large as the differences this lab looks for.

*The battery.* The cells give the network 1.07 mA. Across an internal resistance of 0.3 Ω, the voltage sags by 0.32 mV under this load. The lab reads $V_a$ with the network joined, so the sag is in the reading, and it does no harm. Steps 3 and 4 also catch a slow drift of the cells. Smaller resistors would draw more current. At 100 Ω the cells give about 10 mA, and the contacts of the breadboard start to count.

*The meter on the volt range.* Every voltage is read on the same range of 6 V. The prediction is proportional to the reading of $V_a$. A scale error of the range then changes the prediction and the reading by the same factor, and it cancels.

*The ammeter.* The current in d-g is 1.065 mA without the ammeter. A burden of 10 Ω lowers it to 1.061 mA, by 0.3 %, four counts on the range of 6 mA. So the prediction must include the burden. Here the scale errors do not cancel. The prediction is $V_d/R_{dg}$, from the volt range and the ohm range, and the reading comes from the mA range. The comparison of the current tests the three ranges of the meter against one another, not the solver.

So the plan is fixed before the network is built. With the nominal resistances, the voltages may differ from the readings by tens of millivolts. With the measured resistances, they should agree within about 1.5 mV for the resistances, plus a count or two for the two voltage readings. The current should agree within the scale errors of three ranges, once the burden is included.

## The record

*Simulated readings.* The numbers in this section are simulated readings, not a measurement. `Example_labSimulate` makes them from a model. It draws the true resistances within 5 % of the nominal ones. Two cells of 1.56 V, each with an internal resistance of 0.15 Ω, make the battery. The meter has 6000 counts and a scale error on each range. Its input resistance is 10 MΩ, and its burden on the range of 6 mA is 10 Ω. Each reading is rounded to the last count. Make your own run, and use your own numbers.

The six resistances read 992, 2165, 4810, 3227, 1483 and 999 Ω, in the order a-b, a-c, b-c, b-d, c-d and d-g. All lie within 5 % of their nominal values. The largest change is the 4.7 kΩ resistor, 2.3 % high. With the network joined, $V_a$ reads 3.124 V. The ammeter in d-g reads 1.078 mA. `Example_lab` solves @eq:lin-network with $V_a = 3.124$ V, once for the nominal and once for the measured resistances:

| node | measured (V) | nominal R (V) | difference (mV) | measured R (V) | difference (mV) |
| --- | --- | --- | --- | --- | --- |
| b | 2.558 | 2.558 | -0.5 | 2.558 | +0.0 |
| c | 2.012 | 2.009 | -3.2 | 2.012 | +0.5 |
| d | 1.082 | 1.073 | -8.6 | 1.083 | +0.9 |

: The simulated readings of the three node voltages, and the predictions of @eq:lin-network from the nominal and from the measured resistances. Each difference is the prediction minus the reading, from `Example_lab`. {#tbl:lin-lab}

::: figure fig:lin-lab {fig=f5-08-lab width=1}
The lab of a network of resistors, with simulated readings. (a) The circuit. A battery joins the ground g to the node a, and six resistors join the nodes a, b, c, d and g. An ammeter is in series with the resistor d-g. The values are in kΩ. Each voltage is read between its node and g. (b) The prediction minus the simulated reading of each node voltage, in mV. Hollow circles use the nominal resistances, dots the measured ones. The grey bars are the worst cases for resistances read to 0.1 %. The worst cases for resistors of 5 %, from 53 to 76 mV, lie far off the scale.
:::

With the nominal resistances, the largest difference is 8.6 mV at node d (@fig:lin-lab (b)). That is about 8 times smaller than the worst case of 71 mV there. The six resistors happen to be off in directions that partly cancel. With the measured resistances, the differences shrink to 0.0, 0.5 and 0.9 mV. Each lies inside the band of 1.0, 1.5 and 1.4 mV for resistances read to 0.1 %. They are also within the last counts of the readings: a count of 1 mV in $V_a$ and in each node voltage. The model of the network accounts for every difference down to the resolution of the meter.

The current tells the second story. Without the burden, the model predicts 1.084 mA, 6 µA above the reading of 1.078 mA. With the burden of 10 Ω, it predicts 1.080 mA. The burden accounts for two thirds of the difference. The rest, 2 µA or 0.2 %, is the meter. The model that made the readings reads resistances 0.3 % low, voltages 0.15 % high and currents 0.2 % high. The prediction $V_d/R_{dg}$ is then about 0.45 % high and the reading 0.2 % high. The 0.25 % between them is 2.7 µA, as found within the last count. A real meter does not tell you its scale errors. Its data sheet only bounds them, and the difference of the current should lie within the sum of the three bounds.

## Your own network

Open a terminal in the folder `examples` of the handbook. For the simulated readings above, run `NET_R="992 2165 4810 3227 1483 999" NET_V="3.124 2.558 2.012 1.082" NET_I=1.078 NET_RS=10 go test ./F5/linsolve -run TestMyNetwork -v`, and put your own readings in their place. `NET_R` holds the six resistances in ohms, in the order a-b, a-c, b-c, b-d, c-d and d-g. `NET_V` holds $V_a$, $V_b$, $V_c$ and $V_d$ in volts. `NET_I` is the current in mA and `NET_RS` the burden resistance in ohms. On Windows, give the four values with `set` first. With the simulated readings, the test prints the rows of @tbl:lin-lab and the three currents.

Your own differences will differ from these. If a difference with the measured resistances is larger than about 2 mV, the design list points to the cause. A resistor may have been read with fingers on its leads. A contact of the breadboard may be loose, which a reading across it shows. The cells may have drifted between steps 3 and 4. A meter of 2000 counts reads 3 V only to 10 mV. It still shows the tens of millivolts that the tolerance may cause, but not the differences with the measured resistances.
