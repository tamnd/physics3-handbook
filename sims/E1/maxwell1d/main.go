// Command maxwell1d steps the two curl equations of a plane wave, dEx/dt = -(1/eps) d(By/mu)/dz and
// dBy/dt = -dEx/dz, on a line of cells by the method of Yee, and writes the data for E1, Chapter 13 (fig:emw-fdtd):
//
//	go run ./E1/maxwell1d -out E1/maxwell1d/out
//
// The default run is the one of the figure: 1600 cells of 1 mm, c0 dt = dz/2, a Gaussian pulse of Ex of height
// 1 V/m and width 30 cells that starts at the cell 300 and moves along +z, and a slab with eps = 4 eps0 from the
// cell 900 to the end. The program also measures the speed of a pulse in vacuum and in four materials, the parts
// of a pulse that go back from and into four slabs, the speed of sine waves on the grid against the formula of
// Yee's method, the growth of the shortest waves when c0 dt > dz, and the ends of Mur that let a pulse out.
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

// Medium is one uniform material of the speed table.
type Medium struct {
	EpsR      float64 `json:"eps_r"`
	MuR       float64 `json:"mu_r"`
	Speed     float64 `json:"speed"`       // m/s, from the centroid of the pulse
	Expected  float64 `json:"speed_exact"` // c0/sqrt(eps_r mu_r)
	Ratio     float64 `json:"ratio"`       // speed/expected
	Invariant float64 `json:"invariant_drift"`
}

// Slab is one slab of the reflection table.
type Slab struct {
	EpsR      float64 `json:"eps_r"`
	MuR       float64 `json:"mu_r"`
	R         float64 `json:"r"` // the peak of the pulse that goes back, over the peak that came in
	RExact    float64 `json:"r_exact"`
	T         float64 `json:"t"` // the peak of the pulse in the slab
	TExact    float64 `json:"t_exact"`
	Width     float64 `json:"width_ratio"` // the width in the slab over the width in vacuum
	WidthF    float64 `json:"width_ratio_exact"`
	EnergyR   float64 `json:"energy_back"` // the part of the energy that goes back, r^2
	EnergyT   float64 `json:"energy_in"`   // the part in the slab, 1 - r^2
	Speed     float64 `json:"speed_in_slab"`
	SpeedF    float64 `json:"speed_in_slab_exact"`
	Invariant float64 `json:"invariant_drift"`
}

// Dispersion is one sine wave on the grid.
type Dispersion struct {
	Cells    float64 `json:"cells_per_wavelength"`
	Courant  float64 `json:"courant"`
	Measured float64 `json:"phase_speed_over_c"`
	Formula  float64 `json:"phase_speed_formula"`
}

// Courant is one run of the stability table.
type Courant struct {
	S        float64 `json:"courant"`
	MaxE     float64 `json:"max_e_over_e0"`
	Growth   float64 `json:"growth_per_step"`
	Expected float64 `json:"growth_formula"`
}

