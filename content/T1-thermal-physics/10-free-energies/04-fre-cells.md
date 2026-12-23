---
title: Cells and reactions
---

A shop sells alkaline cells in four sizes. The largest is a heavy lump, and the smallest weighs no more than a pen cap. Each one has the same number on its label, \qty{1.5}{V}. The big cell runs a lamp for a week and the small one for an evening, but the big one does not push any harder. Why does the amount of zinc not matter, and who decided on 1.5 and not on 15?

## Two halves and a wire

Mix grains of zinc and manganese dioxide in a closed pot. The electrons go straight from one grain to the next, and all you get is heat. A cell keeps the two apart (@fig:fre-halves). At its negative end each atom of zinc gives up two electrons. At its positive end the manganese dioxide wants electrons. Between them lies a thin wet sheet, which lets ions pass but no electrons. So the electrons must take the long way, out through the wire and the lamp. Cut the wire, and the reaction stops.

::: figure fig:fre-halves {fig=t1-10-halves width=0.8}
A cell keeps the two halves of its reaction apart. The electrons go through the wire and do work in the lamp. Inside, ions carry the charge through the wet sheet and close the circuit.
:::

How much work do the electrons do on their way? A charge $q$ that moves through the voltage $\mathcal{E}$ does the work $q\mathcal{E}$. One mole of electrons has the charge
$$ F_\mathrm{c} = N_\mathrm{A}e = \qty{96485}{C/mol} . $$ {#eq:fre-faraday}
This is the Faraday constant. It is written with an index here, since $F$ is taken. If $z$ moles of electrons go round for one mole of the reaction, the electrical work is $zF_\mathrm{c}\mathcal{E}$.

This work is useful work, done at the temperature and the pressure of the room. By @eq:fre-work-g it is at most $-\Delta G$. The cell reaches the limit if no entropy is made, that is, if the current is as good as zero. So the voltage of a cell at rest is fixed by its reaction:
$$ \Delta G = -zF_\mathrm{c}\mathcal{E} . $$ {#eq:fre-cell}
This voltage at rest is called the electromotive force of the cell, or emf for short.

Now the shop makes sense. Twice as much zinc gives twice the Gibbs energy, and it also sends twice as many electrons around. A volt is a joule for each coulomb, and the ratio stays the same. The substances set the voltage, and the size sets how long it lasts.

::: example ex:fre-cell-voltage (The voltage of an alkaline cell)
The reaction in an alkaline cell is close to
$$ \mathrm{Zn + 2\,MnO_2 \to ZnO + Mn_2O_3} , \qquad z = 2 . $$
The table gives the enthalpy, counted from the elements, and the entropy of one mole of each solid at \qty{298.15}{K} [@robie1995]. Find the voltage.

| | $\mathrm{Zn}$ | $\mathrm{MnO_2}$ | $\mathrm{ZnO}$ | $\mathrm{Mn_2O_3}$ |
| --- | --- | --- | --- | --- |
| $H$ (kJ/mol) | 0 | −520.0 | −350.5 | −959.0 |
| $S$ (J/(mol K)) | 41.63 | 52.8 | 43.2 | 113.7 |

*Estimate.* The label says \qty{1.5}{V}.

*Solve.* Take the products less what was there at the start. The enthalpy changes by $-350.5 - 959.0 + 2 \times 520.0 = \qty{-269.5}{kJ/mol}$. The entropy changes by $43.2 + 113.7 - 41.63 - 2 \times 52.8 = \qty{9.7}{J/(mol.K)}$, so $T\,\Delta S = \qty{2.9}{kJ/mol}$. Then $\Delta G = -269.5 - 2.9 = \qty{-272.4}{kJ/mol}$, and
$$ \mathcal{E} = \frac{\qty{272400}{J/mol}}{2 \times \qty{96485}{C/mol}} = \qty{1.41}{V} . $$

*Check.* A joule divided by a coulomb is a volt. A new cell shows up to \qty{1.6}{V}. The table holds the hard black mineral, and the factory uses a powder with other crystals, which has more Gibbs energy to give. A table of energies made in a laboratory for rocks comes within an eighth of the label on a battery.
:::

## The heat of a cell

In a closed pot the reaction gives out the heat $-\Delta H$, and no electrical work. In a cell that works slowly, $-\Delta G$ goes out through the wire. What is left is the difference between the two. From $\Delta G = \Delta H - T\,\Delta S$ the cell takes in the heat $T\,\Delta S$ from the room.

For zinc and manganese dioxide this is \qty{2.9}{kJ} for each mole, and it goes *in*. An ideal alkaline cell gives slightly more work than the heat of its reaction, and the room adds the rest. This is the case that puzzled the chemists before Helmholtz. Most reactions go the other way, like the two on the right in @fig:fre-budget. Their entropy falls, so a part of $-\Delta H$ must leave as heat.

::: figure fig:fre-budget {fig=t1-10-budget width=1}
What three reactions can give, for one mole at \qty{298.15}{K}. The left bar of each pair is the heat in a closed pot, $-\Delta H$. The right bar is the most electrical work, $-\Delta G$. The number above each pair is the heat that the ideal cell takes in from the room. A minus sign means that the heat goes out.
:::

The cell in your torch does not get cool, though. It gets a little warm. A real current has to push its way through the pastes and the wet sheet, and this makes entropy. The lamp then gets less than $-\Delta G$, and the lost work heats the cell from inside. We measure it in the next section.

The entropy of a reaction can be read in another way too, without catching any heat. By @eq:fre-dg the slope of each $G$ against $T$ is $-S$, so the slope of $\Delta G$ is $-\Delta S$. Put $-zF_\mathrm{c}\mathcal{E}$ in place of $\Delta G$, and at a fixed pressure
$$ \frac{\mathrm{d}\mathcal{E}}{\mathrm{d}T} = \frac{\Delta S}{zF_\mathrm{c}} . $$ {#eq:fre-cell-slope}
Warm a cell at rest by a few degrees and watch the last digits of a good voltmeter. The voltage tells you $\Delta G$, and its slope tells you $\Delta S$. The sum $\Delta G + T\,\Delta S$ is the heat of the reaction, found without a flame.

## A fuel cell or an engine

A bus stops, and from its tail pipe drips clean water. It runs on hydrogen. One way to do this is to burn the hydrogen in an engine. The other is a fuel cell, which gives the electrons a wire (@fig:fre-fuel-cell). Hydrogen comes in on one side, and oxygen from the air on the other. A thin plastic film between them lets only protons through. Which way gives more work from a kilogram of hydrogen?

::: figure fig:fre-fuel-cell {fig=t1-10-fuel-cell width=0.85}
A hydrogen fuel cell. The hydrogen leaves its electrons in the left plate, and its protons go through the film. The electrons go round through the motor. On the right both meet oxygen and form water.
:::

::: example ex:fre-fuel-cell (The limit of a hydrogen fuel cell)
The reaction $\mathrm{H_2 + \tfrac12\,O_2 \to H_2O}$ sends $z = 2$ electrons round for each molecule of water. For one mole of liquid water at \qty{298.15}{K} and \qty{1}{bar}, $\Delta H = \qty{-285.8}{kJ/mol}$ and $\Delta S = \qty{-163.3}{J/(mol.K)}$ [@cox1989]. Find the voltage, and the largest share of the heat of the reaction that can become work.

*Solve.* A gas and a half turns into a liquid, so the entropy falls, and $T\,\Delta S = 298.15 \times (-163.3) = \qty{-48.7}{kJ/mol}$. Then $\Delta G = -285.8 + 48.7 = \qty{-237.1}{kJ/mol}$. The voltage is $237\,100/(2 \times 96\,485) = \qty{1.23}{V}$, and the share is
$$ \frac{\Delta G}{\Delta H} = \frac{237.1}{285.8} = 0.830 . $$

*Check.* The room must get \qty{48.7}{kJ} for each mole, to pay for the lost entropy of the gases. That is \qty{17}{\%}, and $83 + 17 = 100$.
:::

The engine goes another way. First it turns the reaction into heat. Then it turns the heat into work, and from a hot body at $T_\mathrm{h}$ it gets at most the share $1 - T_0/T_\mathrm{h}$. With steam at \qty{820}{K} that is 0.64 (@fig:fre-engine). To come up to the fuel cell it would need a hot body at \qty{1750}{K}, hotter than steel can bear.

::: figure fig:fre-engine {fig=t1-10-engine width=0.85}
The largest share of the heat of a reaction that can become work. The curve is the limit of Carnot for an engine whose hot body has the temperature $T_\mathrm{h}$, in a room at \qty{298.15}{K}. The level line is the limit of a hydrogen fuel cell in the same room.
:::

Does the fuel cell break the second law? No. The limit of Carnot holds for an engine that takes *heat* from a hot body. In a fuel cell nothing is hot, and the energy goes from the molecules to the electrons without a stop as heat. It has a limit of its own, and that is $-\Delta G$. A flame has the same $-\Delta G$ to start with. It makes entropy as it burns, and so it gives away a part before the engine has even begun.

A real fuel cell falls short of its limit too. If a cell gives \qty{0.70}{V} while the bus climbs a hill, the share is $0.70/1.48 = 0.47$. Here \qty{1.48}{V} is what the cell would show if all of $-\Delta H$ became work.

::: check chk:fre-cells
1. A cell gives \qty{2.0}{A.h} at \qty{1.2}{V}. How much work is that?
2. Two cells in a row give \qty{3}{V}, and two side by side give \qty{1.5}{V}. How many reactions does each electron pass on its way round in each case?
3. Write the reaction of the fuel cell for two moles, $\mathrm{2\,H_2 + O_2 \to 2\,H_2O}$. What are $\Delta G$, $z$ and $\mathcal{E}$ now?
4. The voltage of a cell at rest falls as it gets warmer. Does this cell give heat to the room or take heat from it, when it works slowly?
5. What is $\Delta G$ for the reaction in a cell that is completely flat?
:::
