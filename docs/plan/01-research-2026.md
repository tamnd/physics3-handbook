# 01. Research: physics texts, tools and the state of physics in December 2026

This file is the factual base of the Physics 3.0 spec. It records what exists in December 2026: the open physics texts, the curricula, the findings of physics education research, the formal tools, the data sources, the software and hardware tools, the main results of physics since 2020, and the PhySH taxonomy. Each section ends with a list of sources. A claim that could not be checked against a source is marked "not confirmed" in the text and listed again at the end of the section.

Research date: 17 December 2026. Web search reached its session limit during this research. The later checks used direct fetches of official pages, official APIs (OpenStax CMS, GitHub, Crossref, NASA Exoplanet Archive) and Wikipedia source text. The list of unconfirmed claims at the end of the file reflects that limit.

## 1. Open physics texts and what they lack for a self-learner

### OpenStax

OpenStax (Rice University) publishes free introductory physics books. The OpenStax CMS API gives the current licence of each book:

| Book | First published | Licence | Status |
| --- | --- | --- | --- |
| University Physics Volume 1 | 2016-09-19 | CC BY-NC-SA 4.0 | live |
| University Physics Volume 2 | 2016-10-06 | CC BY-NC-SA 4.0 | live |
| University Physics Volume 3 | 2016-09-29 | CC BY-NC-SA 4.0 | live |
| College Physics 2e | 2022-07-13 | CC BY-NC-SA 4.0 | live |
| College Physics for AP Courses 2e | 2022-07-19 | CC BY-NC-SA 4.0 | live |
| Astronomy 2e | 2022-03-09 | CC BY-NC-SA 4.0 | live |
| Physics (high school) | 2020-03-26 | CC BY 4.0 | live |
| College Physics (first edition) | 2012 | CC BY 4.0 | retired |
| Astronomy (first edition) | 2016 | CC BY 4.0 | retired |

The live university books carry a non-commercial licence. Only the high school book and the retired editions carry CC BY. The books cover one level each: high school, algebra-based college, or calculus-based first-year university. They have end-of-chapter problems with answers to odd problems. They have no runnable code and no real data sets. They exist in English, with some community translations.

### The Feynman Lectures on Physics online

