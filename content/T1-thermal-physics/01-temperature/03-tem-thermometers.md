---
title: Thermometers and their scales
---

The zeroth law says that a thermometer can label the classes of equilibrium. To build one, you need a body with a property that changes from class to class, and a rule that turns the property into a number. This section builds such rules and finds that they disagree.

## A property that changes with temperature

::: definition def:tem-thermometric-property (Thermometric property)
A **thermometric property** is a property $X$ of a body that has one value for each temperature in a range, and that changes in the same direction as the body passes from colder to hotter states.
:::

Many properties will do (@fig:tem-thermometers). The length of a column of mercury or of coloured alcohol in a thin glass tube grows as the liquid warms. The electrical resistance of a platinum wire grows by about 0.4 % for each degree. The voltage between the two ends of a pair of wires of different metals, joined at the hot end, grows with the difference of temperature between the joint and the free ends: this is a thermocouple. The resistance of a thermistor, a bead of metal oxide, falls by about 4 % for each degree. The pressure of a gas held at a fixed volume grows as the gas warms. Each property has a range: mercury freezes at \qty{-39}{°C}, and a thermistor is useful from about \qty{-50}{°C} to \qty{150}{°C}.

::: figure fig:tem-thermometers {fig=t1-01-thermometers width=1}
Four thermometers and their thermometric properties. (a) A liquid in glass: the length of the column. (b) A platinum resistance sensor: the resistance of a coil of platinum wire. (c) A thermocouple of type K: the voltage between the free ends of a chromel wire and an alumel wire joined at the hot end. (d) A thermistor: the resistance of a bead of metal oxide.
:::

## Two fixed points

A property is not yet a temperature: you need numbers. The makers of the first good thermometers chose bodies that are easy to make again with the same state, and gave them fixed numbers. Daniel Fahrenheit, a maker of instruments in Amsterdam, set 0 at a mix of ice, water and salt, 32 at melting ice and 96 at the body of a healthy man [@fahrenheit1724]. Anders Celsius in Uppsala used melting ice and boiling water, with 100 steps between them [@chang2004, Chapter 1]. He put 0 at the boiling point and 100 at the ice; the scale was turned the other way round soon after his death.

The rule that Celsius used is the rule of most thermometers since. Choose a thermometric property $X$. Measure its value $X_0$ in melting ice and its value $X_{100}$ in boiling water at a pressure of one standard atmosphere. Then split the range of $X$ into 100 equal steps.

