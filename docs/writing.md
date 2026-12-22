# The writing standard

This file is the standard for the text of Physics 3.0. Each writer, human or agent, reads it before a chapter. `phb check` enforces the rules that a program can check. The second reading ([quality.md](quality.md)) checks the rest. The reasons are in the plan: [plan/40-the-chapter.md](plan/40-the-chapter.md), [plan/41-experiments.md](plan/41-experiments.md), [plan/42-figures-and-code.md](plan/42-figures-and-code.md) and [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md). Codes such as P13 name the decisions in [plan/00-README.md](plan/00-README.md).

## 1. The voice

- **Plain English in the style of ASD-STE100.** Write short sentences: at most 20 words in an instruction, at most 25 in a description. One idea for each sentence. One meaning for each word. Use the active voice where a person or a thing acts.
- **The reader is "you"; the author is "we".** "We drop the phone from five heights." "You can measure the period with a stopwatch." Never write "the reader" in the text.
- **Present tense** for physics. "The period does not depend on the mass", not "the period will not depend on the mass".
- **Physics words have one sense.** Force, energy, work, power, heat, pressure, weight and mass keep their physics meaning. Never use them in an everyday sense. Heat is energy in transfer, never a quantity that a body has. Weight is a force.
- **Say what is measured and what is inferred.** "The detector counts 412 events" is a measurement. "The particle decays to two photons" is an inference from it. Keep the two apart.
- **State the limits of every model.** Each model says where it fails and gives the size of the error in a typical case.
- **Data support or rule out a model; only mathematics proves.** Never write that an experiment proves a law.
- **Honest about the open.** When physicists do not know, say so, and say what would settle it.
- **No hype and no false ease.** The wonder comes from the physics, not from the adjectives. If a step is short, show it. If it is long, say so and do it.
- **No dashes.** No em dash (U+2014) and no en dash (U+2013). Ranges use "to": "pages 3 to 7", "20 to 25 °C". A pause uses a comma, a colon, a full stop or brackets.
- **No line break inside a paragraph.** One paragraph is one line in the source.

### 1.1 Write like a good teacher

A chapter can follow every rule above and still be hard to learn from. Short sentences alone make a list of facts, not an explanation. A good teacher talks to one person, knows what that person wonders next, and answers it. These rules come from a reading of finished chapters. A program cannot check them, so each writer reads the chapter once for them alone, after the physics is right.

- **Open each section with a reason, not with a definition.** Start from a thing the reader can see, a question that the last section left, or a wrong guess that many people make. The definition comes when the reader needs it.
- **Say why before you say how.** Before an equation, say in words what we look for and why this step finds it. After it, say what it tells the reader about the world.
- **Join the sentences.** Each sentence takes up something from the one before it. Use "so", "but", "because", "then" and "this" to show how two facts belong together. If two sentences can change places and nothing is lost, the link between them is missing.
- **Vary the length.** A long run of sentences of one length and one shape puts the reader to sleep. A sentence of five words after one of twenty makes a point.
- **Ask the question that the reader has at that moment,** then answer it at once. One in each part of a section is enough, and two paragraphs in a row never open with one. A question at the head of every paragraph is a habit, not teaching.
- **Do not repeat.** Say a thing once, in the best place. A paragraph that gives the result above it again, in other words, goes out.
- **Prefer the particular.** "Each square centimetre of its bone" teaches more than "each unit of its cross-section". "A horse" teaches more than "a large body".
- **Put the conditions after the idea.** First the reader understands the law, then learns where it stops. The conditions are never left out.
- **Read the section aloud.** Where you would not say it so to a student at a table, write it again.

An example, from the section on strength in F1, Chapter 7. The first version began:

> A bone, a rope or a column fails when the force on each unit of its cross-section becomes too large. That force over the area is the stress.

It is correct, and it gives no reason to read on. The section now begins:

