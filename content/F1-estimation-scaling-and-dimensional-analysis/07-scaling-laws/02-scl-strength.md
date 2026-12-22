---
title: Strength and size
---

The giant of the stories has the shape of a person and is ten times taller. Can such legs hold up such a body? To answer, we need a number that says how hard a leg is loaded. A thick leg carries a load more easily than a thin one, because each square centimetre of its bone carries less of it. So we divide the force $F$ by the area $A$ of the cross-section. The result is the stress,
$$ \sigma = \frac{F}{A} , $$ {#eq:scl-stress}
in pascals. Every material breaks or yields at some stress, and that stress is its strength. The strength belongs to the material, not to the size of the part. A thick rope of steel holds more force than a thin one, but both break at the same stress.

## The stress grows with the size

Now let the body grow and keep its shape and its material. Its weight grows as $L^{3}$, but the cross-section of its legs grows only as $L^{2}$. So the stress in a leg grows as
$$ \sigma \propto \frac{L^{3}}{L^{2}} = L . $$ {#eq:scl-stress-size}
A body twice as tall has twice the stress in its bones. The bone itself is no stronger than before, so a larger body stands closer to failure (@fig:scl-stress-size). The law holds for isometric scaling in one material, under the same gravity, and for the same kind of load.

::: figure fig:scl-stress-size {fig=f1-07-stress-size width=1}
The stress in the thigh bone of a person who stands on one leg, scaled to other heights in the same shape, on log axes. The dashed line is the estimate of Haldane for the stress at which the bone breaks. Tests on compact bone give a much higher strength. The dots mark the person and the giant of @ex:scl-giant.
:::

::: example ex:scl-giant (The leg of a giant)
A person of mass 70 kg stands on one leg. The bone wall of the shaft of the thigh bone has a cross-section of about $\qty{4.0}{cm^2}$. A giant of the same shape is 10 times taller. Find the stress in the bone for both.

*The person.* $\sigma = 70 \times 9.80665/(\qty{4.0e-4}{m^2}) = \qty{1.7}{MPa}$.

*The giant.* The weight is $10^{3}$ times larger and the cross-section $10^{2}$ times larger, so $\sigma = \qty{17}{MPa}$.

*Meaning.* Haldane told this story of two giants 10 times as tall as a person [@haldane1926]. Each square unit of their bone carries 10 times the weight. He noted that a human thigh bone breaks under about 10 times the weight of the body. So the giants would break their thighs at each step.
:::

Haldane's number needs care. By his estimate, the bone breaks at 10 times the stress of standing, so at 17 MPa. But small pieces of compact bone from the human thigh, pushed along the bone in tests, hold until about 150 MPa to 205 MPa [@morgan2018]. That is about ten times more. Why are the two so far apart? A leg in use is not a column that carries only the weight. When you walk or run, the impacts and the muscles push on the bone and bend it. The stress in its wall is then much more than the weight over the area. This does not save the giants, because the stress from each kind of load grows as $L$ by @eq:scl-stress-size.

If the stress grows with the size, how can a horse run at all? Biewener measured the stress in the leg bones of mammals from 0.1 kg to 300 kg in hard exercise [@biewener1989]. The peak stress did not grow with the size. In all of them, the bone could take 2 to 4 times the peak stress before it failed. This ratio is the safety factor. The large mammals get it from their posture: they stand and run with straighter legs. The force of the ground then passes closer to the joints, and the muscles and the bones carry less force. A change of shape, not a stronger material, saves the large animal.

The giant has no such help, because it keeps the shape and the posture of a person. Take the strength of the tests above and a safety factor of 2 to 4 in hard exercise. The peak stress in your thigh bone is then about 40 MPa to 100 MPa. That is 20 to 60 times the stress when you stand on one leg. By @eq:scl-stress-size, a person only 2 to 4 times larger would use up the whole margin, and the bones would break in hard exercise. A giant ten times larger is far beyond that size.

## Galileo's bones

How thick must the bones of a giant be? Galileo asked this for an animal 3 times larger, and he drew the answer: a small bone, and beside it a bone 3 times longer that does the same work in the large animal [@galilei1914]. For the same stress, the cross-section must grow as the weight, so $d^{2} \propto L^{3}$ for a diameter $d$, and
$$ d \propto L^{3/2} . $$ {#eq:scl-bone}
A bone 3 times longer must be $3^{3/2} = 5.2$ times thicker, not 3 times (@fig:scl-galileo-bones). It is then $\sqrt{3} = 1.7$ times thicker for its length than the small bone. The large bone looks heavy and short for its length, as Galileo said.

::: figure fig:scl-galileo-bones {fig=f1-07-galileo-bones width=1}
Galileo's two bones, redrawn. Left: a small bone. Middle: the same bone 3 times larger in each length. Right: a bone 3 times longer and thick enough for the same stress under a weight 27 times larger.
:::

## How tall can a column be?

Stack stone on stone in a straight column. At some height, the weight of the column crushes the stone at its foot. To find this height, take a column of height $h$ with the same cross-section all the way up. The stress at its foot is the weight over the area, $\rho g h$. The column breaks when this is the strength $\sigma_\text{max}$ of the material, so its height is at most
$$ h_\text{max} = \frac{\sigma_\text{max}}{\rho g} . $$ {#eq:scl-column}
For granite with $\sigma_\text{max} = \qty{200}{MPa}$ and $\rho = \qty{2700}{kg/m^3}$, $h_\text{max} = \qty{7.6}{km}$. The law holds for a column that does not bend. A thin column bends sideways and falls long before its foot is crushed. A column that is wider at its foot can be taller, because each level carries only the weight above it on its own area.

For wood, with a strength of about 40 MPa along the grain and $\rho = \qty{500}{kg/m^3}$, the crushing height is 8.2 km. So the crushing of the wood does not limit trees. The bending in the wind and the lift of the water to the leaves do. Koch and his colleagues studied the redwoods of California, among them the tallest tree known in 2004, of 112.7 m [@koch2004]. From the water stress in the leaves at the top, they estimated the maximum height of a tree to be 122 m to 130 m.

## The records of weightlifting

Does the law of strength hold for people? Weightlifting is a good test, because people of many sizes do the same lift with all their force. The force of a muscle grows with its cross-section, as that of a rope does. For lifters of one shape, the mass that they can lift should then grow as $L^{2}$. With $M$ for the mass of the body, this is $M^{2/3}$. A heavier lifter lifts more, but less for each kilogram of the body. Galileo saw the same in animals: a small dog carries two or three dogs of its size, and a horse cannot carry even one horse [@galilei1914].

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
