---
title: Notes
---

## History

Archimedes reports the hypothesis of Aristarchus in *The Sand-Reckoner*: the Earth goes around the Sun, and the sphere of the stars is so large that the orbit of the Earth is as its centre. Heath gives the passage with the treatise of Aristarchus [@heath1913].

Høg follows the accuracy of the places of stars over two thousand years, from about $\qty{1}{°}$ for Hipparchus and Ptolemy and $\qty{1}{′}$ for Tycho to the milliarcseconds of Hipparcos and the microarcseconds of Gaia [@hog2011]. He gives Bessel's values for 61 Cygni and their errors, and the later values that drifted away from them.

Bradley told the story of his search for the parallax of $\gamma$ Draconis, and of the aberration that he found instead, in a letter to Halley that the Royal Society read in January 1729 [@bradley1729]. The letter gives the observations, the rule $v/c$, and the conclusion that no parallax was left at the level of about one arcsecond.

Bessel announced the parallax of 61 Cygni in the *Astronomische Nachrichten* at the turn of 1839 [@bessel1838]. The paper gives the measurements with the heliometer from August 1837 to October 1838, the parallax from each comparison star, and the distance of 657 700 au. Hirshfeld tells the race among Bessel, Henderson and Struve for the general reader [@hirshfeld2001].

Older books defined the parsec in several slightly different ways. In 2015 the International Astronomical Union fixed it as exactly $648000/\pi$ astronomical units [@mamajek2015].

William Herschel found the motion of the Sun in 1783 from the proper motions of a few bright stars. He saw that they seem to stream away from a point in Hercules, the point towards which the Sun moves [@herschel1783]. The modern value of @sec:dst-motions points to the same part of the sky [@schoenrich2010].

E. E. Barnard reported in 1916 a faint star in Ophiuchus that crosses the sky faster than any other [@barnard1916]. Its proper motion of more than 10 arcseconds a year is still the largest known, and the star carries his name.

Hipparcos, the first satellite built to measure parallaxes, was launched in August 1989 and observed until March 1993 [@esa2026hipparcos]. Its catalogue of 1997 gave the parallaxes of 118 218 stars with a median uncertainty of about 1 mas [@esa1997].

Gaia was launched on 19 December 2013 to a point 1.5 million km beyond the Earth [@prusti2016]. Its third release, DR3, rests on 34 months of data [@vallenari2023]. DR4, from 66 months, came out on 2 December 2026, and DR5, from all 10.5 years of the mission, is planned for not before the end of 2030 [@esa2026gaiarelease].

For a century and a half after Bessel the parallaxes came from the ground, and only they could turn an apparent magnitude into the light that a star sends out [@fraknoi2022, Section 19.2]. Van Leeuwen reduced the measurements of Hipparcos again in 2007 [@vanleeuwen2007], and the bright stars of @sec:dst-luminosity and @sec:dst-misconceptions take their parallaxes from this new reduction.

Surveyors found distances with triangles long before astronomers did. They measure a baseline and the angles to a far point from its two ends, and the farther the point, the longer the baseline they need [@fraknoi2022, Section 19.2]. The lab does the same with a camera, and reads the angle from pixels.

## Uses today

Gaia measures the positions, the parallaxes and the motions of more than a billion stars [@prusti2016]. Its third data release, in 2022, holds 1.47 billion parallaxes [@vallenari2023]. The opening figure counts the sources of this release. As the mission asks, this book states: "This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement."

Parallaxes are the first step of the ladder of distances in astronomy. They calibrate the brightness of stars and of variable stars, which in turn give the distances of other galaxies [@fraknoi2022, Section 19.3]. An error in the parallaxes runs up every step of the ladder.

The zero point of @sec:dst-gaia comes from the quasars. They are so far away that their true parallax is zero, so their median measured parallax of about $-17$ µas shows the offset of the instrument [@lindegren2021b]. The correction of Lindegren and his colleagues depends on the magnitude, the colour and the place on the sky, and most work with the parallaxes of DR3 applies it.

Gaia DR3 gives the radial velocities of more than 33 million stars, and together with the proper motions and the parallaxes they give the full space velocity of each [@vallenari2023]. With them the members of a cluster can be told from the stars around it by their shared motion, as in @fig:dst-hyades-sky. DR4 adds the single observations of each star, about 400 TB against 10 TB for DR3 [@esa2026gaiadr4].

The motion of the Sun is given relative to the local standard of rest, a circular orbit about the centre of the Galaxy at the place of the Sun. The value of Schönrich, Binney and Dehnen is the one used in @sec:dst-motions [@schoenrich2010]. Every space velocity measured from the Earth must be corrected for it before the motions of the stars of the Galaxy can be compared.

The IAU fixed the zero point of the absolute bolometric magnitude in 2015: $M_\mathrm{bol} = 0$ belongs to the luminosity $\qty{3.0128e28}{W}$, and the nominal Sun has $M_\mathrm{bol} = 4.74$ [@mamajek2015].

The 10 parsec sample counts every known star, white dwarf, brown dwarf and planet within 10 pc of the Sun, 540 objects in 339 systems in its version of 2021 [@reyle2021]. It is the one sample of stars that is nearly complete, so it gives how common each kind of star is, and it lists the nearby targets in the search for planets. The data set of @fig:dst-neighbourhood and @fig:dst-absolute-apparent comes from its version of 2023, and @fig:dst-census uses its version of 2021.

