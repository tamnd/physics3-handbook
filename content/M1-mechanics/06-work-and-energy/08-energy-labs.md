---
title: "Labs: a rubber-band bungee and a crash pulse"
---

Two labs test the energy balance of this chapter. The first is a home lab: you measure the force of a chain of rubber bands, compute the work it can store, and predict how far a falling bottle stretches it. The second is a data lab: you take the acceleration of a car in a crash test and follow its kinetic energy into the crush of the car.

::: lab lab:rubber-band-bungee (A rubber-band bungee) {kind=home kit=kitchen}
*Goal.* Measure the force-stretch curve of a chain of rubber bands. Use the area under it to predict the lowest point of a bottle that falls on the chain, and compare the prediction with a video of the drop.

*Kit.* Five to eight equal rubber bands, a kitchen scale that reads to 1 g, a ruler or a tape measure, string and tape. Two closed bottles: a full one of \qty{1.5}{L} and a small one of \qty{0.33}{L}. A phone that films at 60 frames per second or more.

::: safety
A stretched band can snap and hit the eyes: keep your face away from the line of a stretched band, and wear glasses if you have them. Fix the top of the chain to something that cannot fall, such as the handle of a closed door or a broom handle across two heavy chairs. Put a cushion or a folded towel under the drop, and keep feet and anything fragile out of the space below the bottle. Check each loop and knot before each drop.
:::

*Method, the force.* Loop the bands into a chain and hang it from the fixed point. Put the scale on a stack of thin books. Tie the large bottle to the lower end of the chain and stand it on the scale, so that the chain is straight but not stretched. Read the scale, $m_0$, and mark the length $L_0$ of the chain. Now lower the scale and the bottle in steps of \qty{1}{cm}: take books away from under the scale. The chain stretches by $s$, the drop of the scale. The chain then holds part of the weight, and the scale reads less, $m_s$. The force of the chain is $F = (m_0 - m_s)\,g$. Go on until the scale reads about zero. @fig:bungee-force-curve shows the set-up and the kind of curve you will get.

::: figure fig:bungee-force-curve {fig=m1-06-bungee-force-curve width=1}
(a) The force measurement: the chain of bands holds the large bottle, which stands on the kitchen scale. As books come away from under the scale, the bottle goes down, the chain stretches by $s$, and the scale reads less by $F/g$. (b) The shape that a force-stretch curve of rubber bands often has: steep at first, then softer, then stiff again. This curve is a sketch, not a measurement. The trapezoids show how to add up the area from your points.
:::

*Analysis.* Plot $F$ against $s$ with error bars: about \qty{2}{mm} in $s$ from the ruler, and in $F$ the step of the scale times $g$, plus the drift of the reading. The work that the chain stores when it stretches to $s$ is the area under the curve, by @eq:work-one-dimension. Add it up with the trapezoid rule: $A(s_n) = \sum_{j=1}^{n} \tfrac12 (F_{j-1} + F_j)(s_j - s_{j-1})$. Then weigh the small bottle, mass $m$. Hold it at the fixed point with the slack chain tied to it, and let it fall. It falls freely through $L_0$ and then stretches the chain. At the lowest point it is at rest again, so the energy balance gives
$$ mg\,(L_0 + s_\text{max}) = A(s_\text{max}) . $$
@fig:bungee-energy-prediction shows how to read $s_\text{max}$ from your table: it is where the curve $A(s)$ meets the line $mg(L_0 + s)$.

::: figure fig:bungee-energy-prediction {fig=m1-06-bungee-energy-prediction width=0.8}
The energy balance of the drop, as a sketch. The curve is the energy $A(s)$ that the chain stores, from the area under the force curve. The straight line is the potential energy $mg(L_0 + s)$ that the bottle has lost after it falls through $L_0 + s$. The lowest point is where they meet. The band shows how the uncertainty of $A$ moves the prediction.
:::

*Comparison.* Tape a ruler or a strip of paper with marks every centimetre to the wall behind the chain. Film five drops, and read the lowest point in each video frame by frame. Compare the mean with your prediction. To find the uncertainty of the prediction, repeat the reading of $s_\text{max}$ with the area changed by its uncertainty, as in the band of @fig:bungee-energy-prediction. A good chain gives agreement to about one centimetre. If the bottle stops above the predicted point, the bands may be stiffer when they stretch fast than in your slow measurement. To test this, measure the force while you stretch the chain fast and while you let it relax slowly. If the bottle bounces less high each time, the bands turn part of the energy into internal energy.
:::

