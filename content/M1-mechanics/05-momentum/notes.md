---
title: Notes
---

## History

In 1668 the Royal Society of London asked for the laws of the collision of bodies. John Wallis and Christopher Wren sent their answers, and the Society printed them early in 1669 [@wallis1669]. Wallis measures the motion of a body by the product of its weight and its speed. Speed toward one side counts as positive and speed toward the other side as negative. Wren and his colleagues tested the rules with balls that hang on strings, in front of the Society.

Newton puts this quantity at the start of the *Principia* of 1687. His Definition 2 calls the product of the velocity and the quantity of matter the quantity of motion. His Law 2 says that the change of motion is proportional to the force and is along the line of the force [@newton1999, Definition 2 and Law 2]. Corollary 3 to the laws states the conservation of momentum. Add the motions in one direction and subtract the motions in the other: the actions of bodies on one another do not change this total [@newton1999, Corollary 3]. The modern form $\mathbf{F} = \mathrm{d}\mathbf{p}/\mathrm{d}t$ came later, with the calculus of the eighteenth century.

In 1903 Konstantin Tsiolkovsky, a school teacher of mathematics in Kaluga, published a paper on the exploration of space with rockets [@tsiolkovsky1965]. He treats the rocket as a body that throws out part of its own mass, and he derives the logarithm of @eq:rocket. He sees that the speed grows only with the logarithm of the mass ratio, so the exhaust must be as fast as possible. He proposes liquid hydrogen and liquid oxygen as the fuel, the pair that the upper stages of the Saturn V burned 66 years later. @fig:tsiolkovsky-1903 sketches a rocket of the kind his paper describes.

::: figure fig:tsiolkovsky-1903 {fig=m1-05-tsiolkovsky-1903 width=1}
A sketch of a rocket of the kind that Tsiolkovsky described in 1903: tanks of liquid hydrogen and liquid oxygen feed a chamber where they burn. The gas leaves through a long tube that widens toward the back. The sketch is ours, from his description, and is not a copy of his drawing.
:::

## Uses today

Crash tests use the impulse-momentum theorem. In @fig:crumple-zone a car hits a wall at $13.9\ \mathrm{m/s}$, and its front crushes by $0.6\ \mathrm{m}$. With a constant deceleration, the cabin stops in $t = 2d/v = 0.086\ \mathrm{s}$, so its average acceleration is $161\ \mathrm{m/s^2}$, about 16 times $g$. A car with a rigid front that crushes by $5\ \mathrm{cm}$ stops in $7\ \mathrm{ms}$, and the acceleration is about 200 times $g$. The engineers design the front to crush in a controlled way and the cabin not to crush.

::: figure fig:crumple-zone {fig=m1-05-crumple-zone width=1}
A car in a crash test against a rigid wall at $50\ \mathrm{km/h}$. The front crushes by about $0.6\ \mathrm{m}$ and the cabin keeps its shape. The crush makes the stopping time longer and the average force smaller.
:::

Sports scientists use force plates. A force plate is a stiff platform on load cells, and it records the vertical force of the feet many hundred times each second. The area under the force minus the weight, from the start of a jump to the instant the feet leave the plate, is the impulse on the body. Divide it by the mass and you get the speed at take-off. A jumper of $70\ \mathrm{kg}$ with a net impulse of $168\ \mathrm{N\,s}$ leaves the plate at $2.4\ \mathrm{m/s}$.

Engineers rate a rocket engine by its specific impulse: the impulse that it gives for each kilogram of fuel that it burns. By @eq:rocket-motion this is the exhaust speed $u$, in $\mathrm{N\,s/kg} = \mathrm{m/s}$. Many books divide it by $g_\mathrm{n}$ and give it in seconds. The F-1 engines of the Saturn V had $2594.4\ \mathrm{N\,s/kg}$, or $264.6\ \mathrm{s}$, at sea level, the mean of the five engines [@msfc1969, Table 5-1]. Engines that burn hydrogen reach $4$ to $4.5\ \mathrm{km/s}$ in space, and the ion engines of space probes reach $30\ \mathrm{km/s}$ with a tiny thrust.

## Where it goes

Chapter 6 splits the kinetic energy of a system into the energy of its centre of mass and the energy of the motion about it. Chapter 7 applies the conservation of momentum to every kind of collision. It works in the frame of the centre of mass, where two bodies have equal and opposite momenta, and it treats a gravity assist as a collision with a planet. Chapters 8 and 9 build rotation on the centre of mass: a rigid body moves as its centre of mass moves and turns about it, and angular momentum is the moment of momentum. Chapter 10 balances a body on its centre of gravity, and Chapter 12 follows two bodies in orbit about their common centre of mass. Later volumes carry the idea further. M5 follows the flow of momentum in a fluid, and E1 gives momentum to the electromagnetic field. Relativity and quantum mechanics give it to light and to particles.

## Other books

- Kleppner and Kolenkow treat momentum and the centre of mass with more mathematics, and include sections on rockets and on the flow of mass [@kleppner2014, Chapter 4].
- Morin gives many hard problems on momentum, with full solutions [@morin2008, Chapter 5].
- The free OpenStax text has a first treatment with many worked examples [@ling2016, Chapter 9].
- Feynman derives the conservation of momentum from a symmetry argument with two equal bodies [@feynman1963, Chapter 10].

## Talk about it

- A glass falls on a tiled floor and breaks. The same glass falls on a carpet and does not break. Explain the difference to a friend with the words impulse and time.
- You stand on a frictionless frozen lake in smooth socks. How do you get to the shore? Use the conservation of momentum.
- A person in a boat throws a heavy bag to the shore. The boat moves away from the shore. Is the centre of mass of the person, the boat and the bag at rest?
- Show a friend: put a toy car on a light board that rests on round pencils. Push the car forward along the board and watch the board roll back.
- Fill a balloon with air and let it go. Explain its flight with the words thrust and exhaust. Would it fly in a vacuum?
- A sledge moves on smooth ice while snow falls on it. Another sledge moves while sand runs out of a hole in its floor. Which one slows down?
