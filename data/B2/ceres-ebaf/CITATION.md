# How to cite the data

NASA Langley Research Center, CERES Science Team, CERES EBAF (Energy Balanced and Filled) Edition 4.2, monthly fluxes at the top of the air and at the surface on a grid of 1 degree, March 2000 to October 2023 (top of the air) and to September 2023 (surface), in the obs4MIPs form prepared by Remote Sensing Systems (source_id CERES-EBAF-4-2, version v20240513), <https://ceres.larc.nasa.gov/data/>. Read on 28 December 2026 from the ESGF data node of Oak Ridge National Laboratory, <https://esgf-node.ornl.gov/thredds/fileServer/user_pub_work/obs4MIPs/NASA-LaRC/CERES-EBAF-4-2/mon/>.

The methods are in:

- N. G. Loeb et al., "Clouds and the Earth's Radiant Energy System (CERES) Energy Balanced and Filled (EBAF) Top-of-Atmosphere (TOA) Edition-4.0 Data Product", Journal of Climate 31, 895-918 (2018), doi:10.1175/JCLI-D-17-0208.1 (`refs/loeb2018.yaml`), for the top of the air.
- S. Kato et al., "Surface Irradiances of Edition 4.0 Clouds and the Earth's Radiant Energy System (CERES) Energy Balanced and Filled (EBAF) Data Product", Journal of Climate 31, 4501-4527 (2018), doi:10.1175/JCLI-D-17-0523.1 (`refs/kato2018.yaml`), for the surface.
- CERES_EBAF_Ed4.2 Data Quality Summary, version 8, 10 September 2026 (`refs/ceres2026dqs.yaml`), for the changes of Edition 4.2, among them the total solar irradiance it uses.

The eight files and their SHA-256 (as the ESGF index gives them, checked by `fetch.py`):

| Variable | What it is | File ends | SHA-256 |
| --- | --- | --- | --- |
| rsdt | sunlight in, top of the air | 2023-10 | 80c23e98...dbf0b09 |
| rsut | sunlight out, top of the air | 2023-10 | 089e708a...6e485b3b |
| rsutcs | sunlight out, top of the air, clear sky | 2023-10 | e332533c...e202830f |
| rlut | infrared out, top of the air | 2023-10 | 24c1624c...6942345a |
| rsds | sunlight down, surface | 2023-09 | f8b2043c...8eed934a |
| rsus | sunlight up, surface | 2023-09 | 89a925e2...a4ccb72a |
| rlds | infrared down, surface | 2023-09 | 47e75273...7b92e86 |
| rlus | infrared up, surface | 2023-09 | b2cd1713...5590f7749 |

`fetch.py` holds the full hashes.

## The files of extract/

Each file starts with a line of comment that names the source. All fluxes are in W/m², with two decimals, positive in the direction the name gives.

- `global-monthly.csv`: `year`, `month` and the eight variables, the mean over the whole Earth in each month from March 2000. The weight of a band of latitude is the difference of the sines of its edges, the share of the area of a sphere. The surface columns are empty for October 2023.
- `zonal-2001-2022.csv`: `lat`, the middle of a band of 1 degree, and the eight variables, each the mean over all longitudes and over the 264 months from January 2001 to December 2022.
- `regions-2001-2022.csv`: `region`, the box (`south`, `north`, `west`, `east`, in degrees, east positive) and the means of rsdt, rsut, rsds and rsus over the box and the same 264 months. Each cell has the weight of the cosine of its latitude. The albedo of the surface is rsus/rsds, the albedo seen from space rsut/rsdt.

The global means use a sphere. CERES itself weights the zones for an oblate Earth, so its global means can differ from these by about 0.1 W/m².

Used in B2, Chapter 2: the opening flows, the global incoming sunlight and the insolation of the equator (Section 1), the albedo of surfaces, of the bands of latitude and of the Earth (Section 2), and the balance of each band of latitude (Section 3).