Two cameras a known baseline apart find depth with the same triangle as a parallax. The shift of a point between the two images gives its distance, as the baseline times the focal length in pixels over the shift [@szeliski2022]. The calibration of a camera today follows Zhang: photos of a flat pattern of known size from a few directions give the focal length in pixels and the distortion of the lens [@zhang2000]. The known object of the lab is the simplest case of it.

## Other books

- The free OpenStax text explains the parallax, the parsec and the light-year, and the steps of the ladder of distances that rest on them [@fraknoi2022, Sections 19.1 and 19.2]. Its Section 19.2 treats triangulation, the first measurements, Hipparcos and Gaia at the level of this chapter. Its Section 17.4 explains the proper motion, the radial velocity and the space velocity [@fraknoi2022, Section 17.4].
- Carroll and Ostlie derive the parallax, the parsec, the proper motion and the space velocity at the level of a second course [@carroll2007, Chapters 1 and 3]. Their Chapter 3 also derives the absolute magnitude, the distance modulus and the bolometric magnitudes, and their Section 12.1 treats the dimming by dust between the stars [@carroll2007, Section 12.1].
- Hirshfeld's book is a history of the search for the parallax, from the Greeks to Bessel, for the general reader [@hirshfeld2001].
- Taylor shows how two quantities with a common error combine, with the covariance that the scale of the lab brings in [@taylor1997, Chapter 9].
- The GUM gives the rule for input quantities that are correlated, as the scale and the baseline of one phone are for all its pairs [@jcgm2008gum, Section 5.2].

## Talk about it

- The Greeks saw no parallax and most of them concluded that the Earth stands still. Was that a reasonable conclusion from the evidence they had? What else could have decided the question?
- Bradley looked for one effect and found another. Name other discoveries in physics that came from a search for something else.
- Bessel's value of 1840 had more data and a smaller uncertainty, but it lay farther from the truth. How can more data make a result worse? How would you guard against it?
- Books for the public give distances in light-years, and astronomers write parsecs. Which unit would you choose for a book like this one, and why?
- The parallax of Proxima Centauri is about the angle of a coin $\qty{2.3}{cm}$ across seen from $\qty{6}{km}$ away. What else could disturb a measurement of so small an angle?
- Gaia publishes a negative parallax for many faint stars. Would you throw these stars out of a sample? What would happen to the mean distance if you did?
- A distance of $\qty{3}{kpc}$ from Gaia has an error of 10 percent. Is that good? Compare with the distances you know in daily life to 10 percent.
- The mean of the parallaxes and the mean of the distances of a cluster differ. Which would you report, and why?
- Gaia measures stars a billion at a time, yet a small offset of the instrument limits the far stars. What other measurements in physics are limited by such an offset and not by the noise?
- The Sun moves towards Hercules at $\qty{18}{km/s}$. Does this mean the Sun will reach the stars of Hercules? What would you need to know to say?
- Barnard's star will pass closest to the Sun in about 10 000 years. How sure can we be of a forecast so far ahead?
- DR4 is about 400 TB. Who should keep such a data set, and who should pay for it?
- The absolute magnitude moves every star to 10 pc. Would 1 pc, or 1 light-year, serve as well? What would change in @eq:dst-distance-modulus?
- Few of the nearest stars can be seen with the eye, and few of the brightest stars of the sky are near. What picture of the Galaxy would you get from the stars you can see?
- With the same error of the parallax, a star twice as far away has four times the error of the distance. How would you plan a survey that wants the absolute magnitudes of faint stars?
- The constellations are patterns of stars whose distances differ by factors of ten. Are they still useful to astronomers? Why?
- Suppose that an astronomer forgets the dust in front of a cluster of stars. Which of its properties come out wrong, and in which direction?
- The scale of the phone enters every reading, so a wrong scale makes every distance wrong by the same factor. Which questions can you still answer with a phone that you never calibrated?
- Your result and the map differ by 5 percent, more than both uncertainties. Which one do you trust, and how would you find out?
- A longer baseline gives a larger shift. What stops you from taking a baseline of $\qty{100}{m}$ for a tower $\qty{500}{m}$ away?
- A surveyor, an astronomer and a car with two cameras all measure distance with triangles. What sets the longest baseline for each?

## Where it goes

The absolute magnitude and the luminosity of @eq:dst-absolute-luminosity are the vertical axis of the Hertzsprung-Russell diagram in Chapter 8. That chapter puts the stars of Gaia on the diagram, cuts on the error of the parallax, and adds the colour and the bolometric magnitude. The Hyades of @lab:dst-hyades form a clean main sequence there. Chapter 7 explains where the light of the Sun comes from.

Chapter 10 maps the Milky Way far beyond the reach of parallaxes. It measures the dust that this chapter leaves out, and uses the space velocities of @sec:dst-motions to show how the disc of the Milky Way rotates. Chapter 11 starts the ladder of distances from parallaxes, which fix the zero point of the Cepheids, and carries the distances from the stars to the galaxies.
