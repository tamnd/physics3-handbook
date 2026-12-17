# 02. The goal

## 2.1 The goal in one sentence

A person who can read, and who has time and will, can learn physics from Physics 3.0 alone, from the first push and pull to the edge of research in any field of physics, and can check every step: the reasoning on the page, the numbers by the build, the experiments at home or in real data, and the mathematics in Lean where Lean can say it.

## 2.2 What "all of physics" means

"All" is a promise that can be checked, so it is defined by three lists, not by a feeling.

1. **All school physics.** Every topic of physics and physical science in four school systems: the US Next Generation Science Standards (NGSS), the Vietnamese general education programme of 2018 (Khoa học tự nhiên for grades 6 to 9, Vật lí for grades 10 to 12), the AP Physics courses 1, 2 and C, and the IB and A-level physics syllabi; with the IPhO syllabus for the olympiad volumes. roadmap/S-school.md maps each S volume to them.
2. **All of a physics degree.** Every topic of the core of an accredited physics degree (the IOP core of physics and the AAPT and APS recommendations), with the labs and the computation. 01-research-2026.md lists the sources; the undergraduate core path of roadmap/paths.md covers them.
3. **All fields of physics research.** Every one of the 18 disciplines of the APS Physics Subject Headings (PhySH) has at least one graduate volume and at least one research volume (roadmap/coverage.md). The research volumes reach the state of the field in December 2026 and say what is open.

"All" does not mean every result. It means that each field has a volume that takes the reader to the point where the research papers of the field can be read, with the literature named.

## 2.3 Levels of success

| Level | What is true | When |
| --- | --- | --- |
| 1. A real first volume | M1 Mechanics is complete: text, labs, data, simulations, figures, Lean boxes, Vietnamese; a learner who is not the author reads it and learns mechanics from it | Phase 1 |
| 2. A real first year | The nine first-year volumes are released and read by a second reader (v1.0.0); a learner can do the first year of a physics degree from them | Phase 3 |
| 3. A degree | The 37 undergraduate volumes are released (v4.0.0); the undergraduate core path is complete | Phase 6 |
| 4. School | The 25 school volumes are released, in English and Vietnamese; a child can go with a parent from S1 to S23 | School track |
| 5. The edge of research | Every PhySH discipline has its graduate and research volumes released, each with a `state` less than three years old (v6.0.0) | Phase 8 |
| 6. A living handbook | The yearly review keeps the research volumes current, readers send corrections and they are merged, and other people use the volumes to teach | After phase 8 |

## 2.4 Non-goals

- **Not an encyclopedia.** A volume teaches; it does not list every result. The literature in "Sources" and "Recent research" is where the reader goes next.
- **Not a mathematics course.** Math 3.0 teaches the mathematics. Physics 3.0 links to it (P5).
- **Not new research.** The handbook reports and explains research; it does not claim new results. Where it reproduces a published result, it cites the paper.
- **Not a formal proof of physics.** Lean checks mathematical steps and dimensions. A law of nature is tested by experiment, not proved; the book says this plainly (P10).
- **Not a lab manual for institutions.** The experiments are for one person at home with cheap parts, or for real data on a laptop. Experiments that need a university lab are taught through their published data.
- **Not one opinion.** Where physicists disagree (the interpretation of quantum mechanics, the Hubble tension, naturalness, string theory), the book gives the positions and the evidence, and says what would settle the question.

## 2.5 What a reader can do at the end

- **After the school shelf:** explain everyday phenomena with forces, energy, waves, fields and particles; design a measurement, take data with a phone, draw a graph and state an uncertainty; read a news story about physics and judge it.
- **After the undergraduate core:** solve the standard problems of mechanics, electromagnetism, thermal and statistical physics, quantum mechanics and relativity; write a Go program that simulates a physical system and check it; analyse a real data set with a fit and its uncertainty; read a review paper of any field.
- **After a research path:** read the current papers of one field, reproduce one published result from open data or open code, and name the open problems of the field and the experiments that may settle them.

## 2.6 Signals that the plan is wrong

The plan is reviewed when one of these is seen.

1. **A volume needs more than 25 percent over its budget** to reach its milestone. Then the volume is split, or its milestone moves.
2. **Readers stop in the same place.** If the site data or reader reports show that many readers stop in one chapter, that chapter is rewritten before new volumes are written.
3. **Experiments do not work at home.** If a home lab gives results more than three times the stated uncertainty away from the accepted value for second readers, the lab is redesigned.
4. **A research volume is out of date at release.** If a research volume needs large changes in "Recent research" before its first release, the research volumes are written later and closer to their release.
5. **Lean costs more than it gives.** If the Lean work of a volume takes more time than the text, the Lean target for that level is cut to the dimensional checks and the key derivations (43-lean.md).
6. **The graph is wrong.** If a writer needs a concept whose home is in a volume that is not a prerequisite, the graph or the concept home changes, with a pull request labelled `roadmap`.
7. **The pace is too slow.** If the first year takes more than twice its planned time, the plan of the later phases is cut: fewer research volumes, larger merged volumes, or later dates.
