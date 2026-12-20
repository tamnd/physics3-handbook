---
title: "Lab: the field of a coil and $\\mu_0$"
---

This lab tests two results of the chapter with a home-made coil. In the first part, the [magnetometer]{.idx sub="of a phone"} of a phone measures the field on the axis of the coil, and you compare it with @eq:bsv-loop-axis. In the second part, two equal coils on a kitchen scale pull on each other, and the force gives $\mu_0$ in the way of the old definition of the ampere in @sec:bsv-parallel-wires. @fig:bsv-lab-setup shows the two set-ups.

::: figure fig:bsv-lab-setup {fig=e1-08-lab-setup width=1}
(a) The field on the axis. The coil stands on its edge in a slot of cardboard, with its axis horizontal. The phone lies flat on a stack of books, with its magnetometer on the axis of the coil, and slides along a ruler. (b) The coil balance. The lower coil lies on an upside down plastic cup on the scale. The upper coil is taped under a ruler that rests on two stacks of books, with the planes of the two coils at the distance $d$. The same current goes through both coils.
:::

::: lab lab:bsv-coil-field (The field on the axis of a coil) {kind=home kit=phone}
*Kit.* A phone with [phyphox]{.idx}. About \qty{15}{m} of [enamelled copper wire]{.idx}, \qty{0.3}{mm} across, and a glass jar about \qty{9}{cm} across. Two AA cells in a holder, a power resistor of \qty{1.5}{\ohm} and at least \qty{5}{W}, a switch or a clip lead, and the multimeter. Tape, fine sandpaper, a ruler, a stack of books and a piece of cardboard.

*Steps.*

1. Wind 50 turns on the jar in a narrow band: five layers of ten turns, so that the band is about \qty{3}{mm} wide and \qty{2}{mm} thick. Tape the turns together at four places and slide the coil off the jar. Measure the diameter of the coil to the middle of the band, at three places, and take the mean. Half of it is $R$. Sand the enamel off the last \qty{1}{cm} of each end.
2. Connect the cells, the resistor, the switch, the multimeter on its \qty{10}{A} range and the coil in series. Twist the two leads of the coil together, so that their fields cancel.
3. Find the magnetometer in your phone: open "Magnetometer" in phyphox and move a steel screw over the back of the phone. The reading changes most where the sensor is. Mark this place on the case with tape.
4. Stand the coil on its edge in a slot cut in the cardboard. Put the phone flat on the books, with its long side along the axis of the coil and the mark on the axis. Make the stack of books so high that the middle of the phone is at the height of the centre of the coil. The end of the phone can go into the coil. Tape the ruler to the books along the axis, with its zero in the plane of the coil.
5. Put the mark at $z = 0$. Switch on, wait two seconds and read the component of the field along the axis, the mean over two seconds. Then swap the two leads at the cells and read again. Switch off. Half the difference of the two readings is the field of the coil: the field of the Earth and the offset of the phone do not change sign, so they cancel.
6. Repeat step 5 at $z = 1, 2, \dots, 12$ cm. Read the current at the start and at the end.
7. Optional, the field of a wire. Lay one straight metre of the wire on the table, far from the coil and the cells, and put the phone flat beside it. Read the field in the same way at the distances $r = 1, 2, 3, 4$ and \qty{5}{cm} from the wire to the mark.

::: safety
The coil gets warm: switch on only for a reading, and switch off between readings. Never connect the coil to the cells without the resistor. Do not use a lithium cell or a power bank. Keep the wire ends away from eyes when you cut them.
:::
:::

## The analysis of the field on the axis

