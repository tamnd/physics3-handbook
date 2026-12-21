# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 21 December 2026: observer tables of the Sun (10), the Moon (301), Mercury (199), Venus (299), Mars (499), Jupiter (599) and Saturn (699) from the centre of the Earth (500@399), with the astrometric right ascension and declination of J2000 (ICRF) and the apparent ones of the date, in degrees, at five instants of 2027 in UT.

The positions come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The extract keeps the angles as Horizons prints them with EXTRA_PREC, to 1e-9 degree. The ephemeris is far more precise than the program `skychart` that the extract tests, so the extract is exact for this use.

In the book: `refs/horizons2026.yaml`.
