# Open questions

This file lists the decisions that the author must still make, with a recommendation for each. A decision, once made, moves into 00-README.md as a decision P, or into the file it belongs to, and the question here gets the date and the answer.

| # | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| Q6 | Who reads second in phase 1 | The author; a physicist known to the author; reviewer agents then the author | A physicist for M1 and E1, because the pilot sets the bar | v0.5.0 |
| Q7 | The kits: does the project buy and test the maker kit and the optics kit? | Buy one of each and do every lab; describe the kits and trust the parts lists | Buy one of each (under $100 in total) and do every lab once before release | v0.6.0 |
| Q8 | Which PDG and CODATA editions to pin | CODATA 2022 and PDG 2026 now; move to CODATA 2026 when it is published | Pin CODATA 2022 and PDG 2026 now, and plan one change to CODATA 2026 in the release after its publication | v0.2.0 |
| Q9 | Contributions to Physlib | Offer each statement that fits Physlib upstream; keep all in physics3-lean | Offer upstream, with the author's approval for each pull request, because Physlib is the shared home of physics in Lean | v0.3.0 |
| Q10 | The school track: one book for each grade, or by topic | By topic (the plan now, S1 to S25); by grade, to match a national curriculum | By topic, with the curriculum maps of roadmap/S-school.md for each country, so that a teacher can follow a national order | Phase 2 |
| Q11 | The Vietnamese school terms | Follow the one national textbook set chosen for 2026 to 2027 (Decision 3588 of 26 December 2025, "Kết nối tri thức với cuộc sống"); follow the terms of the GDPT 2018 program only | Follow the national textbook set for school terms, and note the other terms in use in the glossary | Vietnamese of the S volumes |
| Q13 | The order of the pilot | M1 then E1 (the plan); M1 then Q1 | M1 then E1, as in roadmap/phases.md: E1 tests fields and the maker kit, which later volumes depend on | Phase 1 |
| Q14 | The pace target | Set now; set from the measured pace of the pilot | Set from the pilot; roadmap/phases.md gives a first guess | Phase 2 |

## Answered

| # | Question | Date | Answer |
| --- | --- | --- | --- |
| Q1 | The names of the repositories | 2026-12-17 | `physics3-handbook`, `physics3-lean`, `physics3-agent` and `physics3`, copied from the four repositories of Math 3.0 (decision P1) |
| Q2 | The domain of the website | 2026-12-17 | physics3.tamnd.com (decision P17) |
| Q3 | Approval of the Cloudflare setup | 2026-12-17 | Approved: the Worker `physics3` with the custom domain physics3.tamnd.com, deployed from the Mac with the credentials of `$HOME/data/.env` (46-site.md) |
| Q4 | The licences | 2026-12-17 | As Math 3.0, because the repositories are copies of those of Math 3.0: CC BY-NC-SA 4.0 for the text and the figures, MIT for the code (toolchain, figure programs, simulations, examples, site shell), Apache 2.0 for the Lean source. The data extracts keep the licence of their source (44-numbers-and-data.md). The author can still change it before v1.0.0 |
| Q5 | Physics Education Research had no graduate or research volume (roadmap/coverage.md) | 2026-12-17 | The recommendation is applied in the plan: F16 How People Learn Physics (graduate) and F17 Research in Physics Education (research) are on shelf F. The coverage check passes. The owner can still remove the two volumes and list the discipline as an exception in tools/catalogue.py |
| Q12 | Interactive simulations in the school volumes on the web | 2026-12-21 | WebAssembly from Go with the standard compiler, one bundle for each volume, loaded only when its figure comes near the screen; TinyGo only if the page weight target of 46-site.md fails (52-webassembly.md) |
