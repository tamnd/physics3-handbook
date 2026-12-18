---
title: Orbits
---

::: figure fig:opening-mars-ellipse {fig=m1-12-opening-mars-ellipse width=1.0 alt="Two panels. Left: four nested closed paths around the Sun, the orbits of Mercury, Venus, the Earth and Mars, drawn from measured positions. Right: the orbit of Mars, larger, with twelve dots at equal steps of time; the dots are farther apart near the Sun. The Sun sits at a focus, away from the centre of the ellipse, and two shaded slices of one time step each, a long thin one and a short wide one, have the same area."}
The orbits of the inner planets from the positions of JPL Horizons [@park2021; @horizons2026]. (a) Mercury, Venus, the Earth and Mars over one orbit each, seen from above the plane of the Earth's orbit, with the Sun at $S$. (b) Only Mars, twice as large, at twelve equal steps of time. The Sun is at a focus of the ellipse, not at its centre $C$. The two shaded sectors are swept in equal times and have equal areas.
:::

Look at the orbit of Mars in @fig:opening-mars-ellipse. It is nearly a circle: the shortest diameter is only 0.4 percent shorter than the longest. But the Sun is not at the centre of this near circle. It sits 0.142 au to one side, at a point called a focus. Mars comes to 1.381 au from the Sun at its nearest and goes out to 1.666 au at its farthest. Near the Sun it moves fast, and far from the Sun it moves slowly. In equal times the line from the Sun to Mars sweeps out equal areas.

Johannes Kepler found these rules in the observations of Tycho Brahe, around 1605, with no theory of why they hold. Why an ellipse, and not a circle or an egg shape? Why is the Sun at a focus, and not at the centre? Why equal areas? Isaac Newton answered all three questions in 1687 [@newton1687] with one law of force, the gravitation of Chapter 11, and his second law. This chapter follows his route with the tools of this volume. The conservation of angular momentum gives the equal areas, the conservation of energy gives the turning points, and one equation of motion gives the ellipse.

The same equations then give you the period of the International Space Station and the burns that move a satellite from a low orbit to a geostationary orbit. They also give the mass of the Sun from the length of the year, and the mass of Jupiter from its moons. At the end you fit an ellipse to the positions of Mars yourself, and you watch a pendulum sweep equal areas on your table.

## Goals

After this chapter you can:

- state Kepler's three laws and test them against the measured orbits of the planets;
- show that a central force keeps the angular momentum constant, and from that derive the plane of the orbit and the law of areas;
- use the conservation of energy and of angular momentum to turn the Kepler problem into a motion in one dimension, and read the kinds of orbit from the effective potential;
- derive the orbit $r = p/(1 + e\cos\theta)$ and Kepler's first law, and find $e$ from the energy and the angular momentum;
- derive Kepler's third law with the masses of both bodies, and find the mass of a star or a planet from an orbit;
- use the vis-viva equation for the speed at each point of an orbit, and compute the burns of a Hohmann transfer;
- fit an ellipse to the positions of Mars and give $a$ and $e$ with their uncertainties;
- compute the period of the ISS from its orbital elements and check it against the measured period.

## Are you ready?

1. A particle of mass 0.2 kg moves at 3 m/s along the line $y = 2\ \mathrm{m}$, in the direction of $+x$. Find its angular momentum about the origin. Chapter 9 has the definition.
2. Give the gravitational potential energy of a 1000 kg satellite at 7000 km from the centre of the Earth, with the zero at infinity. Use $GM_\oplus = 3.986 \times 10^{14}\ \mathrm{m^3/s^2}$. Chapter 11 has the formula.
3. A ball rolls in a bowl with the potential energy $U(x) = x^2$ (in joules, with $x$ in metres) and the total energy 4 J. Between which two values of $x$ does it move? Chapter 6 has energy diagrams.
4. The ellipse $x^2/25 + y^2/9 = 1$ has its foci on the $x$ axis. Find them. Read math3:S24, Chapters 4 and 5, on conics and their foci, and Chapter 7 on polar curves.

The answers are $1.2\ \mathrm{kg\,m^2/s}$, pointing along $-z$; $-5.69 \times 10^{10}\ \mathrm{J}$; between $-2\ \mathrm{m}$ and $+2\ \mathrm{m}$; $(\pm 4, 0)$.

## Predict

A satellite moves on a circular orbit. For a few seconds it fires its engine forward, along its motion, so that it moves a little faster. Half an orbit later, is it higher or lower than before? Is it faster or slower than before? Write down your answers before you read on. Section 12.6 answers both questions, and the answer to the second one surprises most people.
