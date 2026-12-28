# Licence of the data

The numbers come from the 2023 Energy Balances of the United Nations Statistics Division. The terms of use of UNdata, the data service of the Division, say: "All data and metadata provided on UNdata's website are available free of charge and may be copied freely, duplicated and further distributed provided that UNdata is cited as the reference." CITATION.md gives the reference. The extract keeps the 31 lines of the balance of Viet Nam in 2023 that hold a number. Facts are not under copyright, and the extract copies no text or layout of the book.

- balance-2023.csv keeps the flow, the eleven columns of the book in terajoules (primary coal, coal products, primary oil, oil products, natural gas, biofuels and waste, nuclear, electricity, heat, total energy, and the renewables within the total), and a column `estimates` that names the columns the book marks with a star as estimates of the UNSD.

The CSV file of `extract/` is under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The PDF is not in the repository: `fetch.py` downloads it from the UNSD, checks its hash and writes the extract again.
