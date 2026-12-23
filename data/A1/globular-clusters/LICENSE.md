# Licence of the data

The catalogue comes from the web site of W. E. Harris at McMaster University, file <https://physics.mcmaster.ca/~harris/mwgc.dat> (revision of December 2010), linked as "Milky Way GC Catalog Data File (2010)" from <https://physics.mcmaster.ca/~harris/Databases.html> (read on 23 December 2026). The file states its terms at its top, in capitals, as follows:

> COPYRIGHT NOTICE!
>
> THE DATA IN THIS CATALOG ARE SUPPLIED FREE OF CHARGE TO ALL USERS. ANY THIRD PARTY WHO SUPPLIES THIS CATALOG IN TURN TO OTHER USERS MUST REFER TO THE ORIGINAL SOURCE, WHICH IS THIS WEBSITE, AND MUST DO SO WITHOUT CHARGE OF ANY FEE.

It also asks: "Please acknowledge the use of this catalog in any published work you derive from it. The proper citation is the original paper Harris, W.E. 1996, AJ, 112, 1487 which briefly describes the setup of the catalog. When you cite it in your text, please use "Harris 1996 (2010 edition)"."

This is not a named open licence. It allows the data to be passed on free of charge with a reference to the web site, and says nothing about modified or partial copies. `fetch.py` checks that the notice is in the file. The extract is a part of the catalogue (16 of its columns, Parts I and II joined), so the book must refer to the web site above, cite "Harris 1996 (2010 edition)", and not charge for the data. Whether a book that is sold counts as a charge for the data is not said; the extract is given free in this repository. The Crossref record of the paper (doi:10.1086/118116) gives no licence.

The places, distances, metallicities, reddenings and magnitudes of the clusters are measurements, and facts are not under copyright. The repository does not keep the file mwgc.dat; `fetch.py` downloads it into a cache and checks its SHA-256. `fetch.py` is under the code licence of this repository (LICENSE-CODE).
