# Licence of the data

Our World in Data publishes its data, charts and code under the Creative Commons Attribution licence (CC BY 4.0), and asks for attribution. OWID builds the energy data set from data of third parties, and states that such data stays under the terms of its authors. Primary energy comes from the Statistical Review of World Energy of the Energy Institute, which allows the use of its data with the citation that CITATION.md gives. Electricity comes from Ember, under CC BY 4.0, and from the Statistical Review. Population comes from the sources that OWID lists for it, among them the World Population Prospects of the United Nations. The extract keeps yearly totals, and facts are not under copyright.

- per-person.csv keeps 25 columns of 21 places from 1965 to 2025: the population, the total energy supply and the electricity generated, in TWh and per person, and the energy and the electricity of each source.
- countries.csv keeps 6 columns of every country with an ISO code in 2024 and 2025.
- substitution-2024.csv keeps 23 columns of the same 21 places in 2024, from the legacy file. The raw files have 130 columns each, and the extract does not copy the others.

The CSV files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The raw files are not in the repository: `fetch.py` downloads them from Our World in Data and writes the extract again.
