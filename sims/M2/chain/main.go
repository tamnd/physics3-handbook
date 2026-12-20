// Command chain computes the normal modes of a chain of beads and springs and moves the chain, for M2 (the many
// coupled oscillators, the wave equation as the limit of the chain, and the dispersion of the lattice):
//
//	go run ./M2/chain -out M2/chain/out
//
// The modes are the eigenvalues and the eigenvectors of the dynamical matrix M^{-1/2} K M^{-1/2}, found by cyclic
// Jacobi rotations. The motion is the sum of the modes, and a step method (velocity Verlet) checks it. The units are
// the bead mass m, the spring constant k and the spacing a; the default m = k = a = 1 makes sqrt(k/m) = 1 rad/s and
// the long-wave speed c = a sqrt(k/m) = 1 bead spacing per second. The files are modes.csv, spectrum.csv,
// limit.csv, dispersion.csv, pluck.csv, pluck_modes.csv, drive.csv and summary.json.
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

// Spectrum is the check of one chain against the sine formula in summary.json.
type Spectrum struct {
	N        int     `json:"n"`
	MaxError float64 `json:"max_error"` // the largest |omega - 2 sqrt(k/m) sin(n pi/(2(N+1)))|, in units of sqrt(k/m)
	ShapeErr float64 `json:"shape_error"`
	Lowest   float64 `json:"omega_1"`
	Highest  float64 `json:"omega_n"`
}

// Limit is one row of the approach to the string.
type Limit struct {
	N      int     `json:"n"`
	Ratio1 float64 `json:"ratio_1"` // omega_1/(c pi/L), L = (N+1) a
	Ratio3 float64 `json:"ratio_3"`
}

// Drive is the end-driven chain at one frequency.
type Drive struct {
	Omega    float64 `json:"omega"`
	Decay    float64 `json:"decay"`       // mu from cosh(mu) = m omega^2/(2k) - 1, 0 below the cut-off
	Fit      float64 `json:"decay_fit"`   // from the computed amplitudes of the first beads
	AmpFirst float64 `json:"amp_bead_1"`  // the amplitude of the first bead over the drive amplitude
	AmpExact float64 `json:"amp_exact_1"` // 1 below the cut-off, e^{-mu} above
	AmpErr   float64 `json:"amp_error"`   // the largest error of the amplitude over the first beads
	Speed    float64 `json:"front_speed"` // the speed of the front of the wave to bead 50, 0 if it does not arrive
	Group    float64 `json:"group_velocity"`
}

