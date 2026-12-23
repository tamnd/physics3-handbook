---
title: Problems
---

Give each answer with its unit and the number of significant figures that the data allow. On the Earth take $g = \const{g}$. Treat each string, rope and cable as light, and take it to stay tight and not to stretch. Treat each pulley as light and smooth, unless the problem says otherwise. Leave out the air. Each slope is given by its rise $h$, its base $d$ and its length $L$, as in @sec:frc-slope-parts. Draw a free-body diagram of each body before you write the second law, as in @sec:nla-method.

## The method

::: exercise exr:nla-mistake (Find the mistake) {level=1 kind=context}
A child pulls a sledge of \qty{12}{kg} along level snow with a level rope, @fig:nla-exr-mistake. The pull of the rope is $F = \qty{30}{N}$, and $\mu_k = 0.10$ between the sledge and the snow (made up). A student writes: "The friction is $0.10 \times \qty{12}{kg} \times \const{g} = \qty{11.77}{N}$. So $F_\text{net} = \qty{30}{N} + \qty{11.77}{N}$, and $a = \qty{3.48}{m/s^2}$." (a) Find the wrong step in the diagram and in the work. (b) Find the right acceleration. (c) Test the formula of the student with the limit $F = 0$. What does it say about a sledge that nobody pulls? (d) The sledge starts from rest. Find the time that it takes to go \qty{5.0}{m}.
:::

::: figure fig:nla-exr-mistake {fig=s14-13-exr-mistake width=1}
The sledge of @exr:nla-mistake (made up). (a) The scene. (b) The free-body diagram of the student. Compare the direction of each arrow with the motion of the sledge.
:::

::: exercise exr:nla-three-formulas (Test the formulas first) {level=2 kind=derivation}
A block of mass $m$ lies on a smooth level table, with a pulley at each edge, @fig:nla-exr-two-hang. A string runs from each side of the block over a pulley. A mass $m_1$ hangs on the left string and a larger mass $m_2$ hangs on the right string. Four students give a formula for the size of the acceleration:
$$ \text{(A)}\ a = \frac{(m_2 - m_1)\,g}{m_1 + m_2} , \quad \text{(B)}\ a = \frac{(m_2 - m_1)\,g}{m + m_1 + m_2} , \quad \text{(C)}\ a = \frac{m_2 - m_1}{m + m_1 + m_2} , \quad \text{(D)}\ a = \frac{(m_1 + m_2)\,g}{m + m_1 + m_2} . $$
(a) Test each formula with its units, with the case $m_1 = m_2$, and with a large $m$, much larger than $m_1$ and $m_2$. Which formula passes all three tests? (b) Show that the formula that passes also gives the Atwood machine of @sec:nla-atwood for $m = 0$. (c) Derive the acceleration from the second law for each of the three bodies. (d) Find the pulls $F_{T1}$ of the left string and $F_{T2}$ of the right string in terms of the masses, $g$ and $a$. (e) Take $m = \qty{2.0}{kg}$, $m_1 = \qty{0.50}{kg}$ and $m_2 = \qty{1.5}{kg}$. Find $a$, $F_{T1}$ and $F_{T2}$, and check that $F_{T2} - F_{T1} = m a$.
:::

::: figure fig:nla-exr-two-hang {fig=s14-13-exr-two-hang width=1}
A block on a smooth table between two hanging masses (@exr:nla-three-formulas). Each string runs over its own pulley. Find the heavier hanging mass.
:::

## Bodies that move together

::: exercise exr:nla-tractor (A tractor with two trailers) {level=1 kind=computation}
A tractor tows two trailers in a line along a level farm road, @fig:nla-exr-tractor. A bar joins the tractor to the front trailer of \qty{1200}{kg}, and a second bar joins it to the rear trailer of \qty{800}{kg}. The bars are light and level. The force of the front bar is $F_{T1}$, and the force of the rear bar is $F_{T2}$. (a) The tractor speeds up at \qty{0.60}{m/s^2}. Leave out the friction of the road, and find $F_{T1}$ and $F_{T2}$. (b) Each trailer now feels a rolling resistance of 0.020 of its weight (made up). Find the two bar forces for the same acceleration. (c) The tractor brakes and slows down at \qty{1.5}{m/s^2}, with the same resistance. Find the force of each bar. Does each bar pull the trailer behind it, or push it?
:::

