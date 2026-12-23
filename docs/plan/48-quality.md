# Quality

This file gives how Physics 3.0 makes sure that each volume is right and useful: the checks that a machine runs, the second reading that a person does, the list of physics faults that both look for, and the definition of done for a chapter and a volume. It follows the quality file of Math 3.0 and adds what physics needs: experiments, numbers, units, data and safety.

## The checks that a machine runs

`phb check` runs on each pull request and in the hourly job. A failed check stops the merge.

| Check | What fails |
| --- | --- |
| Format | A block, label, reference or citation that is not in the content format |
| Concepts | A bold term without an entry in `concepts.yaml`; a concept defined in two homes |
| Units | A displayed equation whose sides have different dimensions; a function of a quantity with a dimension (exp, log, sin) |
| Constants | A constant typed by hand; a constant without a source |
| Examples | A worked example or estimate whose printed result does not match the result computed from its inputs |
| Data | A data folder without fetch script, checksums, licence or citation; an extract over 2 MB |
| Simulations | A Go test that fails; a simulation without a test |
| Figures | A figure program that fails or changes its output without a change of its source |
| Lean | A Lean box without a tie in `lean/book.json`; a tied declaration with `sorry` or a new axiom at the school or undergraduate level; a statement with neither a tie nor a reason |
| Safety | An experiment without a safety box; a school experiment with heat or tools without "with an adult"; an item from the list of things that are not allowed (P20) |
| Style | An em dash or an en dash; a word from the banned list; a paragraph that is not one line in the source; a sentence over the length limit of the level |
| Budget | A chapter or volume over its page budget by more than 25 percent (a warning over 10 percent) |
| Languages | A translation whose structure differs from the English (47-languages.md) |
| Roadmap | The checks of roadmap/README.md |

## The second reading

Each chapter has a second reader before its volume reaches its minor release. The second reader is a person who knows the physics at the level of the volume and did not write the chapter. In phase 1 the author and one reader read each chapter; from phase 2 on, the second reading can be done by a reviewer agent first, then by a person for the parts that the agent marks.

The second reader does five things:

1. Works the examples and at least one problem of each kind (40-the-chapter.md) without looking at the solution.
2. Does at least one home experiment of the chapter, with the kit that the chapter lists, and checks that the result comes out as the text says.
3. Runs the data lab and checks the numbers.
4. Reads each derivation step by step and checks each Lean box against its words.
5. Reads the chapter as the reader of the level would (roadmap/levels.md) and marks each place where that reader would stop.

## The list of physics faults

Both the checks and the second reader look for these. The list grows: each fault found in a release is added with an example.

| Fault | Example |
| --- | --- |
| A law without evidence | Stating conservation of momentum without a collision lab or data |
| A model used outside its range | Using the ideal gas law for a liquid; using Hooke's law past the elastic limit; using Newtonian gravity for GPS clocks without a note |
| A wrong sign convention, or two conventions mixed | Work done on the system and by the system in one chapter; two metric signatures in one volume |
| A missing assumption | "Energy is conserved" without "no friction"; "the field inside a conductor is zero" without "in equilibrium" |
| A misconception taught by the text | "Heavier objects fall faster" left uncorrected; current "used up" in a bulb; "centrifugal force" without the frame; the Bohr orbit as the true picture of the atom |
| A wrong number or unit | A value from an old CODATA; kg and g mixed; eV and J mixed |
| A false precision | A result with six figures from inputs with two |
| An approximation without a check | sin θ ≈ θ at 60 degrees; neglecting air drag for a ping-pong ball |
| A history myth | Galileo dropping balls from the tower as a proved event; Einstein and the Michelson-Morley result told wrongly |
| A research claim out of date | A tension in the Hubble constant reported without the latest measurements; a retracted discovery cited as fact |
| An unsafe experiment | A lab with mains power, a strong laser, or a chemical that is not safe at home |
| A simulation that is wrong but looks right | An integrator that drifts in energy over long runs; a time step that is too large |

## Common errors to check

The reviews of the M1 and E1 chapters found the same errors again and again. Writers check for these before a chapter goes to review.

1. A printed result that does not follow from the printed inputs. The text rounds a value, but the next step uses the unrounded one (or the reverse). Compute each result again from the numbers on the page, to the digits shown.
2. A rule without its condition. "E = 0 inside a conductor" needs "in equilibrium"; "the charge is the same in series" needs "if they start uncharged"; "E0/κ" needs "a slab that fills the gap, at fixed charge". Check the condition wherever a later section uses the rule.
3. A pointer to a place that does not have the treatment it claims. Before you write "Chapter N", "Section N" or `@sec:`, open the target and find the derivation, example or result there.
4. A caption, an alt text or a docstring that does not match the figure program. Read the program and the caption together after each change of either.
5. A model result described by the expected real-world shape, not by what the model gives. Describe the curve that the model computes, then say how the real world differs.
6. Model digits from a grid or a step that is not converged. Halve the step and print only the digits that stay.
7. Figures that break the physics they show: field lines from one sign only, or not at equal flux per line; line counts that do not follow the charges; arrows of a vector sum at an ad hoc length; a force drawn at the wrong point. Figures wider than their placed width shrink all labels; labels on top of curves cannot be read.
8. An exercise that repeats a worked example with new numbers and no new idea, and a solution that skips a part that its exercise asks.
9. Constants typed by hand that differ from constants.yaml. Write `\const` where the book has the constant.
10. Claims wider than the source or the technology: a history name or date with no source, a device that does not work the way the text says.
11. Uncertainties combined as if they were independent when they are not. Two values from the same fit, the same instrument zero or the same calibration are correlated. Add the covariance term, or derive the result from one measured quantity, or say why the term is small.
12. An alt text that describes what is not in the drawing: a label, an arrow, a value or a curve that the program does not draw, or a shape that the expected physics has but the plot does not show. Write the alt text from the rendered picture, not from the caption or the plan.
13. A rule that is used outside its condition in a later chapter, an exercise or a solution. The condition of item 2 must hold at each place of use, not only where the text states the rule.

phb finds some errors of this kind (N002, N004 and N005 for numbers, F003 for stale pictures, F007 for small labels, S015 for a short summary, I007 and I008 for Vietnamese units and decimals). A check finds only a part of the errors in this list, or none of them. The writer checks each item by hand before review.

## Definition of done

**A chapter is done when:**

1. all machine checks pass;
2. the second reader has done the five things above, and each mark is fixed or answered in the pull request;
3. each home experiment has been done at least once with the listed kit, with a photo or data in the pull request;
4. each data lab runs from the extract on a clean checkout on a server;
5. the Vietnamese text exists and passes `phb i18n check` (or the chapter is marked English only in its volume plan);
6. no `doubt` issue on the chapter is open.

**A volume is done when:**

1. all its chapters are done;
2. the volume has its front matter (prerequisites, kit list, data sets, constants version, `state` month for graduate and research volumes), its index, its glossary and its solutions appendix;
3. the PDF, the EPUB and the web pages build from one commit;
4. its page count is within budget, or the plan of the volume records the new budget and the reason;
5. the release notes list the open questions that the volume leaves, and the changes to the roadmap that writing it showed.

## The yearly review

Once a year, the graduate and research volumes are read for their "Recent research" parts. Each claim is checked against the literature of the year, and the `state` month moves. The constants and the PDG values are checked against the latest editions. The coverage of roadmap/coverage.md is checked against the current PhySH.
