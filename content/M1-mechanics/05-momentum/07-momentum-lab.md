---
title: Lab
---

This chapter has two labs. In the first you film collisions of two toy cars and test the conservation of momentum with your own record. In the second you test the rocket equation on the record of a real flight.

::: lab lab:toy-car-collisions (Collisions of two toy cars) {kind=home kit=phone}
*Goal.* Measure the total momentum of two toy cars before and after a collision, with its uncertainty, for collisions that stick and collisions that bounce.

*Kit.* Two toy cars that roll freely, of $100$ to $300\ \mathrm{g}$ each. A lump of modelling clay and a strong rubber band. A kitchen scale that reads to $1\ \mathrm{g}$. A phone that films at 240 frames per second, and a second phone, a tripod or a pile of books to hold it. A metre rule or a strip of paper with marks every $10\ \mathrm{cm}$. The free program Tracker, or any program that gives the position of a point in each frame of a video.

*Set-up.* @fig:cart-lab-setup shows the set-up.

1. Weigh each car on the scale, with its clay or its rubber band. Write the masses down.
2. Lay the metre rule on a smooth level floor. The cars roll along it.
3. Fix the phone about $1\ \mathrm{m}$ above the rule, with the camera looking straight down.
4. Put a small mark of tape on the top of each car. Tracker follows the marks.

::: figure fig:cart-lab-setup {fig=m1-05-cart-lab-setup width=1}
The set-up of the lab, from the side. A phone on a stand looks straight down on a metre rule on the floor. Car A rolls toward car B, which stands still. Clay on the front of the cars makes them stick; a rubber band on car B makes them bounce. A mark of tape on each car gives Tracker a point to follow.
:::

*Method.*

1. Put clay on the front of both cars. Put car B at rest in the middle of the rule.
2. Start the video. Push car A toward car B, and let it go about $30\ \mathrm{cm}$ before it hits.
3. Stop the video when the cars have rolled $30\ \mathrm{cm}$ after the collision.
4. Repeat with a load of about $100\ \mathrm{g}$ taped on car B.
5. Replace the clay by the rubber band on car B, so that the cars bounce. Repeat steps 1 to 4.

*Analysis.*

1. In Tracker, set the scale with the metre rule and the frame rate to 240 frames per second.
2. Track the mark of each car in each frame.
3. Before the collision, fit a straight line to $x(t)$ over 12 frames for each car. The slope is the velocity.
4. After the collision, do the same. For cars that stick, fit one line to both marks.
5. Take the fits as near the collision as you can, but leave out the frames of the collision itself.
6. Compute the momentum $p = m v$ of each car and the total momentum before and after.

@fig:cart-lab-tracks shows the tracks of run 1 of the sample record below. Before the collision the two marks move on two straight lines of different slopes; after it they move on two parallel lines, because the cars move together. The frames of the collision itself lie in the grey band. They take about $12\ \mathrm{ms}$, three frames, and the fits leave them out.

::: figure fig:cart-lab-tracks {fig=m1-05-cart-lab-tracks width=1}
The positions of the marks of the two cars in run 1, one dot for each frame. The black lines are the fits over 12 frames on each side of the collision (grey band); their slopes are the velocities of the table. The error of a position, $1\ \mathrm{mm}$, is smaller than a dot.
:::

The uncertainty of a fitted velocity is about $0.02\ \mathrm{m/s}$ when the position of a mark has an error of $1\ \mathrm{mm}$ in each frame. The program of the fit gives it to you. The scale gives each mass to $1\ \mathrm{g}$. The uncertainty of one momentum is then $\sigma_p = \sqrt{(m\,\sigma_v)^2 + (v\,\sigma_m)^2}$. The uncertainties of a sum of independent terms add in squares, so the uncertainty of the total momentum is the square root of the sum of the squares of the uncertainties of its terms.

*A sample record.* The table gives the result of five runs. The record is computed from a model of such runs, as the record of the opening. Momenta are in $\mathrm{kg\,m/s}$, and each uncertainty is one standard uncertainty.

| Run | Collision | $m_A$ (kg) | $m_B$ (kg) | Total before | Total after |
| --- | --- | --- | --- | --- | --- |
| 1 | stick | 0.152 | 0.148 | $0.103 \pm 0.004$ | $0.096 \pm 0.006$ |
| 2 | stick | 0.152 | 0.148 | $0.116 \pm 0.004$ | $0.123 \pm 0.006$ |
| 3 | stick | 0.152 | 0.248 | $0.134 \pm 0.006$ | $0.144 \pm 0.008$ |
| 4 | bounce | 0.152 | 0.148 | $0.108 \pm 0.004$ | $0.102 \pm 0.004$ |
| 5 | bounce | 0.152 | 0.248 | $0.129 \pm 0.006$ | $0.140 \pm 0.006$ |

@fig:cart-lab-momentum-table plots the table. In each run the difference of the two totals is about one combined uncertainty, as it should be for random errors. So the record agrees with the conservation of momentum, for collisions that stick and for collisions that bounce. In the runs that stick, the energy of motion falls by about a half or more, but the momentum does not change.

::: figure fig:cart-lab-momentum-table {fig=m1-05-cart-lab-momentum-table width=1}
The total momentum before (open circles) and after (filled circles) each of the five runs of the sample record, with error bars of one standard uncertainty. Runs 1 to 3 stick and runs 4 and 5 bounce. In each run the two points agree within their bars.
:::

