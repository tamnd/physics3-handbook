# References

This folder holds one YAML file for each work that the handbook cites, as `refs/kleppner2014.yaml`. The first records are the main sources of M1 Mechanics, from its block in [docs/plan/roadmap/M-mechanics.md](../docs/plan/roadmap/M-mechanics.md).

The key of a work is the family name of the first author in lower case ASCII and the year, as `kleppner2014`. Add a letter after the year when one author has two works in one year (`cavendish1798a`). The text cites a work with its key: `[@kleppner2014]`, or `[@kleppner2014, Chapter 10]` with a place ([docs/content-format.md](../docs/content-format.md)).

## Rules for sources

- **Write from understanding, not from one source.** A chapter uses at least three sources for its main content. One is a classic text and one is a recent text (2015 or later). One is of a different kind: a paper, a data set, lecture notes or a Physlib file.
- **No copied text.** No sentence, derivation, figure or problem is copied from a source. An exercise taken from a source names it in its `source` attribute.
- **Primary sources for history and data.** A claim about who measured or found what, and when, cites the original paper or a reliable history. A data set cites its publisher and its version.
- **Recent results with care.** A result from 2020 or later is cited from its paper (journal, or arXiv with its identifier). If a result is not yet refereed, the notes say so.
- **Open sources first.** Where two sources are equal, the book cites the one that the reader can get for free.

## The record of a work

```yaml
key: kleppner2014
type: book                      # book, article, chapter, inproceedings, thesis, report, standard, software, web
authors: [Daniel Kleppner, Robert Kolenkow]
title: An Introduction to Mechanics
edition: 2
publisher: Cambridge University Press
year: 2014
isbn: 978-0-521-19811-0
doi: 10.1017/CBO9781139013963
open: false                     # true when the reader can get it for free
note: One line on what the reader gets from the work.
```

| Type | Required fields |
| --- | --- |
| book | authors, title, publisher, year, and isbn or doi or url |
| article | authors, title, journal, volume, year, pages, and doi or url; a preprint gives its arXiv URL |
| chapter, inproceedings | authors, title, booktitle, publisher, year, pages |
| thesis | authors, title, school, year |
| report, standard | title, publisher, year, and number or url |
| software | title, version, url; Physlib and Mathlib also give the commit |
| web | title, url, accessed |

A data set is a `web` or `software` record with its version. Its licence goes in `note`, and its fetch script and checksums go in `data/<code>/`. The other allowed fields are `last_names`, `number`, `series`, `address`, `commit` and `open`; a field outside the list is a warning.

## Checks

`phb check` fails when a key in the text has no file here, and warns when a file here is not cited. `phb refs check` runs with network access on a server. A DOI must resolve and agree with the title and year in Crossref. An ISBN must have a valid check digit, an arXiv identifier must exist, and a URL must answer. The same work under two keys is a fault.

## Printing

A citation prints as "[Kleppner and Kolenkow 2014]" or "[Morin 2008, Chapter 7]"; three or more authors print as "[Feynman et al. 1963]". Each chapter ends with the works it cites, and each volume has a bibliography in the order of the keys.
