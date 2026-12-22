---
title: Notes
---

## History

The sphere of the sky is one of the oldest models of physics. Greek astronomers of the fourth century BCE, Eudoxus among them, put the stars on a sphere that turns about the poles once a day. They explained the motions of the Sun and the planets with more spheres inside it. Hipparchus, in the second century BCE, gave the positions of the stars in numbers and found the precession from them. The *Almagest* of Ptolemy, about 150 CE, keeps his work and his catalogue of more than a thousand stars [@ptolemy1998]. The book was the reference of astronomy for fourteen centuries, in Greek, Arabic and Latin.

Chinese astronomers measured the sky in an equatorial frame from early on. They divided the sky by the hour circles through 28 lunar mansions, and they measured the distance of a star from the pole. These two are close to our right ascension and declination. The calendars of China, Korea and Vietnam came from this tradition. They are lunisolar: the months follow the Moon, and leap months keep them in step with the solstices. A calendar of this kind depends on the time zone. In 1967 North Vietnam began to compute its calendar for the meridian of UTC+7 and not for that of Beijing. In 1968 the new Moon of the new year fell near midnight. So the North kept Tết on 29 January, and the South, still on the old reckoning, on 30 January.

The Greeks knew the difference between solar and sidereal time, but it became a working tool only with the clocks of the seventeenth century. At the Royal Observatory at Greenwich, founded in 1675, John Flamsteed set his clocks by the stars. He used the equation of time to compare them with the Sun. Towns kept their own mean solar time until the railways needed one time over a whole country. In 1884 the International Meridian Conference in Washington chose the meridian of Greenwich as zero longitude. Time zones of one hour followed in the next decades.

Newton explained the precession in the *Principia* in 1687, from the pull of the Sun and the Moon on the bulge of the Earth. His estimate of the size of the bulge was rough, so his rate came out right partly by luck. In 1749 Jean le Rond d'Alembert gave the first full treatment of the Earth as a rigid spinning body. He also explained the nodding of the axis, which James Bradley had announced in 1748.

## Uses today

The formula of @eq:sky-sin-h runs in every planetarium app and in the phone that points a satellite dish or shows the sky. Programs carry the positions of a catalogue to the date with the precession, as `skychart` does. The frame of the catalogues today is the International Celestial Reference Frame. It is fixed by the positions of distant quasars measured by radio telescopes, not by the stars. Its axes agree with the equator and equinox of J2000 to a few hundredths of an arcsecond.

Architects and engineers use the paths of the Sun of @fig:sky-sun-paths. In Hanoi a house facing south gets low sun in winter and is shaded in summer by a short roof. But a west window takes the hot afternoon Sun all year. A solar panel on a fixed mount gets the most light over a year when it tilts toward the equator by about the latitude: $\qty{20}{°}$ in Hanoi and $\qty{10}{°}$ in Ho Chi Minh City. The noon altitude of the Sun on the solstices, which you computed in @ex:sky-noon-sun, sets the length of the shades.

Navigators found their latitude from Polaris and from the noon Sun for centuries, as in @lab:sky-pole-latitude. The satellites of GPS have replaced the sextant, but ships still carry one as a backup. The same rotations of frames now point space telescopes and the antennas that talk to them.

## Other books

- The free OpenStax text treats the sky, the seasons, time and the calendar in words and pictures, with few formulas [@fraknoi2022, Chapters 2 and 4].
- Kutner works out the motions of the sky with the physics behind them, for students of physics [@kutner2003, Chapters 1 and 2].
- Carroll and Ostlie give the coordinates, the time and the precession with the formulas of spherical trigonometry [@carroll2007, Chapter 1].
- Meeus gives every formula that a program of the sky needs, with worked examples to test it [@meeus1998].

## Talk about it

- The celestial sphere is wrong: the stars are not on a sphere. Why do we still use it? Name another model in physics that is wrong in the same useful way.
- A friend in Sydney and you in Hanoi look at the full Moon at the same moment. Do you see it the same way up? Draw what each of you sees.
- Suppose the axis of the Earth were not tilted. What would the year be like in Hanoi, in Helsinki and at the North Pole?
- In 13 000 years the Sun will be in the stars of Sagittarius at the June solstice. Will the summer then be in June or in December? Should the calendar follow the stars or the seasons?
- Your phone knows your latitude from GPS. Why measure it from the pole?

## Where it goes

Chapter 2 uses the sky of this chapter to measure the Earth from the shadow of a stick at noon. It also follows the Moon through its phases and its eclipses. Chapter 3 follows the planets among the stars with `skychart`, and explains their loops with the orbits of M1. Chapter 6 turns the small shift of the nearest stars through the year into their distances: the sphere of this chapter gets its depth. The precession comes back in A4 Observational Astronomy. There the reference frames of the catalogues and the corrections for aberration and nutation are treated in full.
