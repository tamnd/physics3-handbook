# Air conditioner tables and efficiency labels

The files of `extract/` are **numbers printed in documents**: a maker's test tables for one small air conditioner, the reference season of an international standard, and the label levels of Vietnam and the European Union. They are not measurements made for this book and not a simulation. `fetch.py` writes them from tables typed from the pages named below, and with `--check` it checks that the documents are still the ones read on 29 December 2026. LICENSE.md gives the terms, and CITATION.md says how to cite them.

- `extract/daikin-ftkf12a-cooling.csv`: the cooling of the Daikin FTKF12A indoor unit with the RKF12A outdoor unit (an inverter split unit of 3.52 kW), for a room at 27 °C dry bulb and 19 °C wet bulb. Columns `outdoor_C` (outdoor dry bulb, °C), `total_kW` (total cooling, sensible and latent), `sensible_kW` (the part that cools the air) and `power_kW` (electric input). From the capacity table of page 19 (PDF page 23, drawing 3D148831A) of Daikin's engineering data ED3WM22S-NA24V1. Above 43 °C the machine protects itself and runs slower, so the rows at 46 and 48 °C fall.
- `extract/daikin-ftxf12a-heating.csv`: the heating of the twin heat-pump model FTXF12A with RXF12A, for a room at 21.1 °C. Columns `outdoor_wb_C` (outdoor wet bulb, °C), `capacity_kW` and `power_kW`. From page 23 (PDF page 27, drawing 3D148838C) of the same document. The capacity includes the loss of defrosting, which shows as a dip in the ratio near 0 °C.
- `extract/iso16358-bins.csv`: the reference cooling season of ISO 16358-1:2013, Table 3 (page 8): `outdoor_C` (the middle of each bin of 1 K, from 21 to 35 °C) and `hours` (1817 hours in all).
- `extract/tcvn7830-2021-levels.csv`: the five levels of TCVN 7830:2021, Table 1. Columns `type` (single package or split), `capacity_min_W` and `capacity_max_W` (the range of rated cooling capacity; the lower end belongs to the row, the upper end does not; the standard covers machines up to 12000 W) and `level_1` to `level_5` (the lowest cooling seasonal performance factor, CSPF, of each level). Level 1 is the minimum energy performance standard (MEPS), level 5 is five stars on the label.
- `extract/eu626-classes.csv`: the energy classes of air conditioners in Commission Delegated Regulation (EU) No 626/2011, Annex II, Table 1: `class`, `seer_min` (the lowest seasonal energy efficiency ratio of the class) and `scop_min_average` (the lowest seasonal coefficient of performance in heating for the average European climate). The lowest class, G, has no minimum, so its cells are empty.

All ratios are dimensionless (kW of heat moved for each kW of electricity). The CSPF of TCVN and ISO and the SEER of the EU are seasonal ratios computed from tests at several outdoor temperatures, but with different seasons, so they cannot be compared one to one.

## Where the data come from

`fetch.py --check` downloads exactly these three files, with the User-Agent `Mozilla/5.0 (data check)`, and compares their SHA-256 with the values in the script:

1. Daikin, *Engineering data ED3WM22S-NA24V1, FTKF-A and FTXF-A series* (49 pages, PDF made in January 2024), in the public document store of a Daikin dealer:
   `https://hacspace.sfo3.digitaloceanspaces.com/pdfs/Daikin/OTERRA_FTXF_FTKF_RXF_RKF/DAIKIN%20OTERRA%20R-32%20FTXF-FTKF%20AXVJU%20SERIES%20-%20ENGINEERING%20DATA.pdf`
2. The free preview of ISO 16358-1:2013, *Air-cooled air conditioners and air-to-air heat pumps — Testing and calculating methods for seasonal performance factors — Part 1: Cooling seasonal performance factor*, from the iTeh standards store (12 pages; it includes clauses 1 to 6 and Table 3):
   `https://cdn.standards.iteh.ai/samples/56467/90c463d2acea405e9eb3ee48f2d34b38/ISO-16358-1-2013.pdf`
3. Commission Delegated Regulation (EU) No 626/2011, in the copy of the Energy Community Secretariat, which adds in blue the changes made for the members of the Energy Community and keeps Annex II, Table 1, as published:
   `https://www.energy-community.org/dam/jcr:d2ff43b5-12f1-4aef-bece-e7d71ca5b679/Regulation_626_2011_EE.pdf`
   The official text (OJ L 178, 6.7.2011, pp. 1–72) is at https://eur-lex.europa.eu/eli/reg_del/2011/626/oj; EUR-Lex answers scripts with a browser check, so it is not downloaded.

The text of TCVN 7830:2021, *Non-ducted air conditioners — Energy efficiency*, was read on the legal database Dữ liệu pháp luật, at `https://dulieuphapluat.vn/van-ban/dien-dien-tu-van-ban/tieu-chuan-quoc-gia-tcvn-78302021-ve-may-dieu-hoa-khong-khi-khong-ong-gio-hieu-suat-nang-luong-1152037.html`. That page changes with its advertising, so it is not checked by hash; the standard itself is sold by the Vietnam Standards and Quality Institute.

The documents are not in the repository. Run `python -I fetch.py` (standard library only) to write the extract again, and `python -I fetch.py --check` to download the documents into `$XDG_CACHE_HOME/physics3/ac-labels` and check them. `SHA256SUMS` checks the extract. A maker may revise its tables; then the check reports a changed document, and the pages named here should be read again.

B2, Chapter 5 uses these tables: Section 1 (`sec:bld-cop`) compares the cooling row with the Carnot limit, Section 2 (`sec:bld-labels`) computes the seasonal factor of the machine over the ISO season and places it on the Vietnamese and European labels, and Section 5 compares machines.
