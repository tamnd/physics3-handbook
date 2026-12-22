# skychart

The sky for a date, a time and a place. The program turns the right ascension and declination of a body into its altitude and azimuth with one rotation: a turn about the pole by the local sidereal time, then a tilt by 90 degrees minus the latitude. The horizon frame has x to the east, y to the north and z to the zenith, and the azimuth is measured from the north through the east. The local sidereal time comes from the Greenwich mean sidereal time of Meeus (12.4) and the longitude.

The bodies:

- the Sun and the planets from Mercury to Saturn, from the mean elements of JPL for 1800 to 2050 (Standish), by Kepler's equation, with the time of flight of the light and the aberration of the motion of the Earth;
- the Moon from the low-precision series of the Astronomical Almanac, with the parallax of the place;
- the 60 bright stars of `data/A1/bright-stars` (the Bright Star Catalogue), with their proper motion, the aberration and the precession from J2000 to the date (IAU 1976).

Nutation (at most 0.005 degree) and refraction are left out of the positions. Refraction comes in only in the rising and the setting: the Sun rises and sets when its centre is 0.833 degree below the horizon, which is 34 arcminutes of refraction and 16 of radius. `Refraction` gives Bennett's formula for the chapter. The time is UTC; the program takes TT - UT = 69.2 s for the 2020s.

For the Sun, the program finds the noon (hour angle 0), the sunrise and the sunset by iteration, the equation of time and the declination for each day of the year, and the length of the day. For the Moon, `MoonPhase` gives the elongation, the phase angle and the lit fraction of the disk at an instant, from the centre of the Earth. It is the simulation `skychart` of A1, Chapters 1, 2, 3 and 7. Chapter 2 uses it for the noon shadow of a stick (the solar noon and the declination of the Sun on the day of the lab) and for the phases of the Moon.

The model is in the package `model/`, with its tests; `main.go` is the command, with the tests against NOAA and of the output. A moving figure of A1 Chapter 1, the sky tonight, runs the same package in the WebAssembly bundle of A1 (docs/plan/52-webassembly.md), which comes with the moving figures of that chapter.

## Run

```sh
cd sims
go run ./A1/skychart -out A1/skychart/out
```

Flags: `-place` (Hanoi, Ho Chi Minh City, Sydney or Helsinki; default Hanoi), `-lat`, `-lon` (degrees, north and east positive) and `-tz` (hours ahead of UTC), which override the place, `-date` (local, 2027-01-01), `-time` (local, 20:00), `-noaa` (the NOAA extract, from the folder `sims`) and `-out` (the output folder). With no `-out`, the program prints the sky, after two comment lines with the solar noon of the date at the place (with the altitude and the declination of the Sun) and the phase of the Moon at the instant.

## Output

- `sky.csv`: the Sun, the Moon, five planets and 60 stars, with the right ascension and declination of the date, the altitude, the azimuth, the hour angle and the V magnitude of the stars.
- `year.csv`: each day of 2027 at 12:00 UT: the equation of time, the declination of the Sun, the length of the day at the equator, Hanoi, Sydney and 60 degrees north, and the analemma of the place (the Sun at 12:00 local mean time).
- `days.csv`: each day of 2027 at the place: the solar noon in local time, the declination and the altitude of the Sun at it, and the elongation, the phase angle and the lit fraction of the Moon at 20:00 local time.
- `sun-events.csv`: the sunrise, the noon and the sunset of the 12 rows of `data/A1/noaa-solar`, by the program and by the NOAA solar calculator, with the differences in seconds.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above, for Hanoi (21.0285 N, 105.8542 E, UTC+7) on 1 January 2027 at 20:00:

