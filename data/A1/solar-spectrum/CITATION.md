# How to cite the data

R. L. Kurucz, "New atlases for solar flux, irradiance, central intensity, and limb intensity", Memorie della Società Astronomica Italiana Supplementi 8, 189 (2005), with the file `solarfluxintwl.asc` of http://kurucz.harvard.edu/sun/fluxatlas2005/. Read on 22 December 2026: the residual flux of the Sun seen as a star from 300 nm to 1000 nm.

The atlas is a new reduction of the scans of R. L. Kurucz, I. Furenlid, J. Brault and L. Testerman, Solar Flux Atlas from 296 to 1300 nm, National Solar Observatory Atlas No. 1 (1984). J. Brault and L. Testerman took the scans in 1980 and 1981 with the Fourier transform spectrometer of the McMath telescope at Kitt Peak, at a resolving power of 340 000 to 520 000. The wavelengths are in air, in the frame of the Sun, with the gravitational redshift removed. The flux is divided by the continuum, so it is 1 between the lines. A model of the lines of the Earth's air is divided out of each scan, with small errors left near the lines of water vapour and the weak band of oxygen at 628 nm. The strong band of oxygen from 686.7 nm to about 691 nm (Fraunhofer's B) is not divided out: its lines stay in the atlas, as deep as 0.01, and they are lines of the air, not of the Sun.

The extract `atlas.csv` averages the atlas over boxes 0.01 nm wide, so the cores of the narrow lines are a little shallower than in the atlas: the core of the sodium line D2 is at 0.045 in the atlas and at 0.077 in `atlas.csv`. The extract `windows.csv` keeps the atlas at its full step around the D lines and H-alpha.

In the book: `refs/kurucz2005.yaml`. Used in A1, Chapter 5 (the dark lines of the solar spectrum and the Fraunhofer letters).
