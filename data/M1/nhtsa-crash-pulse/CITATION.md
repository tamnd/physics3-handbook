# How to cite the data

National Highway Traffic Safety Administration (NHTSA), Vehicle Crash Test Database, test 10146 (reference BT17100331): 2018 Toyota Camry LE, New Car Assessment Program full frontal test into a rigid barrier at 57.09 km/h, performed by MGA Research on 3 October 2017. https://www.nhtsa.gov/research-data/research-testing-databases. Accessed 17 December 2026 through https://nrd.api.nhtsa.dot.gov/nhtsa/vehicle/v3/api-docs.

The filter of the extract is the channel frequency class 60 of SAE J211-1, Instrumentation for Impact Test, Part 1: Electronic Instrumentation (SAE International).

The uncertainty. The final report of the test is MGA Research, NCAP report M20185100, https://nrd-static.nhtsa.dot.gov/reports/vehdb/v10000/v10100/v10146R001.pdf. Its data sheet 13 (page 22) gives the linearity of the accelerometers as better than 99 percent, so an acceleration has an error of up to about 1 percent of its value. The same sheet gives a calibration every six months, the impact speed of 57.09 km/h with no uncertainty, and a velocity change of 66.8 km/h from the trapezoidal integral of the accelerometers. The four channels of the extract differ from each other by more than this. Their peaks are 388 to 464 m/s^2, and their integrals over the 0.21 s of the extract give velocity changes of 64.5 to 66.2 km/h. So the spread of the four channels, not the linearity, sets the uncertainty of a value read from one of them.

In the book: `refs/nhtsa10146.yaml`.
