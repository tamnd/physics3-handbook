---
title: "Lab: eggs and chocolate"
---

Can a kitchen measure a property of an egg and the speed of light? The egg model of @sec:cok-egg rests on one number, the diffusivity $D$. In the first part of this lab you boil eggs for a few minutes, cut them and measure the runny core. From its size you find $D$. In the second part you melt a bar of chocolate in a microwave oven and find the speed of the waves from the spots.

::: lab lab:cok-egg-chocolate (Eggs and chocolate) {kind=home kit=kitchen}
*Goal.* Find the thermal diffusivity of an egg from the size of its runny core after a short boil. Then find the speed of the waves in a microwave oven from the melted spots on a bar of chocolate.

*Kit.* Nine eggs from the fridge, three small, three medium and three large. A pot that holds at least $\qty{3}{L}$ of water, a slotted spoon, a bowl of water with ice and a kitchen scale that reads grams. A sharp knife, a board, a ruler in millimetres and a phone with a timer and a camera. For the second part, a microwave oven, a plate, a cup of water and five large flat bars of chocolate.

::: safety
Work with an adult in the kitchen. Boiling water burns, so lower the eggs with the spoon and keep the handle of the pot turned in. Cut on a board, away from your fingers. Never run a microwave oven empty, which is why a cup of water stays inside. Put no metal in it, and take out only the glass turntable. Melted chocolate and the plate get hot, so use oven gloves.
:::

*Method, part 1.* @fig:cok-lab-kit shows what you measure.

1. Weigh each egg to the gram, and mark it with a pencil.
2. Bring the pot of water to a full boil, with the lid off and the flame high.
3. Lower one small, one medium and one large egg from the fridge into the water, and start the timer.
4. After $\qty{4}{min}$ lift all three into the ice water, and leave them there for $\qty{2}{min}$.
5. Keep the other eggs in the fridge until their turn. Bring the water back to a full boil, then repeat with three eggs for $\qty{5}{min}$ and with the last three for $\qty{6}{min}$.
6. Peel each egg, cut it in half across its widest part, and measure the width $2a$ of the part that is still runny.

*Method, part 2.*

1. Take out the turntable, and put a cup of water in a back corner of the oven.
2. Lay a bar of chocolate flat on the plate, in the middle of the oven.
3. Heat at full power for $\qty{15}{s}$. Then heat $\qty{5}{s}$ at a time until two or three soft, shiny spots appear.
4. Measure the distance $\ell$ between the centres of two spots next to each other, along the bar.
5. Read the frequency $f$ from the label on the back of the oven.
6. Repeat with the other four bars, each in a new place on the plate.

::: figure fig:cok-lab-kit {fig=b1-06-lab-kit width=0.85}
What the lab measures, not to scale. (a) An egg cut in half after a short boil: a set rim of white around a runny core of width $2a$. (b) A bar of chocolate after a short heat with the turntable out: soft spots a distance $\ell$ apart.
:::

*Analysis, part 1.* Find the radius $R$ of each egg from its mass, as in @sec:cok-egg, with the density of water. The edge of the runny core is where the egg is at $\qty{63}{°C}$ when it leaves the pot. With $T_0 = \qty{4}{°C}$ and $T_\mathrm{w} = \qty{100}{°C}$ this is $\theta = 37/96 = 0.385$. @eq:cok-sphere-series then gives the ratio $a/R$ as a function of one number, $Dt/R^2$:

| $Dt/R^2$ | 0.04 | 0.05 | 0.06 | 0.07 | 0.08 | 0.09 | 0.10 | 0.11 | 0.12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $a/R$ | 0.8076 | 0.7747 | 0.7417 | 0.7080 | 0.6730 | 0.6361 | 0.5966 | 0.5534 | 0.5055 |

For each egg, find $a/R$, read $Dt/R^2$ from the table by straight-line interpolation, and solve for $D$.

*Sample readings, part 1.* The readings below are simulated, not measured. They come from the model egg of @sec:cok-egg with $D = \qty{1.5e-7}{m^2/s}$. A random error of $\qty{1}{mm}$ (one standard deviation) was added to each width, which was then rounded to the millimetre. The last column gives the width of the model without the error.

| Size | Mass (g) | Time (min) | $2a$, simulated (mm) | $2a$, model (mm) |
| --- | --- | --- | --- | --- |
| small | 49 | 4 | 33 | 32.2 |
| small | 52 | 5 | 29 | 30.5 |
| small | 50 | 6 | 26 | 26.6 |
| medium | 59 | 4 | 36 | 35.5 |
| medium | 61 | 5 | 35 | 33.7 |
| medium | 60 | 6 | 31 | 30.6 |
| large | 71 | 4 | 37 | 39.0 |
| large | 69 | 5 | 36 | 36.1 |
| large | 70 | 6 | 33 | 33.9 |