> The giant of the stories has the shape of a person and is ten times taller. Can such legs hold up such a body? To answer, we need a number that says how hard a leg is loaded. A thick leg carries a load more easily than a thin one, because each square centimetre of its bone carries less of it. So we divide the force $F$ by the area $A$ of the cross-section. The result is the stress.

## 2. The banned list

`phb check` fails on the words of `style/banned.yaml` in content/ (case-insensitive, whole words). A word banned only in one sense, marked "(as ...)" below, is a warning for the second reading. Each entry of the file has a reason and a replacement. The list is that of Math 3.0 with a group for physics.

| Group | Words and phrases |
| --- | --- |
| Hype | beautiful, elegant, powerful, remarkable, striking, stunning, profound, deep (as praise), magic, magical, amazing, crucial, vital, pivotal, key (as praise), robust (outside its technical sense), seamless |
| False ease | clearly, obviously, trivially, simply, just (as "only easy"), of course, it is easy to see, it is straightforward, the reader can easily verify, needless to say |
| AI style | delve, dive into, deep dive, unpack, unlock, leverage, harness, journey, landscape, realm, tapestry, navigate (outside graphs), embark, foster, underscore, showcase, intricate, nuanced, multifaceted, holistic, synergy, testament, in today's world, it is worth noting, it is important to note, let us explore, in this section we will explore |
| Filler | basically, essentially, actually, really, very, quite, in order to, due to the fact that, at this point in time, a number of |
| Vague time | currently, recently, nowadays (use a year) |
| Audience | alone, without a teacher, no teacher (the reader learns with others) |
| Physics hype | revolutionary, mysterious (as praise), spooky (outside a quotation), mind-blowing, weird (of nature) |
| Physics sense | heat content (use internal energy or enthalpy), proves (of an experiment or data) |
| Forbidden marks | em dash, en dash, the ellipsis character |

A pull request that changes the list changes `style/banned.yaml` and this table together.

## 3. The chapter

An undergraduate chapter has these parts, in this order. [plan/40-the-chapter.md](plan/40-the-chapter.md), section 40.1, gives each part in full. [plan/roadmap/levels.md](plan/roadmap/levels.md) gives what changes at the other levels.

1. **The opening.** A phenomenon, a measurement or a puzzle that the reader can see, with a figure. It ends with the question that the chapter answers.
2. **Goals.** Three to six actions with a number where one fits: "measure g with a phone to 0.5 percent".
3. **Are you ready?** Three to five questions on the prerequisites, each with the section to read again.
4. **Predict.** The reader writes a prediction before the main idea. The chapter comes back to it.
5. **The sections.** One idea in each section: what we see, a model, its mathematics, a worked example with units, the test against data, the limits. Check-yourself questions follow each section.
6. **The lab.** One home lab or one data lab (section 6).
7. **The simulation.** One Go program (section 8).
8. **Misconceptions.** The wrong ideas that readers bring, each with the evidence that settles it.
9. **Summary.** The main results, each with its equation, its units and its limits, and the table of symbols.
10. **Problems.** The ladder of section 9.
11. **Talk about it.** Two or three questions with no single answer, and one thing to show a friend.
12. **Notes.** History with sources, where the idea is used today, and other books.

A research chapter adds the state of the question with its date, the open problems, and the main papers to read next (P19). A chapter longer than its budget by 25 percent fails the check (P14). A chapter that needs more is split.

## 4. Laws, models and derivations

- **Every law has its evidence (P7).** Each `law` block links to the experiment or the data that tests it. In a volume of theory the evidence is a data lab.
- **A model lists its assumptions first.** Then its equations, then where it fails. "Energy is conserved" never appears without its condition, such as "no friction".
- **A derivation shows every step that a reader at the level needs.** Each step that is not a direct computation names what it uses. A step that the reader can skip is marked, not removed.
- **Mathematics comes from Math 3.0 (P5).** Do not teach what Math 3.0 teaches. Link to the Math 3.0 home of each theorem that the text uses.
- **Theorems in physics volumes.** A mathematical result that the volume proves itself uses the `theorem` and `proof` blocks of Math 3.0, with hypotheses first.
- **Labels.** Each law, model, definition, derivation and statement has a label, unique in the book. A label never changes after a release.