// Summary is the content of summary.json.
type Summary struct {
	Mass         float64    `json:"m"`
	Spring       float64    `json:"k"`
	Spacing      float64    `json:"a"`
	Cutoff       float64    `json:"cutoff"` // 2 sqrt(k/m)
	Spectra      []Spectrum `json:"spectra"`
	Diatomic     float64    `json:"diatomic_ratio"`
	DiaErr       float64    `json:"diatomic_error"` // the largest error of omega^2, in units of k/m
	GapLow       float64    `json:"gap_low"`        // the top of the acoustic branch, sqrt(2k/m2)
	GapHigh      float64    `json:"gap_high"`       // the bottom of the optical branch, sqrt(2k/m1)
	OpticalTop   float64    `json:"optical_top"`
	Limits       []Limit    `json:"limits"`
	EdgePhase    float64    `json:"edge_phase_velocity"` // omega/q at q a = pi, 2c/pi
	PluckN       int        `json:"pluck_n"`
	PluckAt      int        `json:"pluck_bead"`
	Pluck90      int        `json:"pluck_modes_90"` // the fewest modes that hold 90 per cent of the energy
	Pluck99      int        `json:"pluck_modes_99"`
	PluckFirst   float64    `json:"pluck_mode1_fraction"`
	PluckErr     float64    `json:"pluck_verlet_error"`
	PluckEnergy  float64    `json:"pluck_energy_error"` // the modal energies against the start energy
	VerletEnergy float64    `json:"pluck_verlet_energy_drift"`
	Drives       []Drive    `json:"drives"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "chain:", err)
		os.Exit(1)
	}
}

func parseInts(s string) ([]int, error) {
	var xs []int
	for _, f := range strings.Split(s, ",") {
		x, err := strconv.Atoi(strings.TrimSpace(f))
		if err != nil || x < 1 {
			return nil, fmt.Errorf("bad N %q", f)
		}
		xs = append(xs, x)
	}
	return xs, nil
}

func parseFloats(s string) ([]float64, error) {
	var xs []float64
	for _, f := range strings.Split(s, ",") {
		x, err := strconv.ParseFloat(strings.TrimSpace(f), 64)
		if err != nil || x <= 0 {
			return nil, fmt.Errorf("bad frequency %q", f)
		}
		xs = append(xs, x)
	}
	return xs, nil
}

// run parses the flags in args, computes the modes and the motions, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("chain", flag.ContinueOnError)
	m := fs.Float64("m", 1, "the mass of a bead")
	k := fs.Float64("k", 1, "the spring constant")
	a := fs.Float64("a", 1, "the spacing of the beads")
	nshow := fs.Int("n", 5, "the beads of the chain whose mode shapes are written")
	nlist := fs.String("spectra", "2,5,10,50,100", "the chains checked against the sine formula")
	ratio := fs.Float64("ratio", 2, "the mass ratio m2/m1 of the diatomic chain")
	pn := fs.Int("pluck-n", 20, "the beads of the plucked chain")
	pat := fs.Int("pluck-at", 5, "the plucked bead, from 1")
	dlist := fs.String("drive", "1,1.8,2.5", "the drive angular frequencies of the long chain, in units of sqrt(k/m)")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	ns, err := parseInts(*nlist)
	if err != nil {
		return err
	}
	drives, err := parseFloats(*dlist)
	if err != nil {
		return err
	}
	if *m <= 0 || *k <= 0 || *a <= 0 || *ratio <= 1 || *nshow < 1 || *pn < 2 || *pat < 1 || *pat > *pn {
		return fmt.Errorf("need positive m, k and a, ratio above 1, n >= 1, pluck-n >= 2 and pluck-at from 1 to pluck-n")
	}
	head := fmt.Sprintf("# chain -m %g -k %g -a %g -n %d -spectra %s -ratio %g -pluck-n %d -pluck-at %d -drive %s\n",
		*m, *k, *a, *nshow, *nlist, *ratio, *pn, *pat, *dlist)
	w0 := math.Sqrt(*k / *m)
	c := *a * w0
	sum := Summary{Mass: *m, Spring: *k, Spacing: *a, Cutoff: 2 * w0, Diatomic: *ratio}

	// The mode shapes of a short chain, with the fixed ends, against sin(j n pi/(N+1)).
	var b strings.Builder
	N := *nshow
	om, sh := Uniform(N, *m, *k).Modes()
	b.WriteString(head + "mode,omega,omega_exact,bead,x,x_exact\n")
	for n := 1; n <= N; n++ {
		s := shapeScaled(sh[n-1])
		for j := 0; j <= N+1; j++ {
			x := 0.0
			if j >= 1 && j <= N {
				x = s[j-1]
			}
			fmt.Fprintf(&b, "%d,%.12f,%.12f,%d,%.12f,%.12f\n", n, om[n-1], UniformOmega(n, N, *m, *k), j, x,
				math.Sin(float64(j*n)*math.Pi/float64(N+1)))
		}
	}
	if err := write(*out, "modes.csv", b.String()); err != nil {
		return err
	}

	// The spectra against the sine formula.
	b.Reset()
	b.WriteString(head + "n_beads,mode,qa,omega,omega_exact\n")
	for _, N := range ns {
		om, sh := Uniform(N, *m, *k).Modes()
		sp := Spectrum{N: N, Lowest: om[0], Highest: om[N-1]}
		for n := 1; n <= N; n++ {
			ex := UniformOmega(n, N, *m, *k)
			sp.MaxError = math.Max(sp.MaxError, math.Abs(om[n-1]-ex)/w0)
			s := shapeScaled(sh[n-1])
			for j := 1; j <= N; j++ {
				sp.ShapeErr = math.Max(sp.ShapeErr, math.Abs(s[j-1]-math.Sin(float64(j*n)*math.Pi/float64(N+1))))
			}
			fmt.Fprintf(&b, "%d,%d,%.9f,%.12f,%.12f\n", N, n, float64(n)*math.Pi/float64(N+1), om[n-1], ex)
		}
		sum.Spectra = append(sum.Spectra, sp)
	}
	if err := write(*out, "spectrum.csv", b.String()); err != nil {
		return err
	}

	// The approach to the string: omega_n against c n pi/L.
	b.Reset()
	b.WriteString(head + "n_beads,ratio_1,ratio_3,ratio_1_series\n")
	for _, N := range []int{3, 5, 10, 20, 50, 100, 200} {
		om, _ := Uniform(N, *m, *k).Modes()
		L := float64(N+1) * *a
		lm := Limit{N: N, Ratio1: om[0] / (c * math.Pi / L), Ratio3: om[2] / (c * 3 * math.Pi / L)}
		x := math.Pi / float64(N+1)
		fmt.Fprintf(&b, "%d,%.12f,%.12f,%.12f\n", N, lm.Ratio1, lm.Ratio3, 1-x*x/24)
		sum.Limits = append(sum.Limits, lm)
	}
	if err := write(*out, "limit.csv", b.String()); err != nil {
		return err
	}

	// The dispersion relation of the uniform chain and of the diatomic chain (cell length 2a, masses m and ratio m).
	b.Reset()
	b.WriteString(head + "qa,omega,omega_string,phase_velocity,group_velocity,acoustic,optical\n")
	m2 := *ratio * *m
	for i := 0; i <= 200; i++ {
		qa := math.Pi * float64(i) / 200
		q := qa / *a
		wl := Lattice(q, *a, *m, *k)
		vp := c
		if i > 0 {
			vp = wl / q
		}
		ac, op := DiatomicOmega(q, 2**a, *m, m2, *k) // the cell is 2a, so q a = pi is the edge of its first zone
		fmt.Fprintf(&b, "%.6f,%.12f,%.12f,%.12f,%.12f,%.12f,%.12f\n", qa, wl, c*q, vp, GroupVelocity(q, *a, *m, *k), ac, op)
	}
	if err := write(*out, "dispersion.csv", b.String()); err != nil {
		return err
	}
	sum.EdgePhase = Lattice(math.Pi / *a, *a, *m, *k) / (math.Pi / *a)
	// a ring of 20 cells: its modes are the two branches at q = 2 pi p/(20 * 2a)
	ring := Diatomic(20, *m, m2, *k)
	rom, _ := ring.Modes()
	var want []float64
	for p := range 20 {
		ac, op := DiatomicOmega(2*math.Pi*float64(p)/(20*2**a), 2**a, *m, m2, *k)
		want = append(want, ac, op)
	}
	sortFloats(want)
	for i := range want {
		sum.DiaErr = math.Max(sum.DiaErr, math.Abs(rom[i]*rom[i]-want[i]*want[i])/(w0*w0))
	}
	sum.GapLow, sum.GapHigh = math.Sqrt(2**k/m2), math.Sqrt(2**k / *m)
	sum.OpticalTop = math.Sqrt(2 * *k * (1 / *m + 1/m2))

	// The pluck: bead p raised by 1 and the others on the straight lines to the ends, released at rest.
	pc := Uniform(*pn, *m, *k)
	pom, psh := pc.Modes()
	s0 := State{X: make([]float64, *pn), V: make([]float64, *pn)}
	for j := 1; j <= *pn; j++ {
		if j <= *pat {
			s0.X[j-1] = float64(j) / float64(*pat)
		} else {
			s0.X[j-1] = float64(*pn+1-j) / float64(*pn+1-*pat)
		}
	}
	e0 := pc.Energy(s0)
	_, en := ModalMotion(pc, pom, psh, s0, 0)
	b.Reset()
	b.WriteString(head + "mode,omega,energy_fraction,cumulative\n")
	total, cum := 0.0, 0.0
	for _, e := range en {
		total += e
	}
	sum.PluckEnergy = math.Abs(total/e0 - 1)
	sum.PluckN, sum.PluckAt, sum.PluckFirst = *pn, *pat, en[0]/total
	order := make([]float64, len(en))
	copy(order, en)
	sortFloats(order)
	acc := 0.0
	for i := len(order) - 1; i >= 0; i-- {
		acc += order[i]
		if sum.Pluck90 == 0 && acc >= 0.9*total {
			sum.Pluck90 = len(order) - i
		}
		if sum.Pluck99 == 0 && acc >= 0.99*total {
			sum.Pluck99 = len(order) - i
		}
	}
	for n, e := range en {
		cum += e
		fmt.Fprintf(&b, "%d,%.12f,%.12e,%.12f\n", n+1, pom[n], e/total, cum/total)
	}
	if err := write(*out, "pluck_modes.csv", b.String()); err != nil {
		return err
	}
	// the motion over one period of the lowest mode, by the modes and by Verlet with a small step
	T1 := 2 * math.Pi / pom[0]
	h := 1e-3 / w0
	steps := int(math.Ceil(T1 / h))
	h = T1 / float64(steps)
	s := s0
	b.Reset()
	b.WriteString(head + "t,bead,x,x_verlet\n")
	frames := 16
	for i := 0; i <= steps; i++ {
		t := float64(i) * h
		if i%(steps/frames) == 0 || i == steps {
			ex, _ := ModalMotion(pc, pom, psh, s0, t)
			for j := range ex.X {
				sum.PluckErr = math.Max(sum.PluckErr, math.Abs(ex.X[j]-s.X[j]))
			}
			if i%(steps/frames) == 0 {
				for j := 0; j <= *pn+1; j++ {
					var x, xv float64
					if j >= 1 && j <= *pn {
						x, xv = ex.X[j-1], s.X[j-1]
					}
					fmt.Fprintf(&b, "%.6f,%d,%.12f,%.12f\n", t, j, x, xv)
				}
			}
		}
		sum.VerletEnergy = math.Max(sum.VerletEnergy, math.Abs(pc.Energy(s)/e0-1))
		if i < steps {
			s = pc.Step(s, t, h, nil)
		}
	}
	if err := write(*out, "pluck.csv", b.String()); err != nil {
		return err
	}

	// A long chain driven at its left end as sin(omega t), switched on smoothly over 20 periods. Below the cut-off a
	// wave moves along the chain at the group velocity with the drive amplitude; above it the motion falls as
	// (-1)^j e^{-mu j} and no wave moves. The front is the time at which bead 50 first moves by half the drive.
	b.Reset()
	b.WriteString(head + "omega,bead,amp,amp_exact\n")
	const nl, tend, at = 400, 300.0, 50
	lc := Uniform(nl, *m, *k)
	for _, wr := range drives {
		wd := wr * w0
		dr := Drive{Omega: wd, Decay: Decay(wd, *m, *k)}
		if dr.Decay == 0 {
			dr.Group = GroupVelocity(2*math.Asin(wd/(2*w0)) / *a, *a, *m, *k)
		}
		ramp := 20 * 2 * math.Pi / wd
		y := func(t float64) float64 {
			r := 1.0
			if t < ramp {
				r = math.Sin(math.Pi*t/(2*ramp)) * math.Sin(math.Pi*t/(2*ramp))
			}
			return r * math.Sin(wd*t)
		}
		T := 2 * math.Pi / wd
		per := int(math.Ceil(T / (0.005 / w0))) // a whole number of steps in each period of the drive
		h := T / float64(per)
		st := State{X: make([]float64, nl), V: make([]float64, nl)}
		n := int(tend / h)
		proj := 4 * per // the last 4 periods
		cs := make([]float64, nl)
		sn := make([]float64, nl)
		front := -1.0
		for i := range n {
			t := float64(i) * h
			st = lc.Step(st, t, h, y)
			if front < 0 && math.Abs(st.X[at-1]) > 0.5 {
				front = t + h
			}
			if i >= n-proj {
				s, c := math.Sincos(wd * (t + h))
				for j := range nl {
					cs[j] += st.X[j] * c
					sn[j] += st.X[j] * s
				}
			}
		}
		amps := make([]float64, 40)
		for j := range amps {
			amps[j] = 2 * math.Hypot(cs[j], sn[j]) / float64(proj)
			ex := math.Exp(-dr.Decay * float64(j+1))
			dr.AmpErr = math.Max(dr.AmpErr, math.Abs(amps[j]-ex))
			fmt.Fprintf(&b, "%g,%d,%.9e,%.9e\n", wr, j+1, amps[j], ex)
		}
		dr.AmpFirst, dr.AmpExact = amps[0], math.Exp(-dr.Decay)
		if dr.Decay > 0 {
			// the mean slope of ln(amp) over beads 1 to 3
			dr.Fit = (math.Log(amps[0]) - math.Log(amps[2])) / 2
		}
		if front > 0 {
			// the drive reaches half its amplitude at ramp/2, and bead at reaches half at front
			dr.Speed = at * *a / (front - ramp/2)
		}
		sum.Drives = append(sum.Drives, dr)
	}
	if err := write(*out, "drive.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}

	fmt.Fprintf(w, "chain: m = %g, k = %g, a = %g; sqrt(k/m) = %g rad/s, cut-off %g rad/s, c = %g\n", *m, *k, *a, w0,
		2*w0, c)
	for _, sp := range sum.Spectra {
		fmt.Fprintf(w, "N = %d: omega_1 = %.9f, omega_N = %.9f, largest error against the sine formula %.1e, shapes %.1e\n",
			sp.N, sp.Lowest, sp.Highest, sp.MaxError, sp.ShapeErr)
	}
	for _, l := range sum.Limits {
		fmt.Fprintf(w, "N = %d: omega_1/(c pi/L) = %.9f, omega_3/(3 c pi/L) = %.9f\n", l.N, l.Ratio1, l.Ratio3)
	}
	fmt.Fprintf(w, "phase velocity at q a = pi: %.6f (2c/pi = %.6f); group velocity 0 there\n", sum.EdgePhase, 2*c/math.Pi)
	fmt.Fprintf(w, "diatomic ring, m2/m1 = %g: error against the two branches %.1e; gap from %.6f to %.6f, top %.6f\n",
		*ratio, sum.DiaErr, sum.GapLow, sum.GapHigh, sum.OpticalTop)
	fmt.Fprintf(w, "pluck of bead %d of %d: mode 1 has %.4f of the energy, 90 per cent in %d modes, 99 per cent in %d; "+
		"modal energy error %.1e; Verlet against the modes %.1e, energy drift %.1e\n", *pat, *pn, sum.PluckFirst,
		sum.Pluck90, sum.Pluck99, sum.PluckEnergy, sum.PluckErr, sum.VerletEnergy)
	for _, d := range sum.Drives {
		fmt.Fprintf(w, "drive at %.3f rad/s: amplitude of bead 1 %.6f (exact %.6f), largest error over 40 beads %.1e; "+
			"decay per bead %.6f (fit %.6f); front speed %.4f (group velocity %.4f)\n", d.Omega, d.AmpFirst, d.AmpExact,
			d.AmpErr, d.Decay, d.Fit, d.Speed, d.Group)
	}
	return nil
}

// shapeScaled scales a mode shape so that it matches sin(j n pi/(N+1)): the same sign at its largest component and
// sum x^2 = (N+1)/2.
func shapeScaled(s []float64) []float64 {
	N := len(s)
	var ss float64
	for _, x := range s {
		ss += x * x
	}
	f := math.Sqrt(float64(N+1) / 2 / ss)
	// the sign: compare with the first bead, sin(n pi/(N+1)) > 0
	if s[0] < 0 {
		f = -f
	}
	out := make([]float64, N)
	for j, x := range s {
		out[j] = f * x
	}
	return out
}

func sortFloats(x []float64) {
	for i := 1; i < len(x); i++ {
		for j := i; j > 0 && x[j] < x[j-1]; j-- {
			x[j], x[j-1] = x[j-1], x[j]
		}
	}
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
