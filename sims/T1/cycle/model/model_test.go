package model

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s is %.14g, want %.14g within %g", what, got, want, tol)
	}
}

func must(t *testing.T) func(Cycle, error) Cycle {
	return func(c Cycle, err error) Cycle {
		t.Helper()
		if err != nil {
			t.Fatal(err)
		}
		return c
	}
}

// The cycles of Chapter 6: 0.020 mol of air in the Otto and Diesel cycles, the toy of ex:eng-toy and the Carnot
// cycle of fig:eng-carnot-pv.
func cycles(t *testing.T) map[string]Cycle {
	air := Gas{100e3 * 0.5e-3 / (R * 300), 1.4}
	toy := Gas{101e3 * 82e-6 / (R * 318), 1.4}
	car := Gas{400e3 * 1e-3 / (R * 500), 1.4}
	return map[string]Cycle{
		"otto":           must(t)(Otto(air, 0.5e-3, 300, 10, 2500)),
		"diesel":         must(t)(Diesel(air, 0.5e-3, 300, 18, 2)),
		"stirling":       must(t)(Stirling(toy, 80e-6, 82e-6, 293, 343, true)),
		"no regenerator": must(t)(Stirling(toy, 80e-6, 82e-6, 293, 343, false)),
		"carnot":         must(t)(Carnot(car, 1e-3, 2e-3, 300, 500)),
	}
}

// The first law holds in each step and round each cycle, to 1e-12 of the heat taken in; the entropy of the gas comes
// back to its start; and the end of each step is the start of the next.
func TestFirstLaw(t *testing.T) {
	for name, c := range cycles(t) {
		in := c.Total().In
		var w, q, s, du float64
		for i, p := range c.Steps {
			near(t, name+": Q + W - dU", (p.Q+p.W-c.Gas.DU(p))/in, 0, 1e-12)
			w, q, s, du = w+p.W, q+p.Q, s+c.Gas.DS(p), du+c.Gas.DU(p)
			if n := c.Steps[(i+1)%len(c.Steps)]; n.A != p.B {
				t.Errorf("%s: step %d ends at %v and step %d starts at %v", name, i, p.B, i+1, n.A)
			}
		}
		near(t, name+": the heat and the work round the cycle", (q+w)/in, 0, 1e-12)
		near(t, name+": the energy round the cycle", du/in, 0, 1e-12)
		near(t, name+": the entropy round the cycle", s/(in/c.Th), 0, 1e-12)
		a := c.Total()
		near(t, name+": out = in - back", (a.Out-a.In+a.Back)/in, 0, 1e-12)
	}
}

// The work of each step is the area under it, and its heat the area under it on the T-S diagram, by Simpson's rule on
// the points of the path.
func TestAreas(t *testing.T) {
	for name, c := range cycles(t) {
		const n = 2000
		p, in := c.Path(n), c.Total().In
		for i, s := range c.Steps {
			q := p[i*(n+1) : (i+1)*(n+1)]
			var w, h float64
			for k := 0; k+2 <= n; k += 2 {
				w += simpson(q[k][1], q[k+1][1], q[k+2][1], q[k][0], q[k+1][0], q[k+2][0])
				h += simpson(q[k][3], q[k+1][3], q[k+2][3], q[k][2], q[k+1][2], q[k+2][2])
			}
			near(t, name+": the work by its area", (-w-s.W)/in, 0, 1e-9)
			near(t, name+": the heat by its area", (h-s.Q)/in, 0, 1e-9)
		}
	}
}

// simpson is the area under the parabola through three points whose places need not be at equal distances.
func simpson(x0, x1, x2, y0, y1, y2 float64) float64 {
	a, b := x1-x0, x2-x1
	if a == 0 || b == 0 {
		return 0
	}
	return (a + b) / 6 * ((2-b/a)*y0 + (a+b)*(a+b)/(a*b)*y1 + (2-a/b)*y2)
}

