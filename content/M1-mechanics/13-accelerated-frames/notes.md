---
title: Notes
---

## History

Newton knew that a frame in free fall behaves like an inertial frame. Corollary 6 of his laws of motion says that bodies pushed by equal accelerations along parallel lines move among themselves as if no such forces acted [@newton1687]. He argued that the Sun pulls Jupiter and its moons with the same acceleration, because otherwise their orbits would be pushed off centre. In Book 3 of the *Principia* he explained the tides by the difference of the pull of the Moon across the Earth. He found the two bulges and showed why the Sun adds spring and neap tides. He also tested with pendulums that bodies of many materials fall with the same acceleration, to about one part in a thousand.

Pierre-Simon Laplace turned the tide into a problem of the dynamics of the ocean in 1775, and his equations already had the force that we now call the Coriolis force. Gaspard-Gustave Coriolis gave the general equations of motion in a rotating frame in 1835, for machines with parts that turn, such as water wheels. Its role for the winds and the currents came later in the nineteenth century, with William Ferrel.

Loránd Eötvös tested the equality of the two masses with a torsion balance from 1889 to 1908. His results, with those of Dezső Pekár and Jenő Fekete, appeared in full in 1922, and they bound $|\eta|$ to a few parts in $10^9$ [@eotvos1922]. In 1907 Albert Einstein had what he later called the happiest thought of his life: a person who falls freely from a roof feels no weight. He made it the equivalence principle and used it for eight years on the way to general relativity. Since then the tests have gained six orders of magnitude, from the torsion balances of Princeton, Moscow and Seattle to the satellite MICROSCOPE (@fig:equivalence-tests) [@will2014].

The turn of the Earth was argued about long before anyone could measure it. In 1672 Jean Richer found that his pendulum clock ran slow in Cayenne, near the equator, and had to be shortened. Huygens in 1690 and Newton in the *Principia* explained the slower clock by the centrifugal force. Both predicted that the Earth is flat at the poles: Huygens by 1 part in 578 and Newton by 1 part in 230 [@newton1687]. The French expeditions to Lapland and to Peru in the 1730s measured the length of a degree of latitude and confirmed the flat shape. Reich's drops in the mine at Freiberg in 1831 showed the eastward deflection of @sec:falling-body. Foucault's pendulum of 1851 showed the turn of the Earth in a single room, and crowds came to the Panthéon to watch it. In 1859 Le Verrier found the extra turn of the perihelion of Mercury. He looked for an unseen planet, Vulcan, inside the orbit of Mercury to explain it. No such planet exists, and Einstein explained the 43 arcseconds a century in 1915 with general relativity.

## Uses today

- Every phone has an accelerometer of the kind in @fig:accelerometer-model, a small mass on springs etched in silicon, a fraction of a millimetre across. It measures $\mathbf{a} - \mathbf{g}$. At rest it gives the direction of up, and the phone uses it to turn the screen. A sudden drop of the reading to zero tells a laptop that it falls.
- An inertial navigation system in an aircraft, a ship or a missile has three accelerometers and three gyroscopes. The gyroscopes keep track of the turn of the frame, and the accelerometers measure the proper acceleration. Because an accelerometer cannot feel gravity, the computer must add a model of $\mathbf{g}$ at each point. The system then integrates twice to get the position, with no signal from outside.
- The satellite GOCE of the European Space Agency (2009 to 2013) carried six accelerometers in pairs, 50 cm apart. The differences of their readings are the tidal accelerations of the field of the Earth itself, @eq:tidal-acceleration for the Earth. From them it mapped the gravity of the Earth in fine detail.
- Tide tables are made by the fit of @fig:tide-gauge-record, with many more periods. NOAA predicts the tide at Boston from 37 periods, each with an amplitude and a phase fitted to years of the gauge record [@noaa2026].
- Weather models and ocean models solve the equations of motion of the air and the water in the frame of the Earth, with the Coriolis and the centrifugal forces. The centrifugal force is put into $g$, as in @eq:effective-gravity, and the Coriolis force turns the winds along the lines of constant pressure.
- Each GPS satellite has clocks that are set to run slow by 4.465 parts in $10^{10}$ before the launch, so that they keep the time of the ground in orbit [@ashby2003]. Receivers add a small correction of relativity for the ellipse of each orbit.
- Telescopes with turning mirrors of liquid mercury, such as the International Liquid Mirror Telescope in India, use the paraboloid of @eq:paraboloid. They are cheap for their size, but they can only look straight up.

## Where it goes

Chapter 13 closes the volume. The inertial forces let you work in the frame that is natural for a problem: the bus, the lift, the falling station, the turning Earth. Volume M3 (Analytical Mechanics) writes the inertial forces from a Lagrangian in moving coordinates, and treats the rigid body in the frame of its own axes, where the Euler equations hold. Volume M5 (Fluid Mechanics) uses the Coriolis force for the flows of the atmosphere and the ocean, where the ratio of @eq:rossby-number is small and the winds blow along the lines of constant pressure. Volume M9 (Celestial Mechanics and Astrodynamics) works in the frame that turns with two bodies and finds the Lagrange points there. It also treats the tides that slow the spin of the Earth and push the Moon away. The limits of @sec:limits open three volumes. Volume R1 (Special Relativity) gives the momentum $\gamma m\mathbf{v}$ and the slow clocks of moving bodies. Volume R2 (General Relativity) starts from the equivalence principle: a freely falling frame is the inertial frame, gravity is no force, and the tidal acceleration of @eq:tidal-acceleration becomes the curvature of spacetime. There the perihelion of Mercury and the clocks of GPS come out right. Volume Q1 (Modern Physics) starts where the wavelength $h/(mv)$ is as large as the motion, and explains why atoms are stable.

## Other books

- Kleppner and Kolenkow derive the inertial forces of a rotating frame and treat the equivalence principle and the tides [@kleppner2014, Chapter 9].
- Morin has a long chapter on accelerating frames, with many problems on the centrifugal and the Coriolis forces [@morin2008, Chapter 10].
- Feynman explains why a force that comes from the frame is proportional to the mass, as gravity is [@feynman1963, Chapter 12].
- French treats inertial forces and non-inertial frames with care, with the tides and the rotating Earth [@french1971].
- Will reviews the tests of the equivalence principle and of general relativity, for the reader who wants the numbers [@will2014].
- Ashby explains each correction of relativity in GPS, with the numbers of the system [@ashby2003].

## Talk about it

1. A friend says that the centrifugal force is not real, because no body exerts it. Another friend says that it is real, because it throws the water out of the clothes in a washing machine. Who is right, and in which frame?
2. Einstein called the equivalence principle his happiest thought. What does it tell you that the ratio of the gravitational mass to the inertial mass is the same for all bodies to a few parts in $10^{15}$? What would change if it were not?
3. The equilibrium tide gets the periods of the tide right and the heights wrong by a factor of five at Boston. Is it a good model? What would you use it for, and what not?
4. A friend says that relativity proved Newton wrong, so the mechanics of this volume is a waste of time. Use the numbers of @sec:newton-domain to answer. When would you agree with the friend?
