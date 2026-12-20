// Command cyclotron moves a charged particle in a uniform magnetic field, and in crossed uniform electric and
// magnetic fields, by the Boris push, and writes the data for E1, Chapter 7 (the magnetic field):
//
//	go run ./E1/cyclotron -out E1/cyclotron/out
//
// The default particle is a proton in B = 1 T along z. It writes circle.csv (v across B), helix.csv (v with a part
// along B), crossed.csv (E = 1e5 V/m along y as well, for four start speeds: the cycloid, the trochoids and the
// straight path of the velocity selector), steps.csv (the errors against the steps in each turn) and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"
)

// The constants of CODATA 2018 (exact for e).
const (
	charge    = 1.602176634e-19   // C
	mProton   = 1.67262192369e-27 // kg
	mElectron = 9.1093837015e-31  // kg
)

// Crossed is one start speed in crossed fields in summary.json.
type Crossed struct {
	V0       float64 `json:"v0_over_drift"`  // the start speed along x over E/B
	Drift    float64 `json:"drift"`          // the centre of the velocity circle, along x, m/s
	DriftPos float64 `json:"drift_position"` // the turn-averaged speed along x from the positions, m/s
	Radius   float64 `json:"radius"`         // the radius of the circle about the moving centre, m
	RadiusF  float64 `json:"radius_exact"`   // m |v0 - E/B|/(qB)
	Height   float64 `json:"height"`         // the range of y, m
	HeightF  float64 `json:"height_exact"`   // 2 m |v0 - E/B|/(qB)
	MaxY     float64 `json:"max_abs_y"`      // for the selector run, the largest |y|
	MaxW     float64 `json:"max_energy"`     // the largest change of (1/2) m v^2 - q E.x over (1/2) m (E/B)^2
}

