---
title: Notes
---

## History

Newton put the Moon test in the Principia of 1687, in Book 3, Proposition 4 [@newton1999, Book 3, Proposition 4]. He took the mean distance of the Moon as 60 radii of the Earth and its period relative to the stars as 27 days, 7 hours and 43 minutes. For the circumference of the Earth he took 123 249 600 Paris feet, from the measurement of the French. From these numbers he found that the Moon, if it lost its motion along its orbit, would fall $15\tfrac{1}{12}$ Paris feet toward the Earth in the first minute. The Paris foot is about \qty{0.325}{m}, so this is \qty{4.90}{m}, the number of @fig:moon-falls. By the inverse square law, a body near the ground must fall the same distance in the first second. Huygens had found from pendulums that a body falls 15 Paris feet, 1 inch and $1\tfrac{7}{9}$ lines in one second, where a line is a twelfth of an inch. The two numbers agree to better than 1 percent.

If you redo the computation with the numbers above, you get 15.01 feet, not $15\tfrac{1}{12}$. Newton knew that the distance of 60 radii is only a round value, and that the Earth also moves about the common centre of the Earth and the Moon (Chapter 12). In the second edition of 1713 he redid the test with corrections and claimed a far closer agreement. Westfall argued that the precision of that agreement was more than the data could give [@westfall1973]. The test itself is sound: with today's numbers it agrees to about 1 percent, and the difference has the size and the sign that the corrections of @sec:moon-test predict.

The shell theorem is Propositions 70 and 71 of Book 1 [@newton1999, Book 1, Propositions 70 and 71]. Newton proved them with the geometry of small cones and rings, not with integrals. Without them, the Moon test would compare the Moon with a body near the ground with no clear rule for the distance. The ground is close to some parts of the Earth and far from others.

John Michell designed the torsion balance to weigh the Earth, but he died in 1793 before he could use it. Cavendish rebuilt most of the apparatus and made his measurements in 1797 and 1798, in a closed room that he watched through telescopes from outside [@cavendish1798]. He gave his result as the density of the Earth, not as a value of $G$; the two say the same thing, through @eq:density-earth. His paper gives the mean 5.48. The mean of his 29 values is 5.448: in the mean he used 5.88 for the third value, 4.88. You can find this slip with the data of @lab:cavendish, and @exr:cavendish-wires looks at the change of the wire.

## Uses today

The field inside the Earth of @fig:field-inside-earth does not come from holes in the ground. It comes from the times of travel of the waves of earthquakes. Seismologists fit a model of the density, the speeds of the waves and the elastic constants to thousands of such times. The fit must also give the measured mass of the Earth and its moment of inertia. PREM, of 1981, is the standard model of that kind [@dziewonski1981]. The same sum over shells as in @eq:field-inside-ball then gives the field and the pressure at each depth.

The superposition of fields of @eq:gravitation-sum is the base of every program that computes the path of a spacecraft. Such a program adds the pulls of the Sun, the planets and the large moons at each step, as the computation of @fig:newtons-cannon does for one body.

Gravimeters find ores, salt domes and the holes of old mines from the small anomalies of @sec:g-on-the-earth. Pairs of satellites that measure the distance between them follow the changes of the field of the whole Earth from month to month. From these changes geophysicists find how much water moves in the ice sheets and under the ground. Each such survey subtracts the normal gravity of @eq:normal-gravity first, because the anomalies are a million times smaller than $g$.

## Where it goes

The potential energy $-GMm/r$ of @sec:gravitational-potential-energy and the energy of a body in the well of @fig:potential-well-earth are the base of Chapter 12. There the law of gravitation and the shell theorem give Kepler's laws and the orbits of planets and satellites. The zero of the energy at the escape speed of @der:escape-speed divides the closed orbits from the open ones. Chapter 13 treats the tides, which come from the change of the field across a body, and the principle of equivalence, which comes from the equality of gravitational and inertial mass. In E1 the field of a charge follows the same inverse square law, and the shell theorem and the field equation of @rem:gauss-gravity hold for it with a change of sign. General relativity replaces the law of gravitation when the fields are strong or the speeds are close to the speed of light.

## Other books

The Feynman lectures treat the law of gravitation and its history in one chapter, and the field of a shell in the chapter on potential energy [@feynman1963, Chapters 7 and 13]. Kleppner and Kolenkow derive the force of a shell and treat gravitation with more mathematics [@kleppner2014]. Morin has many hard problems on gravitation, most with a full solution [@morin2008]. Newton's own words are in the translation of Cohen and Whitman, with a long guide [@newton1999].

## Talk about it

- The Moon falls toward the Earth all the time. Why does it never land? What would have to change for it to land?
- If you could switch off the gravity of the Earth for one second, what would happen to the Moon in that second?
- Inside a hollow planet you would float. Would you float at every point inside, or only at the centre? How could you test it?
- Cavendish watched his balance through telescopes from outside the closed room. What would go wrong if he stood next to it?
