---
title: "Labs: the slip of a ladder and the leaning tower"
---

How well does the rigid body do on your own table, and how well on a real tower? In the first lab you measure two coefficients of friction. With @eq:ladder-slip you predict the slip angle of a stick that leans on a box, and then you lower the stick until it slips. In the last one you take the published values of the Tower of Pisa. You compare the tilt at which a rigid tower would tip with the tilt that the real tower reached.

::: lab lab:ladder-slip (The slip angle of a ladder) {kind=home kit=phone}
*Goal.* Measure the coefficients of static friction $\mu_f$ at the foot and $\mu_w$ at the top of a stick that leans on a box. Predict its slip angle with @eq:ladder-slip, measure the slip angle, and compare the two to within $3^\circ$.

*Kit.* A wooden metre stick, or a ruler of at least $\qty{50}{cm}$. A phone with the free app phyphox, and masking tape. A large cardboard box filled with books, so that it does not move, and a stiff board of about $\qty{60}{cm}$. Sheets of paper and a piece of smooth cloth, such as a cotton shirt. A thin plastic folder.

::: safety
The stick falls flat on the table when it slips, with the phone taped to it. Work on a stable table, far from its edge, and put a folded towel on the table on each side of the stick, where it falls. Tape the phone firmly. Keep your free hand above the stick, ready to catch it, and keep your face away from the top of the stick.
:::

*Method, the coefficients.*

1. Tape the phone flat on the stick, at its middle. The centre of gravity of the stick and the phone is then still at the middle, and @eq:ladder-slip holds: it needs only the centre of gravity at the middle, not a uniform stick.
2. Tape a sheet of paper on the board. Lay the stick on it and tilt the board slowly, as in @lab:friction-tilt, with phyphox "Inclination". The angle $\theta_s$ at which the stick starts to slide gives $\mu_f = \tan\theta_s$. Make ten runs.
3. Do the same on the cloth, and on the side of the box. For the box, lay it on its side and tilt it, with the stick on the face that is the wall in the next part. This gives $\mu_w$. Make ten runs of each.

*Method, the slip angle.*

1. Tape a sheet of paper on the table, against the side of the box. Stand the stick on the paper with its top against the side of the box, at about $80^\circ$, as in @fig:ladder-lab-setup. The top must touch the flat side of the box, not its upper edge, so the box must be higher than the top of the stick.
2. Start the recording of "Inclination". Move the foot of the stick away from the box by about $\qty{5}{mm}$, let go, and wait two seconds. Do this again and again. With a metre stick, each step lowers the stick by less than half a degree.
3. At some step the foot slides and the stick falls. In the record, the last level part before the fall is the slip angle of the run. Make ten runs.
4. Repeat with the cloth under the foot, and with the plastic folder taped on the side of the box.

*A sample record.* The numbers below come from a simulated run, computed from the model with random errors. They are not a measurement. Make your own runs and use your own numbers. The table gives the means of ten runs with their standard errors, and the prediction of @eq:ladder-slip with the uncertainty that the errors of $\mu_f$ and $\mu_w$ give.

| Foot, top | $\mu_f$ | $\mu_w$ | Predicted | Simulated |
| --- | --- | --- | --- | --- |
| paper, box | $0.35 \pm 0.01$ | $0.30 \pm 0.01$ | $52.0^\circ \pm 0.9^\circ$ | $50.9^\circ \pm 0.5^\circ$ |
| cloth, box | $0.55 \pm 0.02$ | $0.30 \pm 0.01$ | $37.2^\circ \pm 1.2^\circ$ | $36.4^\circ \pm 0.6^\circ$ |
| paper, plastic | $0.35 \pm 0.01$ | $0.15 \pm 0.01$ | $53.5^\circ \pm 0.8^\circ$ | $52.7^\circ \pm 0.5^\circ$ |

::: figure fig:ladder-lab-setup {fig=m1-10-ladder-lab-setup width=1}
The set-up of @lab:ladder-slip. A metre stick with a phone taped at its middle leans against the side of a box full of books. Its foot stands on a sheet of paper taped to the table. The foot moves away from the box in steps of about $\qty{5}{mm}$, and the phone records the angle $\theta$ of the stick. Towels on the table catch the stick when it falls.
:::

*Analysis.* The uncertainty of the prediction comes almost all from $\mu_f$. The derivative of @eq:ladder-slip gives $\partial\theta_\text{min}/\partial\mu_f \approx -89^\circ$ for each unit of $\mu_f$ at $\mu_f = 0.35$, so an error of $0.01$ in $\mu_f$ gives $0.9^\circ$, while an error of $0.01$ in $\mu_w$ gives only $0.1^\circ$. @fig:ladder-lab-data shows the three pairs. In the simulated record, each measured angle is about $1^\circ$ below its prediction, which is about one combined uncertainty, $0.9^\circ$ to $1.3^\circ$. All three lie on the same side, and this suggests a small error of method. Two causes are likely. Each step of the foot gives the stick a small jerk, which can start the slip a little early. And the tilt method measures the friction of the flat face of the stick, while the foot touches the paper with its end. Change one of these and see if the difference changes.

