# How to cite the data

JPL Horizons System, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/horizons/. Query through the API https://ssd.jpl.nasa.gov/api/horizons.api on 21 December 2026: observer tables of the Sun (10) and the Moon (301) from the centre of the Earth (500@399), in UT, with the apparent right ascension and declination of the date in degrees and the distance in au; for the Moon also the lit fraction, the elongation and the phase angle. Every 6 hours over 2026 and 2027, every 2 minutes through the eclipse of the Moon of 7 September 2025, and every minute through the eclipses of the Sun of 12 August 2026 and 2 August 2027.

The positions come from the planetary ephemeris DE441: R. S. Park, W. M. Folkner, J. G. Williams and D. H. Boggs, The JPL Planetary and Lunar Ephemerides DE440 and DE441, The Astronomical Journal 161, 105 (2021), doi:10.3847/1538-3881/abd414.

The extract keeps the angles as Horizons prints them with EXTRA_PREC, to 1e-9 degree, and the distances to 1e-14 au. The figures of A1 Chapter 2 compute the phases, the months, the angular sizes and the eclipses from them, and check the eclipses against the tables of NASA (`refs/espenak2026.yaml`).

In the book: `refs/horizons2026.yaml`.
