# Licence

The six files of four-lepton events are record 5200 of the CERN Open Data Portal, released by the CMS Collaboration and prepared by Thomas McCauley. The record dedicates them to the public domain under CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/), as its page said when it was read on 2026-12-26. CC0 asks for nothing, and the book still cites the record as CITATION.md gives, as the portal asks.

The analysis example that selected the events is record 5500, under the GNU General Public License 3.0. The book does not copy its code: the programs of F6 that read these events are written for the book.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` and `SHA256SUMS` are under the code licence of this repository (LICENSE-CODE). The six source files are not in the repository: `fetch.py` keeps their SHA-256 sums as they were read, and `python fetch.py --raw DIR` downloads them again.
