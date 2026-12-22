---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\const{g}$ for the free-fall acceleration unless the problem gives other values, and $1\ \mathrm{kcal} = \qty{4.184}{kJ}$. A value marked as a model value is a round number for a model, not a measurement.

## Food energy

::: exercise exr:bdy-egg-butter (Table against factors) {level=1 kind=data}
For each $\qty{100}{g}$, the tables of the US Department of Agriculture give a raw egg $\qty{12.6}{g}$ of protein, $\qty{9.51}{g}$ of fat and $\qty{0.72}{g}$ of carbohydrate, and the energy $\qty{599}{kJ}$. They give butter without salt $\qty{81.1}{g}$ of fat and $\qty{0.85}{g}$ of protein, and the energy $\qty{3000}{kJ}$ [@usda2019sr]. Neither food has fibre. (a) Find the food energy of each food with the mean factors of @eq:bdy-food-energy, and the difference from the table in percent. (b) What fraction of the energy of the egg comes from its fat? @fig:bdy-exr-nutrients shows the parts. (c) Why do the factors not give the values of the table?
:::

::: figure fig:bdy-exr-nutrients {fig=b1-04-exr-nutrients width=0.8}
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
Kram and his colleagues tested nine persons with a mean leg length of $\qty{0.89}{m}$. They changed from a walk to a run at $\qty{1.98}{m/s}$ at the gravity of the Earth, at $\qty{1.39}{m/s}$ at $0.4$ of it, and at $\qty{0.97}{m/s}$ at $0.1$ of it [@kram1997]. (a) Find the Froude number at the change at each level of gravity with the mean leg length and $\const{g}$ for the Earth. (b) If the Froude number at the change stayed at its value on the Earth, at what speeds would they change at $0.4$ and $0.1$ of the gravity of the Earth? Compare with @fig:bdy-froude. (c) At $0.1$ of the gravity of the Earth, compare the speed at the change with $v_\mathrm{max}$ of @eq:bdy-walk-limit. What does this tell you about the model of @der:bdy-walk-limit?
:::

::: exercise exr:bdy-pendulum-angle (The fastest walk with long steps) {level=3 kind=derivation}
In @der:bdy-walk-limit the condition $v^2/L \le g$ is applied at the top of the arc. Take the same model: a point mass at the hip on a stiff leg of length $L$, with no losses, so that the mass moves on a circle. The speed at the top is $v_0$, and the leg leaves the ground at the angle $\theta_0$ from the vertical. (a) Find the speed $v(\theta)$ at the angle $\theta$ from the conservation of energy. (b) The leg can only push, so the leg force must not become negative. Show that the condition at the angle $\theta$ is $v(\theta)^2/L \le g\cos\theta$. (c) Show that the whole arc is possible only if $v_0^2/(gL) \le 3\cos\theta_0 - 2$. (d) @fig:bdy-exr-pendulum-angle draws this limit. Find it for $\theta_0 = 20^\circ$, and the angle at which it falls to $0$.
:::

::: figure fig:bdy-exr-pendulum-angle {fig=b1-04-exr-pendulum-angle width=0.75}
The largest value of $v_0^2/(gL)$ at the top of the arc for which a point mass on a stiff leg stays on the circle over the whole step. It is plotted against the angle $\theta_0$ of the leg at the end of the step. The dashed line is $\mathrm{Fr} = 0.5$.
:::

## Keeping warm

::: exercise exr:bdy-heat-store (A ride with no sweat) {level=2 kind=computation}
The cyclist of @ex:bdy-cyclist-sweat makes $\qty{633}{W}$ of heat at $\qty{35}{°C}$, with no loss by convection or radiation. The mass is $\qty{70}{kg}$, and the specific heat capacity of the body is $\qty{3.5}{kJ/(kg K)}$, a model value. Take the temperature to be the same in the whole body. (a) The air is so humid that no sweat evaporates. At what rate does the temperature of the body rise, in kelvins per hour? (b) How long does it take to rise by $\qty{2}{K}$? (c) Evaporation now takes half of the heat. Find the time again. @fig:bdy-exr-heat-store draws both cases. (d) Which condition of the model makes the answers too short or too long?
:::

::: figure fig:bdy-exr-heat-store {fig=b1-04-exr-heat-store width=0.75}
The rise of the temperature of a model cyclist who makes $\qty{633}{W}$ of heat, against the time, for a body of $\qty{70}{kg}$ with the model value $\qty{3.5}{kJ/(kg K)}$. The steeper line has no evaporation; the other has half of the heat taken by evaporation. The dashed line is a rise of $\qty{2}{K}$.
:::

::: exercise exr:bdy-wind-chill-face (A cold wind on the face) {level=1 kind=computation}
(a) Find the wind chill of @eq:bdy-wind-chill at $\qty{-20}{°C}$ and a wind of $\qty{20}{km/h}$. (b) The air is at $\qty{-5}{°C}$. At what wind speed does the wind chill reach $\qty{-15}{°C}$? (c) Why does the formula give no value at $\qty{5}{°C}$? (d) A bottle of water stands in the wind of (a). Can it cool below $\qty{-20}{°C}$?
:::

