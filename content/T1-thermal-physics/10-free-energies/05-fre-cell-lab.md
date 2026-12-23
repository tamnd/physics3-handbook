---
title: "Lab: the energy of an AA cell"
---

Here is a bet for the dinner table. If an AA cell could use all its work to climb straight up, how high would it lift itself? A metre, the height of a house, or the top of a mountain? Write down your guess. One resistor and one day of patience give the answer (@fig:fre-lab-setup).

::: figure fig:fre-lab-setup {fig=t1-10-lab-setup width=0.9}
The kit of @lab:fre-aa-cell, not to scale. The cell sends its current through the resistor. The Arduino reads the voltage at the two ends of the resistor and passes it to the computer.
:::

::: lab lab:fre-aa-cell (The energy of an AA cell) {kind=home kit=maker}
*Goal.* Let a new AA cell run flat through a resistor, and log its voltage. Add up the work that it gives, and compare it with the Gibbs energy of its reaction.

*Kit.* You need one new alkaline AA cell and a holder with two leads. Take a resistor of \qty{10}{Ω} that can bear at least \qty{1}{W}, the Arduino of @lab:tem-jar-zero and a multimeter. The Arduino has to be joined to a computer that stays awake for a day.

*Steps.*

1. Measure the resistance $R$ of the resistor with the multimeter. Measure the voltage of the new cell at rest too.
2. Measure the voltage between the pins 5V and GND of the Arduino. All its readings are fractions of this voltage, and it is often not \qty{5.00}{V}.
3. Join one end of the resistor to GND, and the other to the pin A0. Put two short wires from the ends of the resistor to the board, so that the current of the cell does not run through them.
4. Load a program that reads A0 twenty times in each minute, takes the mean and sends it to the computer with the time.
5. Join the holder to the resistor, with the minus side at GND. Put in the cell, and write down the time.
6. After about half a day pull out one lead of the holder for two minutes and read the voltage of the cell at rest. Then put the lead back.
7. Stop when the voltage under load has come down to \qty{0.80}{V}. Take the cell out.

::: safety
Never join the two ends of a cell with a bare wire. The current is several amperes, and the wire and the cell get hot enough to burn you. Use an alkaline cell for this lab, not a lithium cell or one that can be charged. The resistor gets warm, so lay it on a plate and not on paper. Take the flat cell out at once, because a cell that is run below \qty{0.8}{V} can leak. Bring it to the collection box of a shop.
:::
:::

## Count the joules

At the voltage $V$ the resistor takes the power $V^2/R$. In a short time $\Delta t$ the cell does the work $V^2\,\Delta t/R$, and the charge $V\,\Delta t/R$ goes round. Add these up over the whole run.

*Simulated readings.* The readings below are simulated, not measured. The cell of the simulation holds \qty{2.65}{A.h}, and its inner resistance grows from \qty{0.24}{Ω} to about \qty{2.4}{Ω} as it runs down. The simulation is adjusted to the curves that a maker gives for its own cells [@energizer2026]. The resistor has \qty{10.1}{Ω}, and the pin 5V has \qty{5.02}{V}. The Arduino reads in steps of \qty{4.9}{mV}.

| $t$ (h) | $V$ (V) | work so far (kJ) |
| --- | --- | --- |
| 0 | 1.562 | 0 |
| 4 | 1.383 | 3.03 |
| 8 | 1.268 | 5.54 |
| 12 | 1.147 | 7.62 |
| 16 | 1.028 | 9.31 |
| 20 | 0.905 | 10.65 |
| 22.4 | 0.800 | 11.24 |

Take the first two hours as a sample. The voltage falls from \qty{1.562}{V} to \qty{1.441}{V}, and the power from \qty{0.242}{W} to \qty{0.206}{W}. The mean is \qty{0.224}{W}, and in \qty{7200}{s} this makes \qty{1.61}{kJ}. The computer does the same sum for each minute, and gets \qty{11.24}{kJ} for the whole run (@fig:fre-lab-curves).

::: figure fig:fre-lab-curves {fig=t1-10-lab-curves width=1 interactive=fre-cell}
Simulated readings of @lab:fre-aa-cell. (a) The voltage under load against the time. (b) The same voltage against the charge that has gone round. The area under the curve is the work in the resistor. The dashed curve is the voltage of the cell at rest. The narrow strip below it is the work lost in the cell.
:::

Now the bet. The cell weighs \qty{23}{g} [@energizer2026]. The height is $11\,240/(0.023 \times 9.81) = \qty{49.8}{km}$, more than five times the height of Mount Everest. If you guessed the top of a mountain, you were still far too low. A joule is small, but a cell holds many, and it weighs little.

*How good is the number?* The resistor is known to about \qty{1}{\%}. The voltage is known to about \qty{0.5}{\%}, and it counts twice, since it is squared. Together they give \qty{1.4}{\%}, so we state $W = \qty{11.2(2)}{kJ}$. Another cell from the same pack may differ by more than that.

## Compare with the reaction

The charge that went round is \qty{2.59}{A.h}, or \qty{9340}{C}. Two moles of electrons belong to one mole of zinc, so
$$ n = \frac{\qty{9340}{C}}{2 \times \qty{96485}{C/mol}} = \qty{0.0484}{mol} $$
of zinc has turned into oxide. That is \qty{3.2}{g}, a seventh of the weight of the cell. By @ex:fre-cell-voltage the Gibbs energy of this reaction fell by $0.0484 \times 272.4 = \qty{13.2}{kJ}$.

The resistor got \qty{11.2}{kJ} of it, or \qty{85}{\%}. The other \qty{2}{kJ} became heat in the cell, as in @fig:fre-opening. About half of it is the narrow strip in @fig:fre-lab-curves, the work that the current lost on its way through the cell. The rest is no loss of the current. As the black powder fills with products, the voltage at rest itself comes down, from \qty{1.6}{V} to about \qty{1.0}{V}. Its mean is \qty{1.30}{V}, less than the \qty{1.41}{V} of the pure solids in the table.

You saw the strip in step 6. After twelve hours the cell gave \qty{1.147}{V} under load. With the lead pulled out, the voltage rose to \qty{1.26}{V} within two minutes. At that moment about nine tenths of the work reached the resistor, and one tenth was lost.

Would a slower run give more? Yes. With a larger resistor the current is smaller, and less is lost inside. In @fig:fre-lab-curves the strip gets narrower. If the current goes to zero, the whole area under the dashed curve is yours, but you must wait forever for it. This is the rule of the whole chapter. The Gibbs energy sets a limit, and the price of coming close to it is time.

::: check chk:fre-cell-lab
1. Why do two extra wires lead from the resistor to the Arduino? What would go wrong if the thin leads of the holder were measured too?
2. The pin 5V has only \qty{4.75}{V}, but your program takes it as \qty{5.00}{V}. By how much is the work wrong, and in which direction?
3. In the third hour the mean voltage is \qty{1.426}{V}. How much work does the resistor of \qty{10.1}{Ω} get in that hour?
4. Electricity from the wall costs about 30 cents for a kilowatt-hour, and a cell costs about 50 cents. What does a kilowatt-hour from AA cells cost?
:::
