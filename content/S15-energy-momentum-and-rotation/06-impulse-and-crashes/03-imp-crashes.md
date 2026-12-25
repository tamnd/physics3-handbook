---
title: Crumple zones and airbags
---

In a crash test, a new car is driven into a concrete block while cameras film it. The front folds up like a sheet of paper, and the cabin behind it stays whole. Engineers design the front to crumple in this way. This section takes the record of one real test and the impulse-momentum theorem of @sec:imp-impulse. Together they show why a car that crumples protects the people inside it.

## A crash pulse from a real test

The record comes from test 10146 of NHTSA, the road safety agency of the United States [@nhtsa10146]. A 2018 Toyota Camry of \qty{1719}{kg} hit a rigid barrier at \qty{57.09}{km/h}, that is $v_\text{initial} = \qty{15.86}{m/s}$. Four accelerometers sat on the cross member of the rear seat, inside the cabin, and the data set gives their readings every millisecond. We take forward as the positive direction, so the crash gives a negative acceleration. @fig:imp-crash-pulse (a) plots the right primary sensor, with a grey band that covers all four sensors. A graph of the acceleration of a car against time in a crash is called a *crash pulse*.

The pulse falls fast to a peak of \qty{-388}{m/s^2} at \qty{0.066}{s}, and it is almost over by \qty{0.10}{s}. After that time the acceleration stays smaller than $3g$ in size.

How do we get the change of velocity from this graph? @sec:snd-changing-force showed that it is the area under the acceleration-time graph. Each reading holds for \qty{1}{ms}, so the area is a row of thin strips. The area of one strip is its acceleration times \qty{0.001}{s}. Add the 201 strips from $t = 0$ to the end of the record, and you get $\Delta v = \qty{-18.32}{m/s}$. This is the same as counting the squares under the curve, but a computer does the counting.

The four sensors do not read exactly alike. They give $\Delta v$ from \qty{-17.91}{m/s} to \qty{-18.40}{m/s}, a change of \qty{64.5}{km/h} to \qty{66.2}{km/h} in size, and this spread sets the uncertainty of the result.

The size of $\Delta v$ is larger than the impact speed of \qty{15.86}{m/s}, because the car did not only stop. @fig:imp-crash-pulse (b) starts at \qty{15.86}{m/s} and adds the strips one at a time. The velocity reaches zero at \qty{0.074}{s}, and at the end of the record $v_\text{final} = \qty{-2.5}{m/s}$. The car bounced back off the barrier, and a bounce needs a larger change of velocity than a stop, as for the ball of @ex:imp-bounce.

::: figure fig:imp-crash-pulse {fig=s15-06-crash-pulse width=1}
The crash pulse of the Camry, with forward positive. (a) The acceleration of the right primary sensor, and a grey band that covers all four sensors. The shaded area is the change of velocity, and the dashed rectangle over \qty{0.10}{s} has the same area. (b) The velocity found by adding the strips. It passes zero and ends below it, because the car bounces back.
:::

::: example ex:imp-camry (The mean acceleration of the Camry)
Find the mean acceleration of the Camry in the crash of @fig:imp-crash-pulse, in units of $g$. Compare it with the peak.

Inputs: $\Delta v = \qty{-18.32}{m/s}$ from the strips; $\Delta t = \qty{0.10}{s}$, the length of the pulse, read from the graph to about \qty{0.01}{s}; peak acceleration \qty{-388}{m/s^2}; $g = \const{g}$.

Estimate: a change of \qty{18}{m/s} in \qty{0.1}{s} is \qty{180}{m/s^2}, about $18g$.

*The mean acceleration.* The acceleration is far from steady during the pulse, so @eq:acc-definition gives its mean value over $\Delta t$:
$$ a = \frac{\Delta v}{\Delta t} = \frac{\qty{-18.32}{m/s}}{\qty{0.10}{s}} = \qty{-183.2}{m/s^2} . $$

*In units of $g$.* Divide by $g$:
$$ \frac{a}{g} = \frac{\qty{-183.2}{m/s^2}}{\const{g}} = -18.68 . $$
So the mean acceleration is about $19g$, backward. The time is known to about 10 %, so the result is $19g \pm 2g$ (@sec:msr-how-sure). The four sensors give $18.3g$ to $18.8g$, well inside this range.

