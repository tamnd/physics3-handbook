# How to cite the data

U.S. Geological Survey, Earthquake Hazards Program (2017). Advanced National Seismic System (ANSS) Comprehensive Catalog of Earthquake Events and Products (ComCat), https://doi.org/10.5066/F7MS3QZH ; read through the FDSN event web service https://earthquake.usgs.gov/fdsnws/event/1/ on 2026-12-22.

The extract has the earthquakes of the five years 2019 to 2023 (UTC) anywhere on the Earth. `m5.csv` lists the 8840 earthquakes of magnitude 5.0 or more with their time, place, depth, magnitude, type of magnitude and ComCat id. `counts.csv` gives for each year the number of earthquakes of each magnitude from 4.0 to 8.2, in steps of 0.1 (76 783 in all). `fetch.py` asks the service for each quarter of the five years and writes the extract; `conditions.json` gives the queries and the number of events of each.

The magnitude is the preferred magnitude of ComCat, of several types. Of the earthquakes of magnitude 5.0 or more, 5622 have a moment magnitude (mww, mw, mwr, mwb, mwc, mwp) and 3170 a body-wave magnitude (mb). A later download can differ a little, because ComCat revises events.

In the book: `refs/usgs2017comcat.yaml`.
