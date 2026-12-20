---
title: Problems
---

Take $g = \const{g}$. Give each answer with the number of significant figures of the data. Unless a problem says otherwise, the bodies move on a line, and no external force acts on them during the collision.

## Collisions on a line

::: exercise exr:sticky-wagons {level=1 kind=computation}
A railway wagon of \qty{20}{t} rolls at \qty{2.0}{m/s} into a wagon of \qty{30}{t} at rest, as @fig:exr-sticky-wagons shows. The couplings lock and the wagons move on together. (a) How fast do they move? (b) How much kinetic energy does the coupling turn into other forms? (c) Where does that energy go? (d) Now the wagon of \qty{30}{t} rolls at \qty{2.0}{m/s} into the wagon of \qty{20}{t} at rest. How much kinetic energy does the coupling turn into other forms now? Explain the result with the reduced mass.
:::

::: figure fig:exr-sticky-wagons {fig=m1-07-exr-sticky-wagons width=1}
A wagon of \qty{20}{t} at \qty{2.0}{m/s} rolls toward a wagon of \qty{30}{t} at rest. The couplings lock on contact (@exr:sticky-wagons).
:::

::: exercise exr:puck-boards {level=1 kind=computation}
An ice hockey puck of \qty{0.17}{kg} slides at \qty{8.0}{m/s} straight into the boards at the side of the rink. The coefficient of restitution of the puck on the boards is 0.70, and the contact lasts \qty{5.0}{ms}. (a) How fast does the puck slide back? (b) Find the impulse of the boards on the puck and the mean force. (c) What fraction of its kinetic energy does the puck lose?
:::

::: exercise exr:three-ball-cradle {level=2 kind=computation}
Three steel balls hang in a row on strings, as in @fig:exr-three-ball-cradle. Balls A and B have a mass of \qty{0.10}{kg}, and ball C has a mass of \qty{0.20}{kg}. There are small gaps between them. Ball A hits ball B at \qty{2.0}{m/s}. All the collisions are elastic, and each one ends before the next one begins. (a) Follow the collisions one at a time until no ball hits another. What are the final velocities? (b) Check that the momentum and the kinetic energy at the end are the same as at the start.
:::

::: figure fig:exr-three-ball-cradle {fig=m1-07-exr-three-ball-cradle width=1}
Three balls on strings with small gaps: A and B of \qty{0.10}{kg} and C of \qty{0.20}{kg}. Ball A moves toward B at \qty{2.0}{m/s} (@exr:three-ball-cradle).
:::

::: exercise exr:elastic-from-cm-frame {level=2 kind=derivation}
Start from @eq:elastic-cm, with $v_\mathrm{cm} = (m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}})/(m_1 + m_2)$. Derive @eq:elastic-1d from it. Then show that @eq:elastic-cm also gives @eq:relative-velocity-reverses in one line.
:::

::: exercise exr:largest-energy-transfer {level=3 kind=derivation}
A body of mass $m_1$ hits a body of mass $m_2$ at rest in an elastic collision on a line. (a) Show that body 2 gets the fraction $4q/(1 + q)^2$ of the kinetic energy of body 1, where $q = m_2/m_1$. (b) For which $q$ is the fraction largest? (c) In a nuclear reactor, fast neutrons must lose their energy in collisions with the nuclei of a moderator. Compare hydrogen ($q \approx 1$), carbon ($q \approx 12$) and lead ($q \approx 207$) as moderators, for head-on collisions.
:::

::: exercise exr:stacked-balls {level=3 kind=computation}
You hold a tennis ball of \qty{58}{g} on top of a basketball of \qty{600}{g} and drop them together from a height $h$, as @fig:exr-stacked-balls shows. The basketball hits the floor first and bounces up. Then, at almost the same place, it meets the tennis ball, which still moves down. Treat both collisions as elastic, and the two balls as points. (a) In the limit of a tennis ball of negligible mass, show that it leaves the basketball at three times the speed with which it arrived, and rises to $9h$. (b) How high does it rise with the real masses? (c) Try it, outdoors. Why does the real ball rise much less?
:::

::: figure fig:exr-stacked-balls {fig=m1-07-exr-stacked-balls width=1}
A tennis ball on a basketball, dropped from the height $h$. The basketball bounces from the floor, and then the tennis ball bounces from the basketball (@exr:stacked-balls).
:::

