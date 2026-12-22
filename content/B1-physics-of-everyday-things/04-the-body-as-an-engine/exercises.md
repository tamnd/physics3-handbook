---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\const{g}$ for the free-fall acceleration unless the problem gives other values, and $1\ \mathrm{kcal} = \qty{4.184}{kJ}$. A value marked as a model value is a round number for a model, not a measurement.

## Food energy

::: exercise exr:bdy-egg-butter (Table against factors) {level=1 kind=data}
For each $\qty{100}{g}$, the tables of the US Department of Agriculture give a raw egg $\qty{12.6}{g}$ of protein, $\qty{9.51}{g}$ of fat and $\qty{0.72}{g}$ of carbohydrate, and the energy $\qty{599}{kJ}$. They give butter without salt $\qty{81.1}{g}$ of fat and $\qty{0.85}{g}$ of protein, and the energy $\qty{3000}{kJ}$ [@usda2019sr]. Neither food has fibre. (a) Find the food energy of each food with the mean factors of @eq:bdy-food-energy, and the difference from the table in percent. (b) What fraction of the energy of the egg comes from its fat? @fig:bdy-exr-nutrients shows the parts. (c) Why do the factors not give the values of the table?
:::

::: figure fig:bdy-exr-nutrients {fig=b1-04-exr-nutrients width=0.75}
The food energy in $\qty{100}{g}$ of a raw egg and of butter, from the mean factors, split into the parts from fat, protein and carbohydrate. The ticks mark the values of the tables of the US Department of Agriculture [@usda2019sr].
:::

::: exercise exr:bdy-mountain (Almonds for a mountain) {level=1 kind=computation}
A walker of $\qty{85}{kg}$, with a pack, climbs a path that rises $\qty{1000}{m}$. Take the gross efficiency $\eta = 0.20$, a model value, for all the food energy that the climb uses. (a) How much work do the muscles do to lift the walker? (b) How much food energy does the climb use? (c) Almonds have $\qty{2420}{kJ}$ for each $\qty{100}{g}$ [@usda2019sr]. What mass of almonds gives this energy?
:::

::: exercise exr:bdy-fat-stairs (Climbing off a kilogram of fat) {level=2 kind=estimation}
A person of $\qty{70}{kg}$ wants to use up $\qty{1.0}{kg}$ of fat by climbing stairs. Take the mean factor of fat, $\qty{37}{kJ/g}$, for the energy of the fat, and leave out the water and the other tissue that body fat contains. (a) With @eq:bdy-climb and $\eta = 0.25$, how high must the person climb? Compare with the height of Mount Everest, $\qty{8849}{m}$. (b) Climbing stairs has 6.8 MET (@fig:bdy-met-chart). How many hours of climbing use the energy of the fat? (c) At rest the person would use about 1 MET anyway. How many hours does it take if we count only the energy above rest? (d) State two conditions that the answers of (b) and (c) need.
:::

## Metabolic rate

::: exercise exr:bdy-kleiber-person (Two rules for one person) {level=1 kind=computation}
(a) Find the basal rate of a person of $\qty{60}{kg}$ by the rule of Kleiber, $P_\mathrm{B} = \qty{71.8}{kcal/d} \times (m/\unit{kg})^{3/4}$, in kilocalories per day and in watts. (b) @ex:bdy-bmr gives $\qty{1370}{kcal/d}$ for a woman and $\qty{1536}{kcal/d}$ for a man of the same mass by @eq:bdy-mifflin. By how many percent does each differ from the rule of Kleiber? (c) Which of the two rules would you use for one person, and why?
:::

::: exercise exr:bdy-walk-net (A walk for a banana) {level=1 kind=computation}
A person of $\qty{60}{kg}$ walks briskly, at 4.8 MET, for $\qty{30}{min}$. (a) Find the metabolic power and the food energy that the walk uses, in kilojoules and in kilocalories. (b) At rest the person would use 1 MET. How much food energy does the walk use above rest? (c) How many minutes of brisk walking use, above rest, the energy of the banana of @ex:bdy-banana, $\qty{437.8}{kJ}$?
:::

::: exercise exr:bdy-mouse-food (The food of a mouse) {level=2 kind=computation}
A mouse has a mass of $\qty{25}{g}$. (a) Find its basal rate by the rule of Kleiber of @sec:bdy-metabolic-rate, in kilocalories per day, kilojoules per day and watts. (b) What mass of almonds, at $\qty{2420}{kJ}$ for each $\qty{100}{g}$ [@usda2019sr], gives this energy each day? What fraction of its own mass is this? (c) Do the same for a person of $\qty{70}{kg}$. (d) The basal power per kilogram is drawn in @fig:bdy-exr-per-kg. By what factor is the value of the mouse larger than that of the person? (e) Is the rule of Kleiber tested at the mass of the mouse?
:::

