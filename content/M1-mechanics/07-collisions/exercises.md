---
title: Problems
---

Take $g = \const[3]{g_n}$. Give each answer with the number of significant figures of the data. Unless a problem says otherwise, the bodies move on a line, and no external force acts on them during the collision.

## Collisions on a line

::: exercise exr:sticky-wagons {level=1 kind=computation}
A railway wagon of 20 t rolls at 2.0 m/s into a wagon of 30 t at rest, as @fig:exr-sticky-wagons shows. The couplings lock and the wagons move on together. (a) How fast do they move? (b) How much kinetic energy does the coupling turn into other forms? (c) Where does that energy go?
:::

::: figure fig:exr-sticky-wagons {fig=m1-07-exr-sticky-wagons width=1}
A wagon of 20 t at 2.0 m/s rolls toward a wagon of 30 t at rest. The couplings lock on contact (@exr:sticky-wagons).
:::

::: exercise exr:puck-boards {level=1 kind=computation}
An ice hockey puck of 0.17 kg slides at 8.0 m/s straight into the boards at the side of the rink. The coefficient of restitution of the puck on the boards is 0.70, and the contact lasts 5.0 ms. (a) How fast does the puck slide back? (b) Find the impulse of the boards on the puck and the mean force. (c) What fraction of its kinetic energy does the puck lose?
:::

::: exercise exr:three-ball-cradle {level=2 kind=computation}
Three steel balls hang in a row on strings, as in @fig:exr-three-ball-cradle. Balls A and B have a mass of 0.10 kg, and ball C has a mass of 0.20 kg. There are small gaps between them. Ball A hits ball B at 2.0 m/s. All the collisions are elastic, and each one ends before the next one begins. (a) Follow the collisions one at a time until no ball hits another. What are the final velocities? (b) Check that the momentum and the kinetic energy at the end are the same as at the start.
:::

::: figure fig:exr-three-ball-cradle {fig=m1-07-exr-three-ball-cradle width=1}
Three balls on strings with small gaps: A and B of 0.10 kg and C of 0.20 kg. Ball A moves toward B at 2.0 m/s (@exr:three-ball-cradle).
:::

::: exercise exr:elastic-from-cm-frame {level=2 kind=derivation}
Start from @eq:elastic-cm, with $v_\mathrm{cm} = (m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}})/(m_1 + m_2)$. Derive @eq:elastic-1d from it. Then show that @eq:elastic-cm also gives @eq:relative-velocity-reverses in one line.
:::

::: exercise exr:largest-energy-transfer {level=3 kind=derivation}
A body of mass $m_1$ hits a body of mass $m_2$ at rest in an elastic collision on a line. (a) Show that body 2 gets the fraction $4q/(1 + q)^2$ of the kinetic energy of body 1, where $q = m_2/m_1$. (b) For which $q$ is the fraction largest? (c) In a nuclear reactor, fast neutrons must lose their energy in collisions with the nuclei of a moderator. Compare hydrogen ($q \approx 1$), carbon ($q \approx 12$) and lead ($q \approx 207$) as moderators, for head-on collisions.
:::

::: exercise exr:stacked-balls {level=3 kind=computation}
You hold a tennis ball of 58 g on top of a basketball of 600 g and drop them together from a height $h$, as @fig:exr-stacked-balls shows. The basketball hits the floor first and bounces up. Then, at almost the same place, it meets the tennis ball, which still moves down. Treat both collisions as elastic, and the two balls as points. (a) In the limit of a tennis ball of negligible mass, show that it leaves the basketball at three times the speed with which it arrived, and rises to $9h$. (b) How high does it rise with the real masses? (c) Try it, outdoors. Why does the real ball rise much less?
:::

::: figure fig:exr-stacked-balls {fig=m1-07-exr-stacked-balls width=1}
A tennis ball on a basketball, dropped from the height $h$. The basketball bounces from the floor, and then the tennis ball bounces from the basketball (@exr:stacked-balls).
:::

::: exercise exr:car-crash-calories {level=1 kind=estimation}
A car of 1500 kg hits a rigid barrier at 50 km/h and stops. (a) How much kinetic energy does the crash turn into other forms? Give it in kilojoules and in the food calories (kilocalories, 1 kcal = 4184 J) of a food label. (b) The crash lasts about 0.1 s. What is the mean power of the crash? (c) Why does such a small amount of energy, in food terms, do so much damage?
:::

::: exercise exr:head-on-truck {level=2 kind=context}
A truck of 3000 kg and a car of 1000 kg collide head on, each at 50 km/h, and stick together. (a) What is their velocity after the collision? (b) By how much does the velocity of each vehicle change? (c) The people in the car and in the truck are held by their belts and move with their vehicle. Compare what they feel. (d) Find the kinetic energy that the collision turns into other forms with the reduced mass.
:::

## Restitution and bounces

::: exercise exr:e-two-heights {level=1 kind=computation}
A ball dropped from 1.50 m bounces to 1.20 m. Neglect the air. (a) What is its coefficient of restitution on this floor? (b) How high does it bounce the second time? (c) What fraction of its kinetic energy does it lose at each bounce?
:::

::: exercise exr:click-times {level=2 kind=data}
A phone on a tiled floor records the clicks of a ball that bounces after a drop. The app gives the times of the first seven clicks, in seconds, from the first one: 0.000, 0.521, 0.969, 1.354, 1.686, 1.971 and 2.215. @fig:exr-click-times shows them. (a) Find the six times between clicks and the five ratios of neighbouring times. (b) Find $e$, with the standard uncertainty of its mean. (c) From what height was the ball dropped? (d) How long after the first click does the ball come to rest, if the model holds to the end?
:::

::: figure fig:exr-click-times {fig=m1-07-exr-click-times width=1}
The record of a phone: the sound of a bouncing ball against time, with the seven clicks marked and their times in seconds (@exr:click-times).
:::

## The centre-of-mass frame

::: exercise exr:reduced-mass-equal {level=1 kind=derivation}
(a) Show that the reduced mass of two equal masses $m$ is $m/2$. (b) Show that $\mu$ is always smaller than both $m_1$ and $m_2$. (c) Show that $\mu \to m_1$ when $m_2 \to \infty$, and explain why the reduced mass of a ball and the Earth is the mass of the ball.
:::

::: exercise exr:deuterium-line {level=2 kind=context}
The energies of the states of a hydrogen atom are proportional to the reduced mass of the electron and the nucleus (volume Q1). The nucleus of ordinary hydrogen is a proton, of mass $\const[6]{m_p}$. The nucleus of heavy hydrogen, deuterium, has the mass $3.34358 \times 10^{-27}\,\mathrm{kg}$. The electron has the mass $\const[6]{m_e}$. (a) Find the reduced mass of each atom as a fraction of the mass of the electron. (b) The red line of ordinary hydrogen has the wavelength 656.28 nm, and the wavelength is inversely proportional to the energy. Where is the red line of deuterium? (c) In 1932 Harold Urey and his colleagues found deuterium by a faint line next to the red line of hydrogen. Why did they need a spectrometer that could separate two lines 0.2 nm apart?
:::
