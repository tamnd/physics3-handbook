# How to cite the data

National Imagery and Mapping Agency, Department of Defense World Geodetic System 1984: Its Definition and Relationships with Local Geodetic Systems, Technical Report TR8350.2, third edition, amendment 1, 3 January 2000. The copy read is the mirror https://gis-lab.info/docs/nima-tr8350.2-wgs84fin.pdf (175 pages, SHA-256 831093a17398000d14c65197ea910843cc80522b7585278ec686b09c6bfcdd13), fetched on 23 December 2026.

What `fetch.py` takes from the report: the closed formula of Somigliana for the normal gravity on the surface of the ellipsoid, Equation (4-1) of Section 4.2, and its constants: the normal gravity at the equator, 9.7803253359 m/s², and at the pole, 9.8321849378 m/s², and the formula constant k = 0.00193185265241 (Table 3.4); the first eccentricity squared, 6.69437999014 × 10⁻³ (Table 3.3); the semi-major axis, 6378137.0 m, and the reciprocal of the flattening, 298.257223563 (Table 3.1). The script checks that the PDF has the checksum above and that its text holds each constant. It also checks that the formula gives the value at the pole, and that k equals b γp / (a γe) − 1, as the report says under Equation (4-1), to the digits of the table.

What the extract holds: the latitude in degrees and the normal gravity in m/s², rounded to 10⁻⁶ m/s², at 0 to 90 degrees in steps of 5 degrees, and at five places that S14 Chapter 9 names. The latitude of each place is that of the centre of the city, rounded to 0.01 degree: Singapore 1.35, Ho Chi Minh City 10.82, Hanoi 21.03 and Oslo 59.91 degrees north, and the North Pole at 90 degrees. The latitudes of the cities are common map values, not values from the report.

The values. The normal gravity grows from 9.780325 m/s² at the equator to 9.832185 m/s² at the pole, by 0.053 %. Hanoi has 9.786978 m/s², Ho Chi Minh City 9.782145 m/s².

What the model leaves out. The normal gravity is the gravity of a smooth, spinning model Earth (the WGS 84 ellipsoid, with the mass of the atmosphere), on its surface at sea level. It includes the effect of the spin of the Earth. It leaves out the height of a place, which lowers g by about 3 × 10⁻⁶ m/s² for each metre, and the heavy or light rocks in the ground, which change the measured g by about 10⁻³ m/s² in most places. So the values are good to about three decimals for a real place at a low height.

In the book: `refs/nima2000.yaml`.