// Summary is the content of summary.json.
type Summary struct {
	Q        float64   `json:"q"`
	M        float64   `json:"m"`
	B        float64   `json:"b"`
	E        float64   `json:"e"`
	V        float64   `json:"v"`
	VPar     float64   `json:"v_parallel"`
	Steps    int       `json:"steps_per_turn"`
	Omega    float64   `json:"omega"`         // q B/m, rad/s
	Freq     float64   `json:"f"`             // q B/(2 pi m), Hz
	Period   float64   `json:"period_exact"`  // 2 pi m/(q B), s
	PeriodS  float64   `json:"period"`        // from the turn in each step, s
	PeriodB  float64   `json:"period_boris"`  // 2 pi h/(2 atan(omega h/2)), s
	Radius   float64   `json:"radius_exact"`  // m v/(q B), m
	RadiusS  float64   `json:"radius"`        // from the circle through three positions, m
	RadiusB  float64   `json:"radius_boris"`  // (m v/(q B)) sqrt(1 + (omega h/2)^2), m
	Spread   float64   `json:"radius_spread"` // the largest spread of the radius along the path, m
	SpeedErr float64   `json:"speed_error"`   // the largest relative change of the speed
	Pitch    float64   `json:"pitch"`         // the advance along B in one turn of the helix, m
	PitchF   float64   `json:"pitch_exact"`   // 2 pi m v_par/(q B)
	DriftF   float64   `json:"drift_exact"`   // E/B, m/s
	Crossed  []Crossed `json:"crossed"`
	FElec    float64   `json:"f_electron_exact"` // q B/(2 pi m_e) at the same B, Hz
	FElecS   float64   `json:"f_electron"`
	Order    float64   `json:"order_period"` // the order of the period error in h
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "cyclotron:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, moves the particles, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("cyclotron", flag.ContinueOnError)
	bz := fs.Float64("b", 1, "the magnetic field along z, T")
	ey := fs.Float64("e", 1e5, "the electric field along y in the crossed runs, V/m")
	v := fs.Float64("v", 1e6, "the speed across B of the circle and the helix, m/s")
	vpar := fs.Float64("vpar", 2e5, "the speed along B of the helix, m/s")
	electron := fs.Bool("electron", false, "move an electron in place of a proton")
	steps := fs.Int("steps", 1000, "the steps in each turn")
	turns := fs.Int("turns", 3, "the turns kept in each path")
	every := fs.Int("every", 5, "keep one point in this many steps")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *bz <= 0 || *ey <= 0 || *v <= 0 || *vpar < 0 || *steps < 8 || *turns < 1 || *every < 1 {
		return fmt.Errorf("need positive b, e and v, vpar >= 0, steps >= 8, turns >= 1 and every >= 1")
	}
	q, m := charge, mProton
	if *electron {
		q, m = -charge, mElectron
	}
	pb := Particle{Q: q, M: m, B: Vec{Z: *bz}}
	om := math.Abs(pb.Omega())
	T := 2 * math.Pi / om
	h := T / float64(*steps)
	n := *steps * *turns
	sum := Summary{Q: q, M: m, B: *bz, E: *ey, V: *v, VPar: *vpar, Steps: *steps, Omega: om, Freq: om / (2 * math.Pi),
		Period: T, PeriodB: 2 * math.Pi * h / BorisAngle(om, h), Radius: m * *v / (math.Abs(q) * *bz),
		PitchF: *vpar * T, DriftF: *ey / *bz, FElec: charge * *bz / (2 * math.Pi * mElectron)}
	sum.RadiusB = sum.Radius * math.Sqrt(1+(om*h/2)*(om*h/2))
	head := fmt.Sprintf("# cyclotron -b %g -e %g -v %g -vpar %g -steps %d (q %g C, m %g kg, period %.9g s)\n",
		*bz, *ey, *v, *vpar, *steps, q, m, T)
	cols := "t,x,y,z,vx,vy,vz\n"
	dump := func(b *strings.Builder, path []Sample, pre string) {
		for k, s := range path {
			if k%*every == 0 {
				fmt.Fprintf(b, "%s%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g\n", pre, s.T, s.X.X, s.X.Y, s.X.Z, s.V.X, s.V.Y,
					s.V.Z)
			}
		}
	}

	// The circle and the helix.
	for _, hel := range []bool{false, true} {
		v0 := Vec{X: *v}
		if hel {
			v0.Z = *vpar
		}
		path := pb.Run(Vec{}, v0, h, n)
		g := pb.Measure(path)
		var b strings.Builder
		b.WriteString(head + cols)
		dump(&b, path, "")
		name := "circle.csv"
		if hel {
			name = "helix.csv"
			sum.Pitch = *vpar * 2 * math.Pi * h / g.Angle
		} else {
			sum.RadiusS, sum.Spread = g.Radius, g.RadiusSpread
			sum.PeriodS = 2 * math.Pi * h / g.Angle
			for _, s := range path {
				sum.SpeedErr = math.Max(sum.SpeedErr, math.Abs(s.V.Norm() / *v - 1))
			}
		}
		if err := write(*out, name, b.String()); err != nil {
			return err
		}
	}

	// Crossed fields: E along y, B along z, the drift E/B along x.
	pc := Particle{Q: q, M: m, B: Vec{Z: *bz}, E: Vec{Y: *ey}}
	vd := pc.Drift()
	var b strings.Builder
	b.WriteString(head + "v0_over_drift," + cols)
	for _, f := range []float64{0, 0.5, 1, -1} {
		path := pc.Run(Vec{}, vd.Scale(f), h, n)
		cr := Crossed{V0: f, RadiusF: m * math.Abs(f-1) * vd.Norm() / (math.Abs(q) * *bz)}
		cr.HeightF = 2 * cr.RadiusF
		lo, hi := math.Inf(1), math.Inf(-1)
		w0 := 0.0
		for k, s := range path {
			lo, hi = math.Min(lo, s.X.Y), math.Max(hi, s.X.Y)
			cr.MaxY = math.Max(cr.MaxY, math.Abs(s.X.Y))
			if k > 0 {
				vn := s.V.Add(path[k-1].V).Scale(0.5)
				wk := m*vn.Dot(vn)/2 - q*pc.E.Dot(s.X)
				if k == 1 {
					w0 = wk
				}
				cr.MaxW = math.Max(cr.MaxW, math.Abs(wk-w0)/(m*vd.Dot(vd)/2))
			}
		}
		cr.Height = hi - lo
		// the positions over whole turns of the Boris period: the mean speed along x
		tb := 2 * math.Pi * h / BorisAngle(om, h)
		kEnd := int(math.Floor(float64(n) * h / tb))
		tEnd := float64(kEnd) * tb
		j := int(tEnd / h)
		fr := tEnd/h - float64(j)
		xEnd := path[j].X.X + fr*(path[j+1].X.X-path[j].X.X)
		cr.DriftPos = xEnd / tEnd
		if f != 1 {
			g := pc.Measure(path)
			cr.Drift, cr.Radius = g.Drift.X, g.Radius
		} else {
			cr.Drift = path[len(path)-1].V.X
		}
		sum.Crossed = append(sum.Crossed, cr)
		dump(&b, path, fmt.Sprintf("%g,", f))
	}
	if err := write(*out, "crossed.csv", b.String()); err != nil {
		return err
	}

	// The errors against the steps in each turn.
	b.Reset()
	b.WriteString(head + "steps_per_turn,radius_error,radius_error_boris,period_error,period_error_boris,speed_error\n")
	var pe [2]float64
	for i, ns := range []int{10, 20, 50, 100, 200, 500, 1000} {
		hh := T / float64(ns)
		path := pb.Run(Vec{}, Vec{X: *v}, hh, 3*ns)
		g := pb.Measure(path)
		per := 2 * math.Pi * hh / g.Angle
		rb := sum.Radius * math.Sqrt(1+(om*hh/2)*(om*hh/2))
		sp := 0.0
		for _, s := range path {
			sp = math.Max(sp, math.Abs(s.V.Norm() / *v - 1))
		}
		fmt.Fprintf(&b, "%d,%.6e,%.6e,%.6e,%.6e,%.3e\n", ns, g.Radius/sum.Radius-1, rb/sum.Radius-1, per/T-1,
			om*hh/BorisAngle(om, hh)-1, sp)
		if i == 3 {
			pe[0] = per/T - 1
		}
		if i == 4 {
			pe[1] = per/T - 1
		}
	}
	sum.Order = math.Log2(pe[0] / pe[1])
	if err := write(*out, "steps.csv", b.String()); err != nil {
		return err
	}

	// The electron at the same field.
	pe2 := Particle{Q: -charge, M: mElectron, B: Vec{Z: *bz}}
	he := 2 * math.Pi / math.Abs(pe2.Omega()) / float64(*steps)
	ge := pe2.Measure(pe2.Run(Vec{}, Vec{X: *v}, he, 2**steps))
	sum.FElecS = ge.Angle / (2 * math.Pi * he)

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "circle: radius %.9g m (m v/qB %.9g, Boris %.9g), period %.9g s (2 pi m/qB %.9g, Boris %.9g), "+
		"f %.6g Hz, speed to %.1e\n", sum.RadiusS, sum.Radius, sum.RadiusB, sum.PeriodS, sum.Period, sum.PeriodB,
		sum.Freq, sum.SpeedErr)
	fmt.Fprintf(w, "helix: pitch %.9g m (exact %.9g)\n", sum.Pitch, sum.PitchF)
	for _, c := range sum.Crossed {
		fmt.Fprintf(w, "crossed, v0 = %g E/B: drift %.9g m/s (velocity circle), %.9g m/s (positions), E/B %.9g; "+
			"radius %.6g m (exact %.6g), height %.6g m, |y| up to %.2e m, energy to %.2e\n", c.V0, c.Drift,
			c.DriftPos, sum.DriftF, c.Radius, c.RadiusF, c.Height, c.MaxY, c.MaxW)
	}
	fmt.Fprintf(w, "electron: f %.6g Hz (exact %.6g); period error order %.3f\n", sum.FElecS, sum.FElec, sum.Order)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
