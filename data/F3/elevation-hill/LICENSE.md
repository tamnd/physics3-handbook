# Licence of the data

The heights come from the Shuttle Radar Topography Mission, a project of NASA and the National Geospatial-Intelligence Agency. The SRTM data are distributed by NASA and the U.S. Geological Survey with no restriction on their use, and works of the United States government are not under copyright in the United States.

- The tile is downloaded from the Terrain Tiles on AWS (https://registry.opendata.aws/terrain-tiles/), which serve the SRTM heights as skadi tiles. Their makers ask for this credit for the SRTM part: "SRTM data courtesy of the U.S. Geological Survey".
- The repository does not keep the tile. `fetch.py` downloads it into a cache outside the repository and checks its SHA-256.
- Cite the data as CITATION.md gives.

The file `extract/hill.csv` is a window of the heights, under the licence of the book (LICENSE) as far as a copy of public-domain heights can be licensed. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
