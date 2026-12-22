# How to cite the data

Bosch Sensortec, "BMI160: small, low power inertial measurement unit", data sheet BST-BMI160-DS000-09, revision 1.0 (November 2020), https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi160-ds000.pdf.

STMicroelectronics, "LSM6DSO: iNEMO inertial module, always-on 3-axis accelerometer and 3-axis gyroscope", datasheet DS12140, revision 3 (June 2024), https://www.st.com/resource/en/datasheet/lsm6dso.pdf.

The extract holds the values of the two data sheets that bear on timing with a phone: the output data rates, the accuracy of the rate, the noise density and the RMS noise of the accelerometer. `bmi160-noise.csv` has, for each of the eight output data rates of the BMI160, the 3 dB cutoff frequency of its filter and the RMS noise of its output (Tables 12 and 13 of its data sheet). `conditions.json` has the other values of both data sheets, with the conditions under which the makers state them. The values are typical values of the makers, not measurements of one phone. The values were typed from the tables; `fetch.py` holds them and writes the extract.

In the book: `refs/bosch2020bmi160.yaml` and `refs/st2024lsm6dso.yaml`. F2 uses the data in Chapter 2 (the noise and the rate accuracy against the sampling rate, for the time of a peak and for the lab on the period of a spring).
