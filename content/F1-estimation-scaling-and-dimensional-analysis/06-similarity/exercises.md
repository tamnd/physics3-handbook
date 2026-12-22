---
title: Exercises
---

## Similarity and the groups

::: exercise exr:smy-scale-ratios {level=1 kind=derivation}
A model with the scale factor $\lambda$ has the same $\mathrm{Fr}$ as its body, in the same fluid and under the same $g$. Show that every time of the model is $\lambda^{1/2}$ times shorter and every flow of volume per second is $\lambda^{5/2}$ times smaller than on the body. Show also that every force is $\lambda^{3}$ times smaller and every power is $\lambda^{7/2}$ times smaller.
:::

::: exercise exr:smy-spillway {level=2 kind=computation}
A model of a dam with a spillway has $\lambda = 36$ (@fig:smy-exr-spillway). Gravity and the free surface set the flow, so the model has the same $\mathrm{Fr}$ as the dam. In the model, $\qty{0.050}{m^3/s}$ of water flows over the crest, the water takes 2.0 s from the crest to the block at the foot, and it pushes on the block with 15 N. (a) Find the three values for the dam. (b) Why must the model not be much smaller, even if the tank were too short for it?
:::

::: figure fig:smy-exr-spillway {fig=f1-06-exr-spillway width=1}
A model of a dam with a spillway, in cross-section, for @exr:smy-spillway. Not to scale.
:::

::: exercise exr:smy-three-re {level=1 kind=estimation}
Find $\mathrm{Re}$ for three cases. (a) A raindrop of diameter 2.0 mm that falls at 6.5 m/s in air. (b) A cyclist with a length of 1.7 m at 10 m/s in air. (c) A red blood cell of 8 µm that moves at 1 mm/s through blood plasma with $\nu = \qty{1.2e-6}{m^2/s}$. Use the $\nu$ of air of @sec:smy-reynolds. For each one, say which force wins.
:::

::: exercise exr:smy-honey-swimmer {level=2 kind=estimation}
A swimmer 1.8 m long swims in a pool of honey with $\nu = \qty{7e-3}{m^2/s}$. (a) At what speed does the swimmer have the $\mathrm{Re}$ of the bacterium of @ex:smy-bacterium? (b) How long does a length of 1 m of the pool take at that speed, in days? (c) What does the result say about the swimming of a bacterium?
:::

## Ships and models

::: exercise exr:smy-kayak {level=2 kind=context}
A racing kayak is 5.2 m long. (a) Find its hull speed with @eq:smy-hull, in metres per second and in knots. (b) In a race it reaches 5.0 m/s. Find its $\mathrm{Fr}$, and compare it with the value of the hull speed. (c) A kayak is long and narrow, so it pushes little water aside and makes small waves. Use @fig:smy-hull-wave to say why it can pass its hull speed, while a wide ship that floats on its volume seldom does.
:::

::: exercise exr:smy-ferry-drag {level=3 kind=computation}
A ferry 120 m long sails at 10 m/s in sea water, with the wetted area $\qty{3000}{m^2}$. A model with $\lambda = 30$ is towed in fresh water at the same $\mathrm{Fr}$, and its drag is 25.0 N. Use the water of @ex:smy-froude-method and Froude's method to find the drag and the power against the drag of the ferry. By what factor would a scaling of the whole drag with $\rho\lambda^{3}$ be wrong?
:::

## Walking and rowing

::: exercise exr:smy-mars-walk {level=1 kind=computation}
The gravity of Mars is $\qty{3.71}{m/s^2}$. (a) Predict the speed of the change from a walk to a run on Mars for the people of @ex:smy-walk-run, at $\mathrm{Fr} = 0.5$. (b) Use @fig:smy-walk-run to say if you expect the prediction to hold.
:::

::: exercise exr:smy-rowing-sculls {level=2 kind=data}
Use the data set `rowing-times`. In the double scull and the quad scull each rower pulls two oars, as in the single. (a) For men, find the mean speeds of the single, the double and the quad. (b) Find the slope of $\log v$ against $\log n$ from the first and the last point. (c) Do the same for women. (d) Compare the two slopes with $\frac{1}{9}$ and with the fits of @fig:smy-rowing. Which assumption of the model can the boats with one oar for each rower break, but not the sculls?
:::

::: exercise exr:smy-rowing-friction {level=3 kind=derivation}
In place of a constant $C_\mathrm{T}$, take the drag of a rowing boat to be all friction, with $C_\mathrm{F} \propto \mathrm{Re}^{-1/5}$, a law for a turbulent layer on a flat plate. Keep the other three assumptions of @sec:smy-rowing. (a) Show that $v \propto n^{1/7}$. (b) Compare $\frac{1}{7}$ with the fits of @sec:smy-rowing, in standard uncertainties. (c) The cox of the eight is not in the model. Does the cox move the measured slope towards $\frac{1}{7}$ or away from it?
:::

## Falling paper cases

::: exercise exr:smy-case-height {level=2 kind=computation}
Use @eq:smy-cases-speed with the terminal speeds of @sec:smy-cases-lab (@fig:smy-exr-cases). (a) After what fall does each stack of 1, 4 and 9 cases reach 0.99 of its $v_\text{t}$? (b) From what height must the stack of 9 fall, so that it has 0.99 of $v_\text{t}$ at the strip at 1.00 m?
:::

::: figure fig:smy-exr-cases {fig=f1-06-exr-cases width=1}
The speed over the terminal speed against the distance of the fall, for stacks of 1, 4 and 9 paper cases, from @eq:smy-cases-speed. The dashed line marks 0.99, for @exr:smy-case-height.
:::

::: exercise exr:smy-case-size {level=2 kind=derivation}
A second set of paper cases is made of the same paper, with the same shape, but with twice the diameter. (a) How do the mass and the area of the front of one case change? (b) Use @eq:smy-cases-law to show that a large case and a small case have nearly the same terminal speed. (c) State the condition on $\mathrm{Re}$ under which (b) holds.
:::