// The Carnot efficiency is 1 - Tc/Th to 1e-12 for any gas and any size, and the Stirling cycle with a perfect
// regenerator has it too.
func TestCarnot(t *testing.T) {
	for _, g := range []Gas{{0.096, 1.4}, {1, 5.0 / 3}, {3, 1.1}} {
		for _, k := range [][2]float64{{300, 500}, {290, 820}, {3, 300}, {299, 300}} {
			want := 1 - k[0]/k[1]
			c := must(t)(Carnot(g, 1e-3, 2.5e-3, k[0], k[1]))
			near(t, "the Carnot efficiency", c.Total().Efficiency(), want, 1e-12)
			s := must(t)(Stirling(g, 1e-3, 2.5e-3, k[0], k[1], true))
			near(t, "the Stirling efficiency", s.Total().Efficiency(), want, 1e-12)
			b := c.Reversed().Total()
			near(t, "the fridge", b.Cooling()/(k[0]/(k[1]-k[0])), 1, 1e-12)
			near(t, "the heat pump", b.Heating()/(k[1]/(k[1]-k[0])), 1, 1e-12)
		}
	}
}

// Otto and Diesel against eq:eng-otto and eq:eng-diesel, and both below the Carnot efficiency of their hottest and
// coldest state.
func TestFormulas(t *testing.T) {
	for _, g := range []float64{1.3, 1.4, 5.0 / 3} {
		for _, r := range []float64{4, 8, 10, 18} {
			gas := Gas{0.02, g}
			o := must(t)(Otto(gas, 5e-4, 300, r, 4000))
			near(t, "Otto", o.Total().Efficiency(), 1-math.Pow(r, 1-g), 1e-12)
			d := must(t)(Diesel(gas, 5e-4, 300, r, 2))
			near(t, "Diesel", d.Total().Efficiency(), 1-math.Pow(r, 1-g)*(math.Pow(2, g)-1)/g, 1e-12)
			for _, c := range []Cycle{o, d} {
				if c.Total().Efficiency() >= 1-c.Tc/c.Th {
					t.Errorf("the efficiency %g is not below %g", c.Total().Efficiency(), 1-c.Tc/c.Th)
				}
			}
		}
	}
}

// The numbers that Chapter 6 prints.
func TestChapter(t *testing.T) {
	c := cycles(t)
	o := c["otto"]
	near(t, "T2", o.Steps[0].B.T, 754, 0.5)
	near(t, "p3", o.Steps[2].A.P, 8.33e6, 5e3)
	near(t, "T4", o.Steps[3].A.T, 995, 0.5)
	near(t, "p4", o.Steps[3].A.P, 332e3, 500)
	near(t, "Qh", o.Total().In, 728, 0.5)
	near(t, "the work", o.Total().Out, 438, 0.5)
	near(t, "the Otto cycle", o.Total().Efficiency(), 0.602, 5e-4)
	near(t, "the Diesel cycle", c["diesel"].Total().Efficiency(), 0.632, 5e-4)
	near(t, "the toy", c["stirling"].Total().Out, 0.0322, 5e-5)
	near(t, "the heat of the toy", c["stirling"].Total().In, 0.2206, 5e-5)
	near(t, "the toy with no regenerator", c["no regenerator"].Total().Efficiency(), 0.0093, 5e-5)
	k := c["carnot"]
	near(t, "VC", k.Steps[1].B.V, 7.17e-3, 5e-6)
	near(t, "VD", k.Steps[2].B.V, 3.59e-3, 5e-6)
	near(t, "the hot heat", k.Total().In, 277, 0.5)
	near(t, "the cold heat", k.Total().Back, 166, 0.5)
	near(t, "the Carnot work", k.Total().Out, 111, 0.5)
}

func TestRefuses(t *testing.T) {
	g := Gas{1, 1.4}
	for i, f := range []func() (Cycle, error){
		func() (Cycle, error) { return Otto(g, 1, 300, 1, 2500) },
		func() (Cycle, error) { return Otto(g, 1, 300, 10, 700) },
		func() (Cycle, error) { return Otto(Gas{1, 1}, 1, 300, 10, 2500) },
		func() (Cycle, error) { return Diesel(g, 1, 300, 10, 10) },
		func() (Cycle, error) { return Stirling(g, 2, 1, 300, 500, true) },
		func() (Cycle, error) { return Carnot(g, 1, 2, 500, 300) },
		func() (Cycle, error) { return Carnot(Gas{0, 1.4}, 1, 2, 300, 500) },
	} {
		if _, err := f(); err == nil {
			t.Errorf("case %d gave no error", i)
		}
	}
}
