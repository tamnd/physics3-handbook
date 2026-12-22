---
title: Notes
---

## History

Tycho Brahe measured the positions of the planets for twenty years with large instruments and the naked eye, to about 2 minutes of arc. Johannes Kepler joined him in Prague in 1600 and took on the orbit of Mars. His best model of circles missed some positions by 8 minutes of arc. Another man might have blamed the data. Kepler trusted them more than the circles and kept on. In the *Astronomia nova* of 1609 he gave the ellipse and the law of areas [@kepler1609]. He found the third law on 15 May 1618 and published it in the *Harmonices mundi* of 1619 [@kepler1619]. Kepler had no correct cause for any of the three laws.

In letters from November 1679 to January 1680, Robert Hooke asked Isaac Newton about the motion of a planet as a straight motion bent by an attraction to the Sun. In a letter of 6 January 1680 he proposed an attraction that falls as the inverse square of the distance, and in a later letter he asked for the orbit. Newton did not answer the letters of January, but later he said that he did the calculation then. In August 1684 Edmond Halley visited Newton in Cambridge with the same question, and Newton said that the orbit is an ellipse. In November 1684 he sent Halley a short tract, *De motu*, and from it grew the *Principia*, which appeared in July 1687 at Halley's expense [@newton1687].

The first proposition of Book 1 is the law of areas, and @fig:newton-prop1 redraws Newton's figure. Proposition 11 shows that an ellipse about a focus needs a force that falls as $1/r^2$, as in @exr:conic-force-law. The converse, that every orbit under this force is a conic, Newton only sketched. Jakob Hermann and Johann Bernoulli gave full proofs in 1710, and Hermann's proof used the vector that @der:eccentricity-vector uses [@goldstein1976]. Laplace wrote this vector down in 1799. Today it has the names of Carl Runge, who put it in a book on vectors in 1919, and Wilhelm Lenz, who used it for the hydrogen atom in 1924 [@goldstein1975].

::: figure fig:newton-prop1 {fig=m1-12-newton-prop1 width=0.9 alt="A point S near the bottom. A broken path of three straight steps, A to B, B to C and C to D, bends toward S at B and at C. Dashed lines continue each step straight on to points c and d, and dotted lines from c to C and from d to D are parallel to the lines from B and from C to S. The three triangles SAB, SBC and SCD are shaded and have equal areas."}
Newton's proof of the law of areas, Proposition 1 of Book 1 of the *Principia* [@newton1687]. With no force the body goes on from $B$ to $c$, with $Bc = AB$, and the triangles $SAB$ and $SBc$ have equal areas (@exr:free-body-areas). A short kick toward $S$ at $B$ moves it to $C$ instead, with $Cc$ parallel to $SB$. So $SBC$ and $SBc$ have the same base $SB$ and the same height, and the same area. In the limit of many small kicks the kicks become a central force.
:::

## Uses today

- Each GPS satellite goes around the Earth twice per sidereal day, on the orbit of radius $26\,562\ \mathrm{km}$ that @sec:gps finds from the third law. A receiver computes the position of each satellite from broadcast orbital elements, the $a$, $e$ and angles of this chapter, with small corrections.
- In 1995 Michel Mayor and Didier Queloz saw the star 51 Pegasi move toward us and away from us with a period of 4.2293 d and a speed of about 59 m/s [@mayor1995]. The third law, with the mass of the star, puts its planet at about 0.05 au, less than one seventh of the distance of Mercury from the Sun. Thousands of planets of other stars have since been found by the same method, and by the dimming of the star when a planet crosses it.
- Nearly every mass in the solar system comes from an orbit and the third law. The planets give the Sun, the moons give Jupiter (@exr:ganymede-jupiter), and a spacecraft that passes or goes around an asteroid gives the asteroid.

## Where it goes

Sections 12.5 to 12.7 let the central body move, which puts both masses into the third law. They also use the energy of the orbit for escape, for transfers between orbits and for the satellites of the Earth. Chapter 13 adds frames that turn. An observer who turns with the body sees a centrifugal force $m\dot\theta^2 r = L^2/(mr^3)$, which is the force of the term $L^2/(2mr^2)$ in the effective potential. Volume M3 (Analytical Mechanics) gets the constant $\mathbf{L}$ and the constant eccentricity vector from the symmetries of the Kepler problem. It uses Noether's theorem and the method of Hamilton and Jacobi. Volume M9 (Celestial Mechanics and Astrodynamics) adds the pull of the other planets and fits orbits to tracking data. In Volume Q2 (Quantum Mechanics) the same effective potential, with $L^2$ replaced by $\ell(\ell+1)\hbar^2$, gives the energy levels of hydrogen. There the eccentricity vector explains why levels with different $\ell$ and the same $n$ have the same energy. In Volume R2 (General Relativity) the effective potential gets one more term, in $1/r^3$, and the ellipse turns slowly; for Mercury the turn is 43″ per century.

## Other books

- Kleppner and Kolenkow treat central forces, the effective potential and the conic orbits with care, a little above the level of this chapter [@kleppner2014, Chapter 10].
- Morin has many problems on central forces and orbits, from easy to hard [@morin2008, Chapter 7].
- Feynman tells the story from Tycho and Kepler to Newton, and shows how gravity explains the tides and the motion of the Moon [@feynman1963, Chapter 7].
- Curtis works through orbital elements, transfers between orbits and the numbers of real missions, at the level of an engineering course [@curtis2020].
- French gives a long account of the motion under central forces, with the history from Kepler to Newton [@french1971].

## Talk about it

1. Kepler had the data of Tycho and no theory of force. Newton had a theory of force and much less data than we have now. Which of the two did more to show that the planets obey the same physics as a stone on the Earth?
2. The law of areas holds for every central force, and the ellipse with the centre of force at a focus holds only for the inverse square law. What does each law of Kepler tell you about the force on a planet?
3. A planet of another star is found only from the wobble of its star. Which properties of the planet can you get from the period and the speed of the wobble, and which ones stay unknown?
