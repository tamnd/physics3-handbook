# Languages

This file gives how Physics 3.0 is written in English and Vietnamese. English is the source text. Each chapter is written in both languages in the same pull request, so that every release has both (P18). The system is that of Math 3.0, with the strings of the physics blocks added. The reasons are in [plan/47-languages.md](plan/47-languages.md).

## 1. Principles

- **English is the source of truth.** Each change starts in English. A translation never adds, removes or reorders content. An error found by a translator becomes a fix of the English text.
- **Structure is shared, prose is translated.** Labels, numbers, math, units, figures, citations, problem levels, the concept graph and the Lean ties are the same in both languages.
- **A translation is never silently out of date.** Each translated file records the English file and its hash. The toolchain knows which files are current, stale or missing.
- **One term for each concept.** The glossary fixes one Vietnamese term for each physics term (section 4).
- **The translation reads as if a teacher of that language wrote it.** Translate the meaning of a paragraph, not its words one by one. In Vietnamese, leave out "một" where English only needs its article, and leave out "của nó" where the owner is plain. Use the connecting words of the language ("nên", "thì", "mà", "còn", "nhờ"). Read the text aloud without the English beside it. [writing.md](writing.md), section 1.1, holds for both languages.
- **Each language has its own style guide** in the spirit of [writing.md](writing.md): short sentences, one term for each concept, no filler.

## 2. Languages and their tags

| Tag | Folder and URL | Name shown | State | Terms follow |
| --- | --- | --- | --- | --- |
| `en` | `content/`, `/` | English | source | the English literature and ISO 80000 |
| `vi` | `i18n/vi/`, `/vi/` | Tiếng Việt | active | the textbooks of GDPT 2018, the standard Vietnamese university textbooks of physics, and TCVN |

`i18n/languages.yaml` holds the tags, the folders, the fonts and the reviewer of each language. Tags follow BCP 47. A new language needs a glossary of the school and undergraduate terms, a reader who knows physics in that language, and the decision of the author. None is planned before v2.0.0.

## 3. The order of work

1. **Write the chapter in English** in `content/<volume>/<chapter>/`.
2. **In the same pull request, write the Vietnamese text** in `i18n/vi/<volume>/<chapter>/`, with the same file names.
3. **Name the English file** in the front matter field `source` and its hash in `source_hash`. Fill `translator`, and leave `reviewed_by` empty until a review.
4. **Run `phb check --lang vi`.** It fails when the two texts differ in blocks, labels, equations, figures or problems, or in their order.
5. **A fix of the meaning changes both texts** in the same pull request. A fix of style only may leave the Vietnamese text one release behind, with a warning.
6. **A release has both languages.** A volume whose Vietnamese text is behind is left out of the Vietnamese edition, and the release notes say so.

The research volumes have a full Vietnamese text too. A reader who knows physics in Vietnamese reads each volume before its first minor release. Until such a reader is found, the release notes say that the Vietnamese text has had no such reading.

### Front matter of a translated file

```markdown
---
title: Quỹ đạo
source: content/M1-mechanics/12-orbits/index.md
source_hash: 9c1f4e2a
translator: agent:vi-2027-01
reviewed_by: ""
---
```

## 4. The glossary

`i18n/vi/glossary.yaml` fixes one Vietnamese term for each physics term, so that a term has the same name in every volume. Each entry has:

| Field | Example |
| --- | --- |
| `en` | momentum |
| `vi` | động lượng |
| `home` | M1, the volume that defines it |
| `source` | the textbook or standard that the Vietnamese term follows |
| `note` | other terms in use, and why this one was chosen (optional) |
| `kept` | true when the English word is kept (optional) |

- **The concept registry uses the glossary.** The `term.vi` of a concept in `concepts/<shelf>.yaml` is its glossary term.
- **The sources, in this order:**
  1. the physics textbooks of GDPT 2018, for school terms;
  2. the standard Vietnamese university textbooks of physics, for university terms;
  3. the Vietnamese standards (TCVN), for the names of quantities and units.
- **A term that is not sure stays out** of the glossary until a source fixes it.
- **A research term with no Vietnamese word in use** keeps the English word in italics, with a short Vietnamese explanation at first use. The glossary marks it `kept: true`.
- **A mathematical term** (vector, derivative, eigenvalue) has its entry in the concept registry of Math 3.0. Use that term.
- **Fix the terms of a volume before its Vietnamese text starts,** in one pull request that the reviewer of the language approves.
- **Translators use the glossary** and do not choose their own terms.
- **The names of the quantities.** The table of the quantities in the back matter (`::: quantities`, [content-format.md](content-format.md) section 6) takes the Vietnamese name of a quantity from `i18n/vi/quantities.yaml`, a map from the English name in `quantities.yaml` to the Vietnamese name, else from the glossary. A name in neither stays in English in italics.

## 5. What is shared and what is translated

| Part | Shared | Translated |
| --- | --- | --- |
| Labels, numbers, cross references | yes | |
| Math, symbols and units | yes | words inside `\text{}` go through the strings |
| Block structure (kinds, labels, attributes, order) | yes, checked | |
| Prose, titles, captions, goals, summaries | | yes |
| Problems and solutions | levels, kinds and labels | text |
| Labs | the kit, the method and the numbers | the text, with the safety box first |
| Figures | the program and the data | the labels, through the string table |
| Citations | keys and records | the print style follows the language |
| Lean boxes | the Lean statement | the words around it |
| Data files, code, comments in code | in English only | |
| Fixed words of the toolchain | | the strings of the language |

## 6. Rules for both languages

1. **Symbols and equations are the same** in both languages.
2. **Units use the SI symbols** in both languages. When the Vietnamese text writes a unit as a word, it uses these names: mét, giây, gam, ampe, kelvin, niutơn, jun, oát, culông, vôn, ôm, fara, vêbe, tesla, henry and héc. The prefixes are kilô-, xenti-, mili-, micrô-, nanô-, mega-, giga- and tera-, as in kilôniutơn, xentimét, miliniutơn, micrôculông, nanôculông and kilôhéc. The glossary has the entries for niutơn, vôn, fara, tesla and henry.
3. **The decimal mark follows the language:** a point in English, a comma in Vietnamese (9,81 m/s²). `phb` sets it from `\qty{}` and `\const{}`. Never type it.
4. **Names of people keep their own spelling.**
5. **Translate the safety boxes first and check them twice.** A mistake there can hurt someone.
6. **No idioms and no word play in English,** so that the Vietnamese text can say the same thing.
7. **All text is in Unicode NFC.** The check fails on text that is not NFC.

## 7. States and outputs

| State | Meaning |
| --- | --- |
| missing | no translated file |
| draft | a file exists, and `reviewed_by` is empty |
| current | reviewed, and `source_hash` is the hash of the English file now |
| stale | reviewed, but the English file has changed since |

- **`phb i18n status`** prints the states of each volume. `phb i18n diff vi M1` shows the English changes since each `source_hash`.
- **`phb build M1 --lang vi`** writes the Vietnamese PDF and EPUB. A release build needs all files of the volume current.
- **The website** shows English at the root of https://physics3.tamnd.com and Vietnamese under `/vi/`, with the same paths and anchors.
