# How to cite the data

ESR (Earth & Space Research). 2009. OSCAR third deg. Ver. 1. PO.DAAC, CA, USA, doi:10.5067/OSCAR-03D01. Version 2009.0 of the data set, as served by the ERDDAP server of the NOAA CoastWatch West Coast node under the name jplOscar (https://coastwatch.pfeg.noaa.gov/erddap/griddap/jplOscar), queried on 21 December 2026: the currents u and v at the depth 15 m of the 5-day map of 2012-07-02, from 30 to 44 degrees north and from 76 to 56 degrees west.

The method: F. Bonjean and G. S. E. Lagerloef, Diagnostic model and analysis of the surface currents in the tropical Pacific Ocean, Journal of Physical Oceanography 32, 2938-2954 (2002), doi:10.1175/1520-0485(2002)032<2938:DMAAOT>2.0.CO;2.

The extract rounds the currents to 1e-4 m/s. The currents are the output of an analysis, not readings of a current meter: OSCAR computes them from the height of the sea surface, the wind and the temperature of the surface, all measured from satellites, on a grid of 1/3 degree and as a mean over 5 days. Eddies smaller than the grid do not show.

In the book: `refs/esr2009.yaml` and `refs/bonjean2002.yaml`.