::: figure fig:nla-exr-tractor {fig=s14-13-exr-tractor width=1}
A tractor tows two trailers on light bars along a level road (@exr:nla-tractor). The front bar joins the tractor to the front trailer. Compare the masses of the two trailers.
:::

::: exercise exr:nla-boxes (Two crates on a rough floor) {level=2 kind=computation}
Two crates stand in contact on a level floor, a crate of $m_1 = \qty{30}{kg}$ and a crate of $m_2 = \qty{20}{kg}$. A worker pushes the larger crate with a level push of $F = \qty{180}{N}$, and both crates slide. Between each crate and the floor $\mu_k = 0.25$ (made up). (a) Find the acceleration of the crates. (b) Find the push of the larger crate on the smaller crate. Check it with the system of the larger crate. (c) Show that this push is $F m_2 / (m_1 + m_2)$, and that it does not depend on $\mu_k$. Explain why. (d) The floor under the smaller crate is now smooth, and $\mu_k = 0.25$ stays under the larger crate. Find the acceleration and the push between the crates. Why does the result of (c) fail here?
:::

::: exercise exr:nla-tow (Towing a broken car) {level=2 kind=context}
A car of \qty{1200}{kg} tows a broken car of \qty{1000}{kg} on a level road, @fig:nla-exr-tow. The tow rope is level, and it breaks if its pull is more than \qty{2500}{N}. The resistance of the road and the air is \qty{350}{N} on the front car and \qty{300}{N} on the towed car (made up). (a) Find the largest acceleration that the rope allows. (b) Find the push of the road on the drive wheels of the front car for this acceleration. Check it with the system of the two cars. (c) Find the shortest time to reach \qty{15}{m/s} from rest. (d) Later the front driver slows down at \qty{1.0}{m/s^2}. Find how fast the towed car slows down with no brakes of its own. Why must its driver brake, and with what force?
:::

::: figure fig:nla-exr-tow {fig=s14-13-exr-tow width=1}
A car tows a broken car with a level rope (@exr:nla-tow). Look at which car the road pushes forward.
:::

## The Atwood machine

::: exercise exr:nla-atwood-design (Design a slow fall) {level=1 kind=computation}
A teacher wants an Atwood machine whose heavier mass falls with $a = g/10$. The lighter mass is $m_1 = \qty{0.200}{kg}$. (a) Use @eq:nla-atwood-a to find $m_2$. (b) Find the tension $F_T$, and check it with the second law for each mass. (c) Find the time that the heavier mass takes to fall \qty{0.80}{m} from rest. (d) A student replaces $m_2$ with a mass of \qty{20}{kg}. Find $a$ and $F_T$. Compare them with $g$ and with $2 m_1 g$, and explain the result.
:::

::: exercise exr:nla-lift (The counterweight of a lift) {level=2 kind=context}
A lift car and its people have a mass of \qty{1120}{kg}. One cable runs from the car up over a wheel at the top of the shaft and down to a counterweight of \qty{1000}{kg}, @fig:nla-exr-lift. Model the cable as light, and the wheel as a light smooth pulley. The motor is off, and there is no friction. (a) The brake lets go, and the car starts from rest. Find the acceleration of the car and its direction, and the tension of the cable. (b) Which force must the motor give to hold the car at rest? Compare it with the weight of the car. (c) The empty car has a mass of \qty{800}{kg}. Find its acceleration and its direction when the brake lets go. (d) In case (a), a passenger of \qty{80}{kg} stands on the floor of the car. Find the push of the floor on him, and compare it with his weight. (e) Explain why a lift has a counterweight.
:::

::: figure fig:nla-exr-lift {fig=s14-13-exr-lift width=0.9}
A lift car and its counterweight hang from one cable over a wheel at the top of the shaft (@exr:nla-lift). Compare the masses of the two bodies.
:::

## A block on a table

