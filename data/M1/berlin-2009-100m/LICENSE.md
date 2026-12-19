# Licence of the data

The numbers come from Tables 3, 4, A and D of Graubner and Nixdorf (2011), an article in New Studies in Athletics, the journal of the IAAF (now World Athletics). The article is © by IAAF.

- The extract in `extract/` holds only the measured times, speeds and places of one race: facts, not the text, the tables as laid out or the figures of the article. The repository does not hold the PDF. `fetch.py` downloads it to a cache outside the repository and reads the numbers from it.
- The book uses the numbers as data and cites the article each time, as CITATION.md gives.
- The processing in `fetch.py` is under the code licence of this repository (LICENSE-CODE).
