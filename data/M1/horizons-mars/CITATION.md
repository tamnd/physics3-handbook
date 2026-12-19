# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 18 December 2026: the vectors of Mars (499) from the centre of the Sun (500@10), in the ecliptic and mean equinox of J2000 (ICRF), in au and au per day, from 2019-01-01 to 2025-01-01 TDB every 5 days.

The positions come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The extract rounds the positions to 1e-9 au (about 0.15 km) and the velocities to 1e-11 au per day. The ephemeris itself is far more precise than this, so the rounding sets the precision of the extract.

In the book: `refs/horizons2026.yaml` and `refs/park2021.yaml`.
