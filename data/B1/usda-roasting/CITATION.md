# How to cite the data

U.S. Department of Agriculture, Food Safety and Inspection Service, "Let's Talk Turkey: A Consumer Guide to Safely Roasting a Turkey", University of Tennessee Extension W 849 (10/19), https://giles.tennessee.edu/wp-content/uploads/sites/194/2023/11/W849.pdf ; read on 23 December 2026, from the table "Timetable for roasting turkey at 325 F".

The extract has the twelve rows of the table, for turkey breasts, whole turkeys without stuffing and whole turkeys with stuffing. Each row gives a range of mass in pounds and a range of time in hours; the extract adds the middle of each range, with the mass in kilograms. The values were typed from the leaflet; `fetch.py` holds them, writes the extract, and with `--pdf` checks the SHA-256 of the leaflet.

In the book: `refs/usda2019turkey.yaml`. Used in B1, Chapter 6 (the roasting time against the mass of a turkey).