Caltech and The Feynman Lectures Website publish a free online edition of all three volumes in HTML with MathJax and SVG figures. Michael Gottlieb announced the complete online edition on 13 September 2013. The text is free to read but it is under copyright. It is not under an open licence (not confirmed in the site's own terms, because the site blocked automated fetches). The lectures cover the first two years of a Caltech degree. They have no exercises in the online edition and no code.

### LibreTexts Physics

The Physics library of LibreTexts (phys.libretexts.org) collects many open books, including remixes of OpenStax and of older open texts. The licence differs by book and by page; the bookshelf index shows many pages under CC BY-NC-SA. Pages offer PDF downloads. The quality and the notation change from book to book, because the books come from many authors.

### David Tong

David Tong (University of Cambridge) publishes lecture notes for about 22 courses, from Dynamics and Relativity to String Theory, as free PDF and HTML at davidtong.org. His textbooks page says the notes are "now all grown up and available as a series of books, published by Cambridge University Press". Volumes 1 to 4 are Classical Mechanics, Electromagnetism, Fluid Mechanics and Quantum Mechanics. No open licence statement was found on the site (not confirmed). The notes are at undergraduate and graduate level, with problem sheets for many courses. They have no code and no data.

### MIT OpenCourseWare

MIT OpenCourseWare publishes physics courses (8.01 to 8.962 and others) with lecture notes, problem sets, exams and, for many courses, video. The licence is CC BY-NC-SA 4.0. A course is a set of materials for one semester, not a textbook; the notation and the depth change from course to course.

### Light and Matter

Benjamin Crowell (Fullerton College) writes the Light and Matter books: Light and Matter, Simple Nature, Conceptual Physics, Special Relativity, General Relativity and others. The site states "Web site and books (c) 1998-2019 Benjamin Crowell, CC-BY-SA". These are among the few physics books under a licence that permits commercial reuse and requires share-alike. The books cover introductory physics and relativity.

### Motion Mountain

Christoph Schiller writes Motion Mountain, five free PDF volumes with over 2000 pages in the 2021 edition:

1. Fall, Flow and Heat
2. Relativity and Cosmology
3. Light, Charges and Brains
4. The Quantum of Change
5. Motion Inside Matter: Pleasure, Technology and Stars

The site calls it "an open textbook and a free textbook at the same time". The exact licence is not confirmed. The text is a single author's tour of physics with many puzzles. It is not tied to a curriculum and has no code.

### The Theoretical Minimum

The Theoretical Minimum is a series of Stanford Continuing Studies courses by Leonard Susskind, with video on YouTube and companion books from Basic Books. The site states "All Rights Reserved". It is free to watch but not open.

### Similar projects

- Open Source Physics (compadre.org/osp) publishes simulations and the Tracker video analysis tool. It received NSF support (DUE-0442581) and won the APS Excellence in Physics Education Award in November 2019.
- PhET Interactive Simulations (University of Colorado Boulder) publishes free simulations. The PhET build tools on GitHub use the MIT licence. The licence of the simulations themselves is not confirmed, because the licensing page loads its text by script.
- "Physics Libre" could not be identified as a distinct project. The physicslibre domains did not resolve.

### Vietnamese resources

- The GDPT 2018 programme has three textbook series for Khoa học tự nhiên and Vật lí: Cánh Diều, Kết nối tri thức với cuộc sống, and Chân trời sáng tạo. The textbooks are sold, not openly licensed.
- Decision 3588/QĐ-BGDĐT of 26 December 2025 chose "Kết nối tri thức với cuộc sống" (Vietnam Education Publishing House) as the single national textbook set from school year 2026 to 2027. The stated goal is free textbooks for all pupils by 2030.
- Thư Viện Vật Lý (thuvienvatly.com) holds more than 60 thousand documents. Most are lesson plans, worksheets and exam papers uploaded by teachers. The quality is not reviewed and there is no common licence.
- No open Vietnamese physics series for university level was found.

### The gap

The table summarizes the open texts above.

| Resource | Levels | Licence | Real data | Runnable code | Languages |
| --- | --- | --- | --- | --- | --- |
| OpenStax | high school, first year | CC BY-NC-SA 4.0 (CC BY for the high school book) | no | no | English |
| Feynman Lectures | first and second year | copyright | no | no | English (print translations exist) |
| LibreTexts | many | mixed, mostly CC BY-NC-SA | rarely | rarely | English |
| Tong | undergraduate, graduate | no open licence found | no | no | English |
| MIT OCW | undergraduate, graduate | CC BY-NC-SA 4.0 | some courses | some courses | English |
| Light and Matter | introductory, relativity | CC BY-SA | no | no | English |
| Motion Mountain | broad survey | not confirmed | no | no | English (some translations) |
| Theoretical Minimum | introductory theory | all rights reserved | no | no | English |
| Vietnamese GDPT books | grades 1 to 12 | commercial | no | no | Vietnamese |

No single open series runs from elementary school to research level. No open series checks its numbers by machine, uses real published data in its exercises, ships runnable code with each chapter, and appears in two languages. Each resource covers one or two levels, and the notation changes when the reader moves from one resource to the next. A self-learner who studies alone has no teacher to bridge those changes. Physics 3.0 fills that gap.

### Sources

- https://openstax.org/apps/cms/api/v2/pages/?type=books.Book
- https://openstax.org/details/books/university-physics-volume-1
- https://openstax.org/details/books/college-physics-2e
- https://openstax.org/details/books/physics
- https://en.wikipedia.org/wiki/The_Feynman_Lectures_on_Physics
- https://www.feynmanlectures.caltech.edu/
- https://phys.libretexts.org/
- https://www.davidtong.org/teaching/
- https://www.davidtong.org/textbooks/
- https://ocw.mit.edu/pages/privacy-and-terms-of-use/
- https://www.lightandmatter.com/
- https://open.umn.edu/opentextbooks/textbooks/light-and-matter
- https://www.motionmountain.net/
- https://theoreticalminimum.com/
- https://www.compadre.org/osp/
- https://phet.colorado.edu/
- https://github.com/phetsims/chipper
- https://thuvienvatly.com/
- https://baochinhphu.vn/ket-noi-tri-thuc-voi-cuoc-song-la-sach-giao-khoa-thong-nhat-toan-quoc-tu-nam-hoc-20262027-10225122622052997.htm

### Not confirmed in this section

- The reuse terms of the Feynman Lectures website.
- Any licence for David Tong's notes.
- The licence of Motion Mountain.
- The licence of the PhET simulations (CC BY 4.0 is the common report).
- The identity of "Physics Libre".

## 2. Curricula and standards

### NGSS (United States, school years K to 12)

The Next Generation Science Standards were released in final form in April 2013. Twenty-six lead states developed them with NSTA, AAAS, the National Research Council and Achieve, from the NRC "Framework for K-12 Science Education" (2012). The standards have three dimensions:

- Disciplinary Core Ideas, in four domains: Physical Sciences; Life Sciences; Earth and Space Sciences; Engineering, Technology and Applications of Science.
- Science and Engineering Practices: eight practices, for example "planning and carrying out investigations" and "using mathematics and computational thinking".
- Crosscutting Concepts, for example patterns, cause and effect, scale, energy and matter.

As of March 2023, 20 states and the District of Columbia had adopted the NGSS. Physics content appears under the Physical Sciences domain at every grade band.

### Vietnam: GDPT 2018

The general education programme (Chương trình giáo dục phổ thông 2018) was issued on 26 December 2018 by Thông tư 32/2018/TT-BGDĐT.

- Primary school: Tự nhiên và Xã hội (grades 1 to 3) and Khoa học (grades 4 to 5).
- Lower secondary school (grades 6 to 9): Khoa học tự nhiên is one compulsory integrated subject that covers physics, chemistry, biology and earth science.
- Upper secondary school (grades 10 to 12): Vật lí is an elective subject, with optional thematic modules (chuyên đề học tập). Thông tư 13/2022 (3 August 2022) removed the fixed elective groups.
- The school year has 35 teaching weeks.

The programme was rolled out one grade per stage:

| School year | Grades that started the new programme |
| --- | --- |
| 2020 to 2021 | 1 |
| 2021 to 2022 | 2, 6 |
| 2022 to 2023 | 3, 7, 10 |
| 2023 to 2024 | 4, 8, 11 |
| 2024 to 2025 | 5, 9, 12 |

The number of physics periods per year in grades 10 to 12 (commonly given as 70 periods plus 35 for the modules) is not confirmed.

### AP Physics (United States)

The College Board offers AP Physics 1, AP Physics 2, AP Physics C: Mechanics and AP Physics C: Electricity and Magnetism. In February 2024 the College Board announced revised courses for the 2025 exams. The revision moved fluids into AP Physics 1. The current AP Physics 1 units and exam weights are:

| Unit | Topic | Exam weight |
| --- | --- | --- |
| 1 | Kinematics | 10 to 15% |
| 2 | Force and Translational Dynamics | 18 to 23% |
| 3 | Work, Energy, and Power | 18 to 23% |
| 4 | Linear Momentum | 10 to 15% |
| 5 | Torque and Rotational Dynamics | 10 to 15% |
| 6 | Energy and Momentum of Rotating Systems | 5 to 8% |
| 7 | Oscillations | 5 to 8% |
| 8 | Fluids | 10 to 15% |

The course page also announces exam updates that take effect in May 2027.

### IB Diploma Programme Physics

The current IB Physics syllabus had first teaching in August 2023 and first examinations in May 2025. It has no split between core and options. It has five themes:

| Theme | Topics (HL only marked) |
| --- | --- |
| A. Space, time and motion | A1 Kinematics; A2 Forces and momentum; A3 Work, energy and power; A4 Rigid body mechanics (HL); A5 Galilean and special relativity (HL) |
| B. The particulate nature of matter | B1 Thermal energy transfers; B2 Greenhouse effect; B3 Gas laws; B4 Thermodynamics (HL); B5 Current and circuits |
| C. Wave behaviour | C1 Simple harmonic motion; C2 Wave model; C3 Wave phenomena; C4 Standing waves and resonance; C5 Doppler effect |
| D. Fields | D1 Gravitational fields; D2 Electric and magnetic fields; D3 Motion in electromagnetic fields; D4 Induction |
| E. Nuclear and quantum physics | E1 Structure of the atom; E2 Quantum physics; E3 Radioactive decay; E4 Fission; E5 Fusion and stars |

The recommended teaching time for IB Group 4 subjects is 150 hours at Standard Level and 240 hours at Higher Level. The new syllabus removed some older topics, for example quarks, capacitors, diodes and cosmology.

### A level (England)

The Department for Education published the "GCE AS and A level subject content for science" in 2015, which sets the common content for physics. Exam boards (AQA, OCR, Pearson Edexcel and others) write their own specifications from it. The specifications themselves were not fetched for this research.

### IPhO syllabus

The International Physics Olympiad publishes its statutes and syllabus at ipho-new.org. The current syllabus was accepted in 2011 in Bangkok. The statutes were amended in 2022 and 2023.

- The theoretical examination has 3 problems worth 30 marks in total. The experimental examination has 1 or 2 problems worth 20 marks, in 5 hours.
- Each examination text has fewer than 12000 characters. SI units are used.
- The syllabus sections are: General; Mechanics (kinematics, statics, dynamics, celestial mechanics, hydrodynamics); Electromagnetic fields (including Maxwell's equations in integral form and circuits); Oscillations and waves (including interference and optical devices); Relativity; Quantum physics (probability waves, structure of matter); Thermodynamics and statistical physics; Experimental skills (safety, measurement, accuracy, uncertainty analysis, data analysis); Mathematics.
- Medals: gold for the top 8%, silver for the top 25%, bronze for the top 50%, honourable mention for the top 67%.

The IPhO syllabus is a good upper bound for the high level of Physics 3.0, because it is international and it names experimental skills explicitly.

### The undergraduate degree

- The Institute of Physics accredits bachelor and integrated master physics degrees in the United Kingdom and Ireland. The content of its Degree Accreditation Framework is not confirmed, because iop.org blocked automated fetches.
- The Joint Task Force on Undergraduate Physics Programs (APS and AAPT) published "Phys21: Preparing Physics Students for 21st Century Careers". The year 2016 is not confirmed.
- The Effective Practices for Physics Programs (EP3) Guide of APS and AAPT published its first sections in January 2021 and was updated in October 2025.
- The AAPT "Recommendations for the Undergraduate Physics Laboratory Curriculum" (2014) is widely cited. Its page returned 404, so its content is not confirmed.
- The year-by-year core in `roadmap/levels.md` (mechanics, waves, electromagnetism, modern physics in year 1; quantum mechanics, thermal physics and relativity in year 2; and so on) follows the common pattern of these degrees.

### Sources

- https://en.wikipedia.org/wiki/Next_Generation_Science_Standards
- https://www.nextgenscience.org/
- https://vi.wikipedia.org/wiki/Chương_trình_giáo_dục_phổ_thông_2018
- https://data.moet.gov.vn/index.php/s/LETzPhj5sGGnDii
- https://apcentral.collegeboard.org/courses/ap-physics-1
- https://en.wikipedia.org/wiki/AP_Physics_1
- https://en.wikipedia.org/wiki/IB_Group_4_subjects
- https://www.gov.uk/government/publications/gce-as-and-a-level-for-science
- https://www.ipho-new.org/statutes-syllabus/
- https://en.wikipedia.org/wiki/Institute_of_Physics
- https://www.compadre.org/jtupp/report.cfm
- https://ep3guide.org/

### Not confirmed in this section

- The physics periods per year in GDPT 2018 grades 10 to 12.
- The content of the IOP Degree Accreditation Framework.
- The publication year of Phys21.
- The content of the AAPT 2014 laboratory recommendations.
- The A level specifications of the exam boards (not fetched).

## 3. Physics education research findings

The citations below were checked against the Crossref record of each DOI (authors, title, journal, volume, pages, year). The numbers quoted from Hake 1998 and Freeman et al. 2014 come from the abstracts in the Crossref records. The other summaries state the standard reading of each paper; the full texts were not reread for this research.

### Misconceptions and concept inventories

- Halloun and Hestenes (1985) showed that students enter college physics with stable, common-sense beliefs about motion, and that traditional instruction changes those beliefs very little. American Journal of Physics 53, 1043 to 1055.
- Hestenes, Wells and Swackhamer (1992) published the Force Concept Inventory (FCI), a multiple-choice test of Newtonian concepts whose wrong answers match common misconceptions. The Physics Teacher 30, 141 to 158.
- Thornton and Sokoloff (1998) published the Force and Motion Conceptual Evaluation (FMCE). American Journal of Physics 66, 338 to 352.
- Maloney, O'Kuma, Hieggelke and Van Heuvelen (2001) published the Conceptual Survey of Electricity and Magnetism (CSEM). American Journal of Physics 69, S12 to S23.
- McDermott (1991), in her Millikan Lecture, described the gap between what is taught and what is learned, and the method of research-based curriculum design. American Journal of Physics 59, 301 to 315.

### Interactive engagement and active learning

- Hake (1998) surveyed 62 introductory courses with 6542 students. Fourteen traditional courses reached an average normalized gain of 0.23 ± 0.04. Forty-eight interactive-engagement courses reached 0.48 ± 0.14. American Journal of Physics 66, 64 to 74.
- Crouch and Mazur (2001) reported ten years of Peer Instruction at Harvard, with improved conceptual and quantitative results. American Journal of Physics 69, 970 to 977.
- Deslauriers, Schelew and Wieman (2011) compared one week of deliberate-practice instruction with a lecture section in a large physics class; the test scores of the active section were much higher. Science 332, 862 to 864.
- Freeman and six co-authors (2014) did a meta-analysis of STEM courses. Under traditional lecturing, failure rates were 55% higher than under active learning, and examination scores in active courses would raise average grades by about half a letter. PNAS 111, 8410 to 8415.
- Von Korff and eight co-authors (2016) analysed FCI and FMCE data published from 1995 to 2014 and confirmed that interactive engagement gives higher gains in many settings. American Journal of Physics 84, 969 to 974.
- Deslauriers, McCarty, Miller, Callaghan and Kestin (2019) showed that students in active classes learned more but felt that they had learned less. PNAS 116, 19251 to 19257. This result matters for a self-learner: effort that feels hard is often effort that works.

### Laboratories

- Holmes, Wieman and Bonn (2015) taught students to compare data with models and to act on the comparison, by repeated cycles of measurement and decision. The students kept the skill a year later. PNAS 112, 11199 to 11204.
- Wieman and Holmes (2015) found that a traditional introductory lab that aimed to reinforce lecture content added no measurable learning of that content. American Journal of Physics 83, 972 to 978.
- Holmes and Wieman (2018), "Introductory physics labs: We can do better", argue that labs should teach experimental skills, not confirm known results. Physics Today 71(1), 38 to 45.

### Attitudes and expectations

- Redish, Saul and Steinberg (1998) published the Maryland Physics Expectations survey (MPEX). American Journal of Physics 66, 212 to 224.
- Adams and five co-authors (2006) published the Colorado Learning Attitudes about Science Survey (CLASS). Physical Review Special Topics, Physics Education Research 2, 010101.

### Cognitive science results that apply to a self-learner

- Chi, Feltovich and Glaser (1981): experts sort physics problems by deep principle; novices sort them by surface features. Cognitive Science 5, 121 to 152.
- Chi, Bassok, Lewis, Reimann and Glaser (1989): students who explain worked examples to themselves learn more from them. Cognitive Science 13, 145 to 182.
- Sweller and Cooper (1985): worked examples can replace part of problem solving for novices. Cognition and Instruction 2, 59 to 89.
- Kalyuga, Ayres, Chandler and Sweller (2003): the expertise reversal effect. Help that serves a novice can hinder an advanced learner. Educational Psychologist 38, 23 to 31.
- Kirschner, Sweller and Clark (2006): minimal guidance does not work well for novices. Educational Psychologist 41, 75 to 86.
- Roediger and Karpicke (2006): retrieval practice (testing) gives better long-term retention than restudy. Psychological Science 17, 249 to 255.
- Dunlosky, Rawson, Marsh, Nathan and Willingham (2013) rated ten study techniques. Practice testing and distributed practice rated high utility; highlighting and rereading rated low. Psychological Science in the Public Interest 14, 4 to 58.

### What this means for Physics 3.0

- Each chapter starts from the common wrong idea and lets the reader test it, because misconceptions survive passive reading.
- Each chapter asks the reader to predict before it explains, and to answer questions without looking back, because retrieval and engagement give the gains above.
- Worked examples come first at lower levels and fade at higher levels, because of the expertise reversal effect.
- Experiments teach the comparison of data with a model and the decision that follows, not the confirmation of a known value.
- Concept inventories such as the FCI are not open for publication. A volume can cite them but must not reprint their items.

### Sources

- https://doi.org/10.1119/1.14030
- https://doi.org/10.1119/1.2343497
- https://doi.org/10.1119/1.18863
- https://doi.org/10.1119/1.1371296
- https://doi.org/10.1119/1.16539
- https://doi.org/10.1119/1.18809
- https://doi.org/10.1119/1.1374249
- https://doi.org/10.1126/science.1201783
- https://doi.org/10.1073/pnas.1319030111
- https://doi.org/10.1119/1.4964354
- https://doi.org/10.1073/pnas.1821936116
- https://doi.org/10.1073/pnas.1505329112
- https://doi.org/10.1119/1.4931717
- https://doi.org/10.1063/PT.3.3816
- https://doi.org/10.1119/1.18847
- https://doi.org/10.1103/PhysRevSTPER.2.010101
- https://doi.org/10.1207/s15516709cog0502_2
- https://doi.org/10.1207/s15516709cog1302_1
- https://doi.org/10.1207/s1532690xci0201_3
- https://doi.org/10.1207/S15326985EP3801_4
- https://doi.org/10.1207/s15326985ep4102_1
- https://doi.org/10.1111/j.1467-9280.2006.01693.x
- https://doi.org/10.1177/1529100612453266
- https://api.crossref.org/works/ (record of each DOI above)

### Not confirmed in this section

- The summaries of papers other than Hake 1998, Freeman et al. 2014 and Von Korff et al. 2016 come from the standard reading of each paper, not from a reread of the full text.
- The statement that the FCI items must not be reprinted reflects the usual terms of the authors; the current terms were not fetched.

## 4. Physics in Lean and formal methods

### Physlib

Physlib (formerly PhysLean) is the main Lean 4 library for physics. Joseph Tooby-Smith started it in 2024 as HepLean, for high energy physics. The paper "HepLean: Digitalising high energy physics" appeared in Computer Physics Communications 308 (2025) 109457 (arXiv:2405.08863). The project was renamed PhysLean by May 2025. It merged with Lean-QuantumInfo and was renamed Physlib. The repository is now github.com/leanprover-community/physlib, with the website physlib.io. The commit "refactor: Rename PhysLean to Physlib in code (#1020)" is dated 6 April 2026.

Facts from the repository on 17 December 2026:

- Licence: Apache 2.0.
- About 975 stars. Last push 16 December 2026.
- `lean-toolchain` is `leanprover/lean4:v4.36.0`. The Mathlib dependency is at v4.36.0.
- Maintainers: Léo Lessa, Alex Meiburg, Daniel Morrison, Zhi-Kai Pong, Rodolfo Soldati, Joseph Tooby-Smith, Winston Yin.
- Three top-level folders, 1850 `.lean` files in total:
  - `Physlib/`: the core, with a high review standard.
  - `PhyslibAlpha/`: a lighter review standard, for large contributions written by people or by AI.
  - `QuantumInfo/`: channels, entropy, states, measurements, capacity, classical information and resource theory.

The areas under `Physlib/`, with file counts:

| Area | Files | Contents |
| --- | --- | --- |
| ClassicalMechanics | 66 | Harmonic and damped oscillator, pendulum, Lagrangian and Hamiltonian mechanics, rigid body, orbital mechanics, wave equation |
| Electromagnetism | 36 | Maxwell's equations in distributional and 3D forms |
| QuantumMechanics | 78 | Hydrogen, harmonic oscillator, infinite square well, Pöschl-Teller, qubit, rectangular barrier, blackbody |
| Relativity | 115 | Lorentz group, SL(2,C), Pauli matrices, tensors, special and general relativity |
| Particles | 75 | Standard Model, beyond the Standard Model, flavour physics, neutrino physics, supersymmetry |
| QFT | 76 | Anomaly cancellation, perturbation theory (Wick's theorem), QED, Euclidean QFT |
| StatisticalMechanics | 8 | Canonical and microcanonical ensembles |
| Thermodynamics | 4 | Ideal gas, temperature |
| CondensedMatter | 16 | Band theory, crystals, lattice models, tight-binding chain, topology |
| Optics | 4 | Polarization |
| Cosmology | 15 | FLRW spacetimes |
| FluidDynamics | 17 | Euler equations |
| StringTheory | 13 | F-theory |
| ClassicalFieldTheory | 5 | |
| LatticeQFT | 1 | |
| SpaceAndTime | 64 | |
| Units | 25 | Dimensions, a bridge to the ISQ, SI unit choices, `WithDim` for quantities with a dimension |
| Mathematics | 92 | Supporting mathematics |
| ProbabilisticTheory | 54 | |
| Meta | 17 | |

### Other Lean work

- Lean-QuantumInfo: Meiburg, Lessa and Soldati, "A Formalization of the Generalized Quantum Stein's Lemma in Lean", arXiv:2510.08672 (October 2025). A later paper, arXiv:2607.05492, formalized the data processing inequality and closed the remaining gap. This code now lives in `QuantumInfo/` of Physlib.
- Dimensional analysis: "Formalizing dimensional analysis using the Lean theorem prover", arXiv:2509.13142 (September 2025). It models a dimension as a map from base dimensions to exponents, which forms an abelian group. It proves the Buckingham Pi theorem and works a Lennard-Jones example.
- SciLean (Tomáš Skřivan) is a Lean 4 library for scientific computing, with automatic differentiation and arrays. It is a computing tool more than a proof library.

### Other proof assistants

- Isabelle: Foster and Wolff, "A Sound Type System for Physical Quantities, Units, and Measurements", Archive of Formal Proofs, 20 October 2020. A companion paper (arXiv:2302.07629) covers 7 base units, 32 derived and accepted units, and 24 prefixes.
- Isabelle: Stannett and Németi, "Using Isabelle/HOL to Verify First-Order Relativity Theory", Journal of Automated Reasoning 52(4), 361 to 378 (2014). It proves that no inertial observer moves faster than light, from first-order axioms.
- Isabelle: Schutz's axioms for Minkowski spacetime, arXiv:2108.10868.
- Coq: Boldo, Clément, Filliâtre, Mayero, Melquiond and Weis, "Wave Equation Numerical Resolution: A Comprehensive Mechanized Proof of a C Program", Journal of Automated Reasoning 50(4) (2013). It proves a C program that solves the one-dimensional wave equation, including the floating-point error.

### What a handbook can realistically check

- Units and dimensions of every displayed formula. Physlib `Units` and the dimensional analysis work above give the types. This check suits every level from high school up.
- The algebra and calculus steps of a derivation, when the objects are real or complex numbers, vectors, matrices or smooth functions. Mathlib supplies the tools.
- Statements about the standard textbook models that Physlib already defines: oscillators, the pendulum, hydrogen, the square well, Maxwell's equations, Lorentz transformations, ideal gases, the canonical ensemble.
- Arithmetic of the worked numbers, by a build step outside Lean, as `roadmap/levels.md` already requires for the lower levels.

What a handbook cannot check in Lean in 2026:

- That a model fits the world. Experiment decides that, so the experiments and the data analyses carry this part.
- Most approximations ("for small angles", "far from the source") unless the volume states a precise limit or bound.
- Large parts of field theory, turbulence and condensed matter beyond the definitions in Physlib.

A Lean box in a volume must therefore say what it proves and what it assumes. When no proof is possible, the volume gives a written reason, as `roadmap/levels.md` states for the research level.

### Sources

- https://github.com/leanprover-community/physlib
- https://physlib.io/
- https://arxiv.org/abs/2405.08863
- https://arxiv.org/abs/2505.07939
- https://arxiv.org/abs/2510.08672
- https://arxiv.org/abs/2607.05492
- https://arxiv.org/abs/2509.13142
- https://github.com/lecopivo/SciLean
- https://lecopivo.github.io/scientific-computing-lean/
- https://www.isa-afp.org/entries/Physical_Quantities.html
- https://arxiv.org/abs/2302.07629
- https://doi.org/10.1007/s10817-013-9292-7
- https://arxiv.org/abs/1211.6468
- https://arxiv.org/abs/2108.10868
- https://doi.org/10.1007/s10817-012-9255-4
- https://arxiv.org/abs/1112.1795

### Not confirmed in this section

- The exact month of the rename from HepLean to PhysLean (only "by May 2025" is confirmed).

## 5. Data and constants

### CODATA and the fundamental constants

- The CODATA 2022 values went online on 8 May 2024. The paper is Mohr, Newell, Taylor and Tiesinga, "CODATA recommended values of the fundamental physical constants: 2022", Reviews of Modern Physics 97, 025002 (2025), arXiv:2409.03787.
- The 2022 adjustment used data available by 31 December 2022, with 133 input data and 79 adjusted constants.
- Examples: the inverse fine-structure constant is 137.035 999 177(21). The Newtonian constant of gravitation is 6.674 30(15) x 10^-11 m^3 kg^-1 s^-2, unchanged from 2018.
- The next adjustment is CODATA 2026. Its closing date for data is 31 December 2026. The CODATA Task Group on Fundamental Constants met at the BIPM in September 2026. Results are expected in early 2027. A volume printed in 2027 or later must state which CODATA set it uses.
- NIST publishes the values at physics.nist.gov/cuu/Constants. NIST data made by its employees is not under copyright in the United States. NIST Standard Reference Data (SRD) is under a copyright held by the Secretary of Commerce, but NIST grants a royalty-free worldwide right to copy, modify and distribute it, with an acknowledgement of NIST as the source.

### The SI

- Since 20 May 2019 the SI defines its units by fixed values of seven constants, including the Planck constant h, the elementary charge e, the Boltzmann constant k and the Avogadro constant N_A. The BIPM SI Brochure (9th edition) is the reference.
- The 28th General Conference on Weights and Measures (CGPM) met in Versailles in October 2026. The statement of the CCTF president, Noël Dimarcq, of 15 October 2026 reports three resolutions on time:
  - Resolution 4, "On the future definition of the second", aims at a new definition at the 29th CGPM in 2030. The two options are a single optical transition or a weighted geometric mean of several transitions. Optical frequency standards now have systematic uncertainties about two orders of magnitude below caesium fountains, but two mandatory criteria are still far from met, for example the contribution of optical standards to TAI.
  - Resolution 5: UTC becomes continuous, with no more leap seconds, from 20 May 2027. The long-term limit on UTC minus UT1 is 1 hour.
  - Resolution 6: an international lunar reference time scale, traceable to UTC.
- The CCTF roadmap to the redefinition of the second appeared in Metrologia in 2024 (doi 10.1088/1681-7575/ad17d2).

### Particle Data Group

- The 2024 Review of Particle Physics is S. Navas et al., Physical Review D 110, 030001 (2024).
- The 2026 Review is F. Takahashi et al. (Particle Data Group), International Journal of Modern Physics A 41, 2630011 (2026), DOI 10.1142/S0217751X26300115, published 5 August 2026, 2532 pages. It covers results to January 2026, with 3200 new measurements from 903 papers and 118 reviews, including a new review of the muon g-2.
- PDG offers its data through a web interface and an API.

### NIST physical reference data

NIST publishes the Physical Reference Data collection, which includes the Atomic Spectra Database, XCOM (photon cross sections) and ESTAR, PSTAR and ASTAR (stopping powers). The licence terms above apply. The PhysRefData index page blocked automated fetches, so the current list is not confirmed.

### Open data portals

| Portal | What it holds | Licence | Status |
| --- | --- | --- | --- |
| GWOSC (gwosc.org) | LIGO, Virgo and KAGRA strain data and event catalogues | CC BY 4.0 | confirmed; the O4b and O4c data are released |
| NASA Exoplanet Archive | Confirmed exoplanets and their parameters | public, NASA terms | confirmed; 6477 planets on 17 December 2026 (TAP query) |
| Gaia archive (ESA) | Astrometry and photometry of about 2 billion stars | ESA terms | Data Release 4 published 2 December 2026 |
| Euclid (ESA) | Survey images and catalogues | ESA terms | Q1 released 19 March 2025 (63.1 square degrees); Q2 on 24 June 2026; DR1 planned for October 2026 (not confirmed as released) |
| Vera C. Rubin Observatory | LSST images and alerts | Rubin data rights | First Look images 23 June 2025; full survey operations began 30 June 2026 |
| CERN Open Data (opendata.cern.ch) | Collision data and software of LHC experiments | CC0 (not confirmed) | site timed out during research |
| DESI (data.desi.lbl.gov) | Spectra of galaxies and quasars | not confirmed | DR1 released in March 2025 (not confirmed) |
| Planck Legacy Archive (ESA) | CMB maps | ESA terms | not fetched |
| Materials Project | Computed properties of materials | CC BY 4.0 (not confirmed) | site blocked automated fetches |
| USGS earthquake catalogue | Earthquakes | US public domain (not confirmed) | not fetched |
| Copernicus Climate Data Store | ERA5 reanalysis and climate data | Copernicus licence (not confirmed) | ERA5 is online |

The Rubin camera LSSTCam has 3200 megapixels and sits on an 8.4 m telescope.

### Sources

- https://physics.nist.gov/cuu/Constants/
- https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf
- https://arxiv.org/abs/2409.03787
- https://codata.org/initiatives/data-science-and-stewardship/fundamental-physical-constants/
- https://pml.nist.gov/cuu/Constants/
- https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications
- https://www.bipm.org/en/publications/si-brochure
- https://www.bipm.org/documents/d/guest/statement-cctf-president-cgpm-2026
- https://doi.org/10.1088/1681-7575/ad17d2
- https://pdg.lbl.gov/2026/
- https://pdg.lbl.gov/2026/html/about_pdg.html
- https://doi.org/10.1142/S0217751X26300115
- https://physics.nist.gov/PhysRefData/
- https://gwosc.org/
- https://exoplanetarchive.ipac.caltech.edu/
- https://www.cosmos.esa.int/web/gaia/data-release-4
- https://en.wikipedia.org/wiki/Gaia_(spacecraft)
- https://euclid.caltech.edu/page/euclid-q1-data-release
- https://rubinobservatory.org/news/rubin-first-look
- https://en.wikipedia.org/wiki/Vera_C._Rubin_Observatory
- https://opendata.cern.ch/
- https://data.desi.lbl.gov/
- https://next-gen.materialsproject.org/
- https://earthquake.usgs.gov/
- https://cds.climate.copernicus.eu/

### Not confirmed in this section

- The licences of CERN Open Data, DESI, Materials Project, the USGS catalogue and ERA5.
- The release of Euclid DR1 in October 2026.
- The current list of NIST Physical Reference Data databases.

## 6. Tools

### Go numerics and plotting

| Tool | Licence | Latest release | Use in Physics 3.0 |
| --- | --- | --- | --- |
| Gonum (gonum.org/v1/gonum) | BSD 3-Clause | v0.17.0, 10 January 2026 | Matrices (`mat`), statistics (`stat`), optimization (`optimize`), quadrature (`integrate`, `integrate/quad`), numerical derivatives (`diff/fd`), FFT (`dsp/fourier`), interpolation (`interp`), 3D vectors (`spatial/r3`), special functions (`mathext`), units with dimensions (`unit`) |
| Gonum plot (gonum.org/v1/plot) | BSD 3-Clause | v0.16.0, 27 March 2025 | Plots to PNG, SVG, PDF, EPS and TeX through the `vgimg`, `vgsvg`, `vgpdf`, `vgeps` and `vgtex` backends |
| go-hep (go-hep.org/x/hep) | BSD 3-Clause | v0.37.0, 20 May 2025 | Histograms, fits, ROOT file reading, HEP data formats |
| TinyGo | see repository | v0.45.0, 1 December 2026 | Go on microcontrollers, including some ESP32 and Arduino boards |

Gonum releases every six months, aligned with Go releases. Gonum has no general ODE solver package (the top-level packages are blas, cmplxs, diff, dsp, floats, graph, integrate, interp, lapack, mat, mathext, num, optimize, spatial, stat and unit). A volume that integrates equations of motion writes its own Runge-Kutta or symplectic integrator. That suits the teaching aim, because the reader sees the integrator.

### Phone and microcontroller experiments

| Tool | Licence | Latest release | Notes |
| --- | --- | --- | --- |
| phyphox (Android and iOS) | GPL 3.0 | v1.3.0, 3 December 2026 | Made at the 2nd Institute of Physics, RWTH Aachen University (Sebastian Staacks). Uses the phone's sensors for physics experiments. Free on Google Play, F-Droid and the App Store. "phyphox" is a registered trademark of RWTH Aachen. |
| Arduino CLI | GPL 3.0 | v1.6.0, 10 November 2026 | Command-line build and upload for Arduino boards |
| ESP-IDF (Espressif) | Apache 2.0 | v6.1.1, 16 November 2026 | Official framework for ESP32 chips |

A phone gives an accelerometer, a gyroscope, a magnetometer, a microphone and often a barometer and a light sensor, so a reader with a phone has a small laboratory. A microcontroller adds timing, external sensors and actuators at low cost.

### Sources

- https://github.com/gonum/gonum
- https://pkg.go.dev/gonum.org/v1/gonum
- https://github.com/gonum/plot
- https://github.com/go-hep/hep
- https://github.com/tinygo-org/tinygo
- https://phyphox.org/
- https://github.com/phyphox/phyphox-android
- https://github.com/phyphox/phyphox-ios
- https://github.com/arduino/arduino-cli
- https://github.com/espressif/esp-idf

### Not confirmed in this section

- The list of sensors that phyphox supports on each phone model (it depends on the phone).
- Prices of microcontroller boards.

## 7. The state of physics in December 2026

This section lists confirmed results only. Each item gives the main number and the paper.

### Nobel Prizes in Physics, 2020 to 2026

| Year | Laureates | Citation in short |
| --- | --- | --- |
| 2020 | Roger Penrose; Reinhard Genzel and Andrea Ghez | Black hole formation in general relativity; a supermassive compact object at the centre of the Milky Way |
| 2021 | Syukuro Manabe and Klaus Hasselmann; Giorgio Parisi | Physical modelling of Earth's climate; disorder and fluctuations in physical systems |
| 2022 | Alain Aspect, John Clauser and Anton Zeilinger | Experiments with entangled photons, violation of Bell inequalities, quantum information science |
| 2023 | Pierre Agostini, Ferenc Krausz and Anne L'Huillier | Attosecond pulses of light for the study of electron dynamics |
| 2024 | John Hopfield and Geoffrey Hinton | Foundational discoveries that enable machine learning with artificial neural networks |
| 2025 | John Clarke, Michel Devoret and John Martinis | "for the discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit" |
| 2026 | Francis Halzen | "for decisive contributions to the IceCube Neutrino Observatory and the discovery of high-energy neutrinos of astrophysical origin" |

The 2025 prize was announced on 7 October 2025. The work was done at Berkeley in 1984 and 1985 with Josephson junction circuits. The 2026 prize was announced on 6 October 2026. Halzen (University of Wisconsin-Madison) is the principal investigator of IceCube, which has operated at the South Pole since 2010. He is the first sole laureate in physics since Georges Charpak in 1992.

### Particle physics

- Muon g-2. The Fermilab experiment announced its final result on 3 June 2025, with a precision of 127 parts per billion: a_mu = 116 592 070.5(14.8) x 10^-11. The world average is 116 592 071.5(14.5) x 10^-11 (124 ppb). Physical Review Letters 135, 101802 (2025), arXiv:2506.03069. The Muon g-2 Theory Initiative White Paper of 2025 (arXiv:2505.21476) uses lattice QCD for the hadronic vacuum polarization and gives 116 592 033(62) x 10^-11. The difference between experiment and theory is now about 0.6 standard deviations. With the data-driven prediction of the 2020 White Paper, the difference had grown to about 5 standard deviations by 2023. The 2026 Breakthrough Prize in Fundamental Physics went to the Muon g-2 collaborations.
- CP violation in baryons. LHCb made the first observation of CP violation in baryon decays, in decays of the Lambda_b, at 5.2 standard deviations. Nature 643, 1223 (2025).
- W boson mass. CMS measured 80 360.2 ± 9.9 MeV (arXiv:2412.13872). CDF had reported 80 433.5 ± 9.4 MeV in 2022. The Standard Model prediction is about 80 353 ± 6 MeV. The CMS value agrees with the Standard Model, and the CDF value stays in tension with all other measurements.
- Neutrino mass. KATRIN set an upper limit of 0.45 eV (90% confidence) on the effective electron antineutrino mass. Science 388, 180 (2025).
- JUNO. The Jiangmen Underground Neutrino Observatory published first results on 19 November 2025 (arXiv:2511.14593) after 59 days of data: sin^2(theta_12) = 0.3092 ± 0.0087 and Delta m^2_21 = (7.50 ± 0.12) x 10^-5 eV^2.
- Proton radius. In 2026 a group at Colorado State University (Dylan Yost) measured a proton charge radius of about 0.84 fm from 2S to nS transitions in atomic hydrogen (Bullis and co-authors, Physical Review Letters 136, 123001 (2026), DOI 10.1103/lgl2-6cb8), with a parallel result from the Max Planck Institute of Quantum Optics. The result supports the small radius first found with muonic hydrogen.

### Astrophysics and cosmology

- Dark energy. DESI Data Release 2 (19 March 2025, arXiv:2503.14738) measured baryon acoustic oscillations. DESI with the CMB prefers an evolving dark energy model (w0waCDM) over a cosmological constant at 3.1 standard deviations. With supernova samples the preference is 2.8 (Pantheon+), 3.8 (Union3) or 4.2 (DES Y5) standard deviations. Under LambdaCDM, the sum of neutrino masses is below 0.064 eV.
- Gravitational waves. The fourth LIGO, Virgo and KAGRA observing run (O4) ran from 24 May 2023 to 18 November 2025. The catalogue GWTC-4.0 (26 August 2025) added 128 new candidates, for 218 in total. GWTC-5.0 (arXiv:2605.27225) covers the O4b segment. GW231123 is the most massive binary black hole merger seen so far, with a total mass of about 190 to 265 solar masses. GW250114 is the loudest signal so far (signal-to-noise ratio about 77) and confirmed Hawking's area theorem with high confidence.
- Gravitational-wave background. NANOGrav reported evidence for a nanohertz background in its 15-year data set on 28 June 2023, with Hellings-Downs correlations at about 3 to 4 standard deviations. Astrophysical Journal Letters 951, L8 (2023).
- Early galaxies. JWST spectroscopy confirmed JADES-GS-z14-0 at redshift 14.32 (14.18 from ALMA) in 2024, and MoM-z14 at redshift 14.44 in May 2025, about 280 million years after the Big Bang.
- Black hole imaging. The Event Horizon Telescope released the image of Sagittarius A* on 12 May 2022. Astrophysical Journal Letters 930, L12 to L17.
- High-energy neutrinos. IceCube detected astrophysical neutrinos from the galaxy NGC 1068 (2022) and from the Galactic plane (2023). This work led to the 2026 Nobel Prize (the details of the 2022 and 2023 papers come from the prize coverage, not from the papers).

### Quantum physics and atomic physics

- Quantum error correction. Google Quantum AI showed a surface-code logical qubit below threshold on the Willow processor. Increasing the code distance from 3 to 5 to 7 cut the logical error by a factor Lambda = 2.14 each time. The distance-7 code used 101 qubits and had 0.143% error per cycle, with a lifetime 2.4 times longer than the best physical qubit. Nature 638, 920 (2025), arXiv:2408.13687.
- Thorium-229 nuclear clock. Tiedau and co-authors excited the low-energy nuclear transition of thorium-229 with a laser: 2020.409(7) THz, or 148.3821(5) nm. Physical Review Letters 132, 182501 (2024). Zhang and co-authors measured its frequency against a strontium optical clock. Nature 633, 63 (2024).
- Macroscopic superposition. A 2026 experiment put sodium clusters of 5000 to 10000 atoms into a matter-wave superposition (from the Physics World top 10 of 2026).

### Condensed matter

- Fractional quantum anomalous Hall effect, without a magnetic field: in twisted MoTe2 (Cai and co-authors, Nature 622, 63 (2023)) and in rhombohedral pentalayer graphene (Lu and co-authors, Nature 626, 759 (2024)).
- Altermagnetism: Krempaský and co-authors observed the altermagnetic splitting of bands in MnTe. Nature 626, 517 (2024).
- Nickelate superconductors: La3Ni2O7 superconducts near 80 K under pressure (Nature 621, 493 (2023)). Thin films superconduct at ambient pressure with an onset near 40 K (Ko and co-authors, Nature 638, 935 (2025), and a (La,Pr)3Ni2O7 result in Nature 640, 641 (2025)).

### Plasma physics and fusion

- The National Ignition Facility reached ignition on 5 December 2022: 2.05 MJ of laser energy in, 3.15 MJ of fusion energy out. On 7 April 2025 it set a record of 8.6 MJ, a target gain of 4.13. NIF had reached ignition 12 times by 18 October 2026.

### Awards of the year

- The Physics World Breakthrough of the Year 2025 went to atomically thin metal sheets.
- The Physics World top 10 of 2026 (published 10 December 2026) includes the proton radius measurement, the nanoparticle superposition, thorium nuclear clocks, an exomoon candidate, a 45.5 T magnet with a high-temperature superconducting insert, an X(2370) glueball candidate from IHEP, fluid gears from NYU and multiplexed MRI. The overall winner is not confirmed.

### Open problems

- The Hubble tension. SH0ES gives H0 = 73.04 ± 1.04 km/s/Mpc from the distance ladder (Riess and co-authors 2022, arXiv:2112.04510). Planck with LambdaCDM gives 67.4 ± 0.5 km/s/Mpc (arXiv:1807.06209).
- The nature of dark energy, now sharper after DESI.
- The nature of dark matter. No direct detection so far.
- The absolute neutrino mass and the mass ordering. JUNO aims to measure the ordering.
- The matter and antimatter asymmetry of the universe.
- The strong CP problem.
- A quantum theory of gravity.
- The mechanism of high-temperature superconductivity in cuprates and nickelates.
- Turbulence, including the existence and smoothness of solutions of the Navier-Stokes equations (a Clay Millennium Problem).
- The measurement problem of quantum mechanics.

### Sources

- https://www.nobelprize.org/prizes/physics/2020/summary/
- https://www.nobelprize.org/prizes/physics/2021/summary/
- https://www.nobelprize.org/prizes/physics/2022/summary/
- https://www.nobelprize.org/prizes/physics/2023/summary/
- https://www.nobelprize.org/prizes/physics/2024/summary/
- https://www.nobelprize.org/prizes/physics/2025/popular-information/
- https://www.nobelprize.org/prizes/physics/2026/summary/
- https://www.scientificamerican.com/article/2026-nobel-prize-in-physics-awarded-to-francis-halzen-for-discovery-of-high-energy-neutrinos/
- https://arxiv.org/abs/2506.03069
- https://arxiv.org/abs/2505.21476
- https://breakthroughprize.org/News/98
- https://doi.org/10.1038/s41586-025-09119-3
- https://arxiv.org/abs/2412.13872
- https://doi.org/10.1126/science.adq9592
- https://arxiv.org/abs/2511.14593
- https://doi.org/10.1103/lgl2-6cb8
- https://arxiv.org/abs/2503.14738
- https://desi.lbl.gov/2025/03/19/desi-dr2-results-march-19-guide/
- https://www.ligo.caltech.edu/news/ligo20251118
- https://www.virgo-gw.eu/
- https://arxiv.org/abs/2605.27225
- https://doi.org/10.3847/2041-8213/acdac6
- https://phys.org/news/2025-05-farthest-galaxy-jwst-million-years.html
- https://doi.org/10.3847/2041-8213/ac6674
- https://arxiv.org/abs/2408.13687
- https://doi.org/10.1103/PhysRevLett.132.182501
- https://doi.org/10.1038/s41586-024-07839-6
- https://doi.org/10.1038/s41586-023-06289-w
- https://doi.org/10.1038/s41586-023-07010-7
- https://doi.org/10.1038/s41586-023-06907-7
- https://doi.org/10.1038/s41586-023-06408-7
- https://lmf.llnl.gov/science/achieving-fusion-ignition
- https://physicsworld.com/
- https://arxiv.org/abs/2112.04510
- https://arxiv.org/abs/1807.06209

### Not confirmed in this section

- The overall winner of the Physics World Breakthrough of the Year 2026.
- The 5 standard deviation figure for 2023 comes from the 2023 Fermilab announcement and was not refetched.
- The DOIs of the two 2025 nickelate film papers (not listed).
- The details of the IceCube NGC 1068 and Galactic plane results.

## 8. APS PhySH

PhySH (Physics Subject Headings) is the subject taxonomy of the American Physical Society. APS created it and started to use it in 2016, to classify papers in its journals and talks at its meetings.

- Licence: CC0 1.0. Anyone may reuse it without conditions.
- The source is published at github.com/physh-org/PhySH as SKOS in Turtle (`physh.ttl`). The latest release is v2.8.0 of 24 March 2026; the previous release is v2.7.0 of 18 December 2025.
- The file on the master branch holds 3891 concepts (`skos:Concept`). Each concept URI is a DOI under the prefix 10.29172.
- A concept has a preferred label, alternative labels, broader concepts (`skos:broader`), one or more facets (`inFacet`) and one or more disciplines (`inDiscipline`).

### Facets

The concepts sit in five top-level facets:

1. Research Areas
2. Physical Systems
3. Properties
4. Techniques, with the sub-facets Experimental Techniques, Theoretical Techniques, Computational Techniques, and Theoretical & Computational Techniques
5. Professional Topics

### Disciplines

PhySH has 18 discipline schemes, plus an "APS Taxonomy" overview scheme:

1. Accelerators & Beams
2. Atomic, Molecular & Optical
3. Condensed Matter, Materials & Applied Physics
4. Energy Science & Technology
5. Fluid Dynamics
6. General Physics
7. Gravitation, Cosmology & Astrophysics
8. Interdisciplinary Physics
9. Networks
10. Nonlinear Dynamics
11. Nuclear Physics
12. Particles & Fields
13. Physics Education Research
14. Physics of Living Systems
15. Plasma Physics
16. Polymers & Soft Matter
17. Quantum Information, Science & Technology
18. Statistical Physics & Thermodynamics

The labels above are the `dcterms:title` values of the 18 discipline schemes in `physh.ttl`, in alphabetical order, and they match the list in the Physics 3.0 brief exactly. School volumes use General Physics and Physics Education Research. The English Wikipedia article on PhySH still says 17 disciplines; it is out of date.

### How the taxonomy is organized

The taxonomy is a faceted graph, not a tree. A concept can sit in several disciplines (for example both Condensed Matter, Materials & Applied Physics and Statistical Physics & Thermodynamics) and has broader and narrower concepts within its facet. A Physics 3.0 volume can therefore carry a list of PhySH concept DOIs. The map in `roadmap/README.md` can use the disciplines as its top-level split and the facets as tags. Because the licence is CC0, the spec may copy labels and identifiers without attribution, but a citation of PhySH is good practice.

### Sources

- https://github.com/physh-org/PhySH
- https://github.com/physh-org/PhySH/releases
- https://physh.org/
- https://www.isko.org/cyclo/physh
- https://en.wikipedia.org/wiki/PhySH

### Not confirmed in this section

- None.

## Summary of unconfirmed claims

Web search reached its session limit during this research. The claims below could not be confirmed with a direct fetch and need a check before a volume relies on them:

- Section 1: the reuse terms of the Feynman Lectures website; any licence for David Tong's notes; the Motion Mountain licence; the PhET simulation licence; the identity of "Physics Libre".
- Section 2: the GDPT 2018 physics periods per year; the IOP accreditation framework content; the year of Phys21; the AAPT 2014 laboratory recommendations; the A level board specifications.
- Section 3: the summaries of most papers come from their standard reading, not a reread; the FCI reprint terms.
- Section 4: the exact month of the HepLean to PhysLean rename.
- Section 5: the licences of CERN Open Data, DESI, Materials Project, USGS and ERA5; the release of Euclid DR1; the current NIST Physical Reference Data list.
- Section 6: phone sensor coverage and board prices.
- Section 7: the Physics World 2026 winner; the 2023 muon g-2 tension figure; the DOIs of the 2025 nickelate film papers; the IceCube 2022 and 2023 details.
