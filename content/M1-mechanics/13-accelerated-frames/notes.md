---
title: Notes
---

## History

Newton knew that a frame in free fall behaves like an inertial frame. Corollary 6 of his laws of motion says that bodies pushed by equal accelerations along parallel lines move among themselves as if no such forces acted [@newton1687]. He argued that the Sun pulls Jupiter and its moons with the same acceleration, because otherwise their orbits would be pushed off centre. In Book 3 of the *Principia* he explained the tides by the difference of the pull of the Moon across the Earth. He found the two bulges and showed why the Sun adds spring and neap tides. He also tested with pendulums that bodies of many materials fall with the same acceleration, to about one part in a thousand.

Pierre-Simon Laplace turned the tide into a problem of the dynamics of the ocean in 1775, and his equations already had the force that we now call the Coriolis force. Gaspard-Gustave Coriolis gave the general equations of motion in a rotating frame in 1835, for machines with parts that turn, such as water wheels. Its role for the winds and the currents came later in the nineteenth century, with William Ferrel.

Loránd Eötvös tested the equality of the two masses with a torsion balance from 1889 to 1908. His results, with those of Dezső Pekár and Jenő Fekete, appeared in full in 1922, and they bound $|\eta|$ to a few parts in $10^9$ [@eotvos1922]. In 1907 Albert Einstein had what he later called the happiest thought of his life: a person who falls freely from a roof feels no weight. He made it the equivalence principle and used it for eight years on the way to general relativity. Since then the tests have gained six orders of magnitude, from the torsion balances of Princeton, Moscow and Seattle to the satellite MICROSCOPE (@fig:equivalence-tests) [@will2014].

## Uses today

- Every phone has an accelerometer of the kind in @fig:accelerometer-model, a small mass on springs etched in silicon, a fraction of a millimetre across. It measures $\mathbf{a} - \mathbf{g}$. At rest it gives the direction of up, and the phone uses it to turn the screen. A sudden drop of the reading to zero tells a laptop that it falls.
- An inertial navigation system in an aircraft, a ship or a missile has three accelerometers and three gyroscopes. The gyroscopes keep track of the turn of the frame, and the accelerometers measure the proper acceleration. Because an accelerometer cannot feel gravity, the computer must add a model of $\mathbf{g}$ at each point. The system then integrates twice to get the position, with no signal from outside.
- The satellite GOCE of the European Space Agency (2009 to 2013) carried six accelerometers in pairs, 50 cm apart. The differences of their readings are the tidal accelerations of the field of the Earth itself, @eq:tidal-acceleration for the Earth. From them it mapped the gravity of the Earth in fine detail.
- Tide tables are made by the fit of @fig:tide-gauge-record, with many more periods. NOAA predicts the tide at Boston from 37 periods, each with an amplitude and a phase fitted to years of the gauge record [@noaa2026].

## Where it goes

Sections 13.5 to 13.7 use the rotating frame of the Earth. The centrifugal force tilts the plumb line and flattens the Earth, and the Coriolis force deflects falling bodies, turns the winds and turns the plane of the Foucault pendulum. The last section says where Newtonian mechanics fails. Volume M3 (Analytical Mechanics) writes the inertial forces from a Lagrangian in moving coordinates, and treats the rigid body in the frame of its own axes. Volume M5 (Fluid Mechanics) uses the Coriolis force for the flows of the atmosphere and the ocean, where the winds blow along the lines of constant pressure. Volume M9 (Celestial Mechanics and Astrodynamics) works in the frame that turns with two bodies and finds the Lagrange points there. It also treats the tides that slow the spin of the Earth and push the Moon away. Volume R2 (General Relativity) starts from the equivalence principle. There a freely falling frame is the inertial frame, gravity is no force at all, and the tidal acceleration of @eq:tidal-acceleration becomes the curvature of spacetime.

## Other books

- Kleppner and Kolenkow derive the inertial forces of a rotating frame and treat the equivalence principle and the tides [@kleppner2014, Chapter 9].
- Morin has a long chapter on accelerating frames, with many problems on the centrifugal and the Coriolis forces [@morin2008, Chapter 10].
- Feynman explains why a force that comes from the frame is proportional to the mass, as gravity is [@feynman1963, Chapter 12].
- French treats inertial forces and non-inertial frames with care, with the tides and the rotating Earth [@french1971].
- Will reviews the tests of the equivalence principle and of general relativity, for the reader who wants the numbers [@will2014].

## Talk about it

1. A friend says that the centrifugal force is not real, because no body exerts it. Another friend says that it is real, because it throws the water out of the clothes in a washing machine. Who is right, and in which frame?
2. Einstein called the equivalence principle his happiest thought. What does it tell you that the ratio of the gravitational mass to the inertial mass is the same for all bodies to one part in $10^{15}$? What would change if it were not?
3. The equilibrium tide gets the periods of the tide right and the heights wrong by a factor of five at Boston. Is it a good model? What would you use it for, and what not?
