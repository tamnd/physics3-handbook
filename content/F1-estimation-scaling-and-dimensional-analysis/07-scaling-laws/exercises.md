---
title: Exercises
---

## Area, volume and strength

::: exercise exr:scl-flour {level=2 kind=computation}
Flour is made of small grains (@fig:scl-exr-flour). (a) Show that $N$ equal spheres of diameter $d$ and density $\rho$, with the total mass $M$, have the total area $6M/(\rho d)$. (b) Find the area of the grains in 1.0 kg of flour, with $d = \qty{50}{\micro m}$ and $\rho = \qty{1500}{kg/m^3}$. (c) Compare it with the area of one cube of the same mass and density. (d) A bag of flour burns slowly, but a cloud of flour dust in air can explode. Why?
:::

::: figure fig:scl-exr-flour {fig=f1-07-exr-flour width=1}
One cube of flour and the same mass as small grains, for @exr:scl-flour. Not to scale.
:::

::: exercise exr:scl-bone-shape {level=2 kind=derivation}
Animals of different size carry their weight on leg bones of the same stress. The mass grows as $L^{3}$, and the length of a bone grows as $L$. (a) Show that the diameter of a bone over its length grows as $L^{1/2}$. (b) An animal is 16 times longer than another. By what factor is its bone thicker for its length? (c) Real mammals over a wide range of size have bones that are only a little thicker for their length. Use @sec:scl-strength to say how they carry their weight.
:::

::: exercise exr:scl-column {level=1 kind=computation}
A tower of bricks has the same cross-section at each height (@fig:scl-exr-column). The bricks and the mortar break at a stress of 20 MPa, and the density of the wall is $\qty{1900}{kg/m^3}$. (a) Find the height at which the bottom of the wall is crushed. (b) The tallest towers of brick are much lower than this. Give two reasons.
:::

::: figure fig:scl-exr-column {fig=f1-07-exr-column width=1}
A tower of bricks with one cross-section, and the weight that the bottom layer carries, for @exr:scl-column.
:::

::: exercise exr:scl-women-records {level=2 kind=data}
Use the data set `iwf-records`. (a) Find the exponent of the law of the women's records from the two classes of 49 kg and 81 kg only. (b) Compare it with the fit of @sec:scl-strength and with $\frac{2}{3}$. (c) Predict the total of the class of 87 kg from the record of the class of 81 kg, with your exponent and with $\frac{2}{3}$. Predict it also from the line of the fit. Compare the three with the level that the IWF set, 294 kg.
:::

::: exercise exr:scl-per-kg {level=1 kind=computation}
Use the men's records of the classes of 55 kg and 109 kg in `iwf-records`. (a) Find the total for each kilogram of the limit of each class. (b) Find the ratio of the two values. (c) Compare it with the ratio that the law of $\frac{2}{3}$ predicts.
:::

::: exercise exr:scl-centrifuge {level=2 kind=context}
Engineers test a model of a dam of earth, 50 times smaller in each length than the dam, in a large centrifuge (@fig:scl-exr-centrifuge). The model is at a radius of 4.0 m. Take the radius to the middle of the model. (a) What acceleration must the centrifuge give, for the same stress in the model as in the dam? (b) Find the rotation rate in turns per minute. (c) The dam is 30 m high, and the soil has $\rho = \qty{1900}{kg/m^3}$. Find the stress at the base of the dam and of the model.
:::

::: figure fig:scl-exr-centrifuge {fig=f1-07-exr-centrifuge width=1}
A centrifuge seen from above with a model of a dam in its basket, for @exr:scl-centrifuge.
:::

## Heat and jumping

::: exercise exr:scl-baby {level=2 kind=estimation}
A baby of 3.5 kg and an adult of 70 kg have roughly one shape. (a) By @eq:scl-heat-per-kg, how many times more heat for each kilogram must the baby make, at the same temperature of the skin and of the air? (b) Give one reason why the shape of a baby makes the factor larger still. (c) Why do parents put a hat on a newborn baby?
:::

