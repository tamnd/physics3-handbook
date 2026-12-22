---
title: A pull and a response
---

In @sec:inr-force a net force changed the velocity of a box. This section asks by how much. A class experiment pulls a cart with a steady force and measures its acceleration. Then it changes the pull, and then the mass of the cart.

## A steady pull

@fig:snd-class-setup shows the set-up. A dynamics cart runs on a level track. Its wheels turn on ball bearings, so the friction on the cart is small next to the pulls of this section, and we leave it out. A force sensor is fixed on top of the cart. A student pulls the hook of the sensor with a string along the track. She watches the reading of the sensor on a screen and keeps it as steady as she can. A motion sensor at the end of the track reads the velocity of the cart every \qty{0.1}{s}.

::: figure fig:snd-class-setup {fig=s14-07-class-setup width=1}
The class experiment, not to scale. The force sensor rides on the cart and reads the pull of the string on the cart. The motion sensor reads the velocity of the cart. Metal bars on the cart change its mass.
:::

The cart with the force sensor has a mass of \qty{0.500}{kg}, and each metal bar adds \qty{0.250}{kg}. The cart starts from rest, and each run ends when the cart has moved \qty{1.0}{m}. The readings in this section are simulated: a computer made them from the rules that the section finds, and added random errors of the size that a real class sees.

@fig:snd-one-run shows one run. In panel (a) the reading of the force sensor wobbles a little, because no hand pulls perfectly steadily. Its mean over the run is \qty{0.295}{N}. In panel (b) the velocity readings lie close to a straight line. A straight velocity-time graph means a constant acceleration, and its slope is the acceleration (@sec:acc-velocity-graphs). The line fitted to the readings has a slope of \qty{0.60}{m/s^2}.

::: figure fig:snd-one-run {fig=s14-07-one-run width=1}
One run of the class experiment (simulated readings). (a) The pull of the string on the cart against the time, with its mean as a dashed line. (b) The velocity of the cart against the time, with the straight line fitted to the readings.
:::

So a steady pull does not give a steady velocity. It gives a steady acceleration: the velocity grows by the same amount in each second, for as long as the pull lasts. This is the first result of the experiment.

## Twice the pull

In part A of the experiment the mass stays at \qty{0.500}{kg}, and the student pulls with five different steady forces. For each run the table gives the mean pull $F$ and the acceleration $a$ from the slope of the velocity-time graph.

| Run | Pull $F$ (N) | Acceleration $a$ (m/s²) | $a/F$ (m/s² for each N) |
| --- | --- | --- | --- |
| A1 | 0.101 | 0.20 | 1.98 |
| A2 | 0.202 | 0.40 | 1.98 |
| A3 | 0.295 | 0.60 | 2.03 |
| A4 | 0.409 | 0.82 | 2.00 |
| A5 | 0.498 | 0.98 | 1.97 |

@fig:snd-a-against-f plots the acceleration against the pull. The points lie close to a straight line through the origin. Compare runs A2 and A4: the pull of A4 is about twice the pull of A2, and its acceleration is about twice as large. The last column says the same thing in another way. The ratio $a/F$ is close to 2.0 in every run, while the pull grows five times.

::: figure fig:snd-a-against-f {fig=s14-07-a-against-f width=1}
Part A of the class experiment (simulated readings): the acceleration of the cart against the pull, at a fixed mass. The bars show the uncertainty of each acceleration. The line is fitted to the five points; see where it meets the vertical axis.
:::

The fitted line has a slope of \qty{1.98}{m/s^2} for each newton, and it meets the axis at \qty{0.005}{m/s^2}. This is much smaller than the uncertainty of each point, so the line passes through the origin within the errors. With no pull there is no acceleration, as the first law says. When one quantity is a fixed number times another, the first is *proportional* to the second. So at a fixed mass the acceleration is proportional to the pull:
$$ a \propto F. $$
The sign $\propto$ reads "is proportional to". Twice the pull gives twice the acceleration, and three times the pull gives three times the acceleration.

## Twice the mass

In part B the student keeps the pull close to \qty{0.40}{N} and puts 0 to 4 bars on the cart. The last column multiplies the mass by the acceleration.

