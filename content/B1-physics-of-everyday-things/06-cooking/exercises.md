---
title: Problems
---

Give each answer with the number of significant figures of the data. A value marked as a model value is a round number for a model, not a measurement. Unless a problem gives other values, take $\rho = \qty{1000}{kg/m^3}$ and $D = \qty{1.5e-7}{m^2/s}$ for an egg, $D = \qty{1.4e-7}{m^2/s}$ for meat, and $c_{p,\mathrm{d}} = \qty{1700}{J/(kg K)}$ for the dry part of a food.

## Heat flow

::: exercise exr:cok-glass-dish (A glass dish and a steel tray) {level=1 kind=computation}
A baking dish of glass, $k = \qty{1.4}{W/(m K)}$, has a bottom $\qty{5.0}{mm}$ thick. A tray of stainless steel, $k = \qty{14.9}{W/(m K)}$, has a bottom $\qty{1.0}{mm}$ thick. (a) Find the heat flux through each when the difference of temperature across the bottom is $\qty{15}{K}$. (b) What difference of temperature drives the flux of the glass dish through the steel tray? (c) For the same bottom and the same difference of temperature, by what factor does the steel pass more heat than the glass?
:::

::: exercise exr:cok-clad-pan (A pan with a layer of aluminium) {level=2 kind=derivation}
The bottom of a good pan has a layer of aluminium, $\qty{4.0}{mm}$ thick, under a layer of stainless steel, $\qty{3.0}{mm}$ thick (@fig:cok-exr-clad). The two layers touch closely, and the same flux $q$ crosses both. (a) Use @eq:cok-flux for each layer to show that the difference of temperature across the whole bottom is $q\,(d_1/k_1 + d_2/k_2)$. (b) Find this difference for the flux $\qty{6.37e4}{W/m^2}$ of @ex:cok-pan. Which layer takes most of it? (c) The aluminium layer is not there to pass heat upward. What is it for? Think of a flame that heats only a ring under the pan.
:::

::: figure fig:cok-exr-clad {fig=b1-06-exr-clad width=0.75}
The bottom of a pan with two layers: aluminium of thickness $d_1$ and conductivity $k_1$ below, stainless steel of thickness $d_2$ and conductivity $k_2$ above. The flux $q$ crosses both. On the right, the temperature falls along a straight line in each layer, gently in the aluminium and steeply in the steel.
:::

::: exercise exr:cok-kettle (Boiling water for tea) {level=1 kind=computation}
A kettle of $\qty{2.0}{kW}$ holds $\qty{1.5}{kg}$ of water at $\qty{20}{°C}$. (a) Use @eq:cok-heat and the value of $c_p$ for water in @sec:cok-heat-flow to find the energy that brings the water to $\qty{100}{°C}$. (b) Find the time, if all the power of the kettle goes into the water. (c) Suppose that the kettle takes 10 percent longer than your answer. Where does the rest of the energy go?
:::

::: exercise exr:cok-potato-chicken (Two foods in one oven) {level=1 kind=computation}
A potato of $\qty{0.25}{kg}$ is 79 percent water, and a chicken breast of $\qty{0.25}{kg}$ is 73 percent water, model values. (a) Find the specific heat capacity of each with @eq:cok-mix. (b) Find the energy that warms each from $\qty{5}{°C}$ to $\qty{75}{°C}$. (c) Does the food that needs more energy also need more time? Give a reason from @sec:cok-heat-flow.
:::

## The diffusion time

::: exercise exr:cok-beef-d (The diffusivity of beef) {level=1 kind=computation}
Lean beef has $k = \qty{0.45}{W/(m K)}$, $\rho = \qty{1050}{kg/m^3}$ and $c_p = \qty{3500}{J/(kg K)}$, model values. (a) Find its thermal diffusivity with @eq:cok-diffusivity. (b) Compare it with the value for water at $\qty{20}{°C}$ in @ex:cok-water-d. (c) By what factor does the time of @ex:cok-steak change if you use this value?
:::

::: exercise exr:cok-thin-steak (A thin steak) {level=1 kind=computation}
A steak $\qty{1.0}{cm}$ thick goes from the fridge at $\qty{5}{°C}$ into a water bath at $\qty{60}{°C}$. (a) Use @eq:cok-slab-time to find when its centre reaches $\qty{55}{°C}$. (b) Check your answer with the square law and @ex:cok-steak. (c) Is the first term of @eq:cok-slab-series enough at this time?
:::

::: exercise exr:cok-frying (How far does frying reach?) {level=2 kind=computation}
A thick piece of meat lies in a hot pan, and its lower face is held at a fixed temperature, a model of frying. Use @eq:cok-erf with $D = \qty{1.4e-7}{m^2/s}$. (a) To what depth has half of the step reached after $\qty{2}{min}$? (b) How long does half of the step take to reach a depth of $\qty{10}{mm}$? (c) Why does a cook turn a thick steak, and why does a thick steak need a second way of heating, such as an oven?
:::

