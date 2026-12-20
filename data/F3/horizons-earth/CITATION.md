# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 21 December 2026: the vectors of the Earth-Moon barycentre (3) from the centre of the Sun (500@10), in the ecliptic and mean equinox of J2000 (ICRF), in km and km per second, from 2025-01-01 to 2026-01-01 TDB every day.

The positions come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The extract rounds the positions to 1 km and the velocities to 1e-6 km/s (1 mm/s). The ephemeris itself is far more precise than this, so the rounding sets the precision of the extract.

In the book: `refs/horizons2026.yaml` and `refs/park2021.yaml`.
