# 40. The chapter

This file is the writing standard of Physics 3.0. It takes the writing standard of Math 3.0 (`math3-handbook/docs/writing.md`) as its base: the voice, the banned words, the forms of definitions, statements, proofs and exercises, the bold terms and the index. It adds what physics needs: the phenomenon first, the measurement with every law, units and numbers that are checked, experiments, simulations and the honest limits of every model. roadmap/levels.md says what changes at each level.

## 40.1 The parts of a chapter

A chapter of an undergraduate volume has these parts, in this order. Lower levels use fewer parts (roadmap/levels.md, "Design for each level"); research volumes add the state of the field.

1. **The opening.** A phenomenon, a measurement or a puzzle that the reader can see, with a figure or a photograph: a ball that bounces lower each time, a compass needle that moves near a wire, the colours of a soap film. The opening ends with the question the chapter answers.
2. **Goals.** Three to six lines: what the reader will be able to do at the end, stated as actions ("compute the period of a pendulum of any amplitude to 1 percent", "measure g with a phone to 0.5 percent").
3. **Are you ready?** Three to five short questions on the prerequisites, with the volume and section to read again if an answer is wrong.
4. **Predict.** Before the main idea, the reader writes a prediction: what will happen, which is larger, how a quantity changes. The chapter comes back to the prediction.
5. **The sections.** Each section has one idea. It goes: what we see, a model, the mathematics of the model, a worked example with numbers and units, the test of the model against data, and the limits of the model. Short check-yourself questions follow each section.
6. **The lab.** One home lab or one real-data lab (41-experiments.md), with the goal, the materials, the safety box, the method, the analysis with uncertainty, and the comparison with the accepted value.
7. **The simulation.** One Go program (42-figures-and-code.md): what it computes, how to run it, what to change, and the check that shows it is right.
8. **Misconceptions.** The wrong ideas readers bring to this subject, each with the evidence that settles it. They come from physics education research (01-research-2026.md, section 3) and from the reports of readers.
9. **Summary.** The main results, each with its equation, its units and its limits; the table of symbols of the chapter.
10. **Problems.** At least 15, on a ladder of ★ to ★★★, of five kinds: estimation, derivation, computation, data, and context-rich problems from the world. Answers to all, full solutions to ★ and ★★, hints to ★★★.
11. **Talk about it.** Two or three questions with no single answer, for a study group or a forum, and one thing to show a friend: a measurement, a plot, a demonstration.
12. **Notes.** History (who found it, the experiments that failed first), where the idea is used today, and other books.

## 40.2 The physics forms

The source format of Math 3.0 (fenced divs with a kind and a label) gains these kinds. Each is a block that `phb` numbers, checks and renders.

| Kind | What it holds | Checks |
| --- | --- | --- |
| `law` | A law of physics, with its domain of validity | The units of each side; a link to the experiment that tests it |
| `model` | A model: its assumptions, its equations, where it fails | Assumptions listed; a section that tests it |
| `definition` | A definition of a quantity: its symbol, its SI unit, its dimension | The symbol and unit match `quantities.yaml` |
| `derivation` | A derivation, step by step; each step says what it uses | Each step's dimensions; Lean tie where one exists |
| `example` | A worked example with numbers | Every number recomputed by the build; units on every number |
| `experiment` | A historic or modern experiment: who, when, the setup, the result with its uncertainty | Source cited; data source named if the reader uses it |
| `lab` | A home lab or real-data lab | Safety box present (home labs); data file and licence present (data labs) |
| `simulation` | A Go program and what it shows | The program exists in `sims/` and its test passes |
| `estimate` | An order-of-magnitude estimate | The result is within a factor of 3 of the stated accurate value |
| `misconception` | A wrong idea and the evidence against it | Linked to a section or a lab |
| `safety` | The safety box | Required in each home lab |
| `state` | (research volumes) The state of a question at a date | Has a date and sources |
| `theorem`, `proof` | As in Math 3.0, for the mathematical results that a physics volume proves itself | As in Math 3.0 |

## 40.3 The voice

- Plain English in ASD-STE100 style, as in Math 3.0: short sentences, one meaning for each word, the active voice, no em dash, no en dash, one paragraph on one line.
- **Physics words are used in one sense.** "Force", "energy", "work", "power", "heat", "pressure", "weight", "mass" keep their physics meaning and the text never uses them in an everyday sense. "Heat" is energy in transfer, never a quantity that a body has. "Weight" is a force.
- **Say what is measured and what is inferred.** "The detector counts 412 events" is a measurement. "The Higgs boson decays to two photons" is an inference from it.
- **State the limits of every model.** Each model says where it fails, and the text gives the size of the error in a typical case.
- **Numbers with units, always.** A number with a unit is written with a thin space: 9.81 m/s². A result in the text has a sensible number of significant figures (44-numbers-and-data.md).
- **Names and dates only where certain.** An experiment, a discovery or a result is attributed to a person or a team, with a year, only when the source is certain. Otherwise the text describes the result without a name.
- **No hype.** No "revolutionary", "mysterious", "spooky" or "mind-blowing". The wonder comes from the physics, not from the adjectives.
- **Honest about the open.** When physicists do not know, the text says so, and says what would settle it.

## 40.4 Equations

- Each displayed equation that states a law, a model or a result has a label, and the build checks its dimensions from `quantities.yaml`.
- Vectors are bold upright (**F**), unit vectors have a hat, and components use indices. The conventions of each shelf (the metric signature in R and H: mostly plus in R, mostly minus in H, with a table that converts; Gaussian or SI units in E: SI everywhere except where a section says otherwise; natural units in H and X: stated at the start of the volume with the conversion back to SI) are fixed in the first chapter of each volume and in `notation/<shelf>.yaml`.
- A derivation shows every step a reader at the level of the volume needs. A step that the reader can skip is marked as such, not removed.

## 40.5 Problems

| Kind | What the reader does | Example |
| --- | --- | --- |
| Estimation | Finds an order of magnitude with stated assumptions | How many photons per second reach your eye from a star of magnitude 6? |
| Derivation | Derives a result, or a limit or special case of one | Show that the period of a pendulum grows with amplitude, to second order |
| Computation | Changes or writes a Go program | Change the step size of the orbit program and find where energy drift exceeds 1 percent |
| Data | Analyses a real data set | From the GWOSC strain of GW150914, estimate the chirp mass |
| Context-rich | Solves a problem from life, with information that is missing or extra | Is it safe to stand on the ice of a lake 8 cm thick? |

Each problem has a number of stars: ★ (applies the section), ★★ (joins two ideas or needs a choice), ★★★ (needs a new idea or a long computation). Each chapter has problems of all five kinds.

## 40.6 Figures in the text

The figure rules of Math 3.0 hold: each figure is a program, it is computed from the same numbers as the text, it reads in grey, and it has alt text that says what it shows. Physics adds: each plot of data shows the uncertainty of the data; each plot of a model against data shows the residuals when the fit is the point; each diagram of a setup is drawn to a stated scale or marked "not to scale".

## 40.7 Research volumes

A research volume adds three parts to each chapter: the state of the question with its date, the open problems with the experiments or computations that may settle them, and a list of the key papers to read next, with one sentence on each. Its problems are projects: reproduce a figure of a paper from open data or open code, compare two methods, or estimate what a coming experiment will measure.
