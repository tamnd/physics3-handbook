# How to cite the data

The NASA Exoplanet Archive, table pscomppars ("Planetary Systems Composite Parameters"), read through its TAP service <https://exoplanetarchive.ipac.caltech.edu/TAP/sync> on 23 December 2026, with the query of `fetch.py`:

    select pl_name,hostname,discoverymethod,disc_year,pl_orbper,pl_orbsmax,pl_rade,pl_bmasse,pl_bmassprov,st_teff,st_rad,st_mass,st_lum,sy_dist,pl_eqt from pscomppars

The answer was 1 029 709 bytes, SHA-256 6b1ee073674474067de5dcef3cb26e9004a5d30cf9624424fc4a3a16cf5d3786. The repository keeps the extract made from it, not the answer itself.

The archive asks for this acknowledgement (<https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html>, read on 24 December 2026):

> This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.

It asks that the archive be cited as J. L. Christiansen et al., "The NASA Exoplanet Archive and Exoplanet Follow-up Observing Program: Data, Tools, and Usage", The Planetary Science Journal 6, 186 (2025), doi:10.3847/PSJ/ade3c2, which replaces R. L. Akeson et al., PASP 125, 989 (2013), doi:10.1086/672273. Each row of the table comes from published papers, which the archive lists for each planet.

## The file of extract/

`pscomppars.csv` has one row for each of the 6488 confirmed planets, sorted by name. The numbers are those of the archive, with the zeros at the end of the decimals cut off; an empty field means no value. The columns are:

- `pl_name`, `hostname`: the planet and its star.
- `discoverymethod`: the method that found the planet (Transit 4803, Radial Velocity 1207, Microlensing 296, Imaging 99, Transit Timing Variations 29, Eclipse Timing Variations 17, Astrometry 17, Orbital Brightness Modulation 9, Pulsar Timing 8, Pulsation Timing Variations 2, Disk Kinematics 1).
- `disc_year`: the year of the discovery. 46 planets were found by the end of 2000 and 498 by the end of 2010.
- `pl_orbper`: the period of the orbit, days (6130 planets have it).
- `pl_orbsmax`: the semi-major axis, au.
- `pl_rade`: the radius, Earth radii (6438 have it).
- `pl_bmasse`, `pl_bmassprov`: the mass in Earth masses and its kind. "Mass" (2509 planets) is a measured mass, "Msini" (896) a minimum mass from the wobble, "Msin(i)/sin(i)" (15) a mass from a minimum mass and an inclination, and "M-R relationship" (3037) a mass estimated from the radius by a statistical law, not measured. The figures of the book leave out the last kind.
- `st_teff`, `st_rad`, `st_mass`, `st_lum`: the temperature of the star in K, its radius and mass in solar units, and the logarithm to base 10 of its luminosity in solar units.
- `sy_dist`: the distance of the system, pc.
- `pl_eqt`: the equilibrium temperature of the planet given by the archive, K.

Some radii and masses in pscomppars are computed by the archive, not measured, as its documentation of the table explains. The archive grows every week: `python3 -I fetch.py --refresh DIR` makes a new extract and prints the new counts.

In the book: `refs/christiansen2025.yaml` and `refs/akeson2013.yaml`. Used in A1, Chapter 13 (sec:exo-census and its figures, the moving figure exo-census and some exercises).