::: figure fig:bdy-exr-per-kg {fig=b1-04-exr-per-kg width=0.75}
The basal power per kilogram of body mass against the mass, on logarithmic axes, by the rule of Kleiber, $P_\mathrm{B}/m \propto m^{-1/4}$. The shaded band is the range of masses of his data [@kleiber1932]. The dots mark a mouse of $\qty{25}{g}$ and a person of $\qty{70}{kg}$.
:::

::: exercise exr:bdy-met-mass (Does the bicycle know your mass?) {level=2 kind=context}
The Compendium gives 4.0 MET for cycling on a fixed bicycle at $\qty{50}{W}$ [@pacompendium2024]. (a) By @eq:bdy-met, find the metabolic power and the gross efficiency for riders of $\qty{60}{kg}$, $\qty{70}{kg}$ and $\qty{90}{kg}$. (b) The power on the pedals is the same for the three riders. Which part of the metabolic power grows with the mass of the rider, and which part does not? (c) What does this tell you about the use of one MET value for persons of different mass at a fixed power?
:::

::: exercise exr:bdy-surface-rule (Surface or three quarters?) {level=3 kind=derivation}
A rule older than that of Kleiber takes the basal rate in proportion to the surface area of the body. (a) Show that bodies of the same shape and density have a surface area in proportion to $m^{2/3}$. (b) Draw the lines $m^{2/3}$ and $m^{3/4}$ through the same rate at $\qty{70}{kg}$. By what factor does the rule $m^{2/3}$ differ from the rule $m^{3/4}$ at $\qty{0.150}{kg}$ and at $\qty{679}{kg}$, the ends of the data of Kleiber? (c) In Kleiber's table the constant of the rule $m^{3/4}$ varies by about 8 percent, and that of the rule $m^{2/3}$ by about 24 percent [@kleiber1932]. Can the data tell the two rules apart? (d) Heat leaves through the skin, so a rate in proportion to the area seems natural. Name two conditions of the argument of (a) that real animals do not meet.
:::

## Efficiency and walking

::: exercise exr:bdy-gross-net (Gross and net on a bicycle) {level=2 kind=computation}
A mask measures the oxygen use of a cyclist. At rest it is $\qty{0.25}{L/min}$. On a fixed bicycle at $\qty{150}{W}$, after some minutes, it is steady at $\qty{2.10}{L/min}$. Both values are model values. Take $\qty{20.3}{kJ}$ for each litre of oxygen. (a) Find the metabolic power at rest and on the bicycle. (b) Find the gross and the net efficiency. (c) Compare the gross efficiency with the table of @sec:bdy-efficiency. (d) Why must the reading on the bicycle be taken after some minutes?
:::

::: exercise exr:bdy-kram-gravity (Walking in low gravity) {level=1 kind=data}
In the tests of Kram and his colleagues, nine persons with a mean leg length of $\qty{0.89}{m}$ changed from a walk to a run at $\qty{1.98}{m/s}$ at the gravity of the Earth, at $\qty{1.39}{m/s}$ at $0.4$ of it, and at $\qty{0.97}{m/s}$ at $0.1$ of it [@kram1997]. (a) Find the Froude number at the change at each level of gravity with the mean leg length and $\const{g}$ for the Earth. (b) If the Froude number at the change stayed at its value on the Earth, at what speeds would they change at $0.4$ and $0.1$ of the gravity of the Earth? Compare with @fig:bdy-froude. (c) At $0.1$ of the gravity of the Earth, compare the speed at the change with $v_\mathrm{max}$ of @eq:bdy-walk-limit. What does this tell you about the model of @der:bdy-walk-limit?
:::

::: exercise exr:bdy-pendulum-angle (The fastest walk with long steps) {level=3 kind=derivation}
In @der:bdy-walk-limit the condition $v^2/L \le g$ is applied at the top of the arc. Take the same model: a point mass at the hip on a stiff leg of length $L$, with no losses, so that the mass moves on a circle. The speed at the top is $v_0$, and the leg leaves the ground at the angle $\theta_0$ from the vertical. (a) Find the speed $v(\theta)$ at the angle $\theta$ from the conservation of energy. (b) The leg can only push, so the leg force must not become negative. Show that the condition at the angle $\theta$ is $v(\theta)^2/L \le g\cos\theta$. (c) Show that the whole arc is possible only if $v_0^2/(gL) \le 3\cos\theta_0 - 2$. (d) @fig:bdy-exr-pendulum-angle draws this limit. Find it for $\theta_0 = 20^\circ$, and the angle at which it falls to $0$.
:::

::: figure fig:bdy-exr-pendulum-angle {fig=b1-04-exr-pendulum-angle width=0.75}
The largest value of $v_0^2/(gL)$ at the top of the arc for which a point mass on a stiff leg stays on the circle over the whole step, against the angle $\theta_0$ of the leg at the end of the step. The dashed line is $\mathrm{Fr} = 0.5$.
:::
