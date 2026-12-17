# 42. Figures and code

A reader learns physics by seeing it and by changing it. Physics 3.0 has many figures, each with its source program, and many simulations that the reader can run and change. This file sets how both are made and checked.

## 42.1 Figures

- **Every figure is a program.** A figure is a program in `figs/<code>/<chapter>/` of physics3-handbook, built by the `phb` figure pipeline of Math 3.0, with its content hash cache. The program is printed in the web edition under the figure ("Show the source"), and the reader can run it.
- **Many figures.** The targets of roadmap/levels.md, "Design for each level" and "Figures at every level": at least one figure on every page from elementary to undergraduate level, about one for each 350 words at undergraduate level, and more at school level. Kinds: plots of data with uncertainties, plots of models against data, setups of experiments, field lines and potentials, phase portraits, ray diagrams, energy level diagrams, Feynman diagrams, spacetime diagrams, band structures, sky maps, and photographs of real experiments with their licence.
- **Same numbers as the text.** A figure reads its numbers from `constants.yaml`, from `data/<code>/`, or from the output of a simulation; it never types a number that the text also states.
- **Accessible.** Each figure reads in grey, uses colour with a second code (line style, marker, pattern), and has alt text that says what it shows. Colour palettes are checked for colour vision deficiency.
- **Small and inline on the web.** SVG for diagrams and plots, inlined in the page when small, as in Math 3.0; raster only for photographs and dense maps.

## 42.2 Simulations

- **Go is the language of the simulations.** Each simulation is a Go program in `sims/<code>/<name>/` with a `main.go`, a test file, and a short README. Go is fast, it has one way to build and run, and the reader needs no package manager. Numerics use the standard library and gonum.
- **Every simulation has a test.** The test checks the program against a known result: a conserved quantity (energy, momentum, angular momentum, charge, probability), an exact solution in a special case, a known limit, or a published number. The test runs on a server in CI (P16).
- **The reader changes it.** Each simulation names two or three things to change (a parameter, a step size, an initial condition) and what the reader should see. The problems of the chapter use the simulations.
- **The output feeds the figures.** A simulation writes CSV or JSON to its output folder; the figure program reads it. The build runs the simulation, then the figure.
- **Methods are honest.** The text names the numerical method (Euler, leapfrog, RK4, symplectic, finite differences, Monte Carlo, exact diagonalization), says why it was chosen, and shows its error in one problem. F5 is the home of the methods.
- **On the web.** Where a simulation helps as an interactive figure (school volumes, waves, orbits, fields), it is compiled to WebAssembly and runs in the page with sliders, with the same Go source. The school volumes show the animation; the higher volumes show the code too.

## 42.3 Code in the text

Short Go listings in the text come from `sims/` or `examples/<code>/` and are included by `phb`, never typed by hand, so that the printed code is the tested code. Listings longer than 40 lines are shown in part with a link to the full file.

## 42.4 Research codes

Research volumes cite the codes of the field (lattice QCD codes, numerical relativity codes, cosmological Boltzmann codes, DFT codes, tensor network libraries, climate models) with their licences and versions. The handbook does not ship them. Where a reproduction needs one, the lab gives the exact command and version, and a Go program does the model calculation that the reader can check by hand.

## 42.5 Checks

`phb check` fails on: a figure without its program, a figure whose program fails, a simulation without a test or with a failing test, a listing in the text that differs from its source file, a figure without alt text, or a data file used by a figure that is not in `data/<code>/` with its licence.
