# How to cite the data

Gaia Collaboration, A. Vallenari, A. G. A. Brown, T. Prusti et al., "Gaia Data Release 3: Summary of the content and survey properties", Astronomy and Astrophysics 674, A1 (2023), doi:10.1051/0004-6361/202243940; and Gaia Collaboration, T. Prusti, J. H. J. de Bruijne et al., "The Gaia mission", Astronomy and Astrophysics 595, A1 (2016), doi:10.1051/0004-6361/201629272. Read on 22 December 2026 from the TAP service of the Gaia archive, https://gea.esac.esa.int/tap-server/tap, table `gaiadr3.gaia_source`.

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

`extract/sky-counts-hpx5.csv` gives, for each HEALPix pixel of level 5 in the nested scheme and in equatorial (ICRS) coordinates, the number of Gaia DR3 sources in it. The pixel of a source is its source_id divided by 2^49. The 12288 counts add up to the 1 811 709 771 sources of the release; each pixel covers 3.357 square degrees. `extract/stars.csv` gives the position, the parallax and its standard uncertainty in milliarcseconds, and the G magnitude of Proxima Centauri and of 61 Cygni A and B, as the archive prints them.

In the book: `refs/vallenari2023.yaml` and `refs/prusti2016.yaml`.