- The local sidereal time is 2.7873 h. The altitude of the pole is the latitude, 21.0285 degrees. Polaris (declination 89.380 degrees) is at 21.65 degrees, and at 11.44 degrees from Ho Chi Minh City at the same instant.
- Sirius crosses the meridian at 23:58:28, at 52.22 degrees, which is 90 - 21.03 - 16.75.
- The sidereal day is 86164.0905 s, 235.9 s shorter than the solar day.
- The Sun at noon: 87.59 degrees in Hanoi on 21 June (north of the zenith) and 45.54 degrees on 22 December; 32.70 and 79.57 degrees in Sydney. The ratio of the sunlight on flat ground at noon in Hanoi, June to December, is sin(87.59)/sin(45.54) = 1.400. At 60 degrees north the day of 21 June lasts 18.87 h.
- The equation of time is least, -14.19 min, on 11 February and largest, +16.45 min, on 3 November 2027.
- Refraction is 0.090 degree at 10 degrees and 0.043 degree at 21 degrees.
- At 20:00 the Sun, the Moon, Mercury, Venus, Mars and Jupiter are below the horizon. Saturn is at 52 degrees, Sirius at 20 degrees in the east, Aldebaran at 64 degrees.
- The solar noon of 1 January 2027 is at 11:59:53, with the Sun at 45.95 degrees and declination -23.02 degrees. At 20:00 the Moon is at elongation 69.55 degrees and phase angle 110.31 degrees, and 0.326 of its disk is lit: a waning crescent two days after the last quarter.
- The sunrises and sunsets differ from NOAA by at most 2.6 s. The noons differ by up to 14 s, because the function calcSolNoon of NOAA takes the equation of time half a day early (`data/A1/noaa-solar/CITATION.md`). With the equation of time that NOAA gives at the noon, the noons agree to 1.9 s.

## Tests

- The matrix of the horizon is a rotation, to 1e-15. The altitude of the north pole is the latitude, and that of the south pole minus the latitude, to 1e-9 degree for every quarter degree of latitude and 28 sidereal times (1.4e-14 found). A star on the meridian is at 90 - latitude + declination, due south. Equatorial to horizontal and back gives the star back to 1e-10 degree.
- The sidereal time agrees with Meeus, Examples 12.a and 12.b, to 1e-5 degree. One sidereal day turns the sky by 360 degrees, and the solar day is 235.9 s longer.
- The sunrise, the noon and the sunset of three places on four dates agree with the NOAA solar calculator within 1 minute; the equation of time within 0.1 min and the declination of the Sun within 0.01 degree.
- The Sun, the Moon and five planets at five instants of 2027 agree with JPL Horizons (`data/A1/horizons-sky`, apparent places): the Sun within 0.01 degree (0.005 found), the Moon 0.4 (0.25), Mercury, Venus and Mars 0.05 (0.01), Jupiter and Saturn 0.3 (0.08). The heliocentric Mars of the elements agrees with the 439 rows of `data/M1/horizons-mars` within 0.02 degree and 2e-4 au.
- The precession of Theta Persei agrees with Meeus, Example 21.b, to 2e-5 degree. Kepler's equation is solved to round-off for eccentricities up to 0.97.
- The equation of time of 2027 is least near 11 February (about -14.2 min), largest near 3 November (about +16.4 min) and changes sign four times. Bennett's refraction is 34.5 arcminutes at the horizon and 5.3 at 10 degrees.
- The phase of the Moon agrees with JPL Horizons (`data/A1/horizons-moon`, every 6 hours of 2026 and 2027, 2921 rows): the elongation within 0.5 degree (0.32 found) and the lit fraction within 0.005 (0.0020 found). The elongation and the phase angle add to 180 degrees within 0.2 degree.
- The stars of `stars.go` are the rows of `data/A1/bright-stars`.
- The command writes the files with the numbers above (the noon of 1 January 2027 in Hanoi a few seconds before 12:00, the lit fraction 0.326 within 0.006), and refuses an unknown place, a latitude of 95, a longitude of 400, a time zone of 20 and a month 13.

`GOOS=js GOARCH=wasm go build ./A1/skychart/model` builds the model for js/wasm.