*The peak.* The peak of \qty{-388}{m/s^2} is $39.6g$ in size, about twice the mean. The other three sensors peak higher, up to $47g$.

Units: metres per second divided by seconds is m/s². A value in m/s² divided by $g$ in m/s² has no unit.

Check: the result agrees with the estimate, and the mean is smaller than the peak, as it must be. The dashed rectangle of @fig:imp-crash-pulse (a), $19g$ high over \qty{0.10}{s}, has about the same area as the pulse.
:::

## The same change of momentum, a longer time

Now think of a person of \qty{70}{kg} in the front seat of the Camry. The impulse-momentum theorem of @sec:imp-impulse, @eq:imp-theorem, says that the impulse of the net force on the person equals the change of their momentum, $F_\text{avg} \Delta t = \Delta p$. So the mean net force on the person is
$$ F_\text{avg} = \frac{\Delta p}{\Delta t} . $$
The person must lose all of their forward momentum, so $\Delta p$ is fixed by their mass and the crash speed. Only $\Delta t$ is left to choose, and a longer time gives a smaller mean force. This answers the question in the Predict box of the chapter opening.

The seat holds the person up against their weight, so the upward and downward forces balance. The net force is then the backward force of the belt, with a little help from the seat.

::: example ex:imp-person (A person stopped in 0.10 s and in 0.010 s)
A person of \qty{70}{kg} rides in the Camry at the crash speed, @fig:imp-ex-person. Find the mean net force on the person for a stop in \qty{0.10}{s}, held by a seat belt. Then find it for a stop in \qty{0.010}{s}, against the steering wheel with no belt. Take forward as positive.

Inputs: $m = \qty{70}{kg}$; $v_\text{initial} = \qty{15.86}{m/s}$; $v_\text{final} = 0$; $\Delta t = \qty{0.10}{s}$ and \qty{0.010}{s}; $g = \const{g}$.

Estimate: the momentum is about $\qty{70}{kg} \times \qty{16}{m/s} = \qty{1120}{kg m/s}$. To lose it in \qty{0.1}{s} needs a force of about \qty{11000}{N}.

*The change of momentum.* Before the crash, the person has
$$ p_\text{initial} = m v_\text{initial} = \qty{70}{kg} \times \qty{15.86}{m/s} = \qty{1110}{kg m/s} , $$
and after it $p_\text{final} = 0$. So $\Delta p = p_\text{final} - p_\text{initial} = \qty{-1110}{kg m/s}$.

*The mean net force.* With the belt,
$$ F_\text{avg} = \frac{\Delta p}{\Delta t} = \frac{\qty{-1110}{kg m/s}}{\qty{0.10}{s}} = \qty{-11100}{N} \approx \qty{-11.1}{kN} . $$
With no belt, the same change of momentum in \qty{0.010}{s} needs $F_\text{avg} = \qty{-1110}{kg m/s} / \qty{0.010}{s} = \qty{-111000}{N} \approx \qty{-111}{kN}$. Both forces are negative: they point backward, against the motion.

*Compared with the weight.* The weight of the person is $m g = \qty{70}{kg} \times \const{g} = \qty{686.7}{N}$. So the mean force is about 16 times the weight with the belt, and about 160 times the weight with no belt.

Units: kg m/s divided by s is kg m/s², which is the newton.

Check: a time ten times shorter gives a force ten times larger, and both stops have the same impulse, \qty{-1110}{N s}. For a steady force, the person moves $\tfrac{1}{2} v_\text{initial} \Delta t$ while stopping (@sec:acc-area): \qty{0.79}{m} with the belt and \qty{7.9}{cm} with no belt. The front of the Camry crushed by about half a metre, and a belt gives a little, so \qty{0.79}{m} is a fair distance.
:::

::: figure fig:imp-ex-person {fig=s15-06-ex-person width=0.9}
The person of @ex:imp-person, with forward positive. Before the stop, the momentum $\mathbf{p}$ of the person points forward. (a) The belt pulls back on the person while the front of the car crumples. (b) With no belt, the person moves on until the steering wheel stops them, in a much shorter time.
:::

