# Licence of the data

The employment counts come from the Occupational Employment and Wage Statistics of the U.S. Bureau of Labor Statistics, and the populations from the Population Estimates Program of the U.S. Census Bureau. Both are works of the United States government, which are not under copyright in the United States, and both agencies allow their use with no restriction. BLS asks that its data be cited with their source.

- The repository does not keep the Census file. `fetch.py` downloads it into a cache outside the repository and checks its SHA-256.
- The BLS values come from the public API in one query, with no key.
- Cite the data as CITATION.md gives.

The file `extract/tuners.csv` is under the licence of the book (LICENSE) as far as a copy of public-domain numbers can be licensed. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
