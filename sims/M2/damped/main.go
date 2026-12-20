// Command damped moves a damped oscillator by RK4 and writes the data for M2, Chapter 2 (damping):
//
//	go run ./M2/damped -out M2/damped/out
//
// The oscillator is x” + gamma x' + w0^2 x = 0 with f0 = 1 Hz (the period T0 = 1 s), released at rest from
// x0 = 1. The files are regimes.csv (weak, critical and strong damping from the same start, with the velocity for
// the phase plane), decays.csv and energy.csv (a family of Q), roots.csv (the roots of s^2 + gamma s + w0^2 against
// gamma), return.csv (the time to settle and the decay time against gamma), friction.csv and turns.csv (linear
// drag, dry friction and quadratic drag) and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// Decrement is the measured decay of one Q in summary.json.
type Decrement struct {
	Q        float64 `json:"q"`
	Delta    float64 `json:"log_decrement"`       // ln(x_n/x_{n+1}) of successive maxima, the mean of the first ones
	DeltaF   float64 `json:"log_decrement_exact"` // pi gamma/omega_d
	Cycles   float64 `json:"cycles_e_pi"`         // pi/delta, the cycles in which the amplitude falls by e^{-pi}
	CyclesF  float64 `json:"cycles_e_pi_exact"`   // sqrt(Q^2 - 1/4)
	Td       float64 `json:"period"`              // the mean time between maxima, s
	TdF      float64 `json:"period_exact"`        // 2 pi/omega_d
	Shift    float64 `json:"frequency_shift"`     // 1 - omega_d/omega0, from the measured period
	ShiftF   float64 `json:"frequency_shift_exact"`
	ELoss    float64 `json:"energy_ratio"`       // 2 pi E/(energy lost in the next cycle), E at a maximum
	ELossF   float64 `json:"energy_ratio_exact"` // 2 pi/(1 - e^{-2 delta})
	Maxima   int     `json:"maxima"`
	MaxErr   float64 `json:"x_error"`        // the largest error of x against the exact motion, in units of x0
	Balance  float64 `json:"energy_balance"` // the largest |E + W - E0|/E0, W the work against the drag
	EndRatio float64 `json:"end_energy"`     // E/E0 at the end of the run
}

// Regime is one curve of regimes.csv in summary.json.
type Regime struct {
	G      float64 `json:"gamma_over_omega0"`
	Q      float64 `json:"q"`
	MaxErr float64 `json:"x_error"`
	Settle float64 `json:"settle_1pc"` // the time after which |x| < 0.01 x0, s
	Rate   float64 `json:"slow_rate"`  // the decay rate of the slowest part, 1/s
}

// Summary is the content of summary.json.
type Summary struct {
	F0      float64     `json:"f0"`
	Omega0  float64     `json:"omega0"`
	X0      float64     `json:"x0"`
	Steps   int         `json:"steps"`
	Regimes []Regime    `json:"regimes"`
	Decays  []Decrement `json:"decrements"`

	SettleTol     float64 `json:"settle_tol"`
	SettleMinG    float64 `json:"settle_min_gamma_over_omega0"` // the damping with the shortest time to settle
	SettleMin     float64 `json:"settle_min"`                   // that time, s
	SettleCrit    float64 `json:"settle_critical"`              // the time at critical damping, s
	SettleCritF   float64 `json:"settle_critical_exact"`        // the root of (1 + w0 t) e^{-w0 t} = tol, s
	DecayMinG     float64 `json:"decay_time_min_gamma_over_omega0"`
	DecayMin      float64 `json:"decay_time_min"` // the shortest decay time 1/rate, s (1/w0, at critical damping)
	CoulombA      float64 `json:"coulomb_offset"` // mu/w0^2, the drop of each half swing is twice this
	CoulombStep   float64 `json:"coulomb_drop"`   // the mean drop of (-1)^n x_n between turning points
	CoulombErr    float64 `json:"coulomb_error"`  // the largest error of a turning point against x0 - 2 n a
	CoulombTurns  int     `json:"coulomb_turns"`
	CoulombStop   float64 `json:"coulomb_stop"`   // where the mass stops
	CoulombStopT  float64 `json:"coulomb_stop_t"` // when, s
	QuadC         float64 `json:"quadratic_c"`
	QuadSlope     float64 `json:"quadratic_slope"`       // the slope of 1/|x_n| against the half swings n
	QuadSlopeF    float64 `json:"quadratic_slope_small"` // 4 c/3, for small c x
	LinearQ       float64 `json:"friction_linear_q"`
	LinearHalfErr float64 `json:"linear_turn_error"` // the turning points of the linear drag against x0 e^{-n delta/2}
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "damped:", err)
		os.Exit(1)
	}
}

