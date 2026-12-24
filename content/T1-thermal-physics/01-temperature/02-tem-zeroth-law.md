---
title: The zeroth law and temperature
---

@sec:tem-equilibrium gave a test for two bodies: put them in contact through a diathermal wall and see whether their states change. The test compares two bodies at a time. A thermometer needs more than that. It must compare two bodies that never touch, such as the water of a bath today and the water of a bath last year. This section shows what makes such a comparison possible.

## Three bodies

::: experiment xp:tem-three-bodies (Two bodies in equilibrium with a third)
Take three bodies: a beaker of water A, a block of copper B and a small bulb of gas C with a gauge, which will be the thermometer. Put C in contact with A through a diathermal wall and wait until the gauge stops. C is now in equilibrium with A. Take C away, with an adiabatic wall around it so that its reading stays, and put it in contact with B. Suppose that the gauge does not move: C is also in equilibrium with B. Now put A and B in contact with each other through a diathermal wall. The result, in every test of this kind with any bodies, is that A and B do not change: they are in equilibrium with each other [@blundell2010, Chapter 4] [@schroeder2000, Section 1.1]. @fig:tem-zeroth shows the three steps.
:::

::: figure fig:tem-zeroth {fig=t1-01-zeroth width=1}
The zeroth law in three steps. (a) The thermometer C comes to equilibrium with the body A, and its gauge settles. (b) C, with the same reading, touches the body B, and the gauge does not move. (c) A and B touch each other, and neither of them changes.
:::

The result is a fact of experience, not a rule of logic. Nothing in the idea of equilibrium forces it. It was used for two centuries before anyone wrote it down as a law, and when it was written down, the first and the second laws of thermodynamics had their numbers already. Fowler gave it the name zeroth law in the 1930s, because it comes before the other two in logic [@fowler1939].

::: law law:tem-zeroth (The zeroth law of thermodynamics) {evidence=xp:tem-three-bodies}
The **zeroth law** of thermodynamics: if two bodies are each in thermal equilibrium with a third body, then they are in thermal equilibrium with each other.
:::

## A relation that need not hold

To see that the zeroth law says something, compare it with a relation for which the same step fails. Call two bodies "attracted" when they pull on each other with a magnetic force. A magnet attracts an iron nail, and it attracts a second iron nail. The two nails, far from the magnet, do not attract each other. "Attracted to the same third body" does not give "attracted to each other". The relation of attraction is not transitive: the step from "A with C" and "B with C" to "A with B" fails.

Equilibrium is different, and only experiment can tell. The zeroth law says that thermal equilibrium is transitive. It is also symmetric, because if A does not change B, then B does not change A, and each body is in equilibrium with itself. A relation with these three properties is an equivalence relation (math3:A1). It splits all the states of all bodies into classes: two states are in one class when they are in equilibrium with each other, and in two different classes when they are not. Each state belongs to one class and only one.

## Temperature as the label of a class

The classes are what a thermometer measures. Choose one body C as a thermometer, with a gauge that has one reading for each class. C in contact with a body comes to the class of that body, and its reading then names the class. Two bodies that give C the same reading are in one class, so by the zeroth law they are in equilibrium with each other, although they have never touched. That is the comparison that the start of this section asked for.

::: definition def:tem-temperature (Temperature)
The **temperature** of a body in thermal equilibrium is a number that labels its class: two bodies have the same temperature when they are in thermal equilibrium with each other, and different temperatures when they are not.
:::

The definition makes temperature a property of the state of one body, which a thermometer can read without changing it much, provided that the thermometer is small. It does not yet say which number goes with which class, or which of two classes is hotter. Any rule that gives a different number to each class would do. @sec:tem-thermometers shows that the rule comes from a thermometer and a choice, and that different thermometers give different rules. @sec:tem-gas-thermometer finds a rule that does not depend on the thermometer.

## Isotherms

A class of states can be drawn. For a fixed amount of a gas, the state is set by two numbers, the pressure $p$ and the volume $V$. Put the gas in contact with a large bath of water at a fixed reading of a thermometer, and change its volume slowly with a piston. Each state that the gas passes through is in equilibrium with the bath, so all of them are in one class. Drawn on a graph of $p$ against $V$, these states form a curve, an isotherm. For air near room conditions the product $pV$ stays nearly fixed along an isotherm, so the curves are close to hyperbolas, as Boyle found in 1662. Chapter 2 takes up this law.

Any body with two variables has isotherms of its own. A rubber band has a length and a tension. Hang a rubber band in the same bath, and measure the tension needed to hold it at each length. The pairs of tension and length form the isotherm of the band. @fig:tem-isotherms shows the isotherms of a gas and of a rubber band side by side, each one labelled by the reading of one thermometer. The gas on the isotherm with the reading 40 and the band on its isotherm with the reading 40 are in equilibrium with each other, in any state of each, by the zeroth law. Their curves have nothing else in common.

::: figure fig:tem-isotherms {fig=t1-01-isotherms width=1 interactive=tem-isotherms}
Isotherms of two bodies, labelled by the reading of one thermometer. (a) A gas: the pressure against the volume, for the readings 0, 20, 40, 60 and 80. (b) A rubber band: the tension against the length divided by the length with no load, for the same readings. A state on the curve 40 of (a) is in equilibrium with a state on the curve 40 of (b). The rubber band follows a simple model of the tension in rubber; the curves are not measured.
:::

The rubber band shows a surprise that Chapter 11 explains. At a fixed length, the band pulls harder at a higher temperature: its isotherms move up as the reading grows. A steel wire does the opposite. The isotherms of each body have their own shape, and the zeroth law ties them together only through the labels.

::: check chk:tem-zeroth-law
1. Two cups of tea each give a thermometer the reading 61.0. They have never touched. What does the zeroth law tell you about them?
2. Give a relation among people that is symmetric but not transitive.
3. Why must a thermometer be small compared with the body whose temperature it reads?
4. Two isotherms of one gas cross at a point. Why is that impossible?
:::
