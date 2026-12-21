# How to cite the data

NASA JPL (2013). NASA Shuttle Radar Topography Mission Global 1 arc second, version 3 (SRTMGL1.003). NASA EOSDIS Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MEaSUREs/SRTM/SRTMGL1.003. SRTM data courtesy of the U.S. Geological Survey.

The mission: T. G. Farr and others, "The Shuttle Radar Topography Mission", Reviews of Geophysics 45, RG2004 (2007), https://doi.org/10.1029/2005RG000183.

The copy used: the skadi tile N11E106 of the Terrain Tiles on AWS, https://registry.opendata.aws/terrain-tiles/, downloaded on 2026-12-21, with the SHA-256 that `fetch.py` checks.

The extract is a window of 241 by 241 heights round the top of Núi Bà Đen, Tây Ninh, Vietnam, rows 2094 to 2334 and columns 493 to 733 of the tile, in whole metres above the EGM96 geoid. `fetch.py` gives the steps and the checks.

In the book: `refs/nasajpl2013.yaml`, `refs/farr2007.yaml` and `refs/tilezen2026.yaml`.