::: lab lab:crash-pulse (The energy of a crash) {kind=data data=nhtsa-crash-pulse}
*Goal.* From the acceleration of a car in a [crash test]{.idx}, find its speed and its crush distance during the crash, and follow its kinetic energy of \qty{216}{kJ}.

*Data.* The data come from test 10146 in the vehicle crash test database of the US [National Highway Traffic Safety Administration]{.idx} [@nhtsa10146]. In this test a 2018 Toyota Camry of \qty{1719}{kg} drove into a rigid concrete barrier at \qty{57.09}{km/h}, \qty{15.86}{m/s}. Four accelerometers on the cross member under the rear seat recorded the acceleration of the cabin along the car, 10 000 times a second. The file `data/M1/nhtsa-crash-pulse/extract/pulse.csv` gives the four signals in m/s², after the standard crash filter (CFC 60). It has steps of \qty{1}{ms}, from \qty{10}{ms} before contact to \qty{200}{ms} after. After the test the front of the car was \qty{0.518}{m} shorter.

*Method.* (1) Plot the four signals against time, as in @fig:crash-pulse. At each time take their mean and their standard deviation. (2) Integrate the mean acceleration with the trapezoid rule to get the speed, $v(t) = v_0 + \int_{t_0}^{t} a\,\mathrm{d}t'$, with $v_0 = \qty{15.86}{m/s}$. (3) Integrate the speed to get the distance $x(t)$ that the cabin moves after contact. (4) Plot the force of the barrier, $F = -Ma$, against $x$, and find the area under it up to the largest $x$. (5) Repeat (2) to (4) for each signal by itself, to find the spread of the results.

::: figure fig:crash-pulse {fig=m1-06-crash-pulse width=1}
The acceleration of the cabin of a 2018 Toyota Camry in a full frontal crash into a rigid barrier at \qty{57.09}{km/h}, NHTSA test 10146 [@nhtsa10146]. The curve is the mean of four accelerometers under the rear seat, and the band is one standard deviation of the four on each side. The pulse lasts about \qty{0.1}{s} and peaks at about 42 g.
:::

*Analysis.* The speed falls to zero \qty{74}{ms} after contact, as @fig:crash-v-and-x shows. At that moment the cabin has moved $x_\text{max} = \qty{0.74}{m}$ toward the barrier. The four signals give $x_\text{max}$ from \qty{0.733}{m} to \qty{0.750}{m}, so $x_\text{max} = 0.74 \pm 0.01\,\mathrm{m}$. Then the car moves back from the barrier at about \qty{2.4}{m/s}. The average force over the crush is about $\qty{216}{kJ}/\qty{0.74}{m} = \qty{290}{kN}$, 17 times the weight of the car.

::: figure fig:crash-v-and-x {fig=m1-06-crash-v-and-x width=1}
(a) The speed of the cabin, from the integral of the mean acceleration of @fig:crash-pulse. It falls from \qty{15.86}{m/s} to zero in \qty{74}{ms}, and the car then moves back at about \qty{2.4}{m/s}. (b) The distance that the cabin moves after contact. It peaks at \qty{0.74}{m} when the speed is zero. The band is the spread of the four signals.
:::

*Comparison.* By the work-energy theorem the area under $F(x)$ up to $x_\text{max}$ must equal $\tfrac12 Mv_0^2 = \tfrac12 \times 1719 \times 15.86^2\,\mathrm{J} = \qty{216}{kJ}$. Your two numbers should agree to better than 0.1 percent, as in @fig:crash-energy. That checks your integrals, not the physics. The physics is in where the energy goes. The car moves back at about \qty{2.4}{m/s}, with $\tfrac12 \times 1719 \times 2.4^2\,\mathrm{J} = \qty{5}{kJ}$, about 2 percent of the energy. The front springs back by part of its crush: compare $x_\text{max}$ with the \qty{0.518}{m} measured after the test. Nearly all the rest, about 98 percent, stays in the car as the internal energy of bent and warmed steel. A good crush zone takes the energy over a long distance, so that the force and the acceleration of the cabin stay low. Why does $x_\text{max}$ exceed the crush that the testers measured at the front, and which part of the difference is the spring-back?

::: figure fig:crash-energy {fig=m1-06-crash-energy width=1}
(a) The free-body diagram of the car during the crash: the force $\mathbf{F}$ of the barrier, the weight $\mathbf{F}_g$ and the normal force $\mathbf{F}_N$ of the floor. (b) The force of the barrier, $F = -Ma$, against the distance that the cabin moves. The shaded area up to the largest distance is \qty{216}{kJ}, the kinetic energy $\tfrac12 Mv_0^2$ before the crash. The part of the curve where the car moves back gives back a few percent of it.
:::
:::