::: definition def:tem-two-point-scale (The two-point scale)
The **temperature scale** of a thermometric property $X$ with the fixed points of melting ice and boiling water is the rule that gives the reading
$$ \theta_X = \frac{X - X_0}{X_{100} - X_0} \times \qty{100}{°C} , $$ {#eq:tem-two-point}
where $X_0$ and $X_{100}$ are the values of $X$ at the two fixed points. More generally, a temperature scale is any rule that gives each temperature a number, the same number to the same class of equilibrium.
:::

By @eq:tem-two-point the reading is 0 in melting ice and 100 in boiling water, for every property. Between the fixed points the rule assumes that $X$ grows in proportion to the temperature. That assumption is a choice, and the choice is the scale.

## Scales that disagree

Now go back to the cup of the opening. Three thermometers sit in water in one class of equilibrium. Each gives its own reading on its own two-point scale.

::: example ex:tem-pt100 (A platinum sensor on its own scale)
A platinum sensor of the kind Pt100 has the resistance $R_0 = \qty{100.000}{\Omega}$ in melting ice and $R_{100} = \qty{138.506}{\Omega}$ in boiling water. In a cup of warm water it reads $R = \qty{119.400}{\Omega}$. Find its reading on the two-point scale of its resistance, and compare with the reading of the standard curve.

*The straight line.* By @eq:tem-two-point, with $X$ the resistance, the reading is $(19.400/38.506) \times 100$, which gives \qty{50.38}{°C}.

*The standard curve.* The international standard for these sensors, IEC 60751, gives the resistance above \qty{0}{°C} as a curve with a small square term [@iec60751],
$$ R = R_0 \left( 1 + A \theta + B \theta^2 \right) , $$
with $A = \qty{3.9083e-3}{1/K}$ and $B = \qty{-5.775e-7}{1/K^2}$. The resistance of \qty{119.400}{\Omega} is the value of the curve at \qty{50.01}{°C}, the root of the quadratic.

*Compare.* The two readings differ by \qty{0.37}{K}. The square term of the curve is negative, so the resistance grows a little more slowly at the top of the range than at the bottom. The straight line through the two fixed points lies below the curve between them, and it reads high.
:::

A thermocouple of type K gives \qty{2.023}{mV} at \qty{50}{°C} and \qty{4.096}{mV} at \qty{100}{°C}, with the free ends in melting ice [@burns1993]. On its own two-point scale the reading at \qty{50}{°C} is $2.023/4.096 \times 100 = 49.39$: the thermocouple reads low by \qty{0.61}{K}. A thermistor does worse. With the common law of a thermistor and the constant $\beta = \qty{3950}{K}$, its resistance at \qty{50}{°C} is 0.359 times its resistance at \qty{25}{°C}, at \qty{0}{°C} it is 3.362 times and at \qty{100}{°C} 0.0698 times. On a straight-line scale of its resistance the reading at \qty{50}{°C} is 91.2. On a straight-line scale of the logarithm of its resistance the reading is 57.7, still far from 50.

@fig:tem-scales-disagree shows the difference between each scale and the scale of the gas thermometer over the whole range from 0 to 100. Each difference is zero at both fixed points, by the construction of the scales, and none is zero between them. The platinum scale reads high by up to \qty{0.37}{K}, the thermocouple low by up to \qty{0.65}{K}, and the thermistor scales by tens of kelvins. A liquid in glass has the same fault: mercury and alcohol, set at the same two points, disagree by about a kelvin in the middle.

::: figure fig:tem-scales-disagree {fig=t1-01-scales-disagree width=1 interactive=tem-scales}
The reading of three two-point scales minus the reading of the gas scale, from \qty{0}{°C} to \qty{100}{°C}. (a) A platinum sensor (IEC 60751) and a type K thermocouple (NIST Monograph 175); the readings at \qty{50}{°C} are \qty{50.37}{°C} and \qty{49.39}{°C}. (b) A thermistor with $\beta = \qty{3950}{K}$, on a straight-line scale of its resistance and of the logarithm of its resistance. All curves are zero at the two fixed points.
:::

Which scale is right? On the evidence of this section, none of them more than the others. Each is a valid rule for labelling the classes of equilibrium, because each gives one number to each class. They agree on the order of the classes, hotter or colder, and differ on the numbers between the fixed points. Physics needs one scale that does not depend on the choice of a substance, and the next section finds it.

## A liquid that fails

Water is the worst choice of all. As it warms from \qty{0}{°C}, its volume first falls, reaches a minimum at \qty{3.98}{°C}, and then rises (@fig:tem-water-volume) [@tanaka2001]. A thermometer filled with water would give the same reading at \qty{2}{°C} and at about \qty{6}{°C}, and at \qty{0}{°C} and at about \qty{8}{°C}. It breaks the first demand of a thermometric property: one value for each temperature. This is why a lake in winter freezes from the top: the water at \qty{4}{°C}, which is the densest, sinks to the bottom.

::: figure fig:tem-water-volume {fig=t1-01-water-volume width=0.8}
The volume of one gram of water at one standard atmosphere, from \qty{0}{°C} to \qty{12}{°C}, from the formula of Tanaka and others (2001). The minimum is at \qty{3.98}{°C}. The dashed line joins two states with the same volume, near \qty{0}{°C} and \qty{8}{°C}.
:::

::: check chk:tem-thermometers
1. A column of alcohol is \qty{20.0}{mm} long in melting ice and \qty{180.0}{mm} long in boiling water. Find its reading on its own scale when it is \qty{95.0}{mm} long.
2. Why does every two-point scale read exactly 0 and 100 at the fixed points?
3. Can a property that grows and then falls, as the volume of water near \qty{4}{°C}, be used as a thermometer in some range? Which range?
4. The Fahrenheit scale puts the ice point at 32 and the boiling point at 212. Find the Fahrenheit reading of \qty{50}{°C}.
:::