@fig:imp-pulse shows the two stops as force-time graphs. The two pulses have the same area, the impulse of \qty{-1110}{N s}, but the short one goes ten times deeper. Real pulses are not flat, so the figure draws each one with a peak twice its mean, as for the Camry. In the moving version, a slider stretches the pulse in time, and you can see the peak fall while the area stays the same.

::: figure fig:imp-pulse {fig=s15-06-pulse width=0.9 interactive=imp-pulse}
Two force-time graphs for the person of @ex:imp-person, with forward positive. The shaded areas are equal. The stop in \qty{0.010}{s} needs a force ten times larger than the stop in \qty{0.10}{s}. The dashed lines mark the mean forces.
:::

This is the job of the front of the car. A **crumple zone** is the front or back part of a car that is built to fold up in a crash, in a controlled way. As it folds, the cabin stops over a longer time and a longer distance [@urone2022, Section 8.2]. So the force on the cabin and on the belted people in it is smaller. @eq:kpe-braking tells the same story with energy: for the same kinetic energy, a longer stopping distance means a smaller force.

Many people think that a stiffer car is safer, because a stiff car is damaged less. But a car that does not crumple stops in a much shorter time. The people inside have the same change of momentum, so the forces on them are much larger. The crumpled metal is the cost of a smaller force: the car is damaged so that the people are not.

## Seat belts, airbags and helmets

A crumple zone helps only the people who slow down with the cabin. A person with no belt keeps moving forward at the crash speed, as the first law says (@sec:inr-inertia), while the cabin stops around them. Then the wheel, the dashboard or the windscreen stops them in about a hundredth of a second, as in @ex:imp-person. A seat belt holds the person to the seat, so they share the longer stop of the cabin. The belt is wide, and it crosses the hips and the chest, so it spreads the force over strong parts of the body.

An airbag adds more time and more area for the head and the chest, @fig:imp-airbag-helmet (a). In a crash, gas fills the bag in front of the person in a moment. As the head pushes into the bag, gas escapes through vents in its sides. So the bag gives way and does not throw the head back. A bag with no vents would act like a spring and bounce the head, and a bounce needs a larger impulse than a stop. The vented bag stops the head over a longer distance and time, and it spreads the force over the whole face.

A helmet does the same job for a head that hits the road, @fig:imp-airbag-helmet (b). Its hard outer shell spreads the force of the blow over a wide area of the layer below. That layer is a thick foam liner, which crushes as the head moves into it. The head stops over the depth of the crushed foam, not at once, so the mean force on it is smaller. The crushed foam does not spring back, so a helmet that has taken a hard blow cannot protect the head as well again.

::: figure fig:imp-airbag-helmet {fig=s15-06-airbag-helmet width=1}
Two ways to make the stop of a head longer and softer, in section. (a) The head presses into an airbag, and gas leaves through the vents. (b) In a helmet, the hard shell spreads the blow, and the foam liner crushes under it.
:::

What do the belt, the airbag and the helmet have in common? Each one makes $\Delta t$ longer for the same $\Delta p$, and each one spreads the force over a larger area of the body. The mean force does not tell the whole story. The peak force is larger than the mean, about twice for the Camry. And an injury depends on the force on each part of the body, not on the total.

Chapter 7 follows two bodies that hit each other, such as two cars, with the momentum of both. M1 chapter 5 uses the same crash test at university level, and B1 chapter 3 looks at bounces and rackets in everyday life.

::: check chk:imp-crashes
1. A car hits a wall at \qty{10}{m/s} and stops in \qty{0.080}{s}. Find its mean acceleration in units of $g$.
2. Why is the size of the change of velocity of the Camry larger than its impact speed?
3. The person of @ex:imp-person stops in \qty{0.20}{s} instead of \qty{0.10}{s}. Find the mean net force on the person.
4. Why does an airbag have vents?
5. A friend says that a car with a stiff front is safer than a car that crumples. What do you tell your friend?
:::
