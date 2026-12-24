# Licence of the data

The spectra are tables of the standard ASTM G173-03. The National Laboratory of the Rockies, a laboratory of the Department of Energy of the United States, gives the tables as a free download for use under its data disclaimer, https://www.nlr.gov/disclaimer. The values of the spectral irradiance are computed results, and facts are not under copyright. The text of the standard is under the copyright of ASTM International, and this folder does not copy it.

- The extract keeps the four columns of the file, wavelength and three spectral irradiances, for all 2002 rows, under new column names.
- Use the extract freely for teaching and research, and cite the standard as CITATION.md gives.

The CSV file of `extract/` is under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw zip file is not in the repository: `fetch.py` downloads it and writes the extract again.
