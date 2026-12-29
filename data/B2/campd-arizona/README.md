# Hourly fuel and output of two power plants in Arizona, 2025

The files of `extract/` are **measurements**, not a simulation. They hold the hourly gross load and heat input of two units that report to the Clean Air Markets Program Data (CAMPD) of the US Environmental Protection Agency (EPA), and for one of them the air temperature at Phoenix Sky Harbor airport. `fetch.py` read them on 29 December 2026. LICENSE.md gives the terms, and CITATION.md says how to cite them.

- `extract/springerville-1-2025.csv`: Springerville Generating Station, unit 1 (CAMPD facility 8223), a coal unit of about 400 MW in eastern Arizona. 336 hours, 30 July to 12 August 2025.
- `extract/west-phoenix-cc5b-2025.csv`: APS West Phoenix Power Plant, unit CC5B (CAMPD facility 117), a gas turbine of a combined-cycle block in Phoenix. 329 hours, 21 to 27 January and 6 to 12 June 2025, so that the air spans about 3 to 42 °C.

The columns are `time` (the start of the hour, local standard time; Arizona keeps UTC−7 all year), `gross_load_MW` (the gross electric output, in MW), `heat_input_GJ` (the heat of the fuel burnt in the hour on the higher heating value, in GJ, turned from mmBtu with 1 mmBtu = 1.055056 GJ) and, for West Phoenix, `air_temp_C` (the mean of the routine weather reports at the airport inside the hour, in °C; empty for one hour with no report). Only the hours in which the unit ran for the whole hour with a load and a heat input above zero are kept. Since the load is in MW and the hour is one hour, the efficiency of each row is 3.6 × `gross_load_MW` / `heat_input_GJ`.

CAMPD does not say how the output of a combined-cycle block is split between its units. CC5B shows an efficiency near 0.46 on the higher heating value, far above that of a gas turbine alone, so its gross load seems to include a share of the steam turbine. This is an inference, not a statement of EPA.

## Where the data come from

`fetch.py` downloads exactly these two files, with the User-Agent `Mozilla/5.0 (data check)`:

1. The bulk file of hourly emissions of Arizona for 2025 of CAMPD (184 MB, one row for each unit and hour):
   `https://api.epa.gov/easey/bulk-files/emissions/hourly/state/emissions-hourly-2025-az.csv?api_key=DEMO_KEY`
   `DEMO_KEY` is the shared trial key of api.data.gov, limited to a small number of requests an hour for each address. A free key from https://api.data.gov/signup/ works in its place. The same files can be browsed at https://campd.epa.gov/data/bulk-data-files.
2. The routine reports (METAR) of the ASOS station PHX, Phoenix Sky Harbor International Airport, for 2025, from the ASOS archive of the Iowa Environmental Mesonet (IEM) of Iowa State University (0.3 MB):
   `https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=PHX&data=tmpc&year1=2025&month1=1&day1=1&year2=2026&month2=1&day2=2&tz=Etc/UTC&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3`
   The Global Hourly file of NOAA NCEI for the same station (72278023183) stops on 26 August 2025, so the IEM archive serves instead.

The raw files are not in the repository. Run `python -I fetch.py` (standard library only) to download them into `$XDG_CACHE_HOME/physics3/campd-arizona` and write the extract again, or `python -I fetch.py --raw DIR` to read them from DIR. `SHA256SUMS` checks the extract. EPA may revise a year; then the script reports a changed checksum.

B2, Chapter 4, Section 6 (`lab:pwp-plants-hourly`) fits the fuel line of each unit and the fall of the output of CC5B with the heat of the air.
