// Command M1 is the WebAssembly bundle of the simulations of M1 for the moving figures of the site
// (docs/plan/52-webassembly.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.phbSim and then calls globalThis.phbSimReady("M1"), if the page has defined it:
//
//	phbSim.orbit.period(m1, m2, a)                         the period of the relative orbit, G = 1
//	phbSim.orbit.track(m1, m2, a, e, method, steps, n)     n+1 points of the two bodies over one period
//	phbSim.orbit.drift(m1, m2, a, e, method, orbits, steps) the errors of the energy and the angular momentum
//
// method is 0 for velocity Verlet and 1 for Euler. track gives a Float64Array of 4(n+1) numbers, x1, y1, x2, y2 for
// each point; drift gives 3 numbers for each orbit, the least and the largest relative error of the energy and the
// largest relative error of the angular momentum. A call with bad arguments gives null. The functions run the
// models of sims/M1/<name>/model, the code that the tests of those packages check, and web_test.go checks the
// bundle in Node against the same models run natively.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"

	"github.com/tamnd/physics3-handbook/sims/M1/orbit/model"
)

// work is the most steps that one call may take, so that a page does not stop for long: 2e6 steps of Verlet take
// about 0.1 s in a browser.
const work = 2_000_000

var errArgs = errors.New("bad arguments")

func orbitStart(m1, m2, a, e float64, method int) (model.System, model.Step, error) {
	if !(m1 > 0 && m2 > 0 && a > 0 && e >= 0 && e < 1) {
		return model.System{}, nil, errArgs
	}
	steps := []model.Step{model.Verlet, model.Euler}
	if method < 0 || method >= len(steps) {
		return model.System{}, nil, errArgs
	}
	return model.Kepler(m1, m2, a, e), steps[method], nil
}

func orbitPeriod(m1, m2, a float64) (float64, error) {
	if !(m1 > 0 && m2 > 0 && a > 0) {
		return 0, errArgs
	}
	return model.Period(m1, m2, a), nil
}

// orbitTrack gives n+1 points of the two bodies over one period, with steps a multiple of n.
func orbitTrack(m1, m2, a, e float64, method, steps, n int) ([]float64, error) {
	s, step, err := orbitStart(m1, m2, a, e, method)
	if err != nil || n < 1 || steps < n || steps%n != 0 || steps > work {
		return nil, errArgs
	}
	pts := model.Track(s, step, model.Period(m1, m2, a), steps, n)
	out := make([]float64, 0, 4*len(pts))
	for _, p := range pts {
		out = append(out, p[0].X, p[0].Y, p[1].X, p[1].Y)
	}
	return out, nil
}

// orbitDrift gives the errors of each orbit, as model.Run.
func orbitDrift(m1, m2, a, e float64, method, orbits, steps int) ([]float64, error) {
	s, step, err := orbitStart(m1, m2, a, e, method)
	if err != nil || orbits < 1 || steps < 1 || orbits > work/steps {
		return nil, errArgs
	}
	drift := model.Run(&s, step, model.Period(m1, m2, a), orbits, steps)
	out := make([]float64, 0, 3*len(drift))
	for _, d := range drift {
		out = append(out, d.EMin, d.EMax, d.LMax)
	}
	return out, nil
}
