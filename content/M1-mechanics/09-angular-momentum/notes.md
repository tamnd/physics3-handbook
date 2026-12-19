---
title: Notes
---

## History

Angular momentum entered physics through the planets. In 1609 Johannes Kepler found, from the observations of Mars by Tycho Brahe, that the line from the Sun to a planet sweeps equal areas in equal times [@kepler1609]. He had no reason for the rule. In 1687 Isaac Newton gave one. The first proposition of the *Principia* takes a body pulled toward a fixed centre by a force of any strength. It shows that the body moves in a plane and sweeps equal areas in equal times about the centre [@newton1999, Book 1, Proposition 1]. His proof uses short kicks toward the centre and equal triangles, the same geometry as @fig:area-swept. In the language of this chapter, a central force gives no torque, so $\mathbf{L}$ is constant, and the rate of sweeping area is $L/(2m)$.

Newton did not name the quantity $\mathbf{r}\times\mathbf{p}$. In the eighteenth century, Daniel Bernoulli and Leonhard Euler used the moment of the motion about an axis in special problems, one at a time. In 1775 Euler stated two laws for a body of any shape. The rate of change of the momentum is the net force. The rate of change of the angular momentum about a fixed point is the net torque. He took the second as a law of its own, not as a consequence of the first. Section 9.2 derives it from the first, but only with an extra assumption: the forces between the particles lie on the lines that join them.

The precession of the Earth's axis was found long before anyone could explain it. About 130 BC Hipparchus compared his positions of the stars with those of astronomers about 150 years before him. All the stars had moved by about the same angle along the ecliptic, as if the sky turned slowly on its own. He found the shift to be at least one degree in a century. Newton was the first to explain it, in Book 3 of the *Principia*. The Earth bulges at the equator, and the Sun and the Moon pull on the bulge. Their torque turns the axis on a cone [@newton1999, Book 3, Proposition 39]. His numbers were only partly right, but the idea is the one of @sec:precession.

The slow growth of the day was found through the Moon. In 1695 Edmond Halley compared records of eclipses from Babylon and from Greek and Arab astronomers with the tables of his time. The old eclipses did not fit: the Moon seemed to go faster round the Earth from century to century. This is the secular acceleration of the Moon. A century later Pierre-Simon Laplace explained part of it by a slow change of the orbit of the Earth. In 1853 John Couch Adams showed that this explained only about half. The rest is not in the Moon at all. The Earth turns more slowly, because of the friction of the tides, so a clock that counts days runs slow. Today records of eclipses from Babylon, China, the Arab world and Europe give the length of the day over almost three thousand years. Each record says where on the Earth the shadow of the Moon fell. If the day had kept its length, the shadow of many old eclipses would have fallen thousands of kilometres to the west. @sec:length-of-the-day gives the physics.

In 1894 Étienne-Jules Marey filmed a cat that he dropped upside down, and showed the pictures to the Academy of Sciences in Paris. The cat turned over in the air and landed on its feet, with no torque from outside and no angular momentum at the start. The members of the Academy argued for weeks about how this is possible. The answer does not break the conservation of angular momentum: the cat turns by changing its shape, as the walker on the turntable of Section 9.3 does, and as @fig:cat-righting shows.

## Uses today

A space telescope has nothing to push against, so it turns with the conservation of angular momentum. The Hubble Space Telescope carries four heavy wheels, and it needs three of them. An electric motor spins a wheel one way, and the telescope turns the other way, so that the total angular momentum stays the same. When the motor stops the wheel, the telescope stops too. With this method Hubble turns through $90^\circ$ in about a quarter of an hour, and then it holds a star still to a few thousandths of a second of arc. The tail rotor of a helicopter, in @exr:helicopter-tail, solves the opposite problem: it gives the torque that stops the body from turning against the main rotor.

The gyroscope of the phone in @lab:swivel-chair does not use a spinning wheel. It is a tiny mass on springs in a silicon chip, which shakes back and forth thousands of times each second. When the phone turns, the shaking mass feels a sideways force in the frame of the phone, proportional to the rate of turning. Chapter 13 derives this force, the Coriolis force.

## Where it goes

Chapter 10 uses the angular momentum theorem for a body at rest: $\mathbf{L}$ stays zero, so the external torques add to zero about every point. Chapter 12 starts from the constant $\mathbf{L}$ of a planet: it gives the law of areas, and with the energy it reduces the orbit to a motion on a line in an effective potential. Chapter 13 describes the motion in a frame that turns, where the Coriolis force of the phone gyroscope appears. Later volumes carry angular momentum much further. @sec:l-not-parallel-to-omega showed that $\mathbf{L}$ and $\boldsymbol{\omega}$ need not be parallel. M3 writes $\mathbf{L}$ for a body of any shape with the inertia tensor, a matrix that takes $\boldsymbol{\omega}$ to $\mathbf{L}$, and it solves the spinning top with its nutation in full. M3 also derives the conservation of angular momentum from the symmetry of space under rotations. E1 links the angular momentum of an electron in an atom to its magnetic moment. In quantum mechanics, in Q1 and Q2, angular momentum comes only in steps of the reduced Planck constant $\hbar$. The electron has a spin angular momentum of its own that no turning of a small ball explains.

## Other books

- Kleppner and Kolenkow treat angular momentum with care about the choice of the point, with many worked examples of fixed-axis rotation [@kleppner2014, Chapters 7 and 8].
- Morin splits the subject into angular momentum with a fixed direction and the general case, with many hard problems and full solutions [@morin2008, Chapters 8 and 9].
- The free OpenStax text has a first treatment with many worked examples, among them the skater and the collision with a rod [@ling2016, Chapter 11].
- Feynman builds rotation in a plane first, and then in space with the cross product [@feynman1963, Chapters 18 and 20].

## Talk about it

- If every person on Earth ran east at the same time, would the day become longer or shorter? Make an estimate of the change. Can anyone measure it?
- A skater who pulls in her arms has more kinetic energy but the same angular momentum. Which of the two would you call "the amount of turning"? Why?
- A diver leaves the board with no turn at all. Can she start a somersault in the air? Can she land in another position than the one she left in?
- In Section 9.1, a particle on a straight line had an angular momentum that was not zero. Does it make sense to say that a car on a straight road "turns" about a tree beside the road? What is the same and what differs from a wheel that turns?
