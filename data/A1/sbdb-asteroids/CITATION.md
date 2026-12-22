# How to cite the data

JPL Small-Body Database, Solar System Dynamics group, Jet Propulsion Laboratory, California Institute of Technology. https://ssd.jpl.nasa.gov/tools/sbdb_query.html. Query through the API https://ssd-api.jpl.nasa.gov/sbdb_query.api on 22 December 2026: the semi-major axis `a` of every numbered asteroid (`sb-kind=a`, `sb-ns=n`), 895 910 objects. `fetch.py` gives the query.

The database prints `a` to three decimals of an au or fewer. The elements are osculating elements of the latest orbit solution of each asteroid, at the epoch of that solution. The bins of 0.01 au are wide compared with the error of `a` and with the change of the osculating `a` over the years, so the histogram does not depend on the epoch.

The numbered asteroids are those with orbits good enough for a number. Many more asteroids are known, most of them small and with poorer orbits; the gaps of Kirkwood show in both sets.

In the book: `refs/sbdb2026ast.yaml`.