::: exercise exr:scl-ham {level=2 kind=computation}
A ham of 2.0 kg needs 2.0 h in simmering water. A ham of 4.0 kg has the same shape. (a) Use @eq:scl-cooling to predict its time. (b) Some cookbooks give a time for each kilogram. What time would that rule give? (c) Which rule cooks the larger ham too long, and by how much? (d) In an oven, would the ratio of the two times be larger or smaller than in (a)?
:::

::: exercise exr:scl-takeoff {level=1 kind=computation}
A locust leaves the ground at 3.2 m/s, as in @sec:scl-jumping. Its hind legs push over 40 mm. (a) Use @eq:scl-push to find the time of the push. (b) Bennet-Clark measured a push of 25 ms to 30 ms [@bennetclark1975]. Compare. (c) Find the mean acceleration in the push, as a multiple of $g$.
:::

::: exercise exr:scl-drag-jump {level=3 kind=derivation}
Take a jumping animal to be a cube of side $L$ with the density of water, $\qty{1000}{kg/m^3}$. The drag of the air is $F = \frac{1}{2}\rho_\text{a} C_\mathrm{D} v^{2} L^{2}$, with $\rho_\text{a} = \qty{1.2}{kg/m^3}$ and $C_\mathrm{D} = 1$. (a) Find the drag over the weight at the take-off speed $v$, as a formula. (b) Evaluate it for a flea with $L = \qty{1.0}{mm}$ at 1.0 m/s and for a person with $L = \qty{0.41}{m}$ at 3.1 m/s. (c) At 3.0 m/s, below what side $L$ is the drag at take-off larger than the weight?
:::

## Frequency and the lab

::: exercise exr:scl-tuning-fork {level=1 kind=computation}
A tuning fork has prongs 80 mm long and sounds at 440 Hz (@fig:scl-exr-fork). A maker wants a fork of the same steel and the same thickness at 523.25 Hz. Each prong is a beam held at one end. How long must the prongs be?
:::

::: figure fig:scl-exr-fork {fig=f1-07-exr-fork width=1}
Two tuning forks of the same thickness with prongs of different length, for @exr:scl-tuning-fork.
:::

::: exercise exr:scl-bass {level=2 kind=context}
The highest open string of a violin, the G string, vibrates over 0.33 m at 196 Hz. The G string of a double bass vibrates over 1.05 m at 98 Hz, one octave lower. (a) Predict the frequency of the bass string from the violin string by $f \propto 1/L$, for the same $F_\mathrm{T}/\mu$. (b) By what factor must $F_\mathrm{T}/\mu$ of the bass string be larger than that of the violin string? (c) How long would a string of the violin's kind, with the same $F_\mathrm{T}/\mu$, be at 98 Hz?
:::

::: exercise exr:scl-ruler-thickness {level=2 kind=data}
The fit of $1/\sqrt{\bar f}$ against $L$ in @lab:scl-singing-ruler has the slope $\qty{1.236}{s^{1/2}/m}$, and it gives $\delta = \qty{4.3}{mm}$. (a) Find $C$ in $f = C/(L + \delta)^{2}$. (b) Use @eq:scl-beam with the steel of @ex:scl-ruler-half to find the thickness of the ruler. (c) Predict the frequency at the free length 15 cm, with and without $\delta$.
:::

::: exercise exr:scl-legs-program {level=3 kind=computation}
Write a short program that scales a person of 70 kg and 1.75 m by the factor $\lambda$, in steps of 1 %. The thigh bone has the cross-section $\qty{4.0}{cm^2}$ of @ex:scl-giant (@fig:scl-exr-legs). In a run, one leg carries 3 times the weight, and the bone fails at 170 MPa. Take these as rough values, and take the bone as a column that does not bend. (a) For each $\lambda$, find the stress in the bone in a run, and find the first $\lambda$ at which the bone fails. Give the height and the mass at that $\lambda$. (b) Change the program so that the diameter of the bone grows as $L^{5/4}$. Where does the bone fail now? (c) Check both answers by hand. (d) The safety factor of 2 to 4 of Biewener in @sec:scl-strength gives a much smaller $\lambda$. Why?
:::

::: figure fig:scl-exr-legs {fig=f1-07-exr-legs width=1}
The thigh bone as a column that carries the force of one leg in a run, for @exr:scl-legs-program.
:::
