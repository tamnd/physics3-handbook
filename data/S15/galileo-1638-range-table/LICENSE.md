# Licence of the data

The numbers and the passages come from the English translation of Galileo's Discorsi (1638) by Henry Crew and Alfonso de Salvio, published by Macmillan in New York in 1914. The translation is in the public domain in the United States, and the Internet Archive marks the scan as not in copyright. Galileo's text of 1638 is in the public domain everywhere.

- The extract in `extract/` holds the angles, the amplitudes of the table and the page numbers, typed by hand from page images of the scan. The repository does not hold the scan. `fetch.py` downloads it to a cache outside the repository and checks the passages on their pages.
- The book uses the numbers as data and cites the translation each time, as CITATION.md gives.
- The processing in `fetch.py` is under the code licence of this repository (LICENSE-CODE).
