# How to cite the data

Natural Earth (2022). 1:10m Physical Vectors, Coastline, version 5.1.2. Made with Natural Earth, https://www.naturalearthdata.com/ ; read in the GeoJSON form of the repository of the project, https://github.com/nvkelso/natural-earth-vector (tag v5.1.2), on 2026-12-23.

The extract is the coastline of the island of Great Britain: one closed line of 3707 points, from 6.24 degrees West to 1.77 degrees East and from 49.96 to 58.68 degrees North. The islands around it (the Hebrides, Orkney, Shetland, Anglesey, the Isle of Wight and the others) are separate lines of the layer and are not in the extract. `fetch.py` downloads the layer, checks its SHA-256, finds the one closed line that goes round 2 degrees West, 53 degrees North and writes it; `conditions.json` gives the source and the size of the line.

At the scale 1:10m the points are 1.4 km apart (median), so the line has no detail smaller than about 1 km.

In the book: `refs/naturalearth2022.yaml`.