::: exercise exr:nla-bench (Slotted masses on a hanger) {level=2 kind=computation}
A block of $m_1 = \qty{0.75}{kg}$ lies on a level bench, @fig:nla-exr-bench. A string runs from it over a pulley at the edge to a hanger of \qty{50}{g}. Each slotted mass on the hanger is also \qty{50}{g}. Between the block and the bench $\mu_s = 0.45$ and $\mu_k = 0.30$ (made up). (a) A student adds the slotted masses one at a time. Find the hanging mass at which the block starts to move. (b) With \qty{0.30}{kg} on the string, find the friction on the block, and name its kind. (c) The block slides with \qty{0.35}{kg} on the string. Find $a$ and $F_T$, and compare $F_T$ with the weight of the hanging mass. (d) Find the time for the hanging mass to fall \qty{0.50}{m} from rest. (e) Find $a$ for the same hanging mass on a smooth air track.
:::

::: figure fig:nla-exr-bench {fig=s14-13-exr-bench width=1}
A block on a bench pulled by a hanger with slotted masses (@exr:nla-bench). Count the slotted masses on the hanger.
:::

::: exercise exr:nla-crevasse (A rope team on a glacier) {level=2 kind=context}
Two climbers walk on a level glacier, tied by a rope, @fig:nla-exr-crevasse. Climber B, of \qty{75}{kg}, falls into a crevasse. Climber A, of \qty{65}{kg}, is still on the snow, and the rope runs over the edge. Model the edge as a light smooth pulley, and the rope as level on the snow. (a) The snow under A is smooth. Find the acceleration of the climbers and the pull of the rope. (b) Between A and the snow, $\mu_s = 0.30$ (made up). Can friction stop B? Find the smallest $\mu_s$ that could hold B at rest. (c) A slides with $\mu_k = 0.20$ (made up). Find $a$, $F_T$ and the fall of B in the first \qty{1.0}{s}. (d) A drives an ice axe into the snow and stops. Find the force that the axe must give to hold both climbers at rest.
:::

::: figure fig:nla-exr-crevasse {fig=s14-13-exr-crevasse width=1}
Climber B hangs in a crevasse, and the rope runs over the edge to climber A on the snow (@exr:nla-crevasse). Draw the forces on each climber yourself.
:::

## A block on a slope

::: exercise exr:nla-ramp (A crate that will not stay moving) {level=2 kind=computation}
A crate of \qty{4.0}{kg} sits on a loading ramp with $h = \qty{0.50}{m}$, $d = \qty{1.20}{m}$ and $L = \qty{1.30}{m}$, @fig:nla-exr-ramp. A rope runs up the ramp from the crate, over a pulley at the top, to a bucket of \qty{1.5}{kg}. Between the crate and the ramp $\mu_s = 0.25$ and $\mu_k = 0.20$ (made up). (a) Find the parts of the weight of the crate along the ramp and at right angles to it. (b) The crate is at rest. Find the static friction on it, and its direction. Check that the ramp can give this friction. (c) A worker shoves the crate up the ramp at \qty{0.80}{m/s}. Find its acceleration while it slides up, and how far it goes before it stops. (d) The worker shoves it down the ramp at \qty{0.80}{m/s}. Find its acceleration and how far it goes. (e) Explain why the crate stays at rest at the end of (c) and of (d).
:::

::: figure fig:nla-exr-ramp {fig=s14-13-exr-ramp width=1}
A crate on a loading ramp, tied to a hanging bucket over a pulley at the top (@exr:nla-ramp). The two arrows show the two shoves of the worker.
:::

::: exercise exr:nla-two-slopes (Two slopes and one string) {level=3 kind=derivation}
A wedge has two smooth faces that meet at a pulley at the top, @fig:nla-exr-two-slopes. Both faces rise the same height $h$. The left face has the length $L_1$, and the right face has the length $L_2$. A string over the pulley ties a block $m_1$ on the left face to a block $m_2$ on the right face. (a) Take the positive direction with $m_2$ down its face. Derive the acceleration of the blocks. (b) Find the condition on the masses for which the blocks stay at rest. (c) Take $h = \qty{0.60}{m}$, $L_1 = \qty{1.00}{m}$, $L_2 = \qty{0.75}{m}$ and two blocks of \qty{2.0}{kg}. Find $a$ and $F_T$. (d) Show that your result of (a) gives @eq:nla-slope without friction when the right face stands upright. (e) Explain in words why the block on the steeper face goes down.
:::

