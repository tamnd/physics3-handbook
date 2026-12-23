# Architecture

This file gives the repositories, the toolchain, the layout of the content, the build and the servers of Physics 3.0. The rule is decision P1: Physics 3.0 starts from a copy of the four repositories of Math 3.0 and adds what physics needs. Work on Physics 3.0 never changes a repository of Math 3.0.

## The repositories

| Repository | What it holds | Copied from | Visibility |
| --- | --- | --- | --- |
| `tamnd/physics3-handbook` | The content: text in English and Vietnamese, registries (`concepts/`, `quantities.yaml`, `constants.yaml`), references, figure programs, Go simulations, data fetch scripts, the plan in `docs/plan/` | The layout, the docs and the CI of `tamnd/math3-handbook` | Public |
| `tamnd/physics3-lean` | The Lean source, on Mathlib and Physlib (43-lean.md) | The layout, the scripts and the CI of `tamnd/math3-lean` | Public |
| `tamnd/physics3-agent` | The toolchain `phb`: checks, PDF, EPUB and web builds, figure pipeline, the site tools | `mhb` 0.2.32 of `tamnd/math3-agent` | Public |
| `tamnd/physics3` | The shell of the website at physics3.tamnd.com (46-site.md) | The shell of `tamnd/math3` | Public |

## The toolchain

`phb` is a copy of `mhb`, the Python toolchain of Math 3.0 (Python 3.14 with `uv`, pandoc and Tectonic). The package, the command and the environment variables carry the new name (`phb`, `PHB_ROOT`, `PHB_SRC`), so that both tools can be installed on the same host. It reads the content format of Math 3.0: fenced divs with a kind and a label, `@label` references, `[[concept]]` references, solution and hint blocks, index spans. It writes the PDF, the EPUB and the web pages. It reads the name "Physics 3.0", the shelves, the levels, the domain and the languages from the handbook, not from its code.

### What physics adds to phb

| Addition | What it does | Milestone |
| --- | --- | --- |
| Physics block kinds | law, model, derivation, experiment, lab, simulation, estimate, misconception, safety, state (40-the-chapter.md), besides the kinds of Math 3.0, with their strings in English and Vietnamese | v0.2.0 |
| `phb/quantities.py` | Reads `quantities.yaml`; each symbol has a dimension; checks each displayed equation and each example for dimensions (a small algebra of the seven base dimensions) | v0.2.0 |
| `phb/constants.py` | Reads `constants.yaml`; expands `\const{}`; checks that no constant is typed by hand (a list of known values with a tolerance) | v0.2.0 |
| `phb/examples.py` | Computes each worked example and each estimate from its inputs and compares with the printed result (44-numbers-and-data.md) | v0.2.0 |
| `phb/safety.py` | Checks that each experiment block has a safety block and a kit list, and that school experiments with heat or tools carry "with an adult" | v0.2.0 |
| `phb roadmap check` | The checks of roadmap/README.md, the port of `roadmap/tools/catalogue.py` and `regen.py` | v0.2.0 |
| `phb/data.py` | Checks each `data/<code>/` folder: fetch script, checksums, licence, citation, extract size | v0.3.0 |
| `phb/sims.py` | Runs the Go tests of `sims/<code>/` on a server; builds the WebAssembly bundle for the web | v0.3.0 |

Each addition has tests in physics3-agent and runs on the test volume Z0 in `testdata/`.

## The layout of physics3-handbook

```
physics3-handbook/
  EDITION                    # the pins: phb, physics3-lean, Mathlib, Physlib, Lean, Python
  roadmap.yaml               # the shelves and the volumes, generated from the catalogue
  concepts/                  # one concept, one home (P6): S.yaml, F.yaml, M.yaml and the other shelves
  quantities.yaml            # each quantity with its dimension and its home
  constants.yaml             # CODATA, SI, PDG, IAU values with sources
  refs/                      # the references, one YAML file for each work
  style/banned.yaml          # the words that the style check refuses
  content/
    series.yaml              # the title, the author, the licence and the volumes of this edition
    M1-mechanics/            # one folder for each volume: <code>-<slug>
      volume.yaml
      01-motion/             # one folder for each chapter
        index.md             # the opening of the chapter (English)
        01-*.md              # one file for each section
  i18n/
    languages.yaml
    vi/M1-mechanics/         # the Vietnamese text, with the same folders and file names
  figs/M1/                   # one program for each figure (Python, Matplotlib)
  examples/M1/               # Go code that the text prints, with tests
  sims/M1/                   # Go simulations, each with a _test.go file
  data/M1/                   # fetch scripts, checksums, licences, extracts
  labs/M1/                   # sketches for the microcontroller labs, phyphox configurations
  docs/plan/                 # this plan, with roadmap/ and its tools
  scripts/ci.sh              # all the checks, for a server
```

## Simulations in Go

The simulations are Go programs (decision P11), because they must be fast, tested, and run in the browser. Each simulation has:

1. a package in `sims/<code>/<name>/` with the model and the integrator;
2. a test that checks it against a known result: a conserved quantity to a stated tolerance, an exact solution, or a published number;
3. a command that writes the data for the figures of the PDF;
4. a WebAssembly build for the interactive version on the site.

The Go module is `github.com/tamnd/physics3-handbook/sims`. Go tests run on a server, never on the Mac. 42-figures-and-code.md gives the rules for the code that the text prints.

## The build

| Step | Command | Where |
| --- | --- | --- |
| Check the content | `phb check` | The Mac (Python only, no build), or a server |
| Check the roadmap | `phb roadmap check` (until then `python3 docs/plan/roadmap/tools/catalogue.py check`) | The Mac or a server |
| Figures | `phb figs` | A server |
| Simulations | `go test ./...` in `sims/`, then the WebAssembly build | A server |
| Lean | `lake build` in physics3-lean | server3 or server4 only |
| Books | `phb build` (PDF with Tectonic, EPUB) | A server |
| Website | `phb site build`, then the deploy of 46-site.md | A server |

## The servers

| Host | Use for Physics 3.0 |
| --- | --- |
| server3 | Lean (physics3-lean in `~/physics3/`), the full book build, the data cache |
| server4 | Lean and the book build when server3 is busy. Shared with other sessions: its own folder `~/physics3/`, its own Go and Lake caches, few jobs at a time |
| server1 | Small jobs: `phb check`, Go tests of one volume, figures of one chapter |
| server2 | Small jobs only; it has little free disk, so no data cache and no Lean |

No rented hosts. The Mac edits, views and runs the Python checks that build nothing.

## The hourly job

The hourly job of Math 3.0 gets a second entry for Physics 3.0 on server3. Each hour it pulls the four repositories, and when something changed it runs the checks, the Go tests, the Lean build (if physics3-lean changed), the figures (from the cache), the books and the site. The deploy runs from the Mac, which holds the Cloudflare credentials (46-site.md): it takes the last good site of the job and runs `phb site deploy`. A failure keeps the last good site and opens an issue with the log. The job never pushes to the content repositories.

## CI

The GitHub Actions workflows are switched off since 23 December 2026, because the shared queue held finished chapters back for hours. The checks run on server3 and server4. Before a pull request opens, its author runs `phb check` for the changed volume in both languages and `scripts/ci.sh`, and names the host and the commit in the body of the pull request. A pull request with 0 faults is read and merged at once. Before each release, `phb check` runs on the whole book in both languages, and `scripts/ci.sh` runs in full. The workflow files stay in the repositories, pinned and with read-only permissions, so that they can be switched on again.
