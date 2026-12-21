# How to cite the data

CelesTrak, current GP element sets, the International Space Station (ISS (ZARYA), NORAD catalogue number 25544), https://celestrak.org/NORAD/elements/gp.php?CATNR=25544, accessed 16 December 2026. The element set has the epoch 2026-12-16T13:07:41.783232 UTC. The elements come from the United States Space Force (space-track.org).

The extract keeps the four numbers that Chapter 12 uses: the epoch, the mean motion in turns a day, the eccentricity and the inclination. These are mean elements of the SGP4 model, not osculating elements of a Kepler orbit.

The uncertainty. The source gives no uncertainty for the elements. The digits of each field set its precision: the mean motion is given to 1e-8 turns a day, the eccentricity to 1e-7 and the inclination to 1e-4 degree. For the accuracy, D. A. Vallado, P. Crawford, R. Hujsak and T. S. Kelso, "Revisiting Spacetrack Report #3", AIAA 2006-6753 (2006), https://celestrak.org/publications/AIAA/2006-6753/AIAA-2006-6753-Rev1.pdf, page 30, write that "TLE data is accurate to about a kilometer or so at epoch and it quickly degrades". The orbit of the ISS has a radius of about 6 795 km, so a kilometre is about 1.5e-4 of it.

In the book: `refs/celestrak2026.yaml`.