::: exercise exr:car-crash-calories {level=1 kind=estimation}
A car of \qty{1500}{kg} hits a rigid barrier at \qty{50}{km/h} and stops. (a) How much kinetic energy does the crash turn into other forms? Give it in kilojoules and in the food calories (kilocalories, \qty{1}{kcal} = \qty{4184}{J}) of a food label. (b) The crash lasts about \qty{0.1}{s}. What is the mean power of the crash? (c) Why does such a small amount of energy, in food terms, do so much damage?
:::

::: exercise exr:head-on-truck {level=2 kind=context}
A truck of \qty{3000}{kg} and a car of \qty{1000}{kg} collide head on, each at \qty{50}{km/h}, and stick together. (a) What is their velocity after the collision? (b) By how much does the velocity of each vehicle change? (c) The people in the car and in the truck are held by their belts and move with their vehicle. Compare what they feel. (d) Find the kinetic energy that the collision turns into other forms with the reduced mass.
:::

## Restitution and bounces

::: exercise exr:e-two-heights {level=1 kind=computation}
A ball dropped from \qty{1.50}{m} bounces to \qty{1.20}{m}. Neglect the air. (a) What is its coefficient of restitution on this floor? (b) How high does it bounce the second time? (c) What fraction of its kinetic energy does it lose at each bounce?
:::

::: exercise exr:click-times {level=2 kind=data}
A phone on a tiled floor records the clicks of a ball that bounces after a drop. The app gives the times of the first seven clicks, in seconds, from the first one: 0.000, 0.521, 0.969, 1.354, 1.686, 1.971 and 2.215. @fig:exr-click-times shows them. (a) Find the six times between clicks and the five ratios of neighbouring times. (b) Find $e$ with the safer mean of @lab:bounce-restitution, which uses only the first and the last time between clicks. Each click time has an uncertainty of about \qty{1}{ms}. What is the uncertainty of $e$? (c) From what height was the ball dropped? (d) How long after the first click does the ball come to rest, if the model holds to the end?
:::

::: figure fig:exr-click-times {fig=m1-07-exr-click-times width=1}
The record of a phone: the sound of a bouncing ball against time, with the seven clicks marked and their times in seconds (@exr:click-times).
:::

## The centre-of-mass frame

::: exercise exr:reduced-mass-equal {level=1 kind=derivation}
(a) Show that the reduced mass of two equal masses $m$ is $m/2$. (b) Show that $\mu$ is always smaller than both $m_1$ and $m_2$. (c) Show that $\mu \to m_1$ when $m_2 \to \infty$, and explain why the reduced mass of a ball and the Earth is the mass of the ball.
:::

::: exercise exr:deuterium-line {level=2 kind=context}
The energies of the states of a hydrogen atom are proportional to the reduced mass of the electron and the nucleus (volume Q1). The nucleus of ordinary hydrogen is a proton, of mass $\const[6]{m_p}$. The nucleus of heavy hydrogen, deuterium, has the mass $\qty{3.34358e-27}{kg}$. The electron has the mass $\const[6]{m_e}$. (a) Find the reduced mass of each atom as a fraction of the mass of the electron. (b) The red line of ordinary hydrogen has the wavelength \qty{656.28}{nm}, and the wavelength is inversely proportional to the energy. Where is the red line of deuterium? (c) In 1932 Harold Urey and his colleagues found deuterium by a faint line next to the red line of hydrogen. Why did they need a spectrometer that could separate two lines \qty{0.2}{nm} apart?
:::

## Collisions in a plane

::: exercise exr:puck-wall-angle {level=2 kind=computation}
An ice hockey puck of $\qty{0.17}{kg}$ slides at $\qty{8.0}{m/s}$ into the straight boards of the rink, at $40^\circ$ to the boards, as @fig:exr-puck-wall-angle shows. The boards are smooth, so they push the puck only at a right angle to themselves. The coefficient of restitution for the component of the velocity at a right angle to the boards is 0.70. (a) Find the speed of the puck after the bounce and the angle between its path and the boards. (b) Find the impulse of the boards on the puck. (c) What fraction of its kinetic energy does the puck lose? Compare with @exr:puck-boards.
:::

::: figure fig:exr-puck-wall-angle {fig=m1-07-exr-puck-wall-angle width=1}
A puck slides into the boards at $40^\circ$ and leaves at a smaller angle. The component of its velocity along the boards does not change, and the component at a right angle to them is reversed and multiplied by $e$ (@exr:puck-wall-angle).
:::

