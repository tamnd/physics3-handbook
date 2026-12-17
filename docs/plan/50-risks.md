# Risks

This file lists the risks to Physics 3.0, how likely and how bad each one is, the sign that shows it is happening, and the response to it. The list is read at the end of each phase.

| # | Risk | Likely | Harm | The sign | The response |
| --- | --- | --- | --- | --- | --- |
| R1 | The size. 181 volumes and about 71,600 pages is more than any team has written in one style | High | High | The pilot volumes take more than twice their planned time | The phases put the most used volumes first, so the handbook is useful long before it is complete. The plan is cut by paths (roadmap/paths.md), not by quality. After the pilot, the pace table of roadmap/phases.md is set again from the measured pace |
| R2 | Labs that do not work at home | Medium | High | A second reader gets a result far from the text with the listed kit | Each lab is done once with the listed kit before release (48-quality.md). A lab that is unreliable becomes a data lab with published data, and the text says so |
| R3 | Unsafe experiments | Low | Very high | A lab needs mains power, a strong laser, heat without an adult, a chemical | The safety check and the safety review (P20, 41-experiments.md). The label `safety` on any doubt. When in doubt, the lab is a video or a data lab |
| R4 | Physics that is wrong but looks right | Medium | High | Faults of the list in 48-quality.md found after release | Every law with its evidence; computed examples; units check; Go tests against exact results; the second reading; the `doubt` label; a fault list that grows |
| R5 | Research parts out of date | High | Medium | A "Recent research" claim fails within a year | The `state` month on each graduate and research volume (P19); the yearly review; claims phrased with their date and source |
| R6 | Lean cannot state most of the physics | High | Low | Most Lean boxes of a volume have status `reason` | The targets of 43-lean.md are set by level; the book says what Lean checks and what it does not; physics is checked by evidence, mathematics by Lean |
| R7 | Physlib changes fast and breaks the build | Medium | Medium | A pin move breaks many boxes | Pin at a fixed commit; move the pin once a phase, with the full build first; cite Physlib only where the statement is stable |
| R8 | The two toolchains drift apart | Medium | Medium | A fix in `mhb` of Math 3.0 that `phb` needs is not ported for a month | Each release of `phb` lists the `mhb` releases since the last port; a port is its own pull request with the tests of both |
| R9 | Data sources change or disappear | Medium | Medium | A fetch script fails or a checksum changes | Checksums and extracts in the repository; the monthly fetch test; a second source named for each main data set |
| R10 | Data licences that do not allow use in an open book | Low | High | A licence forbids reuse or redistribution | The licence is read before the first lab uses a source (44-numbers-and-data.md); a source without a clear licence is not used; only extracts are kept |
| R11 | Too much for a self-learner | Medium | High | Readers stop in the first chapters (site data, issues) | Placement questions and paths; the "are you ready" part of each chapter; the school track for readers who need it; problems with hints |
| R12 | The voice slips into a textbook voice that hides the reasoning | Medium | Medium | Second readers mark "why?" often | The chapter standard (40-the-chapter.md): each section opens with a question and a prediction; the style check |
| R13 | Vietnamese falls behind | High | Medium | More than three volumes released in English only | The school volumes first in Vietnamese; the glossary from the start; research volumes may have a short Vietnamese edition (47-languages.md) |
| R14 | Server capacity | Medium | Medium | Builds wait; server4 is shared and server2 low on disk | Lean on server3 first; small jobs on server1; figure and data caches; no rented hosts |
| R15 | Disk space on the Mac | Medium | Low | The disk fills (it did once during planning) | No builds and no data caches on the Mac; large data only on server3 |
| R16 | Overlap and drift with Math 3.0 | Medium | Medium | A mathematical topic taught in both, in two notations | Decision P5: Math 3.0 is the mathematics; the `math3` field of each volume; the concept homes of roadmap/graph.md |
| R17 | A discipline left out | Low | Medium | The coverage check fails, or a reader asks for a field that has no volume | roadmap/coverage.md and its check; the rules for growing the map. The check passes for all 18 disciplines since F16 and F17 closed the gap in Physics Education Research (51-open-questions.md, Q5) |

## Risks that the project accepts

1. The research volumes will be partly out of date on the day they are released. The `state` month tells the reader how much.
2. Some labs need a small purchase (the maker kit and the optics kit of 41-experiments.md). Each such lab has a data alternative.
3. The handbook is written mostly by one author with agents. Second readers are people where it matters most: the first-year volumes, the safety of labs, and the review before v1.0.0.
