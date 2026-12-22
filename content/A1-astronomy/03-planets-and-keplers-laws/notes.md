---
title: Notes
---

## History

The planets were predicted long before anyone drew a picture of space. The Babylonians kept records of the planets for centuries. From cycles of days they could predict their stations and their first and last appearances. One cycle of the kind is the eight years of Venus of @exr:kep-venus-period. The Greeks wanted a geometry. In the *Almagest* of about 150 CE Ptolemy gave each planet a small circle, the epicycle, carried around the Earth on a large one. He fitted their sizes and speeds to the observations [@ptolemy1998]. The models predicted the places of the planets to a degree or so, worse for Mars, and they served for fourteen centuries.

Copernicus published *De revolutionibus* in 1543, the year of his death [@copernicus1543]. His circles were no more accurate than Ptolemy's, and he still needed small circles to fit the observations. What the Sun at the centre gave him was order. In Ptolemy's models one circle of each planet moved in step with the Sun, and the size of each model was free. With the Sun at the centre that circle became the orbit of the Earth, and the loops became the reflection of our own motion. The sizes of all the orbits then followed in one unit. Goldstein argues that this order, with the periods growing with the distances, was a main reason Copernicus kept the Sun at the centre [@goldstein2002].

Tycho Brahe, who rejected the moving Earth, measured the planets more precisely than anyone before the telescope. Kepler used his data on Mars to find the first two laws [@kepler1609], and ten years later the third [@kepler1619]. M1 tells that part of the story (M1, @xp:tycho-mars) and derives the laws from Newton's law of gravitation.

Kepler himself put the Sun at about 3500 radii of the Earth, a seventh of the true distance. His solar parallax of one minute of arc was an upper limit, near the smallest angle that Tycho's instruments could see [@vanhelden1985]. The telescope and the parallax of Mars of 1672 brought the distance near the true value (@sec:kep-au). The transits of 1761 and 1769 were among the first great projects of international science. Rival governments sent hundreds of observers around the world, and the first transit fell in the middle of a war. Their timings still spread by several percent, because of the black drop and the blurred edge of Venus. The work of combining them went on for a century [@teets2003].

## Uses today

Where do the positions of the planets in this chapter come from? They come from JPL Horizons [@horizons2026], which integrates the motions of the Sun, the planets, the Moon and hundreds of asteroids together. Its model is fitted to radar ranges, spacecraft tracking and laser ranges to the Moon. The program `skychart` uses a simpler model: one ellipse for each planet, whose elements change slowly in time. It is good to a few minutes of arc from 1800 to 2050 [@standish2026]. Planetarium programs and phone apps use one of the two.

The synodic period still sets the calendar of space travel. A probe to Mars uses the Hohmann transfer of M1 (M1, @sec:hohmann). This works only when the Earth and Mars stand at the right angle to each other. That happens once each synodic period, so the launch windows to Mars open every 26 months.

The astronomical unit and the masses live on in the ephemerides. JPL fits its tables of the planets to radar ranges and to the tracking of spacecraft, in metres and seconds. The tables list the product $GM$ of each body, which is known far better than the mass. The International Astronomical Union fixes a nominal $GM_\odot$ for the work of astronomers on the Sun and the stars [@prsa2016]. Radar is still in use. The antennas at Goldstone range the asteroids that pass near the Earth to a few metres and fix their orbits for decades ahead.
