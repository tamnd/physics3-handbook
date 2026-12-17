# Languages

This file gives the languages of Physics 3.0 and the glossary of physics terms. Decision P18 holds: English is the source text, and each chapter is written in English and in Vietnamese in the same pull request. The system is that of Math 3.0 (`phb i18n`), with the strings of the physics blocks added.

## The order of work

1. A chapter is written in English in `content/<volume>/<chapter>/`.
2. In the same pull request, the Vietnamese text is written from that English in `i18n/vi/<volume>/<chapter>/`, with the same file names. Each Vietnamese file names its English file in `source` and the hash of that file in `source_hash`.
3. `phb check --lang vi` fails if the two texts do not have the same blocks, labels, equations, figures and problems in the same order. The words may differ; the structure may not.
4. A fix of the English text that changes the meaning also fixes the Vietnamese text in the same pull request. A fix of style only may leave the Vietnamese text one release behind, and the check gives a warning for it.
5. A release has both languages. A volume whose Vietnamese text is behind its English text is left out of the Vietnamese edition of that release, and the release notes say so.

A reader who knows physics in Vietnamese reads each volume before its first minor release. Until a person is found for this, the release notes say that the Vietnamese text has had no such reading.

The research volumes have a full Vietnamese text too. Where a research term has no Vietnamese word in use, the rule of the glossary below applies.

## The glossary

`glossary.yaml` in physics3-handbook fixes one Vietnamese word for each physics term, so that a term has the same name in every volume. Each entry has:

| Field | Example |
| --- | --- |
| `en` | momentum |
| `vi` | động lượng |
| `home` | M1 (the volume that defines it, from `concepts.yaml`) |
| `source` | The textbook or standard that the Vietnamese word follows |
| `note` | Other words in use, and why this one was chosen |

Sources for the Vietnamese terms, in order: the physics textbooks of the general education program of 2018 (GDPT 2018) for school terms; the standard Vietnamese university textbooks of physics for university terms; the Vietnamese standards (TCVN) for the names of units and quantities, which follow ISO 80000. Where a research term has no Vietnamese word in use, the English word is kept in italics with a short Vietnamese explanation at first use, and the glossary marks it `kept`.

The glossary shares its mathematical terms with the glossary of Math 3.0: a term that is in both (vector, derivative, eigenvalue) has one entry, in Math 3.0, and the physics glossary refers to it.

## Rules for both languages

1. Symbols and equations are the same in both languages.
2. Units use the SI symbols in both languages. The decimal mark follows the language: a point in English, a comma in Vietnamese (9,81 m/s²), set by `phb` from the number in the source, never typed.
3. Names of people keep their own spelling.
4. Data files, code, and the comments in code are in English only.
5. The safety boxes of the labs are translated first and checked twice, because a mistake there can hurt someone.

## Later languages

The structure allows more languages. A new language needs a glossary of the school and undergraduate terms, a reader who knows physics in that language, and the author's decision. None is planned before v2.0.0.
