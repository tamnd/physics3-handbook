# How to cite the data

Open Energy Monitor, "HeatpumpMonitor.org: an open database of heat pump performance", https://heatpumpmonitor.org/. Read on 23 December 2026: the list of public systems (`/system/list/public.json`), the year statistics of all systems from 1 December 2025 to 30 November 2026 (`/system/stats?start=2025-12-01&end=2026-11-01`, where the site counts the end month in full), and the daily statistics of system 372 over the same year (`/system/stats/daily?id=372`).

Each system reports a heat meter on the water that leaves the heat pump and an electricity meter on its supply. The owners join by choice, so the systems are not a fair sample of all heat pumps.

The uncertainty. The site gives none for a single number. Its page https://heatpumpmonitor.org/about says that the systems marked "MID" have "billing grade MID approved Class 1 electricity metering and Class 2 heat metering equipment", which are classes of the European directive for measuring instruments. The class of an electricity meter is its limit of error in per cent at the usual load. A heat meter of class 2 has a limit of 2 per cent for the flow alone, with the errors of its two thermometers on top. So a performance factor of such a system is good to a few per cent. The extract does not say which systems carry the mark. The column `boundary` names what the electricity meter counts, and two systems with different boundaries differ by more than their meters do.

In the book: `refs/heatpumpmonitor2026.yaml`. Used in T1, Chapter 9 (the seasonal performance factors of real heat pumps, a year of one heat pump, and the heat pumps that also cool).