::: exercise exr:pucks-90 {level=2 kind=computation}
On an air table a puck at $\qty{4.0}{m/s}$ hits a puck of the same mass at rest. After the collision the first puck moves at $30^\circ$ to its first path, and the second puck at $45^\circ$ on the other side, as @fig:exr-pucks-90 shows. (a) Find the speeds of both pucks. (b) Is the collision elastic? What fraction of the kinetic energy is lost? (c) Without any computation, how could you tell from only the two angles?
:::

::: figure fig:exr-pucks-90 {fig=m1-07-exr-pucks-90 width=1}
A puck hits a puck of the same mass at rest on an air table. After the collision the two paths make $30^\circ$ and $45^\circ$ with the first path, on opposite sides (@exr:pucks-90).
:::

::: exercise exr:alpha-on-proton {level=1 kind=computation}
An alpha particle hits a proton at rest in an elastic collision. The alpha particle is 3.97 times heavier than the proton. (a) What is the largest angle by which the alpha particle can be turned? (b) Can the proton move off at a right angle to the path of the alpha particle?
:::

## Real collisions

::: exercise exr:ballistic-pendulum-energy {level=1 kind=computation}
A bullet of $\qty{5.0}{g}$ hits the block of a ballistic pendulum, of $\qty{1.50}{kg}$, and stays in it. The block swings up by $\qty{8.0}{cm}$. (a) How fast was the bullet? (b) How much kinetic energy is turned into other forms in the collision? (c) A second bullet of the same kind, at the same speed, passes through an equal block of $\qty{1.50}{kg}$ and leaves it at $\qty{100}{m/s}$. How high does this block swing? What fraction of the kinetic energy of the bullet is turned into other forms now?
:::

::: exercise exr:phone-drop {level=1 kind=context}
A phone of $\qty{0.20}{kg}$ slips out of a hand at $\qty{1.20}{m}$ above a tiled floor. It bounces with $e = 0.30$. (a) How fast does it hit the floor, and how high does it bounce? (b) Find the impulse of the floor on the phone. (c) Without a case the contact lasts about $\qty{1.0}{ms}$. A soft case makes it last $\qty{5.0}{ms}$. Find the mean force in each case and compare it with the weight of the phone. (d) Why does a soft case protect the phone, although the impulse is about the same?
:::

::: exercise exr:gravity-assist-head-on {level=3 kind=derivation}
A probe moves at $v$ relative to the Sun, straight toward a planet that moves at $U$ the other way. (a) Use the frame of the planet to show that if the planet turns the probe straight back, the probe leaves at $v + 2U$. (b) For Jupiter, $U = \qty{13.06}{km/s}$, and a probe at $v = \qty{10.0}{km/s}$, find this speed. (c) In fact a planet cannot turn a probe straight back. On a hyperbola with the speed $u$ far from the planet, the path turns by the angle $\delta$ with $\sin(\delta/2) = 1/\varepsilon$, where the eccentricity is $\varepsilon = 1 + r_\mathrm{p}u^2/(GM)$ and $r_\mathrm{p}$ is the closest distance (Chapter 12). For Jupiter $GM = \qty{1.26687e17}{m^3/s^2}$ and the radius is $\qty{71492}{km}$. Find the largest turn, for a pass that grazes the clouds, and the speed of the probe relative to the Sun after it.
:::

## Labs

::: exercise exr:golf-bounce-prediction {level=1 kind=data}
In @lab:bounce-restitution the golf ball has $e = 0.873 \pm 0.003$ at the speed of impact $\qty{3.82}{m/s}$. (a) You drop the ball from $\qty{0.75}{m}$. At what speed does it hit the floor? Is the value of $e$ of the lab right for this drop? (b) Predict the height of the first bounce, with its uncertainty. (c) From what height must you drop the ball for it to bounce to $\qty{1.00}{m}$, if $e$ stays the same? Why will the real ball bounce a little lower?
:::

::: exercise exr:dart-density {level=2 kind=data}
In @lab:dart the change of the orbital speed of Dimorphos is $\Delta v = \qty{2.71}{mm/s}$, and with no ejecta, for a density of $\qty{2400}{kg/m^3}$, it would be $\Delta v_0 = \qty{0.769}{mm/s}$. The density of Dimorphos was not measured. (a) Find $\beta$ in the simple model of the lab for the densities $\qty{1500}{kg/m^3}$ and $\qty{3300}{kg/m^3}$, and compare with the values 2.2 and 4.9 of @cheng2023. (b) For which density would $\beta$ be 1, with no push from the ejecta at all? Is that density reasonable for a body of rock?
:::
