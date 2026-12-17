# 41. Experiments

Physics is the science of what we can measure. A reader of Physics 3.0 measures from the first volume: with the kitchen and the garden at school age, with a phone from middle school, with a microcontroller and cheap parts from high school, and with the real data of the great experiments at every level. This file sets the kinds of experiments, the kit, the analysis, the data labs and the safety rules.

## 41.1 Four kinds of experiment

| Kind | What it is | Where |
| --- | --- | --- |
| Activity | A short thing to do and see, with no numbers or with counting | Elementary volumes, on most page spreads |
| Home lab | A measurement at home with a phone, a microcontroller or simple materials, with an analysis | Middle school to undergraduate |
| Data lab | An analysis of real published data from a historic or modern experiment | High school to research |
| Reproduction | The reproduction of a published result from open data and open code | Graduate and research |

The rule of the map (roadmap/README.md, rule 6) is that every law has its evidence. In a volume of theory the evidence is a data lab.

## 41.2 The kit

The kit grows with the reader. Each volume lists its kit in the introduction, with an approximate price; a lab never needs a part that is not in the kit of its volume or of a lower one.

| Kit | Level | Contents | Approximate cost |
| --- | --- | --- | --- |
| Kitchen kit | elementary | Things from home: cups, string, rulers, a torch, magnets, balloons, a mirror, ice, salt, a kitchen scale | none |
| Phone kit | middle and up | A smartphone with phyphox (free, from RWTH Aachen) for acceleration, rotation, magnetic field, sound, light, pressure and GPS; a tape measure; a stopwatch app | the phone the reader has |
| Maker kit | high (S23) and up | An Arduino-compatible board or ESP32, a breadboard, wires, resistors, capacitors, LEDs, a photodiode, a thermistor, a Hall sensor, an ultrasonic distance sensor, a small DC motor, a multimeter | about 40 US dollars |
| Optics kit | undergraduate (E3) | A class 2 laser pointer below 1 mW, a diffraction grating, polarizer sheets, lenses, a CD | about 20 US dollars |
| Undergraduate extras | undergraduate | A cheap USB spectrometer or a phone spectrometer made from a grating, a cheap software-defined radio (RTL-SDR) for radio astronomy and signals, a small telescope or binoculars for A1 | about 30 to 60 US dollars each, optional |

Every home lab names a version that needs only the phone kit, when one exists, so that a reader without the maker kit can still measure.

## 41.3 Examples by level

| Volume | Lab | What the reader finds |
| --- | --- | --- |
| S1 | Push toy cars of different loads on a floor | More load needs more push for the same start |
| S8 | Drop a phone on a cushion with phyphox recording | Free fall gives about 9.8 m/s² |
| S14 | Roll a ball down a ramp, film it, track it frame by frame | Distance grows as the square of time |
| S23 | Measure the speed of sound with two phones far apart | About 343 m/s at 20 °C, with uncertainty |
| M1 | Measure g with a phone pendulum and the phone accelerometer | g to 0.5 percent, and the effect of the amplitude |
| M2 | Coupled pendulums from string and two bottles | Normal modes and beats |
| E1 | Measure the magnetic field of a wire and a coil with the phone magnetometer | The field falls as 1/r, and the Biot-Savart law |
| E3 | Diffraction of a laser on a hair and on a CD | The width of a hair and the track pitch of a CD |
| T1 | Cool a cup of water and log the temperature with a thermistor | Newton's law of cooling, and where it fails |
| Q1 | The Planck constant from LEDs of different colours | h to about 10 percent |
| F2 | Count the decays of the background radiation with a cheap Geiger counter, or use published counts | Poisson statistics |

## 41.4 Data labs

Data labs use real published data. Each data set has a fetch script, a checksum, a licence and a citation in `data/<code>/` (44-numbers-and-data.md). Examples:

| Volume | Data | Source |
| --- | --- | --- |
| M1 | Planetary orbits; Kepler's third law | JPL Horizons, NASA |
| Q1 | Hydrogen spectral lines; the Rydberg constant | NIST Atomic Spectra Database |
| R1, R5 | GW150914 and other events | GWOSC |
| A3, A8 | The CMB power spectrum | Planck Legacy Archive (ESA) |
| A3 | Supernova distances and the expansion | Pantheon+ public release |
| H1, H6 | Dimuon mass spectrum, the Z boson | CERN Open Data (CMS) |
| B4, B10 | Earthquake catalogue and the Gutenberg-Richter law | USGS |
| B6 | Temperature records, CO₂ | NOAA, Copernicus ERA5 |
| A9 | Exoplanet transits | NASA Exoplanet Archive, TESS |
| C1 | Crystal structures and band gaps | Materials Project |

A data lab says what the data are, how they were taken, what the reader computes, and what the accepted value is, so that the reader can compare.

## 41.5 Analysis

Every home lab and every data lab ends with an analysis at the level of the volume:

- **Middle:** a table, a graph, a sentence on how sure we are.
- **High:** the mean and its uncertainty, a straight-line fit, the comparison with the accepted value in units of the uncertainty.
- **Undergraduate and up:** error propagation, a weighted least squares fit with residuals, a chi-square or a likelihood, the systematic errors listed, and the comparison with the accepted value. The tools come from F2 and F6, and the Go programs of the lab do the computation.

A lab that gets a result far from the accepted value is not a failed lab. The text explains how to find the cause, and the problems ask the reader to find it.

## 41.6 Safety

1. Each home lab has a safety box that names the hazards and how to avoid them.
2. **Never:** mains electricity (only batteries and USB power below 20 V), open high voltage, class 3R, 3B or 4 lasers, strong acids or bases, open flames beyond a candle with an adult, pressure vessels, radioactive sources beyond those sold for school use, opening a smoke detector or a microwave oven.
3. **Elementary and middle:** each activity with heat, sharp tools, small parts or water near electricity carries the mark "with an adult".
4. **Lasers:** only class 2 pointers below 1 mW, never at eyes or at reflective surfaces at eye height.
5. **Sky:** never look at the Sun through optics or with the eye; use projection, or certified solar filters for eclipses.
6. **Batteries:** no lithium cells opened, shorted or charged outside their charger.
7. A reviewer checks every lab against this list (48-quality.md).

## 41.7 Testing the labs

A lab is released only after a second reader did it with the kit of its volume and got a result within the stated uncertainty of the accepted value, or the text explains the gap. The reader's data are kept as an example data set in `data/<code>/` so that a reader without the kit can still do the analysis.
