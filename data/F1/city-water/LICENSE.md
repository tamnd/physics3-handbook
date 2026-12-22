# Licence of the data

The numbers come from NYC Open Data, the portal of the City of New York, which publishes the data of the city agencies for public use under the NYC Open Data Law (Local Law 11 of 2012). The data set "Water Consumption in the City of New York" (ia2d-e54m) of the Department of Environmental Protection carries no licence of its own on the portal: its licence field is empty. The terms of use of the portal could not be read by a script on 2026-12-22 (the page answers 403), so the folder keeps only what a fact table needs.

- The extract keeps the four numbers of each year from 1979 to 2024: the year, the population, the water use and the use per person. These are facts, not creative work.
- `fetch.py` downloads the table from the API of the portal, which needs no key.
- Cite the data as CITATION.md gives.

The file `extract/water.csv` is under the licence of the book (LICENSE) as far as a copy of public numbers can be licensed. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
