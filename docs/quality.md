# Quality

This file gives how Physics 3.0 knows that a chapter and a volume are right. It gives the machine checks, the second reading, the list of physics faults, and the definition of done. A check that a program can do is done by `phb check`, by the Go tests or by Lean. The second reading checks the rest. The reasons are in [plan/48-quality.md](plan/48-quality.md).

## 1. The machine checks

`phb check` runs on each pull request and in the hourly job. A fault stops the merge. `phb` keeps the rules of Math 3.0 (structure, labels, concepts, Lean, exercises, figures, style, budgets, translations) with their codes, and adds the physics checks below. A fault can be allowed in one place with a comment `<!-- phb:allow CODE reason -->`. The release notes list each one. The last column names the milestone of [plan/49-milestones.md](plan/49-milestones.md) that brings the check to `phb`.

| Check | What fails | Milestone |
| --- | --- | --- |
| Format | A block, label, reference or citation that is not in [content-format.md](content-format.md) | v0.1.0 |
| Concepts | A bold term without an entry in `concepts/`; a concept with two homes | v0.1.0 |
| Lean | A Lean box without a tie in `lean/book.json`; at school and undergraduate level, a tie with `sorry` or a new axiom; a statement with neither a tie nor a reason | v0.1.0 |
| Style | An em dash or an en dash; a word of the banned list; a paragraph on more than one line; a sentence over the limit of the level | v0.1.0 |
| Budget | A chapter or a volume more than 25 percent over its page budget (a warning at 10 percent) | v0.1.0 |
| Languages | A translation whose structure differs from its English file | v0.1.0 |
| Units | A labelled display whose sides have different dimensions; exp, log, sin or cos of a quantity with a dimension | v0.2.0 |
| Math | A character in math that KaTeX does not take with the strict settings of the site, as the µ of `\mathrm{µF}`: write `\mu`, put words in `\text{...}` and a unit in `\qty` (S012) | v0.2.0 |
| Math | A command in math that KaTeX of the site or the LaTeX of the PDF does not know, as `\cancel` or `\num`: use the commands of the math table of `phb`, the macros of `phb` (`\qty`, `\unit`, `\const`) and the macros of the notation registry (S013) | v0.2.0 |
| Constants | A constant typed by hand; a constant without a source | v0.2.0 |
| Examples | A worked example or an estimate whose printed result differs from the result computed from its inputs | v0.2.0 |
| Safety | A home lab without a safety box; a school activity with heat or tools without "with an adult"; an item of the list in [writing.md](writing.md), section 6 | v0.2.0 |
| Roadmap | The checks of [plan/roadmap/README.md](plan/roadmap/README.md) | v0.2.0; `scripts/ci.sh` until then |
| Data | A data folder without fetch script, checksums, licence or citation; an extract over 2 MB | v0.3.0 |
| Simulations | A simulation without a test; a Go test that fails | v0.3.0 |
| Figures | A figure without its program; a program that fails; a figure without alt text; a picture beside a program that does not come from the program as it is now, or whose record has other labels than the figure blocks of the text (F003) | v0.1.0 and v0.3.0 |

`scripts/ci.sh` runs the same steps as CI: the roadmap checks, the dash check, and `phb check` once EDITION pins a released phb. The Go tests, the figures and the books build on a server (P16).

### Lean side

physics3-lean has its own checks ([lean.md](lean.md)): the build, no `sorry`, the axiom list, the import rules between volumes, and `bookexport`. Its CI runs them on each pull request.

## 2. The second reading

Each chapter has a second reader before its volume reaches its minor release. The second reader knows the physics at the level of the volume and did not write the chapter. A reviewer agent can read first. A person then reads the parts that the agent marks.

The second reader does five things and writes the result in the pull request:

1. Works the examples and at least one problem of each kind, without the solution.
2. Does at least one home lab of the chapter with the listed kit, and checks the result against the text.
3. Runs the data lab and checks the numbers.
4. Reads each derivation step by step, and checks the words of each Lean box against its Lean statement.
5. Reads the chapter as the reader of the level would ([plan/roadmap/levels.md](plan/roadmap/levels.md)) and marks each place where that reader stops.

The reader also checks each lab against the safety rules of [writing.md](writing.md), section 6. Each finding is a line with the place and a proposal. A finding on the physics is fixed before the merge or becomes a `doubt` issue. A finding on safety is fixed before the merge.

## 3. The list of physics faults

The checks and the second reader look for these faults. Each fault found in a release is added here with an example.

| Fault | Example |
| --- | --- |
| A law without evidence | Conservation of momentum with no collision lab and no data |
| A model used outside its range | The ideal gas law for a liquid; Hooke's law past the elastic limit |
| A wrong sign convention, or two mixed | Work on the system and work by the system in one chapter |
| A missing assumption | "Energy is conserved" without "no friction" |
| A misconception taught by the text | "Heavier objects fall faster" left uncorrected; current "used up" in a bulb |
| A wrong number or unit | A value from an old CODATA; kg and g mixed; eV and J mixed |
| A false precision | A result with six figures from inputs with two |
| An approximation without a check | sin θ ≈ θ at 60 degrees |
| A history myth | Galileo at the tower of Pisa told as a proved event |
| A research claim out of date | A retracted discovery cited as fact |
| An unsafe experiment | A lab with mains power, a strong laser, or a chemical that is not safe at home |
| A simulation that is wrong but looks right | An integrator that drifts in energy over long runs |

## 4. Definition of done

**A chapter is done when:**

1. all machine checks pass;
2. the second reader has done the five things of section 2, and each mark is fixed or answered in the pull request;
3. each home lab was done at least once with the listed kit, with a photo or data in the pull request;
4. each data lab runs from the extract on a clean checkout on a server;
5. the Vietnamese text exists and passes `phb check --lang vi`, or the volume plan marks the chapter English only;
6. no `doubt` issue on the chapter is open.

**A volume is done when:**

1. all its chapters are done;
2. it has its front matter (prerequisites, kit list, data sets, constants version, and `state` for graduate and research volumes), its index, its glossary and its solutions appendix;
3. the PDF, the EPUB and the web pages build from one commit on a server;
4. its page count is within budget, or its plan records the new budget and the reason;
5. the release notes list the open questions that the volume leaves and the changes to the roadmap.

## 5. Measures

`phb stats` prints the measures of Math 3.0 for each chapter and volume, as pages, figures, problems by level and Lean coverage. Physics adds these:

| Measure | Target |
| --- | --- |
| Figures | the bar of [writing.md](writing.md), section 10, for the level of the volume |
| Problems with a figure | at least one in three |
| Laws with evidence | 100 percent |
| Home labs tested by a second reader | 100 percent before release |
| Data labs that run from the extract | 100 percent |
| Simulations with a passing test | 100 percent |
| Problems of each of the five kinds | at least one each, in each chapter |
| Constants from `constants.yaml` | 100 percent |

## 6. The yearly review and errata

- **Once a year,** the graduate and research volumes are read for their "Recent research" parts. Each claim is checked against the literature of the year, and the `state` month moves (P19).
- **Once a year,** the constants and the PDG values are checked against the latest editions. A monthly job opens an issue when a CODATA or PDG value changes.
- **An error report** is an issue with the label `kind/fix`, with the volume, the page and the version. A safety report uses the label `safety` and comes before other work.
- **An erratum on the physics** gets a fix in the next patch release and a line in the errata list of the volume.