func parseList(s, name string) ([]float64, error) {
	var xs []float64
	for _, f := range strings.Split(s, ",") {
		x, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || x <= 0 {
			return nil, fmt.Errorf("bad %s %q", name, f)
		}
		xs = append(xs, x)
	}
	return xs, nil
}

// run parses the flags in args, moves the oscillators, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("damped", flag.ContinueOnError)
	f0 := fs.Float64("f0", 1, "the natural frequency w0/(2 pi), Hz")
	x0 := fs.Float64("x0", 1, "the start, at rest")
	steps := fs.Int("steps", 1000, "the RK4 steps in each period T0")
	glist := fs.String("regimes", "0.5,2,4", "gamma/w0 for the weak, the critical and the strong curve")
	qlist := fs.String("q", "2,5,20,100", "the Q of decays.csv and energy.csv")
	qtab := fs.String("qtable", "1,2,5,10,20,100", "the Q of the log decrement table")
	tol := fs.Float64("tol", 0.01, "the band of the time to settle, in units of x0")
	mu := fs.Float64("mu", 0.03, "the dry friction, in units of w0^2 x0")
	cq := fs.Float64("c", 0.1, "the quadratic drag c, in units of 1/x0")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	gs, err := parseList(*glist, "gamma/w0")
	if err != nil {
		return err
	}
	if len(gs) != 3 {
		return fmt.Errorf("regimes needs three values")
	}
	qs, err := parseList(*qlist, "Q")
	if err != nil {
		return err
	}
	qt, err := parseList(*qtab, "Q")
	if err != nil {
		return err
	}
	for _, q := range qt {
		if q < 1 {
			return fmt.Errorf("the Q of the table must be at least 1, for a few maxima")
		}
	}
	if *f0 <= 0 || *x0 <= 0 || *steps < 50 || *tol <= 0 || *tol >= 1 || *mu <= 0 || *mu >= 0.25 || *cq <= 0 {
		return fmt.Errorf("need positive f0, x0 and c, steps >= 50, 0 < tol < 1 and 0 < mu < 0.25")
	}
	head := fmt.Sprintf("# damped -f0 %g -x0 %g -steps %d -regimes %s -q %s -qtable %s -tol %g -mu %g -c %g\n",
		*f0, *x0, *steps, *glist, *qlist, *qtab, *tol, *mu, *cq)
	w0 := 2 * math.Pi * *f0
	T0 := 1 / *f0
	h := T0 / float64(*steps)
	every := max(1, *steps/100)
	sum := Summary{F0: *f0, Omega0: w0, X0: *x0, Steps: *steps, SettleTol: *tol}
	start := State{X: *x0}

	// Three regimes from the same start, over 5 periods.
	n := 5 * *steps
	var runs [3][]State
	var b strings.Builder
	b.WriteString(head + "t,x_weak,v_weak,x_critical,v_critical,x_strong,v_strong,x_weak_exact,x_critical_exact," +
		"x_strong_exact\n")
	for i, g := range gs {
		o := Osc{W0: w0, Gamma: g * w0}
		runs[i], _ = Model{W0: w0, Drag: Linear(o.Gamma)}.Run(start, h, n)
		rg := Regime{G: g, Q: 1 / g, Settle: o.Settle(*x0, 0, *tol), Rate: o.SlowRate()}
		for k, s := range runs[i] {
			x, _ := o.Exact(*x0, 0, float64(k)*h)
			rg.MaxErr = math.Max(rg.MaxErr, math.Abs(s.X-x) / *x0)
		}
		sum.Regimes = append(sum.Regimes, rg)
	}
	for k := 0; k <= n; k += every {
		t := float64(k) * h
		fmt.Fprintf(&b, "%.4f", t)
		for i := range 3 {
			fmt.Fprintf(&b, ",%.9f,%.9f", runs[i][k].X, runs[i][k].V)
		}
		for _, g := range gs {
			x, _ := Osc{W0: w0, Gamma: g * w0}.Exact(*x0, 0, t)
			fmt.Fprintf(&b, ",%.9f", x)
		}
		b.WriteString("\n")
	}
	if err := write(*out, "regimes.csv", b.String()); err != nil {
		return err
	}

	// A family of Q over 20 periods: x with its envelope, and the energy with e^{-gamma t}.
	n = 20 * *steps
	b.Reset()
	var e strings.Builder
	b.WriteString(head + "t")
	e.WriteString(head + "t")
	fam := make([][]State, len(qs))
	for i, q := range qs {
		fam[i], _ = Model{W0: w0, Drag: Linear(w0 / q)}.Run(start, h, n)
		fmt.Fprintf(&b, ",x_q%g,envelope_q%g", q, q)
		fmt.Fprintf(&e, ",e_q%g,exp_q%g", q, q)
	}
	b.WriteString("\n")
	e.WriteString("\n")
	for k := 0; k <= n; k += every {
		t := float64(k) * h
		fmt.Fprintf(&b, "%.4f", t)
		fmt.Fprintf(&e, "%.4f", t)
		for i, q := range qs {
			o := Osc{W0: w0, Gamma: w0 / q}
			// the envelope of x for a start at rest: x0 (w0/omega_d) e^{-gamma t/2}
			fmt.Fprintf(&b, ",%.9f,%.9f", fam[i][k].X, *x0*w0/o.Wd()*math.Exp(-o.Gamma*t/2))
			m := Model{W0: w0}
			fmt.Fprintf(&e, ",%.9e,%.9e", m.Energy(fam[i][k])/m.Energy(start), math.Exp(-o.Gamma*t))
		}
		b.WriteString("\n")
		e.WriteString("\n")
	}
	if err := write(*out, "decays.csv", b.String()); err != nil {
		return err
	}
	if err := write(*out, "energy.csv", e.String()); err != nil {
		return err
	}

	// The log decrement, the period and the energy per cycle for each Q of the table.
	for _, q := range qt {
		o := Osc{W0: w0, Gamma: w0 / q}
		cyc := int(math.Min(40, math.Max(4, 3*q)))
		m := Model{W0: w0, Drag: Linear(o.Gamma)}
		st, turns := m.Run(start, h, cyc**steps)
		d := Decrement{Q: q, DeltaF: math.Pi * o.Gamma / o.Wd(), CyclesF: math.Sqrt(q*q - 0.25),
			TdF: 2 * math.Pi / o.Wd(), ShiftF: 1 - o.Wd()/w0}
		d.ELossF = 2 * math.Pi / (1 - math.Exp(-2*d.DeltaF))
		e0 := m.Energy(start)
		for k, s := range st {
			x, _ := o.Exact(*x0, 0, float64(k)*h)
			d.MaxErr = math.Max(d.MaxErr, math.Abs(s.X-x) / *x0)
			d.Balance = math.Max(d.Balance, math.Abs(m.Energy(s)+s.W-e0)/e0)
		}
		d.EndRatio = m.Energy(st[len(st)-1]) / e0
		// the maxima: the start and every turning point with x > 0
		mt, mx := []float64{0}, []float64{*x0}
		for _, tp := range turns {
			if tp.X > 0 && tp.X > 1e-9**x0 {
				mt, mx = append(mt, tp.T), append(mx, tp.X)
			}
		}
		use := min(len(mx)-1, 6)
		if use < 1 {
			return fmt.Errorf("Q = %g: no maximum after the start", q)
		}
		d.Maxima = use + 1
		d.Delta = math.Log(mx[0]/mx[use]) / float64(use)
		d.Td = (mt[use] - mt[0]) / float64(use)
		d.Cycles = math.Pi / d.Delta
		d.Shift = 1 - (2*math.Pi/d.Td)/w0
		d.ELoss = 2 * math.Pi * mx[0] * mx[0] / (mx[0]*mx[0] - mx[1]*mx[1])
		sum.Decays = append(sum.Decays, d)
	}

	// The roots against gamma/w0, in units of w0.
	b.Reset()
	b.WriteString(head + "gamma_over_omega0,re1,im1,re2,im2\n")
	for k := 0; k <= 200; k++ {
		g := float64(k) / 50
		r1, i1, r2, i2 := Osc{W0: 1, Gamma: g}.Roots()
		fmt.Fprintf(&b, "%.2f,%.9f,%.9f,%.9f,%.9f\n", g, r1, i1, r2, i2)
	}
	if err := write(*out, "roots.csv", b.String()); err != nil {
		return err
	}

	// The time to settle within tol x0 and the decay time 1/rate against gamma/w0, from rest.
	b.Reset()
	b.WriteString(head + "gamma_over_omega0,settle,decay_time,settle_over_t0,decay_time_over_t0\n")
	sum.SettleMin, sum.DecayMin = math.Inf(1), math.Inf(1)
	scan := func(g float64, rec bool) {
		o := Osc{W0: w0, Gamma: g * w0}
		ts, td := o.Settle(*x0, 0, *tol), 1/o.SlowRate()
		if rec {
			fmt.Fprintf(&b, "%.3f,%.9f,%.9f,%.9f,%.9f\n", g, ts, td, ts/T0, td/T0)
		}
		if ts < sum.SettleMin {
			sum.SettleMin, sum.SettleMinG = ts, g
		}
		if td < sum.DecayMin {
			sum.DecayMin, sum.DecayMinG = td, g
		}
	}
	for k := 10; k <= 400; k++ {
		scan(float64(k)/100, true)
	}
	g0 := sum.SettleMinG
	for k := -40; k <= 40; k++ {
		scan(g0+float64(k)/4000, false)
	}
	if err := write(*out, "return.csv", b.String()); err != nil {
		return err
	}
	sum.SettleCrit = Osc{W0: w0, Gamma: 2 * w0}.Settle(*x0, 0, *tol)
	// (1 + u) e^{-u} = tol, by Newton's method from u = 5.
	u := 5.0
	for range 50 {
		f := (1+u)*math.Exp(-u) - *tol
		u -= f / (-u * math.Exp(-u))
	}
	sum.SettleCritF = u / w0

	// Linear drag, dry friction and quadratic drag from the same start, over 12 periods.
	n = 12 * *steps
	sum.LinearQ = 10
	lin := Osc{W0: w0, Gamma: w0 / sum.LinearQ}
	a := *mu * *x0
	cdrag := *cq / *x0
	sum.CoulombA, sum.QuadC, sum.QuadSlopeF = a, cdrag, 4*cdrag/3
	models := []Model{{W0: w0, Drag: Linear(lin.Gamma)}, {W0: w0, Mu: a * w0 * w0}, {W0: w0, Drag: Quadratic(cdrag)}}
	kinds := []string{"linear", "coulomb", "quadratic"}
	var fr [3][]State
	var tr [3][]Turn
	for i, m := range models {
		fr[i], tr[i] = m.Run(start, h, n)
	}
	b.Reset()
	b.WriteString(head + "t,x_linear,x_coulomb,x_quadratic\n")
	for k := 0; k <= n; k += every {
		fmt.Fprintf(&b, "%.4f,%.9f,%.9f,%.9f\n", float64(k)*h, fr[0][k].X, fr[1][k].X, fr[2][k].X)
	}
	if err := write(*out, "friction.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "kind,n,t,x,x_model\n")
	dl := math.Pi * lin.Gamma / lin.Wd()
	var ns, inv []float64
	for i, kind := range kinds {
		for j, tp := range tr[i] {
			nn := float64(j + 1)
			sg := math.Pow(-1, nn)
			var xm float64
			switch i {
			case 0:
				xm = sg * *x0 * math.Exp(-nn*dl/2)
				sum.LinearHalfErr = math.Max(sum.LinearHalfErr, math.Abs(tp.X-xm) / *x0)
			case 1:
				xm = sg * (*x0 - 2*nn*a)
				sum.CoulombErr = math.Max(sum.CoulombErr, math.Abs(tp.X-xm) / *x0)
			case 2:
				xm = sg / (1 / *x0 + nn*4*cdrag/3)
				ns, inv = append(ns, nn), append(inv, 1/math.Abs(tp.X))
			}
			fmt.Fprintf(&b, "%s,%d,%.9f,%.9f,%.9f\n", kind, j+1, tp.T, tp.X, xm)
		}
	}
	if err := write(*out, "turns.csv", b.String()); err != nil {
		return err
	}
	ct := tr[1]
	sum.CoulombTurns = len(ct)
	if len(ct) > 1 {
		// (-1)^n x_n falls by 2a at each turning point, also at the last one, which may be past the centre
		last := math.Pow(-1, float64(len(ct))) * ct[len(ct)-1].X
		sum.CoulombStep = (-ct[0].X - last) / float64(len(ct)-1)
		sum.CoulombStop, sum.CoulombStopT = ct[len(ct)-1].X, ct[len(ct)-1].T
	}
	if len(ns) > 2 {
		sum.QuadSlope = slope(ns, inv)
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}

	fmt.Fprintf(w, "damped: f0 = %g Hz, w0 = %.6f rad/s, %d steps in a period\n", *f0, w0, *steps)
	for _, r := range sum.Regimes {
		fmt.Fprintf(w, "gamma/w0 = %g (Q = %g): x error %.1e, settle within %g in %.4f s, slow rate %.4f 1/s\n",
			r.G, r.Q, r.MaxErr, *tol, r.Settle, r.Rate)
	}
	for _, d := range sum.Decays {
		fmt.Fprintf(w, "Q = %g: delta %.9f (exact %.9f), cycles to e^-pi %.6f (sqrt(Q^2 - 1/4) = %.6f), period %.9f s "+
			"(%.9f), shift %.3e (%.3e), 2 pi E/dE %.4f (%.4f), x error %.1e, energy balance %.1e\n", d.Q, d.Delta,
			d.DeltaF, d.Cycles, d.CyclesF, d.Td, d.TdF, d.Shift, d.ShiftF, d.ELoss, d.ELossF, d.MaxErr, d.Balance)
	}
	fmt.Fprintf(w, "settle within %g: shortest %.4f s at gamma/w0 = %.4f; at critical damping %.4f s (exact %.4f s)\n",
		*tol, sum.SettleMin, sum.SettleMinG, sum.SettleCrit, sum.SettleCritF)
	fmt.Fprintf(w, "decay time 1/rate: shortest %.6f s at gamma/w0 = %.3f (1/w0 = %.6f s)\n", sum.DecayMin,
		sum.DecayMinG, 1/w0)
	fmt.Fprintf(w, "dry friction a = %g: %d turning points, drop %.9f (2a = %g), error %.1e, stops at x = %.6f, t = %.4f s\n",
		a, sum.CoulombTurns, sum.CoulombStep, 2*a, sum.CoulombErr, sum.CoulombStop, sum.CoulombStopT)
	fmt.Fprintf(w, "quadratic drag c = %g: slope of 1/|x_n| %.6f (4c/3 = %.6f); linear Q = 10 turns error %.1e\n",
		cdrag, sum.QuadSlope, sum.QuadSlopeF, sum.LinearHalfErr)
	return nil
}

// slope is the least-squares slope of y against x.
func slope(x, y []float64) float64 {
	var mx, my float64
	for i := range x {
		mx, my = mx+x[i], my+y[i]
	}
	mx, my = mx/float64(len(x)), my/float64(len(x))
	var sxy, sxx float64
	for i := range x {
		sxy += (x[i] - mx) * (y[i] - my)
		sxx += (x[i] - mx) * (x[i] - mx)
	}
	return sxy / sxx
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
