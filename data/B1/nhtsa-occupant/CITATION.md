# How to cite the data

National Highway Traffic Safety Administration (NHTSA), Vehicle Crash Test Database, test 10146 (reference BT17100331): 2018 Toyota Camry LE, New Car Assessment Program full frontal test into a rigid barrier at 57.09 km/h, performed by MGA Research on 3 October 2017. https://www.nhtsa.gov/research-data/research-testing-databases. Accessed 25 December 2026 through https://nrd.api.nhtsa.dot.gov/nhtsa/vehicle/v3/api-docs. The car pulse of the same test is the data set `data/M1/nhtsa-crash-pulse`.

The dummies. The driver is a Hybrid III 50th percentile male (Part 572E), the front passenger a Hybrid III 5th percentile female (Part 572O). Both wore the belt, and the car had front and knee airbags.

The filters are the channel frequency classes of SAE J211-1, Instrumentation for Impact Test, Part 1: Electronic Instrumentation (SAE International).

The check. The final report of the test is MGA Research, NCAP report M20185100, https://nrd-static.nhtsa.dot.gov/reports/vehdb/v10000/v10100/v10146R001.pdf. It gives HIC15 140 and a chest deflection of 23 mm for the driver, HIC15 335 and 18 mm for the passenger. `fetch.py` computes HIC15 from the extract filters and gets 140 and 335, with chest deflections of 23.2 mm and 17.8 mm. The report gives the linearity of the accelerometers as better than 99 percent, so an acceleration has an error of up to about 1 percent of its value.

In the book: `refs/nhtsa10146.yaml` for the data and `refs/mga2017camry.yaml` for the report.