*Your record.* Make a table of your own runs. Does the total after agree with the total before within the combined uncertainty $\sqrt{\sigma_\text{before}^2 + \sigma_\text{after}^2}$? If all your totals after are smaller, look for friction. Fit closer to the collision, or measure the slowing of one car by itself and correct for it.

::: safety
Clear the floor around the track, and keep it away from stairs. Do not stand on the cars or on the rule. Keep the tripod where nobody can trip over it.
:::
:::

::: lab lab:saturn-v (The first stage of the Saturn V) {kind=data data=saturn-v-as506}
*Goal.* Test the rocket equation on the first stage of AS-506, the Saturn V of Apollo 11, and find the speed lost to gravity and drag.

*Data.* The data come from the flight evaluation report of AS-506, written by the Marshall Space Flight Center of NASA in 1969 [@msfc1969]. The report is a work of the United States government and is in the public domain. The data set `saturn-v-as506` (in `data/M1/saturn-v-as506/`) holds the numbers of the table below and the angles of the path. It also holds the thrust, the specific impulse and the flow of each engine, with the table of the report that gives each one. The speeds are in the space-fixed frame of @sec:rocket-equation, from Table 4-2 of the report. The masses are the actual total masses of the vehicle, from Table 20-1.

| Event | Range time (s) | Mass (kg) | Speed (m/s) | Predicted speed (m/s) | Altitude (km) |
| --- | --- | --- | --- | --- | --- |
| Liftoff | 0.3 | $2\,899\,008$ | 408, computed | | 0.0 |
| Centre engine cutoff | 135.2 | $1\,110\,189$ | 1979.0 | 1989.8 | 44.0 |
| Outboard engines cutoff | 161.6 | $827\,292$ | 2764.1 | 2755.6 | 66.1 |

The speed at liftoff is the speed of the pad in the rotation of the Earth, at the latitude of $28.6^\circ$. We compute it from the radius of the Earth and the length of the sidereal day. The report gives no uncertainties. Its own measure of the quality of the data is the difference between the actual and the predicted values. The masses agree with the prediction within 0.5 percent.

*Analysis.*

1. From the masses, find the mean rate at which the stage burns its mass from liftoff to the centre engine cutoff. Then find it from there to the outboard cutoff.
2. Compare the ratio of the two rates with $4/5$. After the first cutoff, four of the five engines still burn.
3. Compute the mass ratio and the speed of the rocket equation at both cutoffs, with $u = 2.594\ \mathrm{km/s}$ and the speed of the pad at the start.
4. Find the loss at each cutoff: the ideal speed minus the measured speed.
5. Compute the gravity loss $g t$ of a vertical climb at each cutoff. Is the loss that you found larger or smaller? Why?

*Results.* The two burn rates are $13\,260\ \mathrm{kg/s}$ and $10\,716\ \mathrm{kg/s}$. Their ratio is 0.81, close to $4/5$. The first rate agrees with the five F-1 engines of @sec:rocket-equation, which burn $2.59\ \mathrm{t}$ each second each. At the centre engine cutoff the ideal speed is $2.90\ \mathrm{km/s}$, the measured speed is $1.98\ \mathrm{km/s}$, and the loss is $0.92\ \mathrm{km/s}$. At the outboard cutoff the ideal speed is $3.66\ \mathrm{km/s}$, the measured speed is $2.76\ \mathrm{km/s}$, and the loss is $0.90\ \mathrm{km/s}$. @fig:saturn-v-budget shows the second budget.

::: figure fig:saturn-v-budget {fig=m1-05-saturn-v-budget width=1}
The speed budget of the first stage of AS-506 at the outboard engines cutoff. The rocket equation gives $3.25\ \mathrm{km/s}$. The stage added $2.36\ \mathrm{km/s}$ to the speed of the pad; the other $0.90\ \mathrm{km/s}$ went to gravity and drag. The three numbers are rounded, so their sum is off by $0.01\ \mathrm{km/s}$. The grey bar is the loss $g t$ of a vertical climb, an upper bound on the gravity loss of a path that tilts over.
:::

The loss is smaller than the bound $g t$, which is $1.32\ \mathrm{km/s}$ at the first cutoff and $1.58\ \mathrm{km/s}$ at the second. The rocket climbs straight up for only the first few seconds, and then tilts over. Only the part of the weight along the path slows it, and at the outboard cutoff the path rises at only $19^\circ$ above the horizontal. Between the two cutoffs something odd happens. The measured speed grows by $785\ \mathrm{m/s}$, more than the $763\ \mathrm{m/s}$ of the rocket equation, although gravity still acts. The cause is the exhaust speed. Above $40\ \mathrm{km}$ the air is thin and pushes less against the jet at the mouth of the nozzle. So the F-1 gives more thrust for each kilogram of gas than at sea level, as if it threw its gas faster.

*Doubts.* The model uses the exhaust speed at sea level for the whole burn. The true exhaust speed grows as the air thins, so the true ideal speed is larger, and so is the true loss: the loss that we find is a lower bound. The model also compares speeds and not velocities. With the directions of Table 4-2, the change of velocity at the outboard cutoff has the size $2.40\ \mathrm{km/s}$, and the loss is $0.86\ \mathrm{km/s}$ in place of $0.90\ \mathrm{km/s}$. The masses include all mass that leaves the vehicle, not only the burned propellant. The record has only three points, so it cannot show the shape of the curve between them.
:::