By @eq:bsv-loop-axis, with $N$ turns,
$$ B(z) = \frac{B_0}{\left(1 + z^2/R^2\right)^{3/2}}, \qquad B_0 = \frac{\mu_0 N I}{2R} . $$ {#eq:bsv-lab-axis}
Compute $u = (1 + z^2/R^2)^{-3/2}$ for each $z$, and plot $B$ against $u$. If the law holds, the points lie on a straight line through the origin, and its slope is $B_0$. Then
$$ \mu_0 = \frac{2 R B_0}{N I} . $$ {#eq:bsv-lab-mu0}

*A sample record.* The numbers of this lab come from a simulated run, computed from @eq:bsv-lab-axis with random errors. They are not a measurement. Make your own runs and use your own numbers.

In the simulated run, $R = \qty{4.50}{cm}$, $N = 50$ and $I = \qty{0.600}{A}$, so the prediction is $B_0 = \qty{419}{\mu T}$. Each reading has a random error of \qty{1}{\mu T}, and each position an error of \qty{1}{mm}. @fig:bsv-lab-field (a) shows the readings with the curve of @eq:bsv-lab-axis. The straight line through the origin in (b) has the slope $B_0 = \qty{417.6}{\mu T}$, with a standard error of \qty{2.2}{\mu T}. By @eq:bsv-lab-mu0,
$$ \mu_0 = \frac{2 \times \qty{0.0450}{m} \times \qty{417.6e-6}{T}}{50 \times \qty{0.600}{A}} = \qty{1.253e-6}{T.m/A} . $$

::: figure fig:bsv-lab-field {fig=e1-08-lab-field width=1}
A simulated run of the lab, not a measurement. (a) The field on the axis of the coil against $z$, with the prediction of @eq:bsv-lab-axis for $R = \qty{4.50}{cm}$, $N = 50$ and $I = \qty{0.600}{A}$. (b) The same readings against $u = (1 + z^2/R^2)^{-3/2}$, with the straight line through the origin that fits them best. Its slope is $B_0$.
:::

## The uncertainty of $\mu_0$

The slope has a standard error of 0.5 percent. Two other errors are larger. The radius $R$ is known to about \qty{0.5}{mm}, because the turns lie in a band and not on one circle: that is 1.1 percent. The multimeter reads the current to about 1 percent. These three add in squares to 1.6 percent, so the simulated run gives $\mu_0 = (1.25 \pm 0.02) \times 10^{-6}$ T m/A. The value of [CODATA]{.idx} 2022 is $1.25663706127 \times 10^{-6}$ T m/A, inside this range.

The places where the readings scatter most tell you which error matters. Near $z = R/2$ the field falls fastest, by about \qty{8}{\mu T} for each millimetre, so an error of \qty{1}{mm} in the position of the sensor gives a large error there and a small one at the centre and far away. If your points scatter most near $z = R/2$, the position of the mark is the problem. If all your points lie a few percent above or below the curve, look at $R$ and $I$.

For the optional step 7, plot $B$ against $1/r$. By @eq:bsv-wire the points lie on a line through the origin with the slope $\mu_0 I/(2\pi)$. With \qty{0.6}{A}, the field is \qty{6}{\mu T} at \qty{2}{cm}, about a tenth of the field of the Earth, so the reversal of the current in step 5 is needed here even more.

::: lab lab:bsv-coil-balance (Two coils on a kitchen scale) {kind=home kit=kitchen}
*Kit.* Two coils of 50 turns, wound as in the first part on the same jar. The kitchen scale that reads to \qty{0.01}{g}. Four AA cells in a holder with a tap after each cell, the power resistor, the multimeter, a plastic cup, a ruler, two stacks of books, tape and a few coins.

*Steps.*

1. Tape the lower coil flat on the bottom of the cup, and put the cup upside down on the scale. The cup keeps the coil \qty{10}{cm} above the scale.
2. Tape the upper coil under the middle of the ruler, and rest the ends of the ruler on the two stacks of books, so that the two coils are on one axis. Adjust the stacks with paper until the planes of the two coils are \qty{10}{mm} apart. Check the gap with a stack of coins of known height, and then take the coins out.
3. Connect the two coils, the resistor, the multimeter and the cells in series. Let the leads of the lower coil hang in a loose loop, so that they do not pull on the cup.
4. Set the scale to zero with the current off. Use one cell. Switch on, read the scale and the current, and switch off. Swap the two leads of the upper coil only, switch on and read again. In one of the two readings the coils attract and the scale shows less; in the other they repel and the scale shows more.
5. Repeat step 4 with two, three and four cells. Set the scale to zero again before each pair of readings.

::: safety
The coils get warm: switch on only for a reading. Never connect the cells without the resistor. Do not use a lithium cell or a power bank.
:::
:::

## The analysis of the coil balance

Let $m_r$ and $m_a$ be the two readings of the scale, in kilograms, with $m_a$ negative. The force between the coils is $F = (m_r - m_a) g/2$: taking half the difference removes the pull of the leads and any drift of the scale. When the gap is small, each turn sees the other coil as a straight wire, and @eq:bsv-parallel-force gives the force between two wires of length $2\pi R$ with the currents $NI$:
$$ F = \eta\,\frac{\mu_0 N^2 I^2 R}{d} , $$ {#eq:bsv-lab-balance}
where $\eta$ is a correction for the curvature of the turns. For $d = \qty{10}{mm}$ and $R = \qty{4.5}{cm}$, the exact force between two circles gives $\eta = 0.949$ (see the notes). Plot $F$ against $I^2$. The points lie on a line through the origin with the slope $k = \eta\mu_0 N^2 R/d$, so $\mu_0 = k d/(\eta N^2 R)$.

In the simulated run, the currents are \qty{0.178}{A}, \qty{0.350}{A}, \qty{0.515}{A} and \qty{0.670}{A}, and with four cells the two readings are \qty{-0.62}{g} and \qty{0.62}{g}. @fig:bsv-lab-balance shows the four forces against $I^2$. The slope is $k = \qty{13.47e-3}{N/A^2}$ with a standard error of 0.6 percent, so
$$ \mu_0 = \frac{\qty{13.47e-3}{N/A^2} \times \qty{0.010}{m}}{0.949 \times 50^2 \times \qty{0.045}{m}} = \qty{1.262e-6}{T.m/A} . $$

::: figure fig:bsv-lab-balance {fig=e1-08-lab-balance width=0.7}
A simulated run of the coil balance, not a measurement. The force between the coils against the square of the current, for one to four cells, with the line through the origin that fits best. The error bars come from the reading of the scale, \qty{0.01}{g}.
:::

Here the gap is the largest error. A gap of $\qty{10}{mm}$ known to $\qty{0.3}{mm}$ gives 3 percent in $\mu_0$, because $F$ is inversely proportional to $d$. The radius adds 1 percent and the current 2 percent (it enters as $I^2$). The turns lie in a band and not on one circle, and this changes the force by about 1 percent. So the simulated run gives $\mu_0 = (1.26 \pm 0.05) \times 10^{-6}$ T m/A. To check the $1/d$ law, repeat the run at $d = 15$ and \qty{20}{mm}; there $\eta$ is 0.904 and 0.851. Keep your two values of $\mu_0$: the last chapter of the book combines $\mu_0$ with $\varepsilon_0$ from the capacitor lab of Chapter 5 to compute the speed of light.

::: check chk:bsv-coil-lab
1. Why does half the difference of two readings, with the current one way and then the other, remove the field of the Earth?
2. In the simulated run of the first part, the slope $B_0$ is 0.3 percent below the prediction. Is this a sign of an error in the law?
3. In the coil balance, why is it better to measure the gap at \qty{10}{mm} than at \qty{2}{mm}, although the force is five times larger at \qty{2}{mm}?
:::