## 5. Units, numbers and constants

[plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) gives the reasons and the sources.

- **No constant typed by hand.** Write `\const{G}` or `\const{m_e}`. `phb` puts in the value, the unit and the uncertainty from `constants.yaml`.
- **Every number has a unit or is marked as a pure number.** Write a number with its unit as `\qty{9.81}{m/s^2}`. Never type the space by hand.
- **SI units throughout.** Other units (eV, parsec, solar mass, natural units, Gaussian units) appear only where a field uses them. Give the conversion at first use.
- **A volume in natural units says so** at the start of each chapter, with a table to put the units back.
- **Units are roman, quantities are italic,** as in ISO 80000. Vectors are bold upright, unit vectors have a hat, and components use indices.
- **Each symbol is in `quantities.yaml`** with its dimension. A volume that uses another symbol says so in its table of symbols.
- **Each displayed law, model or result has a label.** The build checks its dimensions. The argument of exp, log, sin or cos has no dimension.
- **Significant figures follow the level.** At undergraduate level and above, a result is a value with its standard uncertainty, as 9.807(3) m/s².
- **Worked examples keep full precision and round only at the end.** The example block holds the inputs and the formula. The build recomputes the result.
- **An estimate gives round inputs with their source,** a result to one significant figure, and a check against a known value.
- **Every quoted measured value names its source and year.**
- **Sign conventions and the metric signature are fixed** in the first chapter of each volume and in the notation registry. Never mix two in one volume.

## 6. Experiments and safety

[plan/41-experiments.md](plan/41-experiments.md) gives the kinds of experiment, the kits and the examples.

- **A lab has these parts:** the goal, the kit, the safety box, the method, the analysis with uncertainty, and the comparison with the accepted value.
- **A lab uses only the kit of its volume or of a lower one.** Give a version with the phone kit only when one exists.
- **The analysis follows the level:** a table and a graph in middle school, a fit with residuals and a chi-square at undergraduate level.
- **A result far from the accepted value is not a failed lab.** Explain how to find the cause, and ask for it in a problem.
- **Each home lab has a `safety` block** that names each hazard and how to avoid it (P20).
- **Never use mains electricity, open high voltage, or a laser above class 2 or 1 mW.** Use batteries and USB power below 20 V.
- **Never use strong acids or bases, pressure vessels, or flames beyond a candle with an adult.**
- **Never use radioactive sources beyond those sold for school use.** Never open a smoke detector or a microwave oven.
- **Mark "with an adult"** on each school activity with heat, sharp tools, small parts, or water near electricity.
- **Never look at the Sun** with the eye or through optics. Use projection, or certified solar filters for eclipses.
- **Lithium cells:** never open, short or charge them outside their charger.

## 7. Data

- **Use real published data (P12).** Each data set has a folder `data/<code>/<name>/` with `fetch.py`, `SHA256SUMS`, `LICENSE.md`, `CITATION.md` and an `extract/` under 2 MB.
- **Use a data set only when its licence allows the use in an open book.**
- **A data lab says what the data are and how they were taken.** It says what the reader computes and gives the accepted value.
- **No data value typed by hand** when a fetch script can give it.

## 8. Simulations and code

[plan/42-figures-and-code.md](plan/42-figures-and-code.md) gives the reasons.

- **Simulations are Go programs (P11)** in `sims/<code>/<name>/`. Each has a test against a known result: a conserved quantity, an exact solution, a limit or a published number.
- **Name the numerical method** (Euler, leapfrog, RK4, Monte Carlo and others), say why it was chosen, and show its error in one problem.
- **Name two or three things to change,** such as a parameter, a step size or an initial condition, and what the reader should see.
- **Listings come from `sims/` or `examples/`.** `phb` includes them. Hand-written code in the text is a fault. Show a listing longer than 40 lines in part, with a link.

