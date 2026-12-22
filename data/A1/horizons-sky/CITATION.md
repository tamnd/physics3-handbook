# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 21 December 2026: observer tables of the Sun (10), the Moon (301), Mercury (199), Venus (299), Mars (499), Jupiter (599) and Saturn (699) from the centre of the Earth (500@399), with the astrometric right ascension and declination of J2000 (ICRF) and the apparent ones of the date, in degrees, at five instants of 2027 in UT.

Chapter 3 adds queries of the same API on 22 December 2026: observer tables of Mercury, Venus, Mars, Jupiter and Saturn from the centre of the Earth with the astrometric right ascension and declination of J2000 (quantity 1), the distance (quantity 20), the elongation from the Sun (quantity 23) and the ecliptic longitude of the date (quantity 31), from 2010 to 2035; and vector tables of the Earth (399) and Mars (499) from the Sun, in the ecliptic and mean equinox of J2000, from September 2024 to May 2025. These give the extracts `planets-2024-2027.csv`, `events-2010-2035.csv` and `earth-mars-2024-2025.csv`; `fetch.py` says how.

Chapter 3 also adds queries of the same API on 22 December 2026 for the moons of Jupiter: observer tables of Io (501), Europa (502), Ganymede (503) and Callisto (504) from the centre of the Earth with the offsets from the centre of Jupiter in arc seconds (quantity 6), every 3 hours from 20 January to 5 March 2027 and at 16:00 UT each night from 7 January to 2 March 1610, and tables of Jupiter with its angular diameter (quantity 13) and distance (quantity 20). These give the extracts `jupiter-moons-2027.csv` and `jupiter-moons-1610.csv`. The orbits of the moons come from the satellite ephemeris JUP365 of Horizons (`jup365_merged`): R. A. Jacobson, The Orbits of the Regular Jovian Satellites and the Orientation of the Pole of Jupiter, JPL, with the ephemeris of the planets DE441.

The positions come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The extract of 2027 keeps the angles as Horizons prints them with EXTRA_PREC, to 1e-9 degree; the extracts of chapter 3 round them to 1e-5 degree and the distances to 1e-7 au. The ephemeris is far more precise than the program `skychart` that the extract tests, so the extracts are exact for this use.

In the book: `refs/horizons2026.yaml`.