::: figure fig:nla-exr-two-slopes {fig=s14-13-exr-two-slopes width=1}
Two blocks on the two smooth faces of a wedge, tied by a string over a pulley at the top (@exr:nla-two-slopes). Compare the steepness of the two faces.
:::

## The milestone

::: exercise exr:nla-ms-track (Predict, then measure) {level=2 kind=data}
A cart of $m_1 = \qty{0.500}{kg}$ runs on a level track, pulled by a hanging mass of $m_2 = \qty{0.060}{kg}$. The scale reads each mass to \qty{1}{g} (made up). (a) Predict $a$ without friction. (b) Find how much the \qty{1}{g} of each mass changes your prediction, and give the prediction with its uncertainty. (c) Five runs give $a = \qty{1.00}{m/s^2} \pm \qty{0.02}{m/s^2}$ (made up). Does the prediction pass the test of @sec:nla-milestone? (d) In a friction run, the cart rolls at a steady speed with $\qty{3.0}{g} \pm \qty{0.5}{g}$ on the string (made up). Find the friction on the cart. (e) Give the new prediction with its uncertainty, and test it again.
:::

## The lab

::: exercise exr:nla-lab-readings (One run of the bottle lab) {level=2 kind=data}
In the lab of @sec:nla-atwood-lab, bottle 1 has a mass of \qty{0.920}{kg} and bottle 2 a mass of \qty{1.080}{kg}. The friction run gave a friction of $\qty{0.196}{N} \pm \qty{0.049}{N}$ at the pulleys. Tracker gives the fall $y$ of bottle 2 from the moment of release, @fig:nla-exr-lab-y (simulated readings):

| $t$ (s) | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 | 1.2 | 1.4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ (m) | 0.014 | 0.055 | 0.122 | 0.220 | 0.343 | 0.491 | 0.669 |

(a) Make a row of $t^2$, and plot $y$ against $t^2$. Explain why the points lie near a straight line. (b) Find the slope of the line and the acceleration $a$. (c) Find the prediction $a_0$ without friction. (d) Find the friction $F_f$ at the pulleys from the gap $a_0 - a$. Take $\delta a = \qty{0.020}{m/s^2}$, and the masses to \qty{1}{g} each. Give $F_f$ with its uncertainty. (e) Does your $F_f$ agree with the friction run? Which uncertainty is the largest?
:::

::: figure fig:nla-exr-lab-y {fig=s14-13-exr-lab-y width=0.9}
The fall of bottle 2 against the time, from the moment of release (simulated readings, @exr:nla-lab-readings). See how the gap between two points grows.
:::

::: exercise exr:nla-lab-plan (Half the mass) {level=3 kind=estimation}
A student plans the lab of @sec:nla-atwood-lab with two bottles of half a litre, so the total mass is $M = \qty{1.000}{kg}$. She keeps the same pulleys and the same scale. (a) Take the friction at the pulleys as \qty{0.20}{N}, as in the lab. Find the gap $a_0 - a$ for each pair. Compare it with the gap for $M = \qty{2.000}{kg}$. (b) Take $\delta a = \qty{0.020}{m/s^2}$ from the scatter of the runs, and the masses to \qty{1}{g} each. Estimate the uncertainty of $F_f$ from one pair, for each value of $M$. Which plan measures the friction better? (c) The friction at a pulley comes from its axle, and it grows with the push of the string on the pulley. Estimate how this changes your answer to (a). (d) Name the largest uncertainty in the plan, and suggest one change that makes it smaller.
:::

## Misconceptions

::: exercise exr:nla-claims (Four wrong claims) {level=1 kind=context}
Each claim below is wrong. Explain why, and give the right value. (a) "A hoist lifts a bag of cement of \qty{40}{kg} and speeds it up upward at \qty{0.50}{m/s^2}. Its cable pulls with the weight of the bag, \qty{392}{N}." (b) "Buckets of \qty{10}{kg} and \qty{9.0}{kg} hang from a rope over a pulley. The \qty{10}{kg} bucket falls with $g$." (c) "A string runs from a block on a table over a pulley to a hanging mass. The string pulls the block harder than the hanging mass, because the block is heavier." (d) "A toy truck of \qty{0.80}{kg} lies on a table. A string runs from it over the edge to a cup of coins of \qty{0.15}{kg}. Nothing moves, so there is no friction on the truck."
:::