// Summary is the content of summary.json.
type Summary struct {
	N          int          `json:"cells"`
	Dz         float64      `json:"dz"`
	Dt         float64      `json:"dt"`
	S          float64      `json:"courant"`
	C0         float64      `json:"c0"`
	Steps      []int        `json:"snapshot_steps"`
	VacSpeed   float64      `json:"vacuum_speed"`
	VacRatio   float64      `json:"vacuum_speed_over_c0"`
	Figure     Slab         `json:"figure"`
	TPeakAt    float64      `json:"transmitted_peak_z"`       // m, at the last snapshot
	TPeakAtF   float64      `json:"transmitted_peak_z_exact"` // from the speeds c0 and c0/sqrt(eps mu)
	RPeakAt    float64      `json:"reflected_peak_z"`
	RPeakAtF   float64      `json:"reflected_peak_z_exact"`
	Media      []Medium     `json:"media"`
	Slabs      []Slab       `json:"slabs"`
	Dispersion []Dispersion `json:"dispersion"`
	Courants   []Courant    `json:"stability"`
	OpenLeft1  float64      `json:"open_ends_energy_left_courant_1"`
	OpenLeft   float64      `json:"open_ends_energy_left"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "maxwell1d:", err)
		os.Exit(1)
	}
}

// config is the geometry of the flags.
type config struct {
	n          int
	dz, s      float64
	slab       int
	z0, width  float64 // cells
	eps, mu    float64
	snaps      []int
	pulse      func(s float64) float64
	firstSteps int // the steps before the pulse reaches the slab
}

func (c config) grid(eps, mu float64, slab bool) *Grid {
	ef := func(z float64) float64 {
		if slab && z >= float64(c.slab)*c.dz-c.dz/4 {
			return eps
		}
		if slab {
			return 1
		}
		return eps
	}
	mf := func(z float64) float64 {
		if slab && z >= float64(c.slab)*c.dz {
			return mu
		}
		if slab {
			return 1
		}
		return mu
	}
	g := NewGrid(c.n, c.dz, c.s, ef, mf)
	g.SetPulse(c.pulse, c.z0*c.dz)
	return g
}

// slabRun runs the slab (eps, mu) to the last snapshot and measures the two pulses. snap, if not nil, gets Ex at
// each snapshot step, and log gets a line of energies every 20 steps.
func (c config) slabRun(eps, mu float64, snap map[int][]float64, log *strings.Builder) (Slab, *Grid) {
	g := c.grid(eps, mu, true)
	last := c.snaps[len(c.snaps)-1]
	w0 := g.Width(0, c.n)
	e0 := g.Energy(0, c.n)
	inv0 := g.Invariant()
	drift := 0.0
	mid := last - (last-c.firstSteps)/3 // a step when the pulse in the slab is well inside it
	var zMid, tMid float64
	for {
		if snap != nil {
			for _, s := range c.snaps {
				if s == g.Steps {
					snap[s] = append([]float64(nil), g.E...)
				}
			}
		}
		if log != nil && g.Steps%20 == 0 {
			fmt.Fprintf(log, "%d,%.6e,%.10e,%.10e,%.10e,%.10e\n", g.Steps, g.Time(), g.Invariant(), g.Energy(0, c.n),
				g.Energy(0, c.slab-1), g.Energy(c.slab, c.n))
		}
		drift = math.Max(drift, math.Abs(g.Invariant()-inv0)/inv0)
		if g.Steps == mid {
			zMid, tMid = g.Centroid(c.slab+2, c.n), g.Time()
		}
		if g.Steps == last {
			break
		}
		g.Advance()
	}
	r, t := Reflection(1, 1, eps, mu)
	v := 1 / math.Sqrt(eps*mu)
	pr, _ := g.Peak(0, c.slab-1)
	pt, _ := g.Peak(c.slab, c.n)
	res := Slab{EpsR: eps, MuR: mu, R: pr, RExact: r, T: pt, TExact: t, WidthF: v, Invariant: drift,
		SpeedF: v * C0()}
	res.Width = g.Width(c.slab, c.n) / w0
	res.EnergyR = g.Energy(0, c.slab-1) / e0
	res.EnergyT = g.Energy(c.slab, c.n) / e0
	res.Speed = (g.Centroid(c.slab+2, c.n) - zMid) / (g.Time() - tMid)
	return res, g
}

// speed measures the speed of the pulse in a uniform material from its centroid.
func (c config) speed(eps, mu float64) Medium {
	g := c.grid(eps, mu, false)
	v := C0() / math.Sqrt(eps*mu)
	// move the pulse by about (0.6 n - z0) cells, or less in a slow material
	steps := int((0.6*float64(c.n) - c.z0) / c.s)
	inv0 := g.Invariant()
	drift := 0.0
	for g.Steps < steps/6 {
		g.Advance()
	}
	z1, t1 := g.Centroid(0, c.n), g.Time()
	for g.Steps < steps {
		g.Advance()
		drift = math.Max(drift, math.Abs(g.Invariant()-inv0)/inv0)
	}
	sp := (g.Centroid(0, c.n) - z1) / (g.Time() - t1)
	return Medium{EpsR: eps, MuR: mu, Speed: sp, Expected: v, Ratio: sp / v, Invariant: drift}
}

// standing measures the phase speed of the sine wave with cells cells to the wavelength in a box of 200 cells. The
// wave starts at rest, and its amplitude a(n) = sum of Ex sin(k z) is recorded for 20 periods. For one sine wave on
// the grid a(n+1) + a(n-1) = 2 cos(omega dt) a(n) at each step, and a least-squares fit of this rule gives omega.
func standing(cells, s float64) float64 {
	n := 200
	g := NewGrid(n, 1e-3, s, nil, nil)
	k := 2 * math.Pi / (cells * g.Dz)
	for i := range g.E {
		g.E[i] = math.Sin(k * float64(i) * g.Dz)
	}
	g.E[0], g.E[n] = 0, 0
	amp := func() float64 {
		a := 0.0
		for i := range g.E {
			a += g.E[i] * math.Sin(k*float64(i)*g.Dz)
		}
		return a
	}
	as := []float64{amp()}
	steps := int(20 * cells / s)
	for g.Steps < steps {
		g.Advance()
		as = append(as, amp())
	}
	num, den := 0.0, 0.0
	for i := 1; i+1 < len(as); i++ {
		num += as[i] * (as[i+1] + as[i-1])
		den += 2 * as[i] * as[i]
	}
	omega := math.Acos(num/den) / g.Dt
	return omega / (k * C0())
}

// stability starts a spike of 1 V/m in the middle of a box of 40 cells and steps it 400 times.
func stability(s float64) Courant {
	n := 40
	g := NewGrid(n, 1e-3, s, nil, nil)
	g.E[n/2] = 1
	maxE := func() float64 {
		m := 0.0
		for _, e := range g.E {
			m = math.Max(m, math.Abs(e))
		}
		return m
	}
	top, at300 := 1.0, 0.0
	for g.Steps < 400 {
		g.Advance()
		top = math.Max(top, maxE())
		if g.Steps == 300 {
			at300 = maxE()
		}
	}
	return Courant{S: s, MaxE: top, Growth: math.Pow(maxE()/at300, 1.0/100), Expected: Growth(s, n)}
}

// openEnds sends the pulse out of a vacuum grid with the ends of Mur and gives the energy left over the energy at
// the start.
func (c config) openEnds(s float64) float64 {
	cc := c
	cc.s = s
	g := cc.grid(1, 1, false)
	g.Open = true
	e0 := g.Energy(0, c.n)
	steps := int((float64(c.n) - c.z0 + 8*c.width) / s)
	for g.Steps < steps {
		g.Advance()
	}
	return g.Energy(0, c.n) / e0
}

func parseSteps(s string) ([]int, error) {
	var out []int
	for _, f := range strings.Split(s, ",") {
		v, err := strconv.Atoi(strings.TrimSpace(f))
		if err != nil {
			return nil, fmt.Errorf("bad step %q", f)
		}
		if len(out) > 0 && v <= out[len(out)-1] {
			return nil, fmt.Errorf("the snapshot steps must increase")
		}
		out = append(out, v)
	}
	return out, nil
}

// run parses the flags in args, runs the grids, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("maxwell1d", flag.ContinueOnError)
	n := fs.Int("n", 1600, "the number of cells")
	dz := fs.Float64("dz", 1e-3, "the length of a cell, m")
	s := fs.Float64("courant", 0.5, "c0 dt/dz; above 1 the method is not stable")
	slab := fs.Int("slab", 900, "the first node of the slab")
	eps := fs.Float64("eps", 4, "the relative permittivity of the slab")
	mu := fs.Float64("mu", 1, "the relative permeability of the slab")
	z0 := fs.Float64("z0", 300, "the start of the pulse, in cells")
	width := fs.Float64("width", 30, "the width of the pulse exp(-(z/width)^2), in cells")
	snapFlag := fs.String("snap", "600,1260,2400", "the steps of the snapshots; the last one ends the run")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	snaps, err := parseSteps(*snapFlag)
	if err != nil {
		return err
	}
	if *n < 100 || *dz <= 0 || *s <= 0 || *s > 1 || *eps < 1 || *mu < 1 || *width < 3 {
		return fmt.Errorf("need n >= 100, dz > 0, 0 < courant <= 1, eps >= 1, mu >= 1 and width >= 3")
	}
	if *z0 < 4**width || *z0+4**width > float64(*slab) || *slab+int(4**width) > *n {
		return fmt.Errorf("the pulse must start at least 4 widths from the left end and from the slab")
	}
	c := config{n: *n, dz: *dz, s: *s, slab: *slab, z0: *z0, width: *width, eps: *eps, mu: *mu, snaps: snaps}
	c.pulse = func(x float64) float64 { return math.Exp(-math.Pow(x/(c.width*c.dz), 2)) }
	c.firstSteps = int((float64(c.slab) - c.z0) / c.s)
	last := snaps[len(snaps)-1]
	v2 := 1 / math.Sqrt(*eps**mu)
	// the reflected pulse must stay clear of the left end, and the pulse in the slab must be in it and clear of the end
	if last < c.firstSteps+int(3**width / *s) {
		return fmt.Errorf("the last snapshot must come after the pulse has gone into the slab")
	}
	if back := float64(c.slab) - (float64(last)-float64(c.firstSteps))**s; back < 3**width {
		return fmt.Errorf("the pulse that goes back reaches the left end before the last snapshot")
	}
	if fwd := float64(c.slab) + (float64(last)-float64(c.firstSteps))**s*v2; fwd > float64(*n)-3**width*v2 {
		return fmt.Errorf("the pulse in the slab reaches the right end before the last snapshot")
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	head := fmt.Sprintf("# maxwell1d -n %d -dz %g -courant %g -slab %d -eps %g -mu %g -z0 %g -width %g -snap %s\n", *n,
		*dz, *s, *slab, *eps, *mu, *z0, *width, *snapFlag)

	sum := Summary{N: *n, Dz: *dz, S: *s, C0: C0(), Steps: snaps}

	// the run of the figure
	snap := make(map[int][]float64)
	var eb strings.Builder
	eb.WriteString(head + "step,t,invariant,energy,energy_left_of_slab,energy_in_slab\n")
	fig, g := c.slabRun(*eps, *mu, snap, &eb)
	sum.Dt = g.Dt
	sum.Figure = fig
	_, it := g.Peak(c.slab, c.n)
	_, ir := g.Peak(0, c.slab-1)
	sum.TPeakAt, sum.RPeakAt = float64(it)*c.dz, float64(ir)*c.dz
	tFace := (float64(c.slab) - c.z0) * c.dz / C0()
	sum.TPeakAtF = float64(c.slab)*c.dz + v2*C0()*(g.Time()-tFace)
	sum.RPeakAtF = float64(c.slab)*c.dz - C0()*(g.Time()-tFace)

	var sb strings.Builder
	sb.WriteString(head + "i,z,eps_r")
	for _, st := range snaps {
		fmt.Fprintf(&sb, ",ex_step_%d", st)
	}
	sb.WriteString("\n")
	for i := 0; i <= c.n; i++ {
		fmt.Fprintf(&sb, "%d,%.6g,%g", i, float64(i)*c.dz, g.EpsR[i])
		for _, st := range snaps {
			fmt.Fprintf(&sb, ",%.6e", snap[st][i])
		}
		sb.WriteString("\n")
	}

	// the speed in vacuum and in four materials
	media := [][2]float64{{1, 1}, {4, 1}, {1, 4}, {2, 2}, {9, 1}}
	var mb strings.Builder
	mb.WriteString(head + "eps_r,mu_r,speed,speed_exact,ratio,invariant_drift\n")
	for _, m := range media {
		r := c.speed(m[0], m[1])
		sum.Media = append(sum.Media, r)
		fmt.Fprintf(&mb, "%g,%g,%.9e,%.9e,%.8f,%.1e\n", r.EpsR, r.MuR, r.Speed, r.Expected, r.Ratio, r.Invariant)
	}
	sum.VacSpeed, sum.VacRatio = sum.Media[0].Speed, sum.Media[0].Ratio

	// four slabs
	var lb strings.Builder
	lb.WriteString(head + "eps_r,mu_r,r,r_exact,t,t_exact,width_ratio,width_ratio_exact,energy_back,energy_in,speed_in_slab_over_c0,speed_exact_over_c0,invariant_drift\n")
	for _, m := range media[1:] {
		r, _ := c.slabRun(m[0], m[1], nil, nil)
		sum.Slabs = append(sum.Slabs, r)
		fmt.Fprintf(&lb, "%g,%g,%.6f,%.6f,%.6f,%.6f,%.5f,%.5f,%.6f,%.6f,%.6f,%.6f,%.1e\n", r.EpsR, r.MuR, r.R, r.RExact,
			r.T, r.TExact, r.Width, r.WidthF, r.EnergyR, r.EnergyT, r.Speed/C0(), r.SpeedF/C0(), r.Invariant)
	}

	// sine waves on the grid
	var db strings.Builder
	db.WriteString("# maxwell1d: a sine wave at rest at the start in a box of 200 cells, 20 periods\ncells_per_wavelength,courant,phase_speed_over_c,formula\n")
	for _, sc := range []float64{0.5, 0.9, 1} {
		for _, cells := range []float64{5, 10, 20, 40} {
			d := Dispersion{Cells: cells, Courant: sc, Measured: standing(cells, sc), Formula: PhaseSpeed(cells, sc)}
			sum.Dispersion = append(sum.Dispersion, d)
			fmt.Fprintf(&db, "%g,%g,%.9f,%.9f\n", d.Cells, d.Courant, d.Measured, d.Formula)
		}
	}

	// stability
	var cb strings.Builder
	cb.WriteString("# maxwell1d: a spike of 1 V/m in a box of 40 cells, 400 steps\ncourant,max_e_over_e0,growth_per_step_300_to_400,growth_formula\n")
	for _, sc := range []float64{0.5, 0.9, 1, 1.0005, 1.001, 1.01, 1.05, 1.1} {
		r := stability(sc)
		sum.Courants = append(sum.Courants, r)
		fmt.Fprintf(&cb, "%g,%.6e,%.6f,%.6f\n", r.S, r.MaxE, r.Growth, r.Expected)
	}

	// open ends
	sum.OpenLeft1 = c.openEnds(1)
	sum.OpenLeft = c.openEnds(*s)

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	files := map[string]string{"snapshots.csv": sb.String(), "energy.csv": eb.String(), "media.csv": mb.String(),
		"slabs.csv": lb.String(), "dispersion.csv": db.String(), "stability.csv": cb.String(),
		"summary.json": string(js) + "\n"}
	for name, text := range files {
		if err := write(*out, name, text); err != nil {
			return err
		}
	}

	fmt.Fprintf(w, "c0 = 1/sqrt(eps0 mu0) = %.4f m/s; dz = %g m, dt = %.4e s, courant %g\n", C0(), *dz, g.Dt, *s)
	fmt.Fprintf(w, "vacuum: the pulse moves at %.6e m/s, %.7f c0\n", sum.VacSpeed, sum.VacRatio)
	for _, m := range sum.Media[1:] {
		fmt.Fprintf(w, "eps_r %g, mu_r %g: %.6e m/s, %.7f of c0/sqrt(eps_r mu_r)\n", m.EpsR, m.MuR, m.Speed, m.Ratio)
	}
	f := sum.Figure
	fmt.Fprintf(w, "figure (eps_r %g, mu_r %g), step %d: back %.5f (exact %.5f), in %.5f (exact %.5f), width ratio %.4f (%.4f)\n",
		f.EpsR, f.MuR, last, f.R, f.RExact, f.T, f.TExact, f.Width, f.WidthF)
	fmt.Fprintf(w, "  energy back %.5f, in %.5f, sum %.10f; speed in the slab %.5f c0 (%.5f); invariant drift %.1e\n",
		f.EnergyR, f.EnergyT, f.EnergyR+f.EnergyT, f.Speed/C0(), f.SpeedF/C0(), f.Invariant)
	fmt.Fprintf(w, "  peaks at z = %.4f m (exact %.4f) and %.4f m (exact %.4f)\n", sum.RPeakAt, sum.RPeakAtF, sum.TPeakAt,
		sum.TPeakAtF)
	for _, r := range sum.Slabs {
		fmt.Fprintf(w, "slab eps_r %g, mu_r %g: r %.5f (%.5f), t %.5f (%.5f), width %.4f (%.4f), energy %.5f + %.5f\n",
			r.EpsR, r.MuR, r.R, r.RExact, r.T, r.TExact, r.Width, r.WidthF, r.EnergyR, r.EnergyT)
	}
	for _, d := range sum.Dispersion {
		fmt.Fprintf(w, "sine, %g cells to the wavelength, courant %g: phase speed %.7f c (formula %.7f)\n", d.Cells,
			d.Courant, d.Measured, d.Formula)
	}
	for _, r := range sum.Courants {
		fmt.Fprintf(w, "courant %g: largest |E| %.3e, growth per step %.5f (formula %.5f)\n", r.S, r.MaxE, r.Growth,
			r.Expected)
	}
	fmt.Fprintf(w, "open ends: energy left %.1e at courant 1, %.1e at courant %g\n", sum.OpenLeft1, sum.OpenLeft, *s)
	return nil
}

// write writes text to the file name in the folder dir.
func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
