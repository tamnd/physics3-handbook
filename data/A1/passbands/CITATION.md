# How to cite the data

The transmission curves come from the SVO Filter Profile Service of the Spanish Virtual Observatory, https://svo2.cab.inta-csic.es/theory/fps/, read on 22 December 2026: the filters Generic/Bessell.U, Generic/Bessell.B, Generic/Bessell.V, Generic/Bessell.R, Generic/Bessell.I and GAIA/GAIA3.G. The service asks its users to cite C. Rodrigo, P. Cruz, J. F. Aguilar et al., Astronomy and Astrophysics 689, A93 (2024); C. Rodrigo, E. Solano and A. Bayo, The SVO Filter Profile Service, IVOA report (2012), ADS 2012ivoa.rept.1015R; and C. Rodrigo and E. Solano, The SVO Filter Profile Service (2020), ADS 2020sea..confE.182R.

This research has made use of the SVO Filter Profile Service "Carlos Rodrigo", funded by MCIN/AEI/10.13039/501100011033/ through grant PID2023-146210NB-I00.

The curves of the bands U, B, V, R and I are those of M. S. Bessell, "UBVRI passbands", Publications of the Astronomical Society of the Pacific 102, 1181 (1990), Table 2, doi:10.1086/132749. The curve of the band G is the passband of Gaia EDR3 and DR3 of M. Riello et al., Astronomy and Astrophysics 649, A3 (2021), doi:10.1051/0004-6361/202039587, as ESA gives it at https://www.cosmos.esa.int/web/gaia/edr3-passbands.

The Bessell curves are tables at steps of 5 nm (U) and 10 nm (B, V, R, I; one step of 50 nm at the red end of R), each scaled to a peak of 1. The G curve is the response of the whole instrument, at steps of 1 nm, with its own scale. The pivot wavelengths, the effective widths, the zero points and the mean flux of the Sun in each band (`extract/bands.csv`) are the values that the service prints for each filter.

In the book: `refs/bessell1990.yaml`, `refs/riello2021.yaml` and `refs/svo2026.yaml`.