::: exercise exr:cok-turkey-predict (A turkey outside the table) {level=2 kind=data}
Use the fit of @sec:cok-diffusion, $t = \qty{1.04}{h} \times (m/\unit{kg})^{0.68}$, from the data set `usda-roasting`. (a) Find the roasting time of a whole turkey of $\qty{7.0}{kg}$ without stuffing. (b) Find the time for a small turkey of $\qty{3.0}{kg}$. (c) The table starts at 8 pounds, $\qty{3.6}{kg}$. Why is the answer of (b) less safe than that of (a)? What would you do in the kitchen?
:::

## Boiling an egg

::: exercise exr:cok-quail-egg (A quail egg) {level=1 kind=computation}
A quail egg has a mass of about $\qty{10}{g}$. Treat it as the model egg of @sec:cok-egg, with the same shape and the same $D$. (a) Find its $\tau$ from the value for the egg of $\qty{60}{g}$, with the square law. (b) Find its hard-boiled time from $\qty{4}{°C}$ in water at $\qty{100}{°C}$. (c) Check your answer of (b) against the time of @ex:cok-egg-60 and the law $t \propto m^{2/3}$.
:::

::: exercise exr:cok-ostrich-egg (An ostrich egg) {level=2 kind=estimation}
An ostrich egg has a mass of about $\qty{1.4}{kg}$. (a) Estimate its hard-boiled time from $\qty{4}{°C}$ in boiling water at $\qty{100}{°C}$, with the model of @sec:cok-egg. (b) The shell of an ostrich egg is about $\qty{2}{mm}$ thick, and the shell of a hen egg about $\qty{0.3}{mm}$. Does the model, which leaves out the shell, give too short or too long a time?
:::

::: exercise exr:cok-pressure-cooker (An egg in a pressure cooker) {level=2 kind=computation}
In a pressure cooker the water boils at about $\qty{120}{°C}$, a model value. (a) Find the hard-boiled time of the egg of @ex:cok-egg-60 from $\qty{4}{°C}$ with @eq:cok-egg-time. (b) Compare it with the time at sea level and on Fansipan. (c) Why is the gain from $\qty{100}{°C}$ to $\qty{120}{°C}$ smaller than the loss from $\qty{100}{°C}$ to $\qty{89.5}{°C}$?
:::

::: exercise exr:cok-sphere-mode (The slowest shape of the heat in a sphere) {level=3 kind=derivation}
When the temperature in a sphere depends only on the distance $r$ from the centre, the heat equation reads
$$ \frac{\partial T}{\partial t} = \frac{D}{r^2}\,\frac{\partial}{\partial r}\!\left(r^2\,\frac{\partial T}{\partial r}\right) . $$
(a) Show that $\theta_1 = \dfrac{\sin(\beta r)}{\beta r}\,e^{-D\beta^2 t}$ solves it for any number $\beta$. Hint: first show that $u = r\theta_1$ satisfies $\partial u/\partial t = D\,\partial^2 u/\partial r^2$. (b) What value of $\beta$ makes $\theta_1$ zero at the surface $r = R$, with no zero inside? Show that it gives the first term of @eq:cok-sphere-series and the time $\tau = R^2/(\pi^2 D)$. (c) Show that the second term of the series falls by the factor $e^{-3t/\tau}$ against the first. What is this factor at $t = 2\tau$?
:::

## The surface

::: exercise exr:cok-potato-oven (A potato in the oven and in the pot) {level=1 kind=computation}
A potato has a radius of $\qty{3.0}{cm}$ and $k = \qty{0.6}{W/(m K)}$, model values. (a) Find its Biot number in an oven, with $h = \qty{20}{W/(m^2 K)}$. (b) Find it in boiling water, with $h = \qty{1500}{W/(m^2 K)}$. (c) For which of the two does the model of @sec:cok-egg hold? What sets the pace in the other?
:::

::: exercise exr:cok-grape (A grape in the fridge and in ice water) {level=2 kind=computation}
A grape has a radius of $\qty{1.0}{cm}$, $\rho = \qty{1000}{kg/m^3}$, $c_p = \qty{3700}{J/(kg K)}$ and $k = \qty{0.6}{W/(m K)}$, model values. It starts at $\qty{25}{°C}$, and you want it at $\qty{10}{°C}$. (a) In the still air of a fridge at $\qty{4}{°C}$, $h = \qty{8}{W/(m^2 K)}$. Find $\mathrm{Bi}$ and $\tau$ by @eq:cok-lumped-tau, and the time to reach $\qty{10}{°C}$. (b) In ice water at $\qty{0}{°C}$, $h = \qty{500}{W/(m^2 K)}$. Find $\mathrm{Bi}$, and use @eq:cok-egg-time with $D = \qty{1.6e-7}{m^2/s}$ to find when the centre reaches $\qty{10}{°C}$. (c) By what factor is the ice water faster?
:::

