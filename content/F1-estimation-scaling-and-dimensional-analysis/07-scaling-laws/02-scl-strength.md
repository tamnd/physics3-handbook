---
title: Strength and size
---

A bone, a rope or a column fails when the force on each unit of its cross-section becomes too large. That force over the area is the stress,
$$ \sigma = \frac{F}{A} , $$ {#eq:scl-stress}
in pascals. A material has a strength, the stress at which it breaks or yields. The strength is a property of the material, not of the size of the part.

## The stress grows with the size

A body of one shape and one material carries its own weight on its legs. The weight grows as $L^{3}$, and the cross-section of a leg grows as $L^{2}$. So the stress in the leg grows as
$$ \sigma \propto \frac{L^{3}}{L^{2}} = L . $$ {#eq:scl-stress-size}
The law holds for isometric scaling in one material, under the same gravity, and for the same kind of load. A body twice as tall has twice the stress in its bones. The strength of bone does not change with size, so the margin to failure gets smaller as the body grows (@fig:scl-stress-size).

::: figure fig:scl-stress-size {fig=f1-07-stress-size width=1}
The stress in the thigh bone of a person who stands on one leg, scaled to other heights in the same shape, on log axes. The dashed line is the estimate of Haldane for the stress at which the bone breaks. Tests on compact bone give a much higher strength. The dots mark the person and the giant of @ex:scl-giant.
:::

::: example ex:scl-giant (The leg of a giant)
A person of mass 70 kg stands on one leg. The bone wall of the shaft of the thigh bone has a cross-section of about $\qty{4.0}{cm^2}$. A giant of the same shape is 10 times taller. Find the stress in the bone for both.

*The person.* $\sigma = 70 \times 9.80665/(\qty{4.0e-4}{m^2}) = \qty{1.7}{MPa}$.

*The giant.* The weight is $10^{3}$ times larger and the cross-section $10^{2}$ times larger, so $\sigma = \qty{17}{MPa}$.

*Meaning.* Haldane told this story of two giants 10 times as tall as a person [@haldane1926]. Each square unit of their bone carries 10 times the weight. He noted that a human thigh bone breaks under about 10 times the weight of the body. So the giants would break their thighs at each step.
:::

By the estimate of Haldane, the bone breaks at 10 times the stress of standing, at 17 MPa. This is not the strength of bone. Small pieces of the compact bone of the human thigh, pushed along the bone in tests, break at about 150 MPa to 205 MPa [@morgan2018]. This is about 10 times more. The two values differ because a leg bone in use is not a column that carries only the weight. When a person walks or runs, the impacts and the muscles push on the bone and bend it, so the stress in its wall is much more than the weight over the area. The giants still break their thighs, because the stress from each kind of load grows as $L$ by @eq:scl-stress-size.

Real animals do better than this simple law. Biewener measured the stress in the leg bones of mammals from 0.1 kg to 300 kg in hard exercise [@biewener1989]. The peak stress did not depend on the size, and the bones had a safety factor of 2 to 4 in all of them. For a human thigh bone with the strength of the tests above, a safety factor of 2 to 4 means a peak stress of about 40 MPa to 100 MPa in hard exercise. This is 20 to 60 times the stress of a person who stands on one leg. Large mammals stand and run with straighter legs. Then the force of the ground passes closer to the joints, and the muscles and the bones carry less force. A change of shape, not a stronger material, saves the large animal.

A person of a fixed shape has a safety factor of 2 to 4 in hard exercise. By @eq:scl-stress-size, a person 2 to 4 times larger in the same shape and posture would have a safety factor of 1, and the bones would break in hard exercise.

## Galileo's bones

Galileo drew a bone and a bone 3 times longer that does the same work for an animal 3 times larger [@galilei1914]. For the same stress, the cross-section must grow as the weight, so $d^{2} \propto L^{3}$ for a diameter $d$, and
$$ d \propto L^{3/2} . $$ {#eq:scl-bone}
A bone 3 times longer must be $3^{3/2} = 5.2$ times thicker, not 3 times (@fig:scl-galileo-bones). It is then $\sqrt{3} = 1.7$ times thicker for its length than the small bone. The large bone looks heavy and short for its length, as Galileo said.

::: figure fig:scl-galileo-bones {fig=f1-07-galileo-bones width=1}
Galileo's two bones, redrawn. Left: a small bone. Middle: the same bone 3 times larger in each length. Right: a bone 3 times longer and thick enough for the same stress under a weight 27 times larger.
:::

## How tall can a column be?

A column of height $h$ and one cross-section carries its own weight. The stress at its foot is the weight over the area, $\rho g h$. It breaks when this is the strength $\sigma_\text{max}$ of the material, so its height is at most
$$ h_\text{max} = \frac{\sigma_\text{max}}{\rho g} . $$ {#eq:scl-column}
For granite with $\sigma_\text{max} = \qty{200}{MPa}$ and $\rho = \qty{2700}{kg/m^3}$, $h_\text{max} = \qty{7.6}{km}$. The law holds for a column that does not bend. A thin column bends sideways and falls long before its foot is crushed. A column that is wider at its foot can be taller, because each level carries only the weight above it on its own area.

For wood, with a strength of about 40 MPa along the grain and $\rho = \qty{500}{kg/m^3}$, the crushing height is 8.2 km. So the crushing of the wood does not limit trees. The bending in the wind and the lift of the water to the leaves do. Koch and his colleagues studied the redwoods of California, among them the tallest tree known in 2004, of 112.7 m [@koch2004]. From the water stress in the leaves at the top, they estimated the maximum height of a tree to be 122 m to 130 m.

## The records of weightlifting

The force of a muscle grows with its cross-section, as a rope does. For lifters of one shape, the force of the muscles and the mass that they can lift should grow as $L^{2}$, so as $M^{2/3}$, where $M$ is the mass of the body. A heavier lifter lifts more, but less for each kilogram of the body. This is Galileo's small dog that carries two or three dogs of its size, against the horse that cannot carry one [@galilei1914].

The International Weightlifting Federation (IWF) holds its contests in classes of body mass. The data set `iwf-records` has the world records of the total in the classes of 2018 to 2025 [@iwf2025]. The total is the sum of the two lifts. @fig:scl-records shows the records against the upper limit of each class.

::: figure fig:scl-records {fig=f1-07-records width=1 interactive=scl-records}
The world records of the total in weightlifting against the upper limit of the class, on log axes, for men and for women, 2018 to 2025. Each horizontal bar spans the range of body mass of the class. The lines are the fits by least squares; the dashed line has the slope 2/3.
:::

The fit by least squares of $\log$ total against $\log M$ gives the exponent $0.558 \pm 0.035$ for the nine classes of men and $0.588 \pm 0.050$ for the eight classes of women. The class above the last limit has no upper limit and is not in the fit. Nor is the women's class of 87 kg, whose record is a level that the IWF set and that no lifter reached.

The exponent of the men is 3.1 standard uncertainties below $\frac{2}{3}$, and that of the women is 1.6 below. The law of $\frac{2}{3}$ assumes lifters of one shape, and heavy lifters are not scaled copies of light ones. A larger part of their mass is fat, which adds weight but no force. So their strength grows more slowly than $M^{2/3}$. The fit also uses the limit of each class as the mass of the lifter. Most lifters in a contest are close to the limit of their class, so the error of this choice is small.

::: example ex:scl-lifter (From one class to another)
The record of the men's class of 61 kg is 318 kg. Predict the record of the class of 102 kg with the law of $\frac{2}{3}$, and compare it with the record, 413 kg.

*The law.* $318 \times (102/61)^{2/3} = 318 \times 1.409 = \qty{448}{kg}$.

*The record.* The prediction is 8 % above the record. The line of the fit of @fig:scl-records gives 426 kg, 3 % above.

*Meaning.* The law of $\frac{2}{3}$ gives the record of a class 1.7 times heavier to within 8 %. The fitted exponent, from all nine classes, is closer.
:::

::: check chk:scl-strength
1. A rope of steel holds 20 kN. A rope of the same steel with twice the diameter holds how much?
2. A dog and a horse have one shape, and the horse is 4 times taller. Find the ratio of the stress in their legs.
3. Find the maximum height of a column of steel with $\sigma_\text{max} = \qty{250}{MPa}$ and $\rho = \qty{7850}{kg/m^3}$.
:::
