# Simulations in the page: WebAssembly

This file records the decision for Q12 of 51-open-questions.md: how a simulation of `sims/` runs in a moving figure of the site. It was decided on 2026-12-21, with the first bundle, `sims/web/M1` (orbit).

## The decision

**W1. The standard Go compiler.** The bundles are built by the Go of `sims/go.mod` with GOOS=js GOARCH=wasm, `-trimpath` and `-ldflags="-s -w"`. The browser then runs the same code, compiled by the same compiler and with the same math library, as the tests. TinyGo makes files about ten times smaller, but its runtime and its math library are not the ones that the tests check. TinyGo is used only if the page weight target of 46-site.md fails.

**W2. One bundle for each volume.** The Go runtime is about 1.5 MB of each bundle, and each simulation adds tens of KB. So all the simulations of a volume that a moving figure uses are in one bundle, `sims/web/<code>/`, and not one file each. A page loads the bundle of its volume once, and the browser keeps it for the other pages of the volume.

**W3. The model is a package.** A simulation that a moving figure runs keeps its model in `sims/<code>/<name>/model/`, with the tests of the model. `main.go` stays a thin command that writes the data of the PDF figures. The bundle imports the same package, so it runs the tested code.

**W4. A small interface.** `sims/web/<code>/` is a command for js/wasm. It puts one object for each simulation on `globalThis.phbSim`, with functions of numbers that give a number or a Float64Array, and null for bad arguments. Then it calls `globalThis.phbSimReady("<code>")` if the page has defined it. It uses no fmt and no encoding/json, so that the bundle stays small. Each function limits its work (orbit: 2 million steps for each call), so that a slider does not stop the page.

**W5. Static files, loaded late.** The site is static files only, with no Worker. phb builds each bundle that a page needs into the site, with a hash of its content in the file name, as `wasm/M1.<hash>.wasm`, and copies `wasm_exec.js` of the same Go beside it. A page loads nothing for a simulation until the figure comes near the screen (IntersectionObserver, as the moving figures do now). Until then, and with JavaScript off, the page shows the still picture, the figure of the PDF. So the page weight before the simulations start does not change. The bundles are build output: git does not keep `*.wasm`.

**W6. The moving figure names its bundle.** A moving figure in `interactive/<name>/` that runs a simulation has the field `sim: <code>` in its `figure.yaml`. Its `figure.js` keeps the form `phbFigure(name, {view, model, draw})`, and its model calls `phbSim.<name>`. The runtime of the moving figures starts such a figure only when the bundle is ready. A figure that a formula describes stays in JavaScript only, with no bundle.

**W7. The gate.** The test of each bundle builds it as the site builds it, runs it in Node with `wasm_exec.js`, and checks each function against the model run natively, to 1e-12. A bundle that fails the test does not go to the site.

## The sizes

Measured with Go 1.26.5, the size of the file and its size with gzip at the best level:

| Build | Size | With gzip |
| --- | --- | --- |
| The command of one simulation (flag, fmt, os, encoding/json) | 3.4 MB | 0.95 MB |
| `sims/web/M1` with orbit | 1.98 MB | 0.59 MB |
| `sims/web/A1` with skychart | 2.31 MB | 0.68 MB |
| `wasm_exec.js` | 17 KB | 4.4 KB |

## The parts

| Part | Repository | What it does |
| --- | --- | --- |
| `sims/<code>/<name>/model/` | physics3-handbook | The model and its tests |
| `sims/web/<code>/` | physics3-handbook | The bundle and the gate in Node |
| `sim:` in `figure.yaml` | physics3-agent | The schema of the moving figures (`phb/interactive.py`) |
| The build of the bundles | physics3-agent | Build each bundle that a page uses into `wasm/` of the site, with its hash and `wasm_exec.js` |
| The loader | physics3-agent | `site/figures/figures.js`: load the bundle of a figure with `sim:` when it comes near the screen, then start the figure |