::: exercise exr:cok-tea-60 (Waiting for the tea) {level=1 kind=computation}
Take the tea of @ex:cok-tea, with $\tau = \qty{25}{min}$ in a room at $\qty{20}{°C}$. You like to drink it at $\qty{60}{°C}$. (a) How long does the tea without milk take to cool from $\qty{90}{°C}$ to $\qty{60}{°C}$? (b) How long does it take with the milk first, from $\qty{82.27}{°C}$, with the $\tau = \qty{27.5}{min}$ of the mixture? (c) With the milk last, at what temperature must you add the milk, so that the mixture is at $\qty{60}{°C}$? When is that?
:::

::: exercise exr:cok-two-times (The lumped time and the diffusion time) {level=3 kind=derivation}
A sphere of radius $R$ can be slow for two reasons. Its surface may pass heat slowly, with the time $\tau_\mathrm{l} = \rho c_p R/(3h)$ of @eq:cok-lumped-tau. Its inside may conduct slowly, with the time $\tau_\mathrm{d} = R^2/(\pi^2 D)$ of @sec:cok-egg. (a) Show that $\tau_\mathrm{l}/\tau_\mathrm{d} = \pi^2/(3\,\mathrm{Bi})$, with $D = k/(\rho c_p)$. (b) At what Biot number are the two times equal? (c) Find the ratio for the pea in air of @ex:cok-pea. Which time does the pea follow?
:::

## The microwave oven

::: exercise exr:cok-ready-meal (A ready meal) {level=1 kind=computation}
A ready meal of $\qty{0.40}{kg}$ is 79 percent water. It goes from the fridge at $\qty{5}{°C}$ into an oven of $\qty{800}{W}$, and the food takes up 70 percent of this power, a model value. (a) Find $c_p$ with @eq:cok-mix and the energy that brings the meal to $\qty{75}{°C}$. (b) Find the time. (c) The label says to stir the meal halfway and let it stand for a minute. Give a reason for each from @sec:cok-microwave.
:::

::: exercise exr:cok-defrost (Why ice thaws slowly) {level=2 kind=computation}
Take $\varepsilon'' = 0.003$ for ice at $\qty{2.45}{GHz}$, a model value inside the range of @sec:cok-microwave. (a) Find the power per unit volume in ice in the field of @ex:cok-mug-water, $E^2 = \qty{2.21e6}{V^2/m^2}$, with @eq:cok-dielectric. (b) By what factor is it smaller than in water at the same field? (c) A frozen meal has a few spots of melted water. Where does the power go, and why does the oven pause between bursts?
:::

::: exercise exr:cok-depth (How much of the power the skin takes) {level=2 kind=computation}
Model the power of the waves in water as falling with the depth $z$ as $P/P_0 = e^{-z/\delta}$, where $\delta$ is the depth of @sec:cok-microwave at which the power has fallen to $1/e$ (@fig:cok-exr-depth). (a) What share of the power that enters water at $\qty{23}{°C}$ is taken up in the first $\qty{10}{mm}$? (b) In the first $\qty{20}{mm}$? (c) What share is taken up in the first $\qty{20}{mm}$ of water at $\qty{120}{°C}$? What does the difference mean for a thick dish?
:::

::: figure fig:cok-exr-depth {fig=b1-06-exr-depth width=0.75}
The power of the waves against the depth in water, as $e^{-z/\delta}$, with $\delta = \qty{19}{mm}$ at $\qty{23}{°C}$ and $\delta = \qty{118}{mm}$ at $\qty{120}{°C}$ [@gezahegn2021]. The shaded strip is the first $\qty{20}{mm}$. The dotted line marks $z = \qty{19}{mm}$.
:::

## The lab

::: exercise exr:cok-lab-predict (Using the measured diffusivity) {level=2 kind=data}
The lab of @sec:cok-egg-lab gives $D = \qty{1.53(5)e-7}{m^2/s}$ from simulated readings. (a) The model egg of $\qty{60}{g}$ is soft-boiled after $\qty{4.8}{min}$ and hard-boiled after $\qty{1016}{s}$ from the fridge, with $D = \qty{1.5e-7}{m^2/s}$. Find both times with the measured $D$. (b) What uncertainty does the uncertainty of $D$ give to the hard time? (c) Which egg of the table of simulated readings lies furthest from the model, and by how many times the reading error of $\qty{1}{mm}$?
:::

::: exercise exr:cok-other-chocolate (A second bar of chocolate) {level=2 kind=data}
A second reader does part 2 of the lab with an oven labelled $\qty{2.45}{GHz}$ and finds the spacings 5.8, 6.0, 5.6, 5.9 and $\qty{5.7}{cm}$. (a) Find the mean, the standard deviation and the standard error of $\ell$. (b) Find $v$ with @eq:cok-chocolate, and its uncertainty with the 2.0 percent of the frequency, as in the lab. (c) How many uncertainties is $v$ from $\const[4]{c}$? What may have gone wrong?
:::