::: exercise exr:bdy-sitting-cold (Sitting still in the cold) {level=2 kind=computation}
A person of $\qty{70}{kg}$ with a skin area of $\qty{1.85}{m^2}$ sits at rest, at 1 MET, outdoors in still air at $\qty{0}{°C}$, with the skin at $\qty{33}{°C}$. Take 24 percent of the heat to leave by evaporation, as in @sec:bdy-keeping-warm, and $h_\mathrm{c} + h_\mathrm{r} = \qty{7.9}{W/(m^2 K)}$ in still air. (a) How many clo must the clothes have for a steady state? (b) In these clothes the person walks at $\qty{4.0}{km/h}$, 3.0 MET (@fig:bdy-met-chart). The walk makes a wind of $\qty{1.1}{m/s}$ on the body. Find the dry heat flow through the clothes now, with $h_\mathrm{c}$ from the manikin formula. (c) Take again 24 percent of the heat by evaporation. How much heat must the body lose in some other way, or store? What does a walker in warm clothes do?
:::

::: exercise exr:bdy-radiation-error (How good is the straight line?) {level=3 kind=derivation}
@eq:bdy-radiation-linear replaces $T_\mathrm{s}^4 - T_\mathrm{w}^4$ by $4T^3(T_\mathrm{s} - T_\mathrm{w})$, with $T$ the mean of the two temperatures. (a) Write $T_\mathrm{s} = T + \delta$ and $T_\mathrm{w} = T - \delta$, and show that the exact difference is $4T^3(T_\mathrm{s} - T_\mathrm{w})\,(1 + \delta^2/T^2)$. (b) Find the relative error of the straight line for skin at $\qty{33}{°C}$ and walls at $\qty{20}{°C}$. (c) On a clear winter night, a person looks up at a sky that radiates like a black body at $\qty{-40}{°C}$, a model value. Find the relative error for skin at $\qty{33}{°C}$, and the net radiation of a square metre of skin that faces the sky, with $\varepsilon = 0.98$. (d) For what difference of temperature is the error 1 percent, near $T = \qty{300}{K}$?
:::

## The heart and the breath

::: exercise exr:bdy-heart-exercise (The heart in a race) {level=2 kind=computation}
@fig:bdy-exr-pv-loop shows a model loop of the left heart of an athlete in hard exercise. The heart fills from $\qty{60}{mL}$ to $\qty{150}{mL}$ while the pressure rises from 8 to $\qty{12}{mmHg}$, and squeezes at a fixed volume to $\qty{90}{mmHg}$. It pushes out the blood while the pressure rises to $\qty{150}{mmHg}$ at $\qty{120}{mL}$ and falls to $\qty{120}{mmHg}$ at $\qty{60}{mL}$, and then relaxes at a fixed volume. The heart beats 170 times a minute. All values are model values. (a) Find the stroke volume and the cardiac output. (b) Find the work of one beat from the area of the loop, and the power of the left heart. (c) Find the power by @eq:bdy-heart-power with a mean arterial pressure of $\qty{110}{mmHg}$, a model value, and compare. (d) What fraction is the power of (b) of a metabolic power of $\qty{1.2}{kW}$?
:::

::: figure fig:bdy-exr-pv-loop {fig=b1-04-exr-pv-loop width=0.75}
A model loop of the pressure $p$ in the left heart against its volume $V$ for one beat of an athlete in hard exercise. The corners are at $(\qty{60}{mL}, \qty{8}{mmHg})$, $(\qty{150}{mL}, \qty{12}{mmHg})$, $(\qty{150}{mL}, \qty{90}{mmHg})$, $(\qty{120}{mL}, \qty{150}{mmHg})$ and $(\qty{60}{mL}, \qty{120}{mmHg})$, joined by straight lines. The values are model values.
:::

## The lab

::: exercise exr:bdy-lab-height (A lower step) {level=3 kind=data}
The model person of @lab:bdy-step-test, of $\qty{70}{kg}$, repeats the stepping on a step of $\qty{0.20}{m}$, with the same 72 climbs in $\qty{180}{s}$. The simulated heart rate after the stepping is 114 per minute; the rates at rest and after the walk are those of the sample record, 68 and 112 per minute. (a) Find $P_\mathrm{mech}$, $P_\mathrm{net}$ and $\eta_\mathrm{net}$ with @eq:bdy-step-net. @fig:bdy-exr-lab-cal shows the calibration line and both steps. (b) Find the ratio of $\eta_\mathrm{net}$ on the low step to $\eta_\mathrm{net}$ on the step of $\qty{0.25}{m}$ of the lab. (c) The MET values have errors of 10 percent, but these errors are the same for both steps. Show that they cancel in the ratio, and find the uncertainty of the ratio from heart rates with errors of 2 per minute. Remember that the rate at rest enters both efficiencies. (d) Does the efficiency depend on the height of the step, within the errors?
:::

::: figure fig:bdy-exr-lab-cal {fig=b1-04-exr-lab-cal width=0.75}
The calibration of the step lab for the model person of $\qty{70}{kg}$. The metabolic power against the heart rate is a straight line through rest, $\qty{81.3}{W}$ at 68 per minute, and the brisk walk, $\qty{390.4}{W}$ at 112 per minute. The hollow dots are the stepping on a step of $\qty{0.25}{m}$, at 124 per minute, and on a step of $\qty{0.20}{m}$, at 114 per minute. The heart rates are simulated, not measured.
:::

## The body as a heater

::: exercise exr:bdy-lecture-hall (A hall full of heaters) {level=1 kind=estimation}
A lecture hall of $\qty{15}{m} \times \qty{20}{m} \times \qty{4}{m}$ holds 120 students of $\qty{65}{kg}$, who sit for $\qty{90}{min}$ at about 1.0 MET. The air has a density of $\qty{1.2}{kg/m^3}$ and a specific heat capacity of $\qty{1.0}{kJ/(kg K)}$. (a) Find the heat that the students give off in the lecture. (b) If all of it went into the air of the hall, by how much would the air warm? (c) The air of a real hall warms by a few kelvins at most. Where does the rest of the heat go?
:::
