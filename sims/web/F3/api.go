// Command F3 is the WebAssembly bundle of the simulations of F3 for the moving figures of the site
// (docs/plan/52-webassembly.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.phbSim and then calls globalThis.phbSimReady("F3"), if the page has defined it:
//
//	phbSim.taylor.sum(f, p, n, x)                 the Taylor polynomial of order n of f about 0 at x
//	phbSim.taylor.poly(f, p, n, x0, x1, count)    the same polynomial at count points from x0 to x1
//	phbSim.taylor.sums(f, p, n, x)                the polynomials of the orders 0 to n at x
//	phbSim.taylor.bound(f, p, n, x)               the bound of Lagrange on the remainder
//	phbSim.taylor.reach(f, p, n, tol, h, xmax)    the first x > 0 where the polynomial is tol away from f
//	phbSim.taylor.period(theta0)                  T/T0 of a pendulum, 1/AGM(1, cos(theta0/2))
//	phbSim.taylor.midpoint(theta0, n)             T/T0 by the midpoint rule with n points
//	phbSim.taylor.series(theta0, order)           T/T0 by the series in theta0 to the correction of the order 0 to 3
//	phbSim.taylor.swing(theta0, h, steps)         theta/theta0 at the times 0, h, ..., steps h (in units of T0), by RK4
//	phbSim.taylor.agm(a, b)                       the steps of the AGM, a_k and b_k for each k from 0
//
// f is 0 for sin x, 1 for cos x, 2 for e^x, 3 for (1 + x)^p and 4 for ln(1 + x); p is used only for 3. The angles are
// in radians. poly, sums, swing and agm give a Float64Array; the others give a number. A call with bad arguments
// gives null. The functions run the model of sims/F3/taylor/model, the code that the tests of that package check, and
// web_test.go checks the bundle in Node against the same model run natively.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"

	"github.com/tamnd/physics3-handbook/sims/F3/taylor/model"
)

// work is the most terms or steps that one call may take, so that a page does not stop for long.
const work = 2_000_000

var errArgs = errors.New("bad arguments")

func fun(f int) (model.Func, error) {
	if f < 0 || f >= len(model.Funcs) {
		return 0, errArgs
	}
	return model.Funcs[f], nil
}

func taylorSum(f int, p float64, n int, x float64) (float64, error) {
	g, err := fun(f)
	if err != nil {
		return 0, err
	}
	return model.Sum(g, p, n, x)
}

// taylorPoly gives the polynomial at count points from x0 to x1, the ends included.
func taylorPoly(f int, p float64, n int, x0, x1 float64, count int) ([]float64, error) {
	g, err := fun(f)
	if err != nil || count < 2 || n < 0 || count > work/(n+1) || !(x1 > x0) {
		return nil, errArgs
	}
	out := make([]float64, count)
	for i := range out {
		x := x0 + (x1-x0)*float64(i)/float64(count-1)
		if out[i], err = model.Sum(g, p, n, x); err != nil {
			return nil, err
		}
	}
	return out, nil
}

func taylorSums(f int, p float64, n int, x float64) ([]float64, error) {
	g, err := fun(f)
	if err != nil {
		return nil, err
	}
	return model.Sums(g, p, n, x)
}

func taylorBound(f int, p float64, n int, x float64) (float64, error) {
	g, err := fun(f)
	if err != nil {
		return 0, err
	}
	return model.Bound(g, p, n, x)
}

func taylorReach(f int, p float64, n int, tol, h, xmax float64) (float64, error) {
	g, err := fun(f)
	if err != nil || n < 0 || xmax/h*float64(n+1) > 10*work {
		return 0, errArgs
	}
	return model.Reach(g, p, n, tol, h, xmax)
}

func taylorSwing(theta0, h float64, steps int) ([]float64, error) {
	if steps > work {
		return nil, errArgs
	}
	return model.Swing(theta0, h, steps)
}

func taylorAGM(a, b float64) ([]float64, error) {
	if !(a > 0 && b > 0) || a > 1e300 || b > 1e300 {
		return nil, errArgs
	}
	_, steps := model.AGM(a, b)
	out := make([]float64, 0, 2*len(steps))
	for _, s := range steps {
		out = append(out, s[0], s[1])
	}
	return out, nil
}
