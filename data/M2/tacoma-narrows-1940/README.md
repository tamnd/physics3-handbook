# The motions of the Tacoma Narrows bridge in 1940

Typed values from the guide of Fuller, Lang and Lang (2000), which quotes the report of the Federal Works Agency on the failure, and from Billah and Scanlan (1991). `fetch.py` holds the values and writes the extract; it downloads nothing.

- `extract/motions.csv`: four motions of the main span. Columns `when`, `motion` (vertical or torsion), `segments` (segments of the main span between the towers), `per_minute` (vibrations a minute, as the report gives them), `f_hz` (the same in Hz), `size` and `size_unit` (the height from the top to the bottom of the motion in feet, or the twist each way in degrees), `wind_mph` and `source`.
- `extract/bridge.json`: the size of the bridge, the dates, the motions before November in words, and the frequency of vortex shedding on 7 November.

M2, Chapter 3 uses these values in Sections 3.1 and 3.6 and in the figures `m2-03-bridge-frequencies` and `m2-03-tacoma-modes`.

Run `python fetch.py` (standard library only) to write the extract again; `python fetch.py --check` checks it against `SHA256SUMS`.