| Run | Mass $m$ (kg) | Pull $F$ (N) | Acceleration $a$ (m/s²) | $m a$ (kg m/s²) |
| --- | --- | --- | --- | --- |
| B1 | 0.50 | 0.394 | 0.80 | 0.40 |
| B2 | 0.75 | 0.398 | 0.52 | 0.39 |
| B3 | 1.00 | 0.404 | 0.40 | 0.40 |
| B4 | 1.25 | 0.402 | 0.33 | 0.41 |
| B5 | 1.50 | 0.396 | 0.26 | 0.39 |

A larger mass gives a smaller acceleration. From B1 to B3 the mass doubles, and the acceleration falls from 0.80 to \qty{0.40}{m/s^2}, half as much. From B1 to B5 the mass triples, and the acceleration falls to about a third. In @fig:snd-a-against-m (a) the points of $a$ against $m$ lie on a curve, not on a line, and a curve is hard to test by eye. So panel (b) plots $a$ against $1/m$, the number 1 divided by the mass. Now the points lie close to a straight line through the origin.

::: figure fig:snd-a-against-m {fig=s14-07-a-against-m width=1 interactive=snd-a-against-m}
Part B of the class experiment (simulated readings), with the same pull on more and more mass. (a) The acceleration against the mass: the points fall along a curve. (b) The same accelerations against 1 divided by the mass: the points lie close to a straight line through the origin.
:::

So at a fixed pull the acceleration is proportional to $1/m$:
$$ a \propto \frac{1}{m}. $$
We say that $a$ is *inversely proportional* to $m$. Twice the mass gives half the acceleration. The last column of the table shows it in another way. The product $m a$ stays close to 0.40 in every run, the same number as the pull in newtons.

## Pull and mass together

The two results combine into one rule: the acceleration is proportional to the pull divided by the mass,
$$ a \propto \frac{F}{m}. $$
Try it with run A3. The pull divided by the mass is $0.295 / 0.500 = 0.590$, and the measured acceleration is \qty{0.60}{m/s^2}. With these units the rule is more than a proportion: the acceleration in m/s² is the pull in newtons divided by the mass in kilograms. @sec:snd-law shows that this is no accident, and turns the rule into a law.

@fig:snd-cart shows the rule at work for the class cart. A pull of \qty{0.40}{N} on \qty{0.50}{kg} gives \qty{0.80}{m/s^2}. Twice the pull, \qty{0.80}{N}, makes the velocity-time line twice as steep, \qty{1.6}{m/s^2}. Twice the mass, \qty{1.00}{kg}, makes it half as steep, \qty{0.40}{m/s^2}. This answers the prediction of the chapter opening. In the moving figure you set the pull and the mass, and the graph draws as the cart moves.

::: figure fig:snd-cart {fig=s14-07-cart width=1 interactive=snd-cart}
(a) The cart at equal steps of time under a steady pull: the gaps between the pictures grow. (b) The velocity against the time for three settings of the pull and the mass. Compare the slopes of the three lines.
:::

::: example ex:snd-proportion (A new pull on a new mass)
A steady pull of $F_1 = \qty{0.30}{N}$ gives the class cart of $m_1 = \qty{0.50}{kg}$ an acceleration of $a_1 = \qty{0.60}{m/s^2}$. The student puts two bars on the cart, so that its mass is $m_2 = \qty{1.00}{kg}$, and pulls with $F_2 = \qty{0.45}{N}$. Find the new acceleration. Leave out friction.

The pull grows by the factor $F_2 / F_1 = 1.5$, so the acceleration grows by the factor 1.5. The mass grows by the factor 2, so the acceleration falls by the factor 2. Together,
$$ a_2 = a_1 \times \frac{F_2}{F_1} \times \frac{m_1}{m_2} = \qty{0.45}{m/s^2}. $$

Check: the pull divided by the mass is $0.45 / 1.00 = 0.45$, the same number. @sec:snd-law gives this shorter way.
:::

::: check chk:snd-pull-and-response
1. A cart has a steady net force on it. Sketch its velocity-time graph. Is its velocity or its acceleration constant?
2. A steady pull of \qty{0.20}{N} gives a cart an acceleration of \qty{0.50}{m/s^2}. Find the acceleration of the same cart with a pull of \qty{0.60}{N}.
3. The same steady pull acts on a cart of \qty{2.0}{kg} and on a cart of \qty{4.0}{kg}. The first cart has an acceleration of \qty{0.80}{m/s^2}. Find the acceleration of the second.
4. Why does part B plot the acceleration against $1/m$, and not only against $m$?
5. A friend says: "In run A3 the pull was steady, so the cart moved at a steady speed." Use @fig:snd-one-run to answer.
:::
