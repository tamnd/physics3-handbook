# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 18 December 2026: the vectors of Mars (499) from the centre of the Sun (500@10), in the ecliptic and mean equinox of J2000 (ICRF), in au and au per day, from 2019-01-01 to 2025-01-01 TDB every 5 days.

The positions come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The extract rounds the positions to 1e-9 au (about 0.15 km) and the velocities to 1e-11 au per day. The uncertainty of the ephemeris, given below, is a little larger than this rounding.

The uncertainty. Horizons gives no uncertainty for the vectors of a planet. For DE430, the ephemeris before DE440 and DE441, W. M. Folkner, J. G. Williams, D. H. Boggs, R. S. Park and P. Kuchynka, "The Planetary and Lunar Ephemerides DE430 and DE431", IPN Progress Report 42-196 (2014), https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf, write in the abstract that "the orbits of the inner planets are known to subkilometer accuracy". The tie of the ephemeris to the International Celestial Reference Frame is the largest error for the orbits of the terrestrial planets, and it "corresponds to orbit uncertainties of a few hundred meters". DE440 and DE441 add seven years of data to those of DE430 (Park and others 2021). So a position of the extract is good to a few hundred metres, a few times 1e-9 au, and that is a little more than the rounding.

In the book: `refs/horizons2026.yaml` and `refs/park2021.yaml`.