Take the small egg of $\qty{49}{g}$ after $\qty{4}{min}$. Its radius is $R = \qty{22.7}{mm}$, so $a/R = 16.5/22.7 = 0.727$. This lies between 0.7417 and 0.7080 in the table, so
$$ \frac{Dt}{R^2} = 0.06 + 0.01 \times \frac{0.7417 - 0.727}{0.7417 - 0.7080} = 0.0644 , \qquad D = \frac{0.0644 \times (\qty{0.0227}{m})^2}{\qty{240}{s}} = \qty{1.38e-7}{m^2/s} . $$
The other eggs give, in the order of the table:

| Mass (g) | 49 | 52 | 50 | 59 | 61 | 60 | 71 | 69 | 70 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $R$ (mm) | 22.7 | 23.2 | 22.9 | 24.2 | 24.4 | 24.3 | 25.7 | 25.4 | 25.6 |
| $a/R$ | 0.727 | 0.625 | 0.568 | 0.744 | 0.717 | 0.638 | 0.720 | 0.709 | 0.645 |
| $Dt/R^2$ | 0.0644 | 0.0928 | 0.1066 | 0.0593 | 0.0673 | 0.0895 | 0.0664 | 0.0697 | 0.0876 |
| $D$ ($10^{-7}\ \mathrm{m^2/s}$) | 1.38 | 1.66 | 1.55 | 1.45 | 1.34 | 1.47 | 1.83 | 1.50 | 1.59 |

The mean of the nine is $\qty{1.53e-7}{m^2/s}$, with a standard deviation of $\qty{0.15e-7}{m^2/s}$. The standard error of the mean is $0.15/\sqrt 9 = 0.05$ in the same unit, so
$$ D = \qty{1.53(5)e-7}{m^2/s} . $$
@fig:cok-lab-fit compares the readings with the model. The model value, $\qty{1.5e-7}{m^2/s}$, lies within one standard error of the mean.

::: figure fig:cok-lab-fit {fig=b1-06-lab-fit width=1}
Simulated readings of the egg lab against the model. (a) The ratio $a/R$ against $Dt/R^2$, with $D = \qty{1.5e-7}{m^2/s}$. The curve is the model of @eq:cok-sphere-series, and the dots are the nine simulated eggs. (b) The value of $D$ from each egg. The solid line is the mean, the band one standard error each side, and the dashed line the model value. The readings are simulated, not measured.
:::

*Sample readings, part 2.* These readings are also simulated, not measured. They assume spots exactly $\lambda/2$ apart, with a random error of $\qty{4}{mm}$ in each distance, and $f = \qty{2.45}{GHz}$.

| Bar | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $\ell$, simulated (cm) | 6.3 | 5.4 | 5.8 | 6.1 | 6.7 |
| $v = 2\ell f$ ($10^{8}\ \mathrm{m/s}$) | 3.09 | 2.65 | 2.84 | 2.99 | 3.28 |

The mean distance is $\qty{6.06}{cm}$, with a standard deviation of $\qty{0.49}{cm}$ and a standard error of $0.49/\sqrt 5 = \qty{0.22}{cm}$. By @eq:cok-chocolate, $v = 2 \times \qty{0.0606}{m} \times \qty{2.45e9}{Hz} = \qty{2.97e8}{m/s}$. The standard error is 3.6 percent of the mean. The oven may run anywhere in the band from $\qty{2400}{MHz}$ to $\qty{2500}{MHz}$ [@gezahegn2021], which adds 2.0 percent. Together they give $\sqrt{3.6^2 + 2.0^2} = 4.1$ percent, so
$$ v = \qty{2.97(12)e8}{m/s} . $$
The speed of light, $\const[4]{c}$, lies inside this range (@fig:cok-lab-speed).

::: figure fig:cok-lab-speed {fig=b1-06-lab-speed width=0.8}
The speed $v = 2\ell f$ from each of the five simulated bars of chocolate. The solid line is the mean, the band its uncertainty of 4.1 percent each side, and the dashed line the speed of light. The readings are simulated, not measured.
:::

*Model and limits.* The simulated eggs cannot test the model, because they came from it. They show what an error of $\qty{1}{mm}$ in a width does: it moves each $D$ by about 10 percent. Real eggs add errors of their own. An egg is longer than it is wide, and the cut across its widest part shows its short axis. Heat inside the egg still flows inwards for a short time in the ice water, so the core shrinks a little after the boil. Vega and Mercadé-Prieto also found that eggs in baths of $\qty{60}{°C}$ to $\qty{70}{°C}$ warm faster than conduction predicts [@vega2011]. For the chocolate, @sec:cok-microwave found that the spots of a real oven need not lie $\lambda/2$ apart. A real set of bars may therefore give a value below the speed of light.

*Questions.* Do the large eggs give the same $D$ as the small ones? Does $D$ come out larger after $\qty{4}{min}$ than after $\qty{6}{min}$, and what would that tell you? Lay a bar across the oven instead of along it: is $\ell$ the same?
:::

The lab gives two numbers that the exercises use. The simulated eggs give $D = \qty{1.53(5)e-7}{m^2/s}$, and the simulated bars give $v = \qty{2.97(12)e8}{m/s}$. The runny core of a short-boiled egg records how far the heat has reached. A few soft spots on a bar of chocolate record the length of a wave that you cannot see.
