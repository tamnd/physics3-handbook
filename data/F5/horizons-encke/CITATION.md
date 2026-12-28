# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 28 December 2026: the vectors of comet 2P/Encke (record 90000091, orbit solution JPL#K273/40 of 21 December 2026, from observations of 5 November 2018 to 18 December 2026), of the Sun (10) and of the barycentres of the eight planets (1 to 8), from the barycentre of the Solar System (500@0), in the ecliptic and mean equinox of J2000 (ICRF), in au and au per day, from 2017-01-01 to 2027-01-01 TDB every 10 days.

The planets come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The orbit of the comet comes from the JPL Small-Body Database (https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=2P). Horizons integrates it with the planets, the sixteen largest asteroids (the set SB441-N16) and the non-gravitational forces of the comet. Their model is that of B. G. Marsden, Z. Sekanina and D. K. Yeomans, Comets and nongravitational forces. V, The Astronomical Journal 78, 211 (1973), doi:10.1086/111402.

The extract rounds the positions to 1e-10 au (about 15 m) and the velocities to 1e-12 au per day.

The uncertainty. Horizons gives no uncertainty for the vectors of a planet; for the planets of DE441 it is below a kilometre, far below the rounding of any number in the book. For the comet, the same query with the table option `2xp` gives the standard deviations of the position from the covariance of the orbit solution. On the first day of each year from 2017 to 2027 their root sum of squares lies between 96 and 476 km. So the position of the comet in the sky is known to about 100 to 500 km (one standard deviation). A program that matches the extract more closely than that matches the model of Horizons, not the comet itself.

In the book: `refs/horizons2026.yaml`, `refs/park2021.yaml`, `refs/sbdb2026encke.yaml` and `refs/marsden1973.yaml`.
