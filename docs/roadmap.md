# The roadmap file

`roadmap.yaml` at the root of the handbook is the catalogue of all volumes of Physics 3.0: their codes, titles, levels, budgets, prerequisites in Physics 3.0 and in Math 3.0, and disciplines. The toolchain reads it to check the prerequisites of each `volume.yaml` and the budgets, and the website reads it to show the map of the shelves.

## Where it comes from

The roadmap has two sources in `docs/plan/roadmap/`, and they must agree:

- The master catalogue: the `DATA` block of `tools/catalogue.py`, one line for each volume (code, title, level, year or grades, pages, prerequisites, Math 3.0 prerequisites).
- The shelf files (`S-school.md`, `F-foundations.md`, ..., `X-frontiers.md`). Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan of the volume in prose. The block adds the slug, the PhySH disciplines, the status and the state.

`tools/roadmap_export.py` reads the shelf files, checks them against the catalogue, and writes `roadmap.yaml`. It also writes the `volumes` and `slugs` of `content/series.yaml`, in the same order, and keeps the title, the author and the licence of that file. Do not edit `roadmap.yaml` or the volumes of `content/series.yaml` by hand. Change the catalogue and the shelf file, then export again:

```sh
uv run --with pyyaml python tools/roadmap_export.py export
```

Then check that the file is current and the graph is sound:

```sh
uv run --with pyyaml python tools/roadmap_export.py check
```

Both commands read `docs/plan/roadmap/` by default; give another folder as an argument. `check` fails on these faults:

- a block with a missing field, an unknown level, status or PhySH discipline, or a bad slug, state or Math 3.0 code;
- a code given twice, or a code, shelf or title that differs from its heading;
- a block that differs from the catalogue in its title, slug, level, year, grades, pages, prerequisites or Math 3.0 prerequisites;
- a prerequisite that does not exist or that has a higher level (or, inside the undergraduate level, a later year);
- a cycle;
- a graduate or research volume past `planned` without `state: YYYY-MM`;
- a `roadmap.yaml` or a `content/series.yaml` that differs from the export.

The other checks of the plan run from `docs/plan/roadmap/`:

```sh
python3 tools/catalogue.py check      # codes, levels, cycles, redundant prerequisites, Math 3.0 codes
python3 tools/catalogue.py coverage   # each PhySH discipline has a graduate and a research volume
python3 tools/regen.py --check        # the generated tables of the plan are current
```

`catalogue.py check` checks the Math 3.0 codes against the `roadmap.yaml` of math3-handbook that the variable `MATH3_ROADMAP` names. `scripts/ci.sh` fetches that file at the commit that `EDITION` pins (`math3_commit`). `phb roadmap check` in tamnd/physics3-agent replaces these scripts in milestone v0.2.0.

A change to the map is one pull request that changes the catalogue, the shelf file, the generated tables and `roadmap.yaml` together.

## The fields

The file has three keys: `shelves` (the letter and the name of each shelf, in shelf order), `levels` (the six levels, in order) and `volumes` (one entry for each volume, in shelf order and then by number).

| Field | Meaning |
| --- | --- |
| `code` | The letter of the shelf and a number, as `M1`. A code never changes after the first release of its volume |
| `title` | The plain name of the subject, as "Mechanics" |
| `slug` | The name of the volume folder after the code: `content/M1-mechanics/` |
| `shelf` | The letter of the shelf: S, F, M, E, T, Q, R, C, H, A, B or X |
| `level` | One of `elementary`, `middle`, `high`, `undergraduate`, `graduate`, `research` |
| `year` | Undergraduate volumes only: the usual year of study, 1 to 4 |
| `grades` | School volumes only: the school years that the volume covers, 1 to 12 |
| `budget` | The page budget of the volume. `phb check` warns at 10 percent over and fails at 25 percent over |
| `prerequisites` | The codes of the direct physics prerequisites. The volume assumes these and the volumes that they need, and nothing else |
| `math3` | The codes of the direct Math 3.0 prerequisites, as `N1`. A shelf file writes them as `math3:N1` |
| `physh` | The disciplines of APS PhySH that the volume covers (`docs/plan/roadmap/coverage.md`) |
| `status` | One of `planned`, `writing`, `review`, `released`, `redirect`, `withdrawn` |
| `state` | Graduate and research volumes: the month (`YYYY-MM`) when the survey of the literature was closed |

The field names follow `volume.yaml` (`docs/content-format.md`): the shelf files say `pages` and `prereqs`, and the export writes `budget` and `prerequisites`.

## The numbers

The roadmap has 181 volumes and 71,640 pages of budget.

| Level | Volumes | Pages |
| --- | --- | --- |
| elementary | 7 | 1,030 |
| middle | 6 | 1,400 |
| high | 12 | 3,780 |
| undergraduate | 37 | 15,280 |
| graduate | 51 | 22,390 |
| research | 68 | 27,760 |
| total | 181 | 71,640 |

The order of the levels is a rule: a prerequisite of a volume has a level at most the level of the volume. The plan of the map, its rules for growth and its reading paths are in `docs/plan/roadmap/README.md`.