## 9. Problems

| Mark | Meaning | In the book |
| --- | --- | --- |
| ★ | Applies the section | Answer and full solution |
| ★★ | Joins two ideas or needs a choice | Answer and full solution |
| ★★★ | Needs a new idea or a long computation | Answer and a hint |

- **Each chapter has at least 15 problems** and problems of all five kinds: estimation, derivation, computation, data, and context-rich problems from the world.
- **A computation problem changes or writes a Go program.** A data problem analyses a real data set.
- **A research volume sets projects:** reproduce a figure of a paper from open data, compare two methods, or estimate what a coming experiment will measure.
- **No answer in the text of a problem.**

## 10. Figures

Physics 3.0 has many figures in every volume. The bar below is a minimum, from [plan/roadmap/levels.md](plan/roadmap/levels.md). When in doubt, add a figure.

| Level | Figures |
| --- | --- |
| elementary | A picture on every page, and most pages are more picture than text. A picture for each step of each activity |
| middle | At least one figure on every page, and two on most pages |
| high | At least one figure on every page, about one for each 300 words |
| undergraduate | At least one figure on every page, about one for each 350 words |
| graduate | At least one figure for each 450 words, and one for each main result |
| research | At least one figure for each 600 words, and one for each main result and each data set |

At every level:

- **Each chapter opens with a large figure.**
- **When a picture can explain an idea, the picture comes first.**
- **Each main idea, worked example and derivation has a picture.**
- **Each problem with forces has a free-body diagram.** Each experimental set-up has a drawing.
- **Each data set has a plot with error bars.**
- **At least one problem in three has a figure.**
- **From the high level up, each chapter has at least three moving figures on the site.**

The rules for each figure:

- **Every figure is a program** in `figs/<code>/`, computed from the same numbers as the text. A figure never types a number that the text also states.
- **A caption says what to see,** not only what the figure is.
- **Each figure is referenced in the text before it appears.**
- **Each figure reads in grey** and has alt text that says what it shows. Colour is never the only carrier of meaning.
- **A plot of data shows the uncertainty of the data.** A fit shows its residuals when the fit is the point.
- **A diagram of a setup is drawn to a stated scale** or is marked "not to scale".

## 11. The Lean box

A Lean box shows the Lean statement of a main result. The writer writes only the label: `::: lean thm:energy-conservation` and `:::`. [lean.md](lean.md) gives the rules.

- **The words of the box say what Lean checks and what is assumed.** Never write that Lean checked physics (P10).
- **The box is optional for the reader.** The text never depends on it.

## 12. Cross references, history and names

- **A reference uses a label.** `phb` prints the number. A reference to another volume prints its code, as "M1, Section 3.2".
- **A code that mixes the projects** is `physics3:Q2` or `math3:N4`.
- **A name and a date only where the source is certain.** Otherwise describe the result without a name.
- **No history myths.** Tell a disputed story only with its sources and the doubt about it.
- **Each name of a person in the notes has a year and a source.**

## 13. Writing for translation and for the learner who shares

- **English is the source of the Vietnamese text** ([languages.md](languages.md)). No idioms, no word play, no meaning carried by English sentence shape.
- **Fixed words such as "Law" come from the toolchain,** never typed in templates or figures.
- **Give a reason first.** The opening asks a question that the reader wants answered, and the chapter answers it.
- **One new idea in each section.** Each definition comes after the phenomenon that needs it.
- **Mark the hard parts.** Say what a first reading can skip and where to come back.
- **Remind, do not assume.** When a chapter uses an idea from far back, recall it in one sentence with a reference to its home.
- **Invite sharing.** "Talk about it" gives prompts for a partner or a group, and one measurement, plot or demonstration to show others.