::: figure fig:ladder-lab-data {fig=m1-10-ladder-lab-data width=1}
A simulated run of @lab:ladder-slip, not a measurement. The simulated slip angle against the predicted one for the three pairs of surfaces, with error bars of one standard error for the simulated angles and of one standard uncertainty for the predictions. The diagonal line is the place where the two agree. The three points lie about $1^\circ$ below it.
:::
:::

::: lab lab:stick-fingers (A metre stick on two fingers) {kind=activity kit=kitchen}
Hold a metre stick level on your two index fingers and move the fingers slowly toward each other, as in @fig:meter-stick-fingers. Start with the fingers at different distances from the middle. Watch which finger slides, and read the mark where they meet. Then tape a heavy spoon or a set of keys near one end and do it again. Explain with the torques about the centre of gravity why the fingers always meet under it.
:::

::: lab lab:leaning-tower (The tilt of the Tower of Pisa) {kind=data data=pisa-tower}
*Goal.* Use the published values of the Tower of Pisa to find the tilt at which a rigid tower on rigid ground would tip. Compare it with the tilt of $5.5^\circ$ at which the real tower was close to failure, and follow the works that reduced its tilt.

*The data.* The data set `pisa-tower` holds the values of @burland2009. In 1993 the tower weighed $W = \qty{142}{MN}$, its centre of gravity was $h = \qty{22.6}{m}$ above the foundation, and it leaned at $5.5^\circ$ to the south. The foundation is a ring of $\qty{19.60}{m}$ outer and $\qty{4.5}{m}$ inner diameter. The paper gives the overturning moment of the weight about the centre of the base, $\qty{327}{MN m}$, and the mean pressure under the foundation, about $\qty{500}{kPa}$. The file `rotation.csv` gives the reduction of the tilt since 1993, and `works.csv` the dates of the works.

*Analysis.*

1. *The rigid limit.* A rigid tower on rigid ground tips when its centre of gravity is above the south edge of its base, $\qty{9.80}{m}$ from the centre. By the same reasoning as @eq:tipping-angle, $\tan\phi_\text{tip} = 9.80/22.6$, so $\phi_\text{tip} = 23.4^\circ$, four times the tilt of 1993.
2. *The lever arm of the weight.* At $5.5^\circ$ the centre of gravity of a straight tower is $\qty{22.6}{m} \times \sin 5.5^\circ = \qty{2.17}{m}$ to the south of the centre of the base. The published moment gives $\qty{327}{MN m}/\qty{142}{MN} = \qty{2.30}{m}$. The two agree to 6 percent. The tower is not a straight uniform cylinder, so a small difference is no surprise.
3. *The pressure under the base.* The area of the ring is $\tfrac{\pi}{4}\big((\qty{19.60}{m})^2 - (\qty{4.5}{m})^2\big) = \qty{286}{m^2}$, and $W/A = \qty{497}{kPa}$, as the paper gives. The weight does not act at the centre of the base, so the pressure is not uniform. The paper gives about $\qty{1000}{kPa}$ at the south edge, where the soil was close to giving way, and close to zero at the north edge.
4. *The works.* Plot the reduction of the tilt against the year, as in @fig:pisa-margin. By September 2008 the works had reduced the tilt by $1948$ arc seconds, $0.54^\circ$, about one tenth of the tilt of 1993. Before the works the tilt grew by about $6$ arc seconds a year.

::: figure fig:pisa-margin {fig=m1-10-pisa-margin width=1}
The reduction of the tilt of the Tower of Pisa since 1993, in arc seconds to the north, from the values that @burland2009 prints. The shaded bands are the works: the lead on the north side in 1993, the two stages of underexcavation from 1999 to 2001 and the drainage of 2002. The dashed line is the trend of 1990, a growth of the tilt by 6 arc seconds a year, drawn forward as if nothing had been done. The dots between 1994 and 2002 are joined by a straight line only to guide the eye; the paper gives the full record.
:::

*Conclusion.* The rigid model of this chapter puts the limit at $23^\circ$. The real tower came close to failure at $5.5^\circ$, because the soft ground under its south edge gave way under twice the mean pressure. Each small increase of the tilt moved more of the weight onto that ground. The limit was set by the soil, not by the geometry. The works did not make the soil stronger. They moved the centre of gravity back to the north by $\qty{22.6}{m} \times \sin 0.54^\circ = \qty{0.21}{m}$, enough to reduce the pressure at the south edge and to stop the growth of the tilt.
:::
