# Licence of the data

The set holds two composites of the total solar irradiance.

The Community-Consensus TSI Composite is offered for download by G. Kopp (Laboratory for Atmospheric and Space Physics, University of Colorado) on his page https://spot.colorado.edu/~koppg/TSI/, with no licence stated. The header of the file names the method, Dudok de Wit et al. (2017). The set uses the composite as published data of science, with that citation; the book must cite it where it uses the data. Before the book is published, the writer should confirm the terms with the author or with LASP.

The ROB TSI composite is published by the Royal Observatory of Belgium (ROB, SIDC) under its data policy (https://www.astro.oma.be/en/information/data-policy/). The data "may only be used for private, educational or scientific purposes". Every copy and publication must state the source (the URL of the web page) and the name of the project or researcher. Commercial use needs the written consent of the Director General of ROB. The credit to print is: "ROB TSI composite, S. Dewitte, Royal Observatory of Belgium, https://www.sidc.be/observations/space-based-timelines/tsi".

The repository does not keep the source files. `fetch.py` downloads them into a cache and keeps the columns that the extract lists.

- `extract/tsi-daily-1978-2001.csv` and `extract/tsi-daily-2002-2025.csv` are under the terms of the community composite given above.
- `extract/tsi-daily-rob-2003-2026.csv` is under the ROB data policy, which allows no commercial use.
- `extract/tsi-monthly.csv` falls under both, since it holds both composites.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).
